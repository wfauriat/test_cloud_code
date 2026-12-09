"""Quantity-of-interest (QoI) extraction for steady incompressible Navier-Stokes."""

from __future__ import annotations

import numpy as np
from scipy.optimize import brentq
from scipy.sparse import csr_matrix

from ufe.assembly import (
    FEContext,
    assemble_convection,
    assemble_divergence,
    assemble_stiffness_p2,
)
from ufe.elements import MeshLike, p1_basis, p2_basis, p2_basis_grad
from ufe.geometry import DFGGeometry


def compute_obstacle_forces(
    mesh: MeshLike,
    u: np.ndarray,
    v: np.ndarray,
    p: np.ndarray,
    nu: float,
    obstacle_tag: str = "obstacle",
    fx: np.ndarray | None = None,
    fy: np.ndarray | None = None,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
    K: csr_matrix | None = None,
    Bx: csr_matrix | None = None,
    By: csr_matrix | None = None,
) -> tuple[float, float]:
    """Compute drag F_D and lift F_L on the obstacle via consistent weak-residual evaluation.

    Uses the discrete weak momentum residual dotted with the indicator vector
    ``chi_obs`` (1 on obstacle P2 nodes, 0 elsewhere). With the sign convention
    in ``ufe.assembly``:
        r_x = (nu * K + N(u, v)) @ u + Bx.T @ p - Fx
        r_y = (nu * K + N(u, v)) @ v + By.T @ p - Fy
    the weak residual equals int_{Gamma_obs} (sigma . n_outward_fluid) ds, so the
    force exerted by the fluid on the obstacle is:
        F_D = -chi_obs @ r_x,   F_L = -chi_obs @ r_y.
    """
    if obstacle_tag not in mesh.boundary_nodes:
        raise ValueError(f"Boundary tag {obstacle_tag!r} not found in mesh.boundary_nodes.")

    obs_nodes = mesh.boundary_nodes[obstacle_tag]
    if obs_nodes.size == 0:
        raise ValueError(f"Boundary tag {obstacle_tag!r} has no nodes.")

    fe = ctx if (ctx is not None and ctx.quad_degree >= quad_degree) else FEContext.from_mesh(mesh, quad_degree=quad_degree)
    if K is None:
        K = assemble_stiffness_p2(mesh, quad_degree=quad_degree, ctx=fe)
    if Bx is None or By is None:
        Bx, By = assemble_divergence(mesh, quad_degree=quad_degree, ctx=fe)
    N = assemble_convection(mesh, u, v, quad_degree=quad_degree, ctx=fe)

    A_mom = nu * K + N
    r_x = A_mom @ u + Bx.T @ p
    r_y = A_mom @ v + By.T @ p
    if fx is not None:
        r_x = r_x - fx
    if fy is not None:
        r_y = r_y - fy

    f_drag = -float(np.sum(r_x[obs_nodes]))
    f_lift = -float(np.sum(r_y[obs_nodes]))
    return f_drag, f_lift


def compute_force_coefficients(
    f_drag: float,
    f_lift: float,
    u_mean: float,
    diameter: float,
    rho: float = 1.0,
) -> tuple[float, float]:
    """Compute dimensionless drag and lift coefficients C_D, C_L."""
    denom = 0.5 * rho * (u_mean ** 2) * diameter
    if denom <= 0.0:
        raise ValueError(f"Denominator 0.5 * rho * u_mean^2 * D must be positive, got {denom}.")
    return f_drag / denom, f_lift / denom


def _locate_triangle_and_ref_coords(
    mesh: MeshLike,
    xy: tuple[float, float] | np.ndarray,
    tol: float = 1e-9,
    candidate_tris: np.ndarray | None = None,
) -> tuple[int, float, float]:
    """Locate the triangle containing ``xy`` and return ``(tri_idx, xi, eta)``.

    Uses exact P1 barycentric coordinates first, then refines ``(xi, eta)``
    with Newton iterations if the triangle is curved.
    """
    x, y = float(xy[0]), float(xy[1])
    tri_idx_pool = (
        np.arange(mesh.triangles.shape[0], dtype=np.int64)
        if candidate_tris is None
        else np.asarray(candidate_tris, dtype=np.int64)
    )
    if tri_idx_pool.size == 0:
        raise ValueError(f"No candidate triangles to locate point ({x}, {y}).")

    p1_tris = mesh.triangles[tri_idx_pool, :3]
    v0 = mesh.nodes[p1_tris[:, 0]]
    v1 = mesh.nodes[p1_tris[:, 1]]
    v2 = mesh.nodes[p1_tris[:, 2]]

    e1x = v1[:, 0] - v0[:, 0]
    e1y = v1[:, 1] - v0[:, 1]
    e2x = v2[:, 0] - v0[:, 0]
    e2y = v2[:, 1] - v0[:, 1]
    det = e1x * e2y - e1y * e2x

    dx = x - v0[:, 0]
    dy = y - v0[:, 1]
    xi = (dx * e2y - dy * e2x) / det
    eta = (e1x * dy - e1y * dx) / det
    lam0 = 1.0 - xi - eta

    min_lam = np.minimum(lam0, np.minimum(xi, eta))
    best_local = int(np.argmax(min_lam))
    best_min = float(min_lam[best_local])
    if best_min < -1e-6:
        raise ValueError(f"Point ({x}, {y}) is outside the mesh (min barycentric={best_min:.3e}).")

    tri_idx = int(tri_idx_pool[best_local])
    xi_val = float(xi[best_local])
    eta_val = float(eta[best_local])

    # Clamp tiny numerical overshoot on boundary/vertices
    if best_min < 0.0 and best_min >= -tol:
        xi_val = float(np.clip(xi_val, 0.0, 1.0))
        eta_val = float(np.clip(eta_val, 0.0, 1.0 - xi_val))

    # Refine (xi, eta) for curved isoparametric triangles
    if mesh.curved_triangles.size > 0 and np.any(mesh.curved_triangles == tri_idx):
        elem_coords = mesh.nodes[mesh.triangles[tri_idx]]  # (6, 2)
        xi_c, eta_c = xi_val, eta_val
        for _ in range(5):
            phi = p2_basis(np.array(xi_c), np.array(eta_c))
            pos = phi @ elem_coords
            res = np.array([x - pos[0], y - pos[1]], dtype=np.float64)
            if np.hypot(res[0], res[1]) < 1e-13:
                break
            dphi = p2_basis_grad(np.array(xi_c), np.array(eta_c))
            jac = elem_coords.T @ dphi  # (2, 2): dx/d(xi,eta)
            det_j = jac[0, 0] * jac[1, 1] - jac[0, 1] * jac[1, 0]
            if abs(det_j) < 1e-15:
                break
            d_xi = (jac[1, 1] * res[0] - jac[0, 1] * res[1]) / det_j
            d_eta = (-jac[1, 0] * res[0] + jac[0, 0] * res[1]) / det_j
            xi_c += float(d_xi)
            eta_c += float(d_eta)
        if min(xi_c, eta_c, 1.0 - xi_c - eta_c) >= -1e-6:
            xi_val = float(np.clip(xi_c, 0.0, 1.0))
            eta_val = float(np.clip(eta_c, 0.0, 1.0 - xi_val))

    return tri_idx, xi_val, eta_val


def eval_pressure_at(
    mesh: MeshLike,
    p: np.ndarray,
    xy: tuple[float, float] | np.ndarray,
) -> float:
    """Evaluate the P1 pressure field ``p`` at physical point ``xy = (x, y)``."""
    tri_idx, xi, eta = _locate_triangle_and_ref_coords(mesh, xy)
    psi = p1_basis(np.array(xi), np.array(eta))
    p_elem = p[mesh.triangles[tri_idx, :3]]
    return float(psi @ p_elem)


def eval_velocity_at(
    mesh: MeshLike,
    u: np.ndarray,
    v: np.ndarray,
    xy: tuple[float, float] | np.ndarray,
    candidate_tris: np.ndarray | None = None,
) -> tuple[float, float]:
    """Evaluate the P2 velocity field ``(u, v)`` at physical point ``xy = (x, y)``."""
    tri_idx, xi, eta = _locate_triangle_and_ref_coords(
        mesh, xy, candidate_tris=candidate_tris
    )
    phi = p2_basis(np.array(xi), np.array(eta))
    tri_dofs = mesh.triangles[tri_idx]
    return float(phi @ u[tri_dofs]), float(phi @ v[tri_dofs])


def compute_recirculation_length(
    mesh: MeshLike,
    u: np.ndarray,
    geometry: DFGGeometry | None = None,
    n_samples: int = 400,
) -> float:
    """Compute wake recirculation length L_a behind the obstacle along y = cy.

    Evaluates ``u(x, cy)`` using P2 barycentric interpolation from ``x_rear``
    downstream, and finds the zero-crossing where ``u`` changes from negative
    to positive. Returns ``0.0`` if no recirculation bubble is present.
    """
    geom = geometry if geometry is not None else DFGGeometry()
    hx, _ = geom.obstacle.bounding_half_extents()
    x_rear = geom.cx + hx
    y_c = geom.cy
    x_end = geom.L - 1e-6

    # Pre-filter triangles whose y-bounding box contains y_c and x_max >= x_rear - 1e-6
    tri_coords = mesh.nodes[mesh.triangles]  # (n_tri, 6, 2)
    y_min = np.min(tri_coords[:, :, 1], axis=1)
    y_max = np.max(tri_coords[:, :, 1], axis=1)
    x_max = np.max(tri_coords[:, :, 0], axis=1)
    cand_tris = np.flatnonzero(
        (y_min <= y_c + 1e-6) & (y_max >= y_c - 1e-6) & (x_max >= x_rear - 1e-6)
    )
    if cand_tris.size == 0:
        return 0.0

    xs = np.linspace(x_rear + 1e-5, x_end, n_samples)
    dummy_v = np.zeros_like(u)
    us = np.empty_like(xs)
    for i, x_val in enumerate(xs):
        us[i], _ = eval_velocity_at(mesh, u, dummy_v, (float(x_val), y_c), candidate_tris=cand_tris)

    # Look for first negative region followed by a sign change to >= 0
    neg_indices = np.flatnonzero(us < -1e-12)
    if neg_indices.size == 0:
        return 0.0

    start_idx = int(neg_indices[0])
    for k in range(start_idx, len(xs) - 1):
        if us[k] < 0.0 and us[k + 1] >= 0.0:
            x_root = brentq(
                lambda x_val: eval_velocity_at(
                    mesh, u, dummy_v, (float(x_val), y_c), candidate_tris=cand_tris
                )[0],
                float(xs[k]),
                float(xs[k + 1]),
                xtol=1e-11,
            )
            return float(max(0.0, x_root - x_rear))

    return 0.0


def extract_dfg_qois(
    mesh: MeshLike,
    u: np.ndarray,
    v: np.ndarray,
    p: np.ndarray,
    nu: float,
    u_max: float,
    geometry: DFGGeometry | None = None,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
    K: csr_matrix | None = None,
    Bx: csr_matrix | None = None,
    By: csr_matrix | None = None,
) -> dict[str, float]:
    """Extract all four DFG 2D-1/2D-2 benchmark QoIs: C_D, C_L, L_a, Delta_p."""
    geom = geometry if geometry is not None else DFGGeometry()
    f_d, f_l = compute_obstacle_forces(
        mesh=mesh,
        u=u,
        v=v,
        p=p,
        nu=nu,
        obstacle_tag="obstacle",
        quad_degree=quad_degree,
        ctx=ctx,
        K=K,
        Bx=Bx,
        By=By,
    )
    u_mean = (2.0 / 3.0) * u_max
    _, hy = geom.obstacle.bounding_half_extents()
    diameter = 2.0 * hy
    c_d, c_l = compute_force_coefficients(f_d, f_l, u_mean=u_mean, diameter=diameter)

    hx, _ = geom.obstacle.bounding_half_extents()
    p_front = eval_pressure_at(mesh, p, (geom.cx - hx, geom.cy))
    p_rear = eval_pressure_at(mesh, p, (geom.cx + hx, geom.cy))
    delta_p = p_front - p_rear

    l_a = compute_recirculation_length(mesh, u, geometry=geom)

    return {
        "F_D": f_d,
        "F_L": f_l,
        "C_D": c_d,
        "C_L": c_l,
        "L_a": l_a,
        "Delta_p": delta_p,
        "p_front": p_front,
        "p_rear": p_rear,
    }
