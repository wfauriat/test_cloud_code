"""Self-contained MMS verification tests for ufe P2/P1 finite-element engine."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.sparse.linalg import spsolve

from ufe.assembly import (
    assemble_convection,
    assemble_convection_jacobian,
    assemble_mass_p1,
    assemble_mass_p2,
    assemble_rhs,
    assemble_stiffness_p2,
    compute_errors,
    solve_stokes,
)
from ufe.bc import apply_dirichlet_scalar
from ufe.elements import edge_quadrature, triangle_quadrature


@dataclass
class LocalMesh:
    """Minimal MeshLike implementation for self-contained FEM MMS tests."""

    nodes: np.ndarray
    triangles: np.ndarray
    n_p1_nodes: int
    boundary_edges: dict[str, np.ndarray]
    boundary_nodes: dict[str, np.ndarray]
    curved_triangles: np.ndarray


def _build_p2_from_p1(
    p1_nodes: np.ndarray,
    p1_tris: np.ndarray,
    boundary_p1_edges: dict[str, np.ndarray],
    midpoint_projector: dict[str, callable] | None = None,
) -> LocalMesh:
    """Promote a P1 triangulation to P2 by inserting unique edge midpoints."""
    n_p1 = p1_nodes.shape[0]
    edge_map: dict[tuple[int, int], int] = {}
    mid_coords: list[np.ndarray] = []

    def get_midpoint(a: int, b: int) -> int:
        key = (a, b) if a < b else (b, a)
        if key in edge_map:
            return edge_map[key]
        idx = n_p1 + len(mid_coords)
        edge_map[key] = idx
        mid_coords.append(0.5 * (p1_nodes[a] + p1_nodes[b]))
        return idx

    n_tri = p1_tris.shape[0]
    tris_p2 = np.empty((n_tri, 6), dtype=np.int64)
    tris_p2[:, :3] = p1_tris
    for e in range(n_tri):
        v0, v1, v2 = int(p1_tris[e, 0]), int(p1_tris[e, 1]), int(p1_tris[e, 2])
        tris_p2[e, 3] = get_midpoint(v0, v1)
        tris_p2[e, 4] = get_midpoint(v1, v2)
        tris_p2[e, 5] = get_midpoint(v2, v0)

    nodes_p2 = np.vstack([p1_nodes, np.asarray(mid_coords, dtype=np.float64)])

    boundary_edges: dict[str, np.ndarray] = {}
    boundary_nodes: dict[str, np.ndarray] = {}
    curved_edge_mids: set[int] = set()

    for tag, edges in boundary_p1_edges.items():
        b_edges = np.empty((len(edges), 3), dtype=np.int64)
        for k, (v0, v1) in enumerate(edges):
            mid = get_midpoint(int(v0), int(v1))
            b_edges[k] = [v0, v1, mid]
            if midpoint_projector and tag in midpoint_projector:
                nodes_p2[mid] = midpoint_projector[tag](nodes_p2[v0], nodes_p2[v1])
                curved_edge_mids.add(mid)
        boundary_edges[tag] = b_edges
        boundary_nodes[tag] = np.unique(b_edges.ravel())

    if curved_edge_mids:
        curved_mask = np.isin(tris_p2[:, 3:], list(curved_edge_mids)).any(axis=1)
        curved_tris = np.flatnonzero(curved_mask).astype(np.int64)
    else:
        curved_tris = np.empty(0, dtype=np.int64)

    return LocalMesh(
        nodes=nodes_p2,
        triangles=tris_p2,
        n_p1_nodes=n_p1,
        boundary_edges=boundary_edges,
        boundary_nodes=boundary_nodes,
        curved_triangles=curved_tris,
    )


def make_unit_square_p2_mesh(nx: int, ny: int) -> LocalMesh:
    """Create a structured P2 mesh on [0, 1]^2 with CCW triangles."""
    xs = np.linspace(0.0, 1.0, nx + 1)
    ys = np.linspace(0.0, 1.0, ny + 1)
    gx, gy = np.meshgrid(xs, ys, indexing="ij")
    p1_nodes = np.column_stack([gx.ravel(), gy.ravel()])

    def vid(i: int, j: int) -> int:
        return i * (ny + 1) + j

    tris: list[list[int]] = []
    for i in range(nx):
        for j in range(ny):
            v00 = vid(i, j)
            v10 = vid(i + 1, j)
            v11 = vid(i + 1, j + 1)
            v01 = vid(i, j + 1)
            tris.append([v00, v10, v11])
            tris.append([v00, v11, v01])

    bottom = [[vid(i, 0), vid(i + 1, 0)] for i in range(nx)]
    right = [[vid(nx, j), vid(nx, j + 1)] for j in range(ny)]
    top = [[vid(i + 1, ny), vid(i, ny)] for i in range(nx)]
    left = [[vid(0, j + 1), vid(0, j)] for j in range(ny)]

    return _build_p2_from_p1(
        p1_nodes=p1_nodes,
        p1_tris=np.asarray(tris, dtype=np.int64),
        boundary_p1_edges={
            "bottom": np.asarray(bottom, dtype=np.int64),
            "right": np.asarray(right, dtype=np.int64),
            "top": np.asarray(top, dtype=np.int64),
            "left": np.asarray(left, dtype=np.int64),
        },
    )


def make_annulus_p2_mesh(
    nr: int,
    ntheta: int,
    r_in: float = 0.5,
    r_out: float = 1.0,
    curved: bool = True,
) -> LocalMesh:
    """Create a P2 mesh on the annulus r_in <= r <= r_out."""
    rs = np.linspace(r_in, r_out, nr + 1)
    thetas = np.linspace(0.0, 2.0 * np.pi, ntheta, endpoint=False)

    coords = []
    for r in rs:
        for th in thetas:
            coords.append([r * np.cos(th), r * np.sin(th)])
    p1_nodes = np.asarray(coords, dtype=np.float64)

    def vid(ir: int, it: int) -> int:
        return ir * ntheta + (it % ntheta)

    tris: list[list[int]] = []
    for ir in range(nr):
        for it in range(ntheta):
            v00 = vid(ir, it)
            v10 = vid(ir + 1, it)
            v11 = vid(ir + 1, it + 1)
            v01 = vid(ir, it + 1)
            tris.append([v00, v10, v11])
            tris.append([v00, v11, v01])

    inner = [[vid(0, it), vid(0, it + 1)] for it in range(ntheta)]
    outer = [[vid(nr, it), vid(nr, it + 1)] for it in range(ntheta)]

    def project_circle(radius: float):
        def _proj(p0: np.ndarray, p1: np.ndarray) -> np.ndarray:
            mid = 0.5 * (p0 + p1)
            return radius * mid / np.linalg.norm(mid)

        return _proj

    projectors = (
        {"inner": project_circle(r_in), "outer": project_circle(r_out)} if curved else None
    )

    return _build_p2_from_p1(
        p1_nodes=p1_nodes,
        p1_tris=np.asarray(tris, dtype=np.int64),
        boundary_p1_edges={
            "inner": np.asarray(inner, dtype=np.int64),
            "outer": np.asarray(outer, dtype=np.int64),
        },
        midpoint_projector=projectors,
    )


def _convergence_orders(hs: list[float], errs: list[float]) -> list[float]:
    return [
        float(np.log(errs[i] / errs[i + 1]) / np.log(hs[i] / hs[i + 1]))
        for i in range(len(hs) - 1)
    ]


def test_quadrature_exactness() -> None:
    """Verify Dunavant triangle quadrature and 1D Gauss-Legendre edge rules."""
    from math import factorial

    for deg in (1, 2, 4, 5, 6, 8):
        pts, wts = triangle_quadrature(deg)
        assert np.isclose(np.sum(wts), 0.5, atol=1e-14)
        for i in range(deg + 1):
            for j in range(deg + 1 - i):
                approx = float(np.sum(wts * (pts[:, 0] ** i) * (pts[:, 1] ** j)))
                exact = factorial(i) * factorial(j) / factorial(i + j + 2)
                assert np.isclose(approx, exact, atol=1e-13), f"deg={deg}, i={i}, j={j}"

    pts1d, wts1d = edge_quadrature(4)
    for k in range(8):
        approx = float(np.sum(wts1d * (pts1d**k)))
        exact = 1.0 / (k + 1)
        assert np.isclose(approx, exact, atol=1e-14)


def test_convection_jacobian_finite_difference() -> None:
    """Verify analytical Newton convection Jacobian blocks against finite differences."""
    mesh = make_unit_square_p2_mesh(4, 4)
    rng = np.random.default_rng(42)
    n_p2 = mesh.nodes.shape[0]
    u = rng.normal(size=n_p2)
    v = rng.normal(size=n_p2)
    du = rng.normal(size=n_p2)
    dv = rng.normal(size=n_p2)

    eps = 1e-7
    n_uv = assemble_convection(mesh, u, v)
    cx0 = n_uv @ u
    cy0 = n_uv @ v

    n_pert = assemble_convection(mesh, u + eps * du, v + eps * dv)
    dcx_fd = (n_pert @ (u + eps * du) - cx0) / eps
    dcy_fd = (n_pert @ (v + eps * dv) - cy0) / eps

    c_uu, c_uv, c_vu, c_vv = assemble_convection_jacobian(mesh, u, v)
    dcx_an = c_uu @ du + c_uv @ dv
    dcy_an = c_vu @ du + c_vv @ dv

    assert np.allclose(dcx_an, dcx_fd, atol=1e-6, rtol=1e-6)
    assert np.allclose(dcy_an, dcy_fd, atol=1e-6, rtol=1e-6)


def test_mms_poisson_p2_convergence() -> None:
    """MMS Poisson P2 test: verify L2 order ~3.0 and H1 order ~2.0 on unit square."""

    def u_exact(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return np.sin(np.pi * x) * np.sin(np.pi * y)

    def grad_u_exact(x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return (
            np.pi * np.cos(np.pi * x) * np.sin(np.pi * y),
            np.pi * np.sin(np.pi * x) * np.cos(np.pi * y),
        )

    def f_rhs(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return 2.0 * (np.pi**2) * np.sin(np.pi * x) * np.sin(np.pi * y)

    ns = [4, 8, 16, 32]
    hs: list[float] = []
    l2_errs: list[float] = []
    h1_errs: list[float] = []

    for n in ns:
        mesh = make_unit_square_p2_mesh(n, n)
        K = assemble_stiffness_p2(mesh, quad_degree=5)
        M = assemble_mass_p2(mesh, quad_degree=5)
        assert np.isclose(M.sum(), 1.0, atol=1e-13)

        b = assemble_rhs(mesh, f_rhs, quad_degree=6)
        b_dofs = np.unique(np.concatenate(list(mesh.boundary_nodes.values())))
        A_bc, b_bc = apply_dirichlet_scalar(K, b, b_dofs, 0.0, symmetric=True)
        u_h = spsolve(A_bc, b_bc)

        l2, h1 = compute_errors(mesh, u_h, u_exact, grad_u_exact, quad_degree=6)
        hs.append(1.0 / n)
        l2_errs.append(l2)
        h1_errs.append(h1)

    l2_orders = _convergence_orders(hs, l2_errs)
    h1_orders = _convergence_orders(hs, h1_errs)
    assert l2_orders[-1] > 2.95, f"Expected L2 order ~3.0, got {l2_orders}"
    assert h1_orders[-1] > 1.95, f"Expected H1 order ~2.0, got {h1_orders}"


def test_mms_stokes_p2_p1_convergence() -> None:
    """MMS Stokes P2/P1 test: verify u L2 ~3.0, u H1 ~2.0, p L2 ~2.0."""
    nu = 1.0

    def u_exact(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return np.sin(np.pi * x) * np.cos(np.pi * y)

    def v_exact(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return -np.cos(np.pi * x) * np.sin(np.pi * y)

    def grad_u_exact(x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return (
            np.pi * np.cos(np.pi * x) * np.cos(np.pi * y),
            -np.pi * np.sin(np.pi * x) * np.sin(np.pi * y),
        )

    def grad_v_exact(x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return (
            np.pi * np.sin(np.pi * x) * np.sin(np.pi * y),
            -np.pi * np.cos(np.pi * x) * np.cos(np.pi * y),
        )

    def p_exact(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return np.cos(np.pi * x) * np.cos(np.pi * y)

    def fx_rhs(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return (2.0 * np.pi**2 * nu - np.pi) * np.sin(np.pi * x) * np.cos(np.pi * y)

    def fy_rhs(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return -(2.0 * np.pi**2 * nu + np.pi) * np.cos(np.pi * x) * np.sin(np.pi * y)

    ns = [4, 8, 16, 32]
    hs: list[float] = []
    u_l2_errs: list[float] = []
    u_h1_errs: list[float] = []
    p_l2_errs: list[float] = []

    for n in ns:
        mesh = make_unit_square_p2_mesh(n, n)
        M_p = assemble_mass_p1(mesh, quad_degree=4)
        assert np.isclose(M_p.sum(), 1.0, atol=1e-13)

        b_dofs = np.unique(np.concatenate(list(mesh.boundary_nodes.values())))
        u_h, v_h, p_h = solve_stokes(
            mesh,
            nu=nu,
            fx_func=fx_rhs,
            fy_func=fy_rhs,
            u_dofs=b_dofs,
            u_bc=u_exact,
            v_dofs=b_dofs,
            v_bc=v_exact,
            mean_zero_pressure=True,
            quad_degree=6,
        )

        u_l2, u_h1 = compute_errors(mesh, u_h, u_exact, grad_u_exact, quad_degree=6)
        v_l2, v_h1 = compute_errors(mesh, v_h, v_exact, grad_v_exact, quad_degree=6)
        p_l2, _ = compute_errors(mesh, p_h, p_exact, is_p1=True, quad_degree=6)

        hs.append(1.0 / n)
        u_l2_errs.append(float(np.hypot(u_l2, v_l2)))
        u_h1_errs.append(float(np.hypot(u_h1, v_h1)))
        p_l2_errs.append(p_l2)

    u_l2_orders = _convergence_orders(hs, u_l2_errs)
    u_h1_orders = _convergence_orders(hs, u_h1_errs)
    p_l2_orders = _convergence_orders(hs, p_l2_errs)

    assert u_l2_orders[-1] > 2.95, f"Expected velocity L2 order ~3.0, got {u_l2_orders}"
    assert u_h1_orders[-1] > 1.95, f"Expected velocity H1 order ~2.0, got {u_h1_orders}"
    assert p_l2_orders[-1] > 1.95, f"Expected pressure L2 order ~2.0, got {p_l2_orders}"


def test_curved_boundary_restoration() -> None:
    """Verify straight-sided P1 geometry degrades on an annulus while curved P2 restores O(h^3) L2 / O(h^2) H1."""
    r_in, r_out = 0.5, 1.0

    def u_exact(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        r2 = x * x + y * y
        return (r2 - r_in**2) * (r_out**2 - r2)

    def grad_u_exact(x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        r2 = x * x + y * y
        factor = 2.0 * (r_in**2 + r_out**2 - 2.0 * r2)
        return factor * x, factor * y

    def f_rhs(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        r2 = x * x + y * y
        return 16.0 * r2 - 4.0 * (r_in**2 + r_out**2)

    levels = [(2, 16), (4, 32), (8, 64), (16, 128)]
    hs = [1.0 / nr for nr, _ in levels]

    def run_study(curved: bool) -> tuple[list[float], list[float]]:
        l2s, h1s = [], []
        for nr, nt in levels:
            mesh = make_annulus_p2_mesh(nr, nt, r_in=r_in, r_out=r_out, curved=curved)
            K = assemble_stiffness_p2(mesh, quad_degree=6)
            b = assemble_rhs(mesh, f_rhs, quad_degree=6)
            b_dofs = np.unique(np.concatenate(list(mesh.boundary_nodes.values())))
            # Homogeneous Dirichlet u = 0 on boundary (exposes geometric approximation error on straight meshes)
            A_bc, b_bc = apply_dirichlet_scalar(K, b, b_dofs, 0.0, symmetric=True)
            u_h = spsolve(A_bc, b_bc)
            l2, h1 = compute_errors(mesh, u_h, u_exact, grad_u_exact, quad_degree=6)
            l2s.append(l2)
            h1s.append(h1)
        return l2s, h1s

    l2_straight, h1_straight = run_study(curved=False)
    l2_curved, h1_curved = run_study(curved=True)

    ord_l2_straight = _convergence_orders(hs, l2_straight)
    ord_h1_straight = _convergence_orders(hs, h1_straight)
    ord_l2_curved = _convergence_orders(hs, l2_curved)
    ord_h1_curved = _convergence_orders(hs, h1_curved)

    # Straight-sided geometry degrades to ~2.0 in L2 and ~1.5 in H1
    assert ord_l2_straight[-1] < 2.2, f"Expected degraded straight L2 order, got {ord_l2_straight}"
    assert ord_h1_straight[-1] < 1.7, f"Expected degraded straight H1 order, got {ord_h1_straight}"

    # Curved isoparametric P2 restores optimal ~3.0 L2 and ~2.0 H1
    assert ord_l2_curved[-1] > 2.9, f"Expected restored curved L2 order ~3.0, got {ord_l2_curved}"
    assert ord_h1_curved[-1] > 1.95, f"Expected restored curved H1 order ~2.0, got {ord_h1_curved}"
