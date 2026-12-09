"""Post-processing of P2/P1 flow fields: vorticity and plotting triangulations."""

from __future__ import annotations

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

from .assembly import FEContext, _get_ctx, assemble_mass_p2
from .elements import MeshLike


def compute_vorticity(
    mesh: MeshLike,
    u: np.ndarray,
    v: np.ndarray,
    quad_degree: int = 5,
    ctx: FEContext | None = None,
) -> np.ndarray:
    """Return the scalar vorticity ``omega = dv/dx - du/dy`` as a P2 nodal field.

    The pointwise curl of a P2 velocity is discontinuous across elements; it is
    mapped back to the continuous P2 space by a consistent L2 projection,
    ``M omega = int phi_i (dv/dx - du/dy) dx``, using the same isoparametric
    quadrature as the solver (curved obstacle edges included).

    Args:
        mesh: P2/P1 mesh satisfying the shared mesh contract.
        u, v: P2 nodal velocity components, shape ``(n_p2,)``.
        quad_degree: Quadrature degree for the projection.
        ctx: Optional cached ``FEContext``.

    Returns:
        Vorticity at P2 nodes, shape ``(n_p2,)``.
    """
    fe = _get_ctx(mesh, quad_degree, ctx)
    tris = mesh.triangles
    u_e = np.asarray(u, dtype=np.float64)[tris]  # (n_tri, 6)
    v_e = np.asarray(v, dtype=np.float64)[tris]
    dv_dx = np.einsum("eqa,ea->eq", fe.grad_phi[..., 0], v_e)
    du_dy = np.einsum("eqa,ea->eq", fe.grad_phi[..., 1], u_e)
    omega_q = dv_dx - du_dy

    elem_rhs = np.einsum("eq,eq,qa->ea", fe.w_q, omega_q, fe.phi_q)
    rhs = np.zeros(mesh.nodes.shape[0], dtype=np.float64)
    np.add.at(rhs, tris, elem_rhs)

    M = assemble_mass_p2(mesh, quad_degree=quad_degree, ctx=fe)
    return splu(sparse.csc_matrix(M)).solve(rhs)


def p2_subtriangles(mesh: MeshLike) -> np.ndarray:
    """Split each P2 triangle into 4 linear sub-triangles over its 6 nodes.

    Useful to contour P2 fields with ``matplotlib.tri`` at full P2 resolution
    (vertices + edge midpoints) instead of the P1 vertices only.

    Returns:
        Integer array of shape ``(4 * n_tri, 3)`` indexing ``mesh.nodes``.
    """
    t = mesh.triangles
    v0, v1, v2, m01, m12, m20 = (t[:, k] for k in range(6))
    sub = np.stack(
        [
            np.column_stack([v0, m01, m20]),
            np.column_stack([m01, v1, m12]),
            np.column_stack([m20, m12, v2]),
            np.column_stack([m01, m12, m20]),
        ],
        axis=1,
    )
    return sub.reshape(-1, 3).astype(np.int64)
