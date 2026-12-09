"""Post-processing of P2/P1 flow fields: vorticity and plotting triangulations."""

from __future__ import annotations

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

from .assembly import FEContext, _get_ctx, assemble_mass_p2
from .elements import MeshLike


class VorticityProjector:
    """Reusable vorticity operator for one mesh (quadrature and factorized mass matrix cached).

    Use it to post-process many snapshots of the same run: the isoparametric
    geometry and the sparse LU factorization of the P2 mass matrix are built
    once, so each call only costs one element loop and one triangular solve.
    """

    def __init__(self, mesh: MeshLike, quad_degree: int = 5, ctx: FEContext | None = None) -> None:
        self.mesh = mesh
        self.fe = _get_ctx(mesh, quad_degree, ctx)
        M = assemble_mass_p2(mesh, quad_degree=self.fe.quad_degree, ctx=self.fe)
        self._lu = splu(sparse.csc_matrix(M))

    def __call__(self, u: np.ndarray, v: np.ndarray) -> np.ndarray:
        """Return P2 nodal vorticity ``dv/dx - du/dy`` for P2 nodal velocities ``u``, ``v``."""
        fe = self.fe
        tris = self.mesh.triangles
        u_e = np.asarray(u, dtype=np.float64)[tris]  # (n_tri, 6)
        v_e = np.asarray(v, dtype=np.float64)[tris]
        omega_q = np.einsum("eqa,ea->eq", fe.grad_phi[..., 0], v_e) - np.einsum(
            "eqa,ea->eq", fe.grad_phi[..., 1], u_e
        )
        elem_rhs = np.einsum("eq,eq,qa->ea", fe.w_q, omega_q, fe.phi_q)
        rhs = np.zeros(self.mesh.nodes.shape[0], dtype=np.float64)
        np.add.at(rhs, tris, elem_rhs)
        return self._lu.solve(rhs)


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
    quadrature as the solver (curved obstacle edges included). For many
    snapshots of one run, build a ``VorticityProjector`` once instead.

    Args:
        mesh: P2/P1 mesh satisfying the shared mesh contract.
        u, v: P2 nodal velocity components, shape ``(n_p2,)``.
        quad_degree: Quadrature degree for the projection.
        ctx: Optional cached ``FEContext``.

    Returns:
        Vorticity at P2 nodes, shape ``(n_p2,)``.
    """
    return VorticityProjector(mesh, quad_degree=quad_degree, ctx=ctx)(u, v)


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
