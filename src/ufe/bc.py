"""Dirichlet boundary conditions and pressure-pin constraints for scalar and coupled systems."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from scipy import sparse
from scipy.sparse import csr_matrix, spmatrix

from ufe.elements import MeshLike, compute_isoparametric_geometry


def _resolve_values(
    dofs: np.ndarray,
    values: np.ndarray | float | Callable[[np.ndarray, np.ndarray], np.ndarray],
    nodes: np.ndarray | None = None,
) -> np.ndarray:
    """Evaluate or broadcast Dirichlet values for the given DOF indices."""
    if callable(values):
        if nodes is None:
            raise ValueError("`nodes` must be provided when Dirichlet `values` is callable.")
        coords = nodes[dofs]
        vals = np.asarray(values(coords[:, 0], coords[:, 1]), dtype=np.float64)
        return np.broadcast_to(vals, (len(dofs),)).copy()
    arr = np.asarray(values, dtype=np.float64)
    if arr.ndim == 0:
        return np.full(len(dofs), float(arr), dtype=np.float64)
    if arr.shape != (len(dofs),):
        raise ValueError(f"Expected values of shape ({len(dofs)},), got {arr.shape}.")
    return arr.copy()


def apply_dirichlet_scalar(
    A: spmatrix,
    b: np.ndarray,
    dofs: np.ndarray,
    values: np.ndarray | float | Callable[[np.ndarray, np.ndarray], np.ndarray],
    nodes: np.ndarray | None = None,
    symmetric: bool = True,
) -> tuple[csr_matrix, np.ndarray]:
    """Apply Dirichlet boundary conditions to a scalar linear system ``A u = b``.

    When ``symmetric=True`` (default), uses symmetric lifting:
        b <- b - A[:, dofs] @ vals
        rows & cols in `dofs` zeroed, diagonal set to 1.0, b[dofs] <- vals.
    When ``symmetric=False``, performs exact row replacement:
        rows in `dofs` zeroed, diagonal set to 1.0, b[dofs] <- vals.
    """
    A_csr = A.tocsr()
    b_new = np.asarray(b, dtype=np.float64).copy()
    n = A_csr.shape[0]

    dofs_arr = np.asarray(dofs, dtype=np.int64).ravel()
    if dofs_arr.size == 0:
        return A_csr, b_new

    vals_arr = _resolve_values(dofs_arr, values, nodes=nodes)
    # Deduplicate while preserving deterministic order (last occurrence wins if duplicated)
    _, rev_idx = np.unique(dofs_arr[::-1], return_index=True)
    keep_idx = len(dofs_arr) - 1 - rev_idx
    order = np.argsort(dofs_arr[keep_idx])
    dofs_u = dofs_arr[keep_idx][order]
    vals_u = vals_arr[keep_idx][order]

    if symmetric:
        b_new -= A_csr[:, dofs_u] @ vals_u

    free_mask = np.ones(n, dtype=np.float64)
    free_mask[dofs_u] = 0.0
    D_free = sparse.diags(free_mask, format="csr")
    D_bc = sparse.diags(1.0 - free_mask, format="csr")

    if symmetric:
        A_new = (D_free @ A_csr @ D_free + D_bc).tocsr()
    else:
        A_new = (D_free @ A_csr + D_bc).tocsr()

    A_new.eliminate_zeros()
    b_new[dofs_u] = vals_u
    return A_new, b_new


def apply_dirichlet_stokes(
    A: spmatrix,
    b: np.ndarray,
    n_p2: int,
    u_dofs: np.ndarray,
    u_values: np.ndarray | float | Callable[[np.ndarray, np.ndarray], np.ndarray],
    v_dofs: np.ndarray,
    v_values: np.ndarray | float | Callable[[np.ndarray, np.ndarray], np.ndarray],
    p_pin_dof: int | None = None,
    p_pin_val: float = 0.0,
    nodes: np.ndarray | None = None,
    symmetric: bool = True,
) -> tuple[csr_matrix, np.ndarray]:
    """Apply Dirichlet BCs to a coupled (u, v, p) Stokes or Navier-Stokes system.

    Unknown ordering is assumed to be ``[u (0..n_p2-1), v (n_p2..2*n_p2-1), p (2*n_p2..)]``.
    """
    u_dofs_arr = np.asarray(u_dofs, dtype=np.int64).ravel()
    v_dofs_arr = np.asarray(v_dofs, dtype=np.int64).ravel()

    u_vals = _resolve_values(u_dofs_arr, u_values, nodes=nodes) if u_dofs_arr.size > 0 else np.empty(0)
    v_vals = _resolve_values(v_dofs_arr, v_values, nodes=nodes) if v_dofs_arr.size > 0 else np.empty(0)

    dof_parts = [u_dofs_arr, n_p2 + v_dofs_arr]
    val_parts = [u_vals, v_vals]

    if p_pin_dof is not None:
        dof_parts.append(np.array([2 * n_p2 + int(p_pin_dof)], dtype=np.int64))
        val_parts.append(np.array([float(p_pin_val)], dtype=np.float64))

    all_dofs = np.concatenate(dof_parts)
    all_vals = np.concatenate(val_parts)
    return apply_dirichlet_scalar(A, b, all_dofs, all_vals, symmetric=symmetric)


def compute_pressure_integral_weights(mesh: MeshLike, quad_degree: int = 4) -> np.ndarray:
    """Return vector ``c`` of shape ``(n_p1_nodes,)`` such that ``c @ p == int_Omega p dx``."""
    _, w_q, _, _, psi_q, _ = compute_isoparametric_geometry(mesh, quad_degree=quad_degree)
    # elem_c[e, a] = sum_q w_q[e, q] * psi_q[q, a]
    elem_c = np.einsum("eq,qa->ea", w_q, psi_q)
    p1_tris = mesh.triangles[:, :3]
    c = np.zeros(mesh.n_p1_nodes, dtype=np.float64)
    np.add.at(c, p1_tris, elem_c)
    return c


def add_pressure_mean_constraint(
    A: spmatrix,
    b: np.ndarray,
    mesh: MeshLike,
    target_mean: float = 0.0,
    quad_degree: int = 4,
) -> tuple[csr_matrix, np.ndarray]:
    """Augment a Stokes/NS system with a Lagrange multiplier enforcing int_Omega p dx = target_mean * |Omega|.

    Appends one row and one column to ``A`` and one entry to ``b``.
    Preserves symmetry if ``A`` is symmetric.
    """
    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes
    expected_n = 2 * n_p2 + n_p1
    if A.shape != (expected_n, expected_n):
        raise ValueError(f"Expected system shape ({expected_n}, {expected_n}), got {A.shape}.")

    c = compute_pressure_integral_weights(mesh, quad_degree=quad_degree)
    domain_area = float(np.sum(c))

    c_full = np.zeros((1, expected_n), dtype=np.float64)
    c_full[0, 2 * n_p2 :] = c
    c_sparse = sparse.csr_matrix(c_full)
    zero_corner = sparse.csr_matrix((1, 1), dtype=np.float64)

    A_aug = sparse.bmat([[A.tocsr(), c_sparse.T], [c_sparse, zero_corner]], format="csr")
    b_aug = np.concatenate([np.asarray(b, dtype=np.float64), [target_mean * domain_area]])
    return A_aug, b_aug


def shift_pressure_zero_mean(p: np.ndarray, mesh: MeshLike, quad_degree: int = 4) -> np.ndarray:
    """Shift a P1 pressure vector by a constant so its integral over Omega is zero."""
    c = compute_pressure_integral_weights(mesh, quad_degree=quad_degree)
    area = float(np.sum(c))
    mean_p = float(c @ p) / area
    return p - mean_p
