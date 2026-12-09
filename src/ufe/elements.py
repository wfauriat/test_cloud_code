"""Reference finite elements, quadrature rules, and isoparametric P2 mappings."""

from __future__ import annotations

from functools import lru_cache
from typing import Protocol

import numpy as np


class MeshLike(Protocol):
    """Duck-typed mesh protocol shared across ufe modules."""

    nodes: np.ndarray
    triangles: np.ndarray
    n_p1_nodes: int
    boundary_edges: dict[str, np.ndarray]
    boundary_nodes: dict[str, np.ndarray]
    curved_triangles: np.ndarray


@lru_cache(maxsize=16)
def triangle_quadrature(degree: int) -> tuple[np.ndarray, np.ndarray]:
    """Return symmetric quadrature points and weights on the reference triangle.

    Reference triangle has vertices (0, 0), (1, 0), (0, 1) and area 0.5.
    Weights sum to 0.5.

    Args:
        degree: Minimum polynomial degree of exactness (supports up to 8).

    Returns:
        points: Array of shape (n_q, 2) with (xi, eta) coordinates.
        weights: Array of shape (n_q,) with quadrature weights summing to 0.5.
    """
    if degree <= 1:
        pts = np.array([[1.0 / 3.0, 1.0 / 3.0]], dtype=np.float64)
        wts = np.array([0.5], dtype=np.float64)
    elif degree <= 2:
        pts = np.array(
            [
                [1.0 / 6.0, 1.0 / 6.0],
                [2.0 / 3.0, 1.0 / 6.0],
                [1.0 / 6.0, 2.0 / 3.0],
            ],
            dtype=np.float64,
        )
        wts = np.full(3, 1.0 / 6.0, dtype=np.float64)
    elif degree <= 4:
        # Dunavant 6-point degree-4 rule
        a1 = 0.445948490915965
        b1 = 0.108103018168070
        w1 = 0.223381589678011 * 0.5
        a2 = 0.091576213509771
        b2 = 0.816847572980459
        w2 = 0.109951743655322 * 0.5
        pts = np.array(
            [
                [a1, a1],
                [b1, a1],
                [a1, b1],
                [a2, a2],
                [b2, a2],
                [a2, b2],
            ],
            dtype=np.float64,
        )
        wts = np.array([w1, w1, w1, w2, w2, w2], dtype=np.float64)
    elif degree <= 5:
        # Dunavant 7-point degree-5 rule
        a1 = 0.470142064105115
        b1 = 0.059715871789770
        w1 = 0.132394152788506 * 0.5
        a2 = 0.101286507323456
        b2 = 0.797426985353087
        w2 = 0.125939180544827 * 0.5
        w0 = 0.225000000000000 * 0.5
        pts = np.array(
            [
                [1.0 / 3.0, 1.0 / 3.0],
                [a1, a1],
                [b1, a1],
                [a1, b1],
                [a2, a2],
                [b2, a2],
                [a2, b2],
            ],
            dtype=np.float64,
        )
        wts = np.array([w0, w1, w1, w1, w2, w2, w2], dtype=np.float64)
    elif degree <= 6:
        # Dunavant 12-point degree-6 rule
        a1 = 0.249286745170910
        b1 = 0.501426509658179
        w1 = 0.116786275726379 * 0.5

        a2 = 0.063089014491502
        b2 = 0.873821971016996
        w2 = 0.050844906370207 * 0.5

        c1 = 0.053145049844817
        c2 = 0.310352451033784
        c3 = 0.636502499121399
        w3 = 0.082851075618374 * 0.5

        pts = np.array(
            [
                [a1, a1],
                [b1, a1],
                [a1, b1],
                [a2, a2],
                [b2, a2],
                [a2, b2],
                [c1, c2],
                [c2, c1],
                [c1, c3],
                [c3, c1],
                [c2, c3],
                [c3, c2],
            ],
            dtype=np.float64,
        )
        wts = np.array(
            [w1, w1, w1, w2, w2, w2, w3, w3, w3, w3, w3, w3],
            dtype=np.float64,
        )
    elif degree <= 8:
        # Dunavant 16-point degree-8 rule
        w0 = 0.144315607677787 * 0.5
        a1, b1, w1 = 0.459292588292723, 0.081414823414554, 0.095091634267285 * 0.5
        a2, b2, w2 = 0.170569307751760, 0.658861384496480, 0.103217370534718 * 0.5
        a3, b3, w3 = 0.050547228317031, 0.898905543365938, 0.032458497623198 * 0.5
        c1, c2, c3, w4 = (
            0.008394777409958,
            0.263112829634638,
            0.728492392955404,
            0.027230314174435 * 0.5,
        )
        pts = np.array(
            [
                [1.0 / 3.0, 1.0 / 3.0],
                [a1, a1],
                [b1, a1],
                [a1, b1],
                [a2, a2],
                [b2, a2],
                [a2, b2],
                [a3, a3],
                [b3, a3],
                [a3, b3],
                [c1, c2],
                [c2, c1],
                [c1, c3],
                [c3, c1],
                [c2, c3],
                [c3, c2],
            ],
            dtype=np.float64,
        )
        wts = np.array(
            [w0, w1, w1, w1, w2, w2, w2, w3, w3, w3, w4, w4, w4, w4, w4, w4],
            dtype=np.float64,
        )
    else:
        raise ValueError(f"Unsupported triangle quadrature degree {degree}; maximum is 8.")

    pts.setflags(write=False)
    wts.setflags(write=False)
    return pts, wts


@lru_cache(maxsize=16)
def edge_quadrature(n_points: int) -> tuple[np.ndarray, np.ndarray]:
    """Return 1D Gauss-Legendre quadrature points and weights on [0, 1].

    Args:
        n_points: Number of quadrature points (exact up to degree 2*n_points - 1).

    Returns:
        points: Array of shape (n_points,) in (0, 1).
        weights: Array of shape (n_points,) summing to 1.0.
    """
    if n_points < 1:
        raise ValueError("n_points must be >= 1")
    x, w = np.polynomial.legendre.leggauss(n_points)
    pts = 0.5 * (x + 1.0)
    wts = 0.5 * w
    pts.setflags(write=False)
    wts.setflags(write=False)
    return pts, wts


def p1_basis(xi: np.ndarray, eta: np.ndarray) -> np.ndarray:
    """Evaluate P1 (3-node) reference basis functions at (xi, eta).

    Node ordering: 0=(0,0), 1=(1,0), 2=(0,1).

    Returns:
        Array of shape (..., 3).
    """
    lam0 = 1.0 - xi - eta
    lam1 = xi
    lam2 = eta
    return np.stack([lam0, lam1, lam2], axis=-1)


def p1_basis_grad(xi: np.ndarray, eta: np.ndarray) -> np.ndarray:
    """Evaluate P1 reference basis gradients d(psi)/d(xi, eta).

    Returns:
        Array of shape (..., 3, 2).
    """
    shape = np.broadcast_shapes(np.shape(xi), np.shape(eta))
    grad = np.empty((*shape, 3, 2), dtype=np.float64)
    grad[..., 0, 0] = -1.0
    grad[..., 0, 1] = -1.0
    grad[..., 1, 0] = 1.0
    grad[..., 1, 1] = 0.0
    grad[..., 2, 0] = 0.0
    grad[..., 2, 1] = 1.0
    return grad


def p2_basis(xi: np.ndarray, eta: np.ndarray) -> np.ndarray:
    """Evaluate P2 (6-node) reference basis functions at (xi, eta).

    Node ordering:
      0=(0,0), 1=(1,0), 2=(0,1),
      3=(0.5,0) edge(0,1), 4=(0.5,0.5) edge(1,2), 5=(0,0.5) edge(2,0).

    Returns:
        Array of shape (..., 6).
    """
    lam0 = 1.0 - xi - eta
    lam1 = xi
    lam2 = eta
    return np.stack(
        [
            lam0 * (2.0 * lam0 - 1.0),
            lam1 * (2.0 * lam1 - 1.0),
            lam2 * (2.0 * lam2 - 1.0),
            4.0 * lam0 * lam1,
            4.0 * lam1 * lam2,
            4.0 * lam2 * lam0,
        ],
        axis=-1,
    )


def p2_basis_grad(xi: np.ndarray, eta: np.ndarray) -> np.ndarray:
    """Evaluate P2 reference basis gradients d(phi)/d(xi, eta).

    Returns:
        Array of shape (..., 6, 2).
    """
    lam0 = 1.0 - xi - eta
    lam1 = xi
    lam2 = eta

    d_xi = np.stack(
        [
            -(4.0 * lam0 - 1.0),
            4.0 * lam1 - 1.0,
            np.zeros_like(lam0),
            4.0 * (lam0 - lam1),
            4.0 * lam2,
            -4.0 * lam2,
        ],
        axis=-1,
    )
    d_eta = np.stack(
        [
            -(4.0 * lam0 - 1.0),
            np.zeros_like(lam0),
            4.0 * lam2 - 1.0,
            -4.0 * lam1,
            4.0 * lam1,
            4.0 * (lam0 - lam2),
        ],
        axis=-1,
    )
    return np.stack([d_xi, d_eta], axis=-1)


def compute_isoparametric_geometry(
    mesh: MeshLike,
    quad_degree: int = 5,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Compute physical quadrature points, weights, and physical basis gradients.

    Uses a fast affine path for straight triangles and full quadratic P2
    isoparametric mapping for triangles listed in ``mesh.curved_triangles``.

    Args:
        mesh: MeshLike object satisfying the shared mesh contract.
        quad_degree: Quadrature degree on the reference triangle.

    Returns:
        x_q: Physical quadrature coordinates, shape (n_tri, n_q, 2).
        w_q: Physical quadrature weights (w_ref * detJ), shape (n_tri, n_q).
        phi_q: P2 basis values at quadrature points, shape (n_q, 6).
        grad_phi: Physical P2 basis gradients, shape (n_tri, n_q, 6, 2).
        psi_q: P1 basis values at quadrature points, shape (n_q, 3).
        grad_psi: Physical P1 basis gradients, shape (n_tri, n_q, 3, 2).
    """
    pts, wts = triangle_quadrature(quad_degree)
    xi = pts[:, 0]
    eta = pts[:, 1]
    n_q = len(wts)
    n_tri = mesh.triangles.shape[0]

    phi_q = p2_basis(xi, eta)  # (n_q, 6)
    dphi_ref = p2_basis_grad(xi, eta)  # (n_q, 6, 2)
    psi_q = p1_basis(xi, eta)  # (n_q, 3)
    dpsi_ref = p1_basis_grad(xi, eta)  # (n_q, 3, 2)

    nodes = mesh.nodes
    tris = mesh.triangles

    x_q = np.empty((n_tri, n_q, 2), dtype=np.float64)
    w_q = np.empty((n_tri, n_q), dtype=np.float64)
    grad_phi = np.empty((n_tri, n_q, 6, 2), dtype=np.float64)
    grad_psi = np.empty((n_tri, n_q, 3, 2), dtype=np.float64)

    curved_idx = np.asarray(mesh.curved_triangles, dtype=np.int64)
    if curved_idx.size > 0:
        is_curved = np.zeros(n_tri, dtype=bool)
        is_curved[curved_idx] = True
        straight_idx = np.flatnonzero(~is_curved)
    else:
        straight_idx = np.arange(n_tri, dtype=np.int64)

    # Fast affine path for straight triangles: J is constant per triangle
    if straight_idx.size > 0:
        t_s = tris[straight_idx, :3]
        v0 = nodes[t_s[:, 0]]  # (n_s, 2)
        v1 = nodes[t_s[:, 1]]
        v2 = nodes[t_s[:, 2]]
        e1 = v1 - v0  # d(x)/d(xi), shape (n_s, 2)
        e2 = v2 - v0  # d(x)/d(eta), shape (n_s, 2)

        det_j = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]
        if np.any(det_j <= 0.0):
            raise ValueError("Degenerate or inverted straight triangle encountered (detJ <= 0).")
        inv_det = 1.0 / det_j

        # x_q = v0 + xi * e1 + eta * e2
        x_q[straight_idx] = (
            v0[:, None, :]
            + xi[None, :, None] * e1[:, None, :]
            + eta[None, :, None] * e2[:, None, :]
        )
        w_q[straight_idx] = det_j[:, None] * wts[None, :]

        # J^{-T} = (1/detJ) * [[e2_y, -e1_y], [-e2_x, e1_x]]
        # grad_x = (e2_y * d_xi - e1_y * d_eta) / detJ
        # grad_y = (-e2_x * d_xi + e1_x * d_eta) / detJ
        grad_phi[straight_idx, :, :, 0] = (
            e2[:, None, None, 1] * dphi_ref[None, :, :, 0]
            - e1[:, None, None, 1] * dphi_ref[None, :, :, 1]
        ) * inv_det[:, None, None]
        grad_phi[straight_idx, :, :, 1] = (
            -e2[:, None, None, 0] * dphi_ref[None, :, :, 0]
            + e1[:, None, None, 0] * dphi_ref[None, :, :, 1]
        ) * inv_det[:, None, None]

        grad_psi[straight_idx, :, :, 0] = (
            e2[:, None, None, 1] * dpsi_ref[None, :, :, 0]
            - e1[:, None, None, 1] * dpsi_ref[None, :, :, 1]
        ) * inv_det[:, None, None]
        grad_psi[straight_idx, :, :, 1] = (
            -e2[:, None, None, 0] * dpsi_ref[None, :, :, 0]
            + e1[:, None, None, 0] * dpsi_ref[None, :, :, 1]
        ) * inv_det[:, None, None]

    # Full isoparametric P2 path for curved triangles
    if curved_idx.size > 0:
        elem_coords = nodes[tris[curved_idx]]  # (n_c, 6, 2)
        x_q[curved_idx] = np.einsum("qa,ead->eqd", phi_q, elem_coords)
        # J[e, q, d, alpha] = sum_a elem_coords[e, a, d] * dphi_ref[q, a, alpha]
        jac = np.einsum("ead,qab->eqdb", elem_coords, dphi_ref)
        j00 = jac[:, :, 0, 0]
        j01 = jac[:, :, 0, 1]
        j10 = jac[:, :, 1, 0]
        j11 = jac[:, :, 1, 1]
        det_j = j00 * j11 - j01 * j10
        if np.any(det_j <= 0.0):
            raise ValueError("Degenerate or inverted curved triangle encountered (detJ <= 0).")
        inv_det = 1.0 / det_j
        w_q[curved_idx] = det_j * wts[None, :]

        grad_phi[curved_idx, :, :, 0] = (
            j11[:, :, None] * dphi_ref[None, :, :, 0] - j10[:, :, None] * dphi_ref[None, :, :, 1]
        ) * inv_det[:, :, None]
        grad_phi[curved_idx, :, :, 1] = (
            -j01[:, :, None] * dphi_ref[None, :, :, 0] + j00[:, :, None] * dphi_ref[None, :, :, 1]
        ) * inv_det[:, :, None]

        grad_psi[curved_idx, :, :, 0] = (
            j11[:, :, None] * dpsi_ref[None, :, :, 0] - j10[:, :, None] * dpsi_ref[None, :, :, 1]
        ) * inv_det[:, :, None]
        grad_psi[curved_idx, :, :, 1] = (
            -j01[:, :, None] * dpsi_ref[None, :, :, 0] + j00[:, :, None] * dpsi_ref[None, :, :, 1]
        ) * inv_det[:, :, None]

    return x_q, w_q, phi_q, grad_phi, psi_q, grad_psi
