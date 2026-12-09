"""Vectorized sparse finite-element matrix assembly and error evaluation for Taylor-Hood P2/P1."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np
from scipy import sparse
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import spsolve

from ufe.bc import (
    add_pressure_mean_constraint,
    apply_dirichlet_stokes,
    shift_pressure_zero_mean,
)
from ufe.elements import MeshLike, compute_isoparametric_geometry


@dataclass(frozen=True)
class FEContext:
    """Cached isoparametric quadrature geometry for a mesh at a given quadrature degree."""

    mesh: MeshLike
    quad_degree: int
    x_q: np.ndarray
    w_q: np.ndarray
    phi_q: np.ndarray
    grad_phi: np.ndarray
    psi_q: np.ndarray
    grad_psi: np.ndarray

    @classmethod
    def from_mesh(cls, mesh: MeshLike, quad_degree: int = 5) -> FEContext:
        x_q, w_q, phi_q, grad_phi, psi_q, grad_psi = compute_isoparametric_geometry(
            mesh, quad_degree=quad_degree
        )
        return cls(
            mesh=mesh,
            quad_degree=quad_degree,
            x_q=x_q,
            w_q=w_q,
            phi_q=phi_q,
            grad_phi=grad_phi,
            psi_q=psi_q,
            grad_psi=grad_psi,
        )


def _get_ctx(mesh: MeshLike, quad_degree: int, ctx: FEContext | None) -> FEContext:
    if ctx is not None and ctx.quad_degree >= quad_degree:
        return ctx
    return FEContext.from_mesh(mesh, quad_degree=quad_degree)


def _assemble_coo(
    elem_mats: np.ndarray,
    row_dofs: np.ndarray,
    col_dofs: np.ndarray,
    shape: tuple[int, int],
) -> csr_matrix:
    """Assemble element matrices of shape (n_tri, n_r, n_c) into a CSR sparse matrix."""
    n_tri, n_r, n_c = elem_mats.shape
    rows = np.broadcast_to(row_dofs[:, :, None], (n_tri, n_r, n_c)).ravel()
    cols = np.broadcast_to(col_dofs[:, None, :], (n_tri, n_r, n_c)).ravel()
    mat = sparse.coo_matrix((elem_mats.ravel(), (rows, cols)), shape=shape).tocsr()
    mat.sum_duplicates()
    return mat


def assemble_mass_p2(
    mesh: MeshLike,
    quad_degree: int = 5,
    ctx: FEContext | None = None,
) -> csr_matrix:
    """Assemble the P2 scalar mass matrix M_{ij} = int_Omega phi_i phi_j dx (n_p2 x n_p2)."""
    fe = _get_ctx(mesh, quad_degree, ctx)
    n_p2 = mesh.nodes.shape[0]
    p2_tris = mesh.triangles
    # elem_m[e, a, b] = sum_q w_q[e, q] * phi_q[q, a] * phi_q[q, b]
    elem_m = np.einsum("eq,qa,qb->eab", fe.w_q, fe.phi_q, fe.phi_q)
    return _assemble_coo(elem_m, p2_tris, p2_tris, (n_p2, n_p2))


def assemble_stiffness_p2(
    mesh: MeshLike,
    quad_degree: int = 5,
    ctx: FEContext | None = None,
) -> csr_matrix:
    """Assemble the P2 scalar stiffness matrix K_{ij} = int_Omega grad(phi_i) . grad(phi_j) dx."""
    fe = _get_ctx(mesh, quad_degree, ctx)
    n_p2 = mesh.nodes.shape[0]
    p2_tris = mesh.triangles
    elem_k = np.einsum("eq,eqad,eqbd->eab", fe.w_q, fe.grad_phi, fe.grad_phi)
    return _assemble_coo(elem_k, p2_tris, p2_tris, (n_p2, n_p2))


def assemble_mass_p1(
    mesh: MeshLike,
    quad_degree: int = 4,
    ctx: FEContext | None = None,
) -> csr_matrix:
    """Assemble the P1 pressure mass matrix (M_p)_{ij} = int_Omega psi_i psi_j dx (n_p1 x n_p1)."""
    fe = _get_ctx(mesh, quad_degree, ctx)
    n_p1 = mesh.n_p1_nodes
    p1_tris = mesh.triangles[:, :3]
    elem_mp = np.einsum("eq,qa,qb->eab", fe.w_q, fe.psi_q, fe.psi_q)
    return _assemble_coo(elem_mp, p1_tris, p1_tris, (n_p1, n_p1))


def assemble_divergence(
    mesh: MeshLike,
    quad_degree: int = 5,
    ctx: FEContext | None = None,
) -> tuple[csr_matrix, csr_matrix]:
    """Assemble P1/P2 divergence blocks Bx, By of shape (n_p1 x n_p2).

    Sign convention:
        (Bx)_{ij} = -int_Omega psi_i (d phi_j / dx) dx
        (By)_{ij} = -int_Omega psi_i (d phi_j / dy) dx
    so that the symmetric Stokes saddle-point system is:
        [[nu*K, 0, Bx.T], [0, nu*K, By.T], [Bx, By, 0]] [u, v, p]^T = [Fx, Fy, 0]^T.
    """
    fe = _get_ctx(mesh, quad_degree, ctx)
    n_p1 = mesh.n_p1_nodes
    n_p2 = mesh.nodes.shape[0]
    p1_tris = mesh.triangles[:, :3]
    p2_tris = mesh.triangles

    elem_bx = -np.einsum("eq,qa,eqb->eab", fe.w_q, fe.psi_q, fe.grad_phi[:, :, :, 0])
    elem_by = -np.einsum("eq,qa,eqb->eab", fe.w_q, fe.psi_q, fe.grad_phi[:, :, :, 1])

    bx = _assemble_coo(elem_bx, p1_tris, p2_tris, (n_p1, n_p2))
    by = _assemble_coo(elem_by, p1_tris, p2_tris, (n_p1, n_p2))
    return bx, by


def assemble_convection(
    mesh: MeshLike,
    u: np.ndarray,
    v: np.ndarray,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
) -> csr_matrix:
    """Assemble the P2 convection matrix N(u, v) of shape (n_p2 x n_p2).

    N(u, v)_{ij} = int_Omega phi_i (u_h d(phi_j)/dx + v_h d(phi_j)/dy) dx.
    """
    fe = _get_ctx(mesh, quad_degree, ctx)
    n_p2 = mesh.nodes.shape[0]
    p2_tris = mesh.triangles

    u_elem = u[p2_tris]  # (n_tri, 6)
    v_elem = v[p2_tris]
    u_q = np.einsum("qa,ea->eq", fe.phi_q, u_elem)  # (n_tri, n_q)
    v_q = np.einsum("qa,ea->eq", fe.phi_q, v_elem)

    # adv_grad_phi[e, q, b] = u_q * dphi_b/dx + v_q * dphi_b/dy
    adv_grad_phi = (
        u_q[:, :, None] * fe.grad_phi[:, :, :, 0]
        + v_q[:, :, None] * fe.grad_phi[:, :, :, 1]
    )
    elem_n = np.einsum("eq,qa,eqb->eab", fe.w_q, fe.phi_q, adv_grad_phi)
    return _assemble_coo(elem_n, p2_tris, p2_tris, (n_p2, n_p2))


def assemble_convection_jacobian(
    mesh: MeshLike,
    u: np.ndarray,
    v: np.ndarray,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
) -> tuple[csr_matrix, csr_matrix, csr_matrix, csr_matrix]:
    """Assemble linearized Newton convective Jacobian blocks (C_uu, C_uv, C_vu, C_vv).

    For the nonlinear residual c_x(u, v) = N(u, v) u, c_y(u, v) = N(u, v) v:
        C_uu = N(u, v) + int phi_i phi_j (du/dx) dx
        C_uv =           int phi_i phi_j (du/dy) dx
        C_vu =           int phi_i phi_j (dv/dx) dx
        C_vv = N(u, v) + int phi_i phi_j (dv/dy) dx
    """
    fe = _get_ctx(mesh, quad_degree, ctx)
    n_p2 = mesh.nodes.shape[0]
    p2_tris = mesh.triangles

    u_elem = u[p2_tris]
    v_elem = v[p2_tris]
    u_q = np.einsum("qa,ea->eq", fe.phi_q, u_elem)
    v_q = np.einsum("qa,ea->eq", fe.phi_q, v_elem)

    du_dx = np.einsum("eqa,ea->eq", fe.grad_phi[:, :, :, 0], u_elem)
    du_dy = np.einsum("eqa,ea->eq", fe.grad_phi[:, :, :, 1], u_elem)
    dv_dx = np.einsum("eqa,ea->eq", fe.grad_phi[:, :, :, 0], v_elem)
    dv_dy = np.einsum("eqa,ea->eq", fe.grad_phi[:, :, :, 1], v_elem)

    adv_grad_phi = (
        u_q[:, :, None] * fe.grad_phi[:, :, :, 0]
        + v_q[:, :, None] * fe.grad_phi[:, :, :, 1]
    )
    elem_n = np.einsum("eq,qa,eqb->eab", fe.w_q, fe.phi_q, adv_grad_phi)

    elem_cuu = elem_n + np.einsum("eq,eq,qa,qb->eab", fe.w_q, du_dx, fe.phi_q, fe.phi_q)
    elem_cuv = np.einsum("eq,eq,qa,qb->eab", fe.w_q, du_dy, fe.phi_q, fe.phi_q)
    elem_cvu = np.einsum("eq,eq,qa,qb->eab", fe.w_q, dv_dx, fe.phi_q, fe.phi_q)
    elem_cvv = elem_n + np.einsum("eq,eq,qa,qb->eab", fe.w_q, dv_dy, fe.phi_q, fe.phi_q)

    c_uu = _assemble_coo(elem_cuu, p2_tris, p2_tris, (n_p2, n_p2))
    c_uv = _assemble_coo(elem_cuv, p2_tris, p2_tris, (n_p2, n_p2))
    c_vu = _assemble_coo(elem_cvu, p2_tris, p2_tris, (n_p2, n_p2))
    c_vv = _assemble_coo(elem_cvv, p2_tris, p2_tris, (n_p2, n_p2))
    return c_uu, c_uv, c_vu, c_vv


def assemble_rhs(
    mesh: MeshLike,
    f_func: Callable[[np.ndarray, np.ndarray], np.ndarray],
    quad_degree: int = 6,
    ctx: FEContext | None = None,
) -> np.ndarray:
    """Assemble the P2 scalar load vector F_i = int_Omega f(x, y) phi_i(x, y) dx."""
    fe = _get_ctx(mesh, quad_degree, ctx)
    n_p2 = mesh.nodes.shape[0]
    p2_tris = mesh.triangles

    f_q = np.asarray(f_func(fe.x_q[:, :, 0], fe.x_q[:, :, 1]), dtype=np.float64)
    f_q = np.broadcast_to(f_q, fe.w_q.shape)
    elem_f = np.einsum("eq,eq,qa->ea", fe.w_q, f_q, fe.phi_q)

    rhs = np.zeros(n_p2, dtype=np.float64)
    np.add.at(rhs, p2_tris, elem_f)
    return rhs


def assemble_vector_rhs(
    mesh: MeshLike,
    fx_func: Callable[[np.ndarray, np.ndarray], np.ndarray] | None,
    fy_func: Callable[[np.ndarray, np.ndarray], np.ndarray] | None,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Assemble P2 load vectors (Fx, Fy) for a 2D vector forcing (fx, fy)."""
    fe = _get_ctx(mesh, quad_degree, ctx)
    n_p2 = mesh.nodes.shape[0]
    fx = assemble_rhs(mesh, fx_func, quad_degree=quad_degree, ctx=fe) if fx_func is not None else np.zeros(n_p2)
    fy = assemble_rhs(mesh, fy_func, quad_degree=quad_degree, ctx=fe) if fy_func is not None else np.zeros(n_p2)
    return fx, fy


def compute_errors(
    mesh: MeshLike,
    u_h: np.ndarray,
    u_exact: Callable[[np.ndarray, np.ndarray], np.ndarray],
    grad_u_exact: Callable[[np.ndarray, np.ndarray], tuple[np.ndarray, np.ndarray]] | None = None,
    is_p1: bool = False,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
) -> tuple[float, float]:
    """Compute exact L2 and H1 errors of a P2 (or P1) FE solution against analytical functions.

    Args:
        mesh: MeshLike object.
        u_h: Nodal FE solution vector of shape (n_p2,) or (n_p1,).
        u_exact: Analytical function ``u_exact(x, y) -> array``.
        grad_u_exact: Optional analytical gradient ``grad_u_exact(x, y) -> (du_dx, du_dy)``.
        is_p1: If True, ``u_h`` is a P1 nodal vector of length ``mesh.n_p1_nodes``.
        quad_degree: Quadrature degree for error integration (default 6).
        ctx: Optional precomputed FEContext.

    Returns:
        (l2_error, h1_error): L2 norm of ``u_h - u_exact`` and full H1 norm
        ``sqrt(||e||_{L2}^2 + ||grad e||_{L2}^2)`` (or ``l2_error`` if ``grad_u_exact`` is None).
    """
    fe = _get_ctx(mesh, quad_degree, ctx)
    xq = fe.x_q[:, :, 0]
    yq = fe.x_q[:, :, 1]

    if is_p1:
        u_elem = u_h[mesh.triangles[:, :3]]
        uh_q = np.einsum("qa,ea->eq", fe.psi_q, u_elem)
        basis_grad = fe.grad_psi
    else:
        u_elem = u_h[mesh.triangles]
        uh_q = np.einsum("qa,ea->eq", fe.phi_q, u_elem)
        basis_grad = fe.grad_phi

    u_ex_q = np.broadcast_to(np.asarray(u_exact(xq, yq), dtype=np.float64), fe.w_q.shape)
    err_q = uh_q - u_ex_q
    l2_sq = float(np.sum(fe.w_q * (err_q * err_q)))
    l2_err = float(np.sqrt(max(l2_sq, 0.0)))

    if grad_u_exact is None:
        return l2_err, l2_err

    guh_x = np.einsum("eqa,ea->eq", basis_grad[:, :, :, 0], u_elem)
    guh_y = np.einsum("eqa,ea->eq", basis_grad[:, :, :, 1], u_elem)
    gex_x, gex_y = grad_u_exact(xq, yq)
    gex_x_q = np.broadcast_to(np.asarray(gex_x, dtype=np.float64), fe.w_q.shape)
    gex_y_q = np.broadcast_to(np.asarray(gex_y, dtype=np.float64), fe.w_q.shape)

    grad_err_sq = (guh_x - gex_x_q) ** 2 + (guh_y - gex_y_q) ** 2
    h1_semi_sq = float(np.sum(fe.w_q * grad_err_sq))
    h1_err = float(np.sqrt(max(l2_sq + h1_semi_sq, 0.0)))
    return l2_err, h1_err


def build_stokes_system(
    mesh: MeshLike,
    nu: float,
    fx_func: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
    fy_func: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
) -> tuple[csr_matrix, np.ndarray]:
    """Build the unconstrained symmetric Stokes saddle-point system A x = b.

    System block structure:
        [[nu*K,   0,  Bx.T],
         [  0,  nu*K, By.T],
         [ Bx,   By,   0  ]]
    """
    fe = _get_ctx(mesh, quad_degree, ctx)
    n_p1 = mesh.n_p1_nodes
    K = assemble_stiffness_p2(mesh, quad_degree=quad_degree, ctx=fe)
    Bx, By = assemble_divergence(mesh, quad_degree=quad_degree, ctx=fe)
    nu_K = nu * K

    A = sparse.bmat(
        [
            [nu_K, None, Bx.T],
            [None, nu_K, By.T],
            [Bx, By, None],
        ],
        format="csr",
    )
    Fx, Fy = assemble_vector_rhs(mesh, fx_func, fy_func, quad_degree=quad_degree, ctx=fe)
    b = np.concatenate([Fx, Fy, np.zeros(n_p1, dtype=np.float64)])
    return A, b


def solve_stokes(
    mesh: MeshLike,
    nu: float,
    fx_func: Callable[[np.ndarray, np.ndarray], np.ndarray] | None,
    fy_func: Callable[[np.ndarray, np.ndarray], np.ndarray] | None,
    u_dofs: np.ndarray,
    u_bc: np.ndarray | float | Callable[[np.ndarray, np.ndarray], np.ndarray],
    v_dofs: np.ndarray,
    v_bc: np.ndarray | float | Callable[[np.ndarray, np.ndarray], np.ndarray],
    p_pin_dof: int | None = None,
    p_pin_val: float = 0.0,
    mean_zero_pressure: bool = False,
    quad_degree: int = 6,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Assemble and solve the steady Stokes system with Dirichlet BCs.

    Returns:
        (u, v, p): Velocity P2 nodal arrays (n_p2,) and pressure P1 nodal array (n_p1,).
    """
    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes

    A, b = build_stokes_system(mesh, nu, fx_func, fy_func, quad_degree=quad_degree)
    A_bc, b_bc = apply_dirichlet_stokes(
        A,
        b,
        n_p2=n_p2,
        u_dofs=u_dofs,
        u_values=u_bc,
        v_dofs=v_dofs,
        v_values=v_bc,
        p_pin_dof=p_pin_dof,
        p_pin_val=p_pin_val,
        nodes=mesh.nodes,
        symmetric=True,
    )

    if mean_zero_pressure and p_pin_dof is None:
        A_bc, b_bc = add_pressure_mean_constraint(A_bc, b_bc, mesh, target_mean=0.0, quad_degree=quad_degree)
        sol = spsolve(A_bc, b_bc)
        u = sol[:n_p2]
        v = sol[n_p2 : 2 * n_p2]
        p = sol[2 * n_p2 : 2 * n_p2 + n_p1]
    else:
        sol = spsolve(A_bc, b_bc)
        u = sol[:n_p2]
        v = sol[n_p2 : 2 * n_p2]
        p = sol[2 * n_p2 :]
        if mean_zero_pressure:
            p = shift_pressure_zero_mean(p, mesh, quad_degree=quad_degree)

    return u, v, p
