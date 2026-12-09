"""Unit tests for 2D P2/P1 mesh generation and geometry."""

from __future__ import annotations

import numpy as np
import pytest

from ufe.geometry import DFGGeometry, ObstacleGeometry
from ufe.mesh import (
    Mesh,
    generate_annulus_mesh,
    generate_dfg_mesh,
    generate_unit_square_mesh,
)


def _triangle_areas_and_min_angle(mesh: Mesh) -> tuple[np.ndarray, float, float]:
    p0 = mesh.nodes[mesh.triangles[:, 0]]
    p1 = mesh.nodes[mesh.triangles[:, 1]]
    p2 = mesh.nodes[mesh.triangles[:, 2]]
    v01 = p1 - p0
    v12 = p2 - p1
    v20 = p0 - p2
    signed_area = 0.5 * (v01[:, 0] * (-v20[:, 1]) - v01[:, 1] * (-v20[:, 0]))

    l01 = np.hypot(v01[:, 0], v01[:, 1])
    l12 = np.hypot(v12[:, 0], v12[:, 1])
    l20 = np.hypot(v20[:, 0], v20[:, 1])

    cos0 = np.clip(np.sum(v01 * (-v20), axis=1) / (l01 * l20), -1.0, 1.0)
    cos1 = np.clip(np.sum((-v01) * v12, axis=1) / (l01 * l12), -1.0, 1.0)
    cos2 = np.clip(np.sum((-v12) * v20, axis=1) / (l12 * l20), -1.0, 1.0)
    angles_deg = np.degrees(np.arccos(np.column_stack([cos0, cos1, cos2])))
    min_angle = float(np.min(angles_deg))

    # Aspect ratio: max_edge / (2 * inradius) = max_edge * perimeter / (4 * area)
    perim = l01 + l12 + l20
    max_edge = np.maximum(l01, np.maximum(l12, l20))
    max_aspect = float(np.max(max_edge * perim / (4.0 * signed_area)))
    return signed_area, min_angle, max_aspect


def _p2_jacobian_dets(mesh: Mesh, tri_indices: np.ndarray) -> np.ndarray:
    """Evaluate quadratic P2 mapping det(J) at sample points on selected triangles."""
    if tri_indices.size == 0:
        return np.empty((0,), dtype=np.float64)

    # Sample points on reference triangle (xi >= 0, eta >= 0, xi+eta <= 1)
    pts_ref = []
    n_sub = 6
    for i in range(n_sub + 1):
        for j in range(n_sub + 1 - i):
            pts_ref.append((i / n_sub, j / n_sub))
    xi_eta = np.asarray(pts_ref, dtype=np.float64)
    xi = xi_eta[:, 0]
    eta = xi_eta[:, 1]
    l1 = 1.0 - xi - eta
    l2 = xi
    l3 = eta

    # Reference gradients of P2 basis:
    # phi = [l1(2l1-1), l2(2l2-1), l3(2l3-1), 4*l1*l2, 4*l2*l3, 4*l3*l1]
    dphi_dxi = np.column_stack(
        [
            -(4.0 * l1 - 1.0),
            4.0 * l2 - 1.0,
            np.zeros_like(xi),
            4.0 * (l1 - l2),
            4.0 * l3,
            -4.0 * l3,
        ]
    )
    dphi_deta = np.column_stack(
        [
            -(4.0 * l1 - 1.0),
            np.zeros_like(eta),
            4.0 * l3 - 1.0,
            -4.0 * l2,
            4.0 * l2,
            4.0 * (l1 - l3),
        ]
    )

    coords = mesh.nodes[mesh.triangles[tri_indices]]  # (n_c, 6, 2)
    dx_dxi = np.einsum("qi,cia->cqa", dphi_dxi, coords)
    dx_deta = np.einsum("qi,cia->cqa", dphi_deta, coords)
    det_j = dx_dxi[..., 0] * dx_deta[..., 1] - dx_dxi[..., 1] * dx_deta[..., 0]
    return det_j


def _check_p2_invariants(mesh: Mesh) -> None:
    n_p1 = mesh.n_p1_nodes
    n_p2 = mesh.n_p2_nodes
    assert mesh.nodes.shape == (n_p2, 2)
    assert mesh.nodes.dtype == np.float64
    assert mesh.triangles.ndim == 2 and mesh.triangles.shape[1] == 6
    assert mesh.triangles.dtype == np.int64

    assert np.all(mesh.triangles[:, :3] >= 0)
    assert np.all(mesh.triangles[:, :3] < n_p1)
    assert np.all(mesh.triangles[:, 3:] >= n_p1)
    assert np.all(mesh.triangles[:, 3:] < n_p2)

    for tag, edges in mesh.boundary_edges.items():
        assert edges.ndim == 2 and edges.shape[1] == 3
        assert edges.dtype == np.int64
        bnodes = mesh.boundary_nodes[tag]
        assert bnodes.dtype == np.int64
        assert np.array_equal(bnodes, np.unique(edges.ravel()))

    # Non-curved triangles must have exact straight midpoints
    curved_mask = np.zeros(mesh.n_triangles, dtype=bool)
    curved_mask[mesh.curved_triangles] = True
    straight_tris = mesh.triangles[~curved_mask]
    for c_mid, (a, b) in [(3, (0, 1)), (4, (1, 2)), (5, (2, 0))]:
        expected = 0.5 * (mesh.nodes[straight_tris[:, a]] + mesh.nodes[straight_tris[:, b]])
        assert np.allclose(mesh.nodes[straight_tris[:, c_mid]], expected, atol=1e-15)


def _check_watertight_and_euler(mesh: Mesh, expected_euler: int) -> None:
    tri_p1 = mesh.triangles[:, :3]
    e01 = np.sort(tri_p1[:, [0, 1]], axis=1)
    e12 = np.sort(tri_p1[:, [1, 2]], axis=1)
    e20 = np.sort(tri_p1[:, [2, 0]], axis=1)
    all_edges = np.vstack([e01, e12, e20])
    _, counts = np.unique(all_edges, axis=0, return_counts=True)

    # Every edge appears either once (boundary) or twice (interior)
    assert np.all((counts == 1) | (counts == 2))
    n_v = mesh.n_p1_nodes
    n_e = int(counts.shape[0])
    n_f = mesh.n_triangles
    assert n_v - n_e + n_f == expected_euler


@pytest.mark.parametrize(
    ("level", "min_tris", "max_tris"),
    [
        ("coarse", 300, 600),
        ("campaign", 1200, 2500),
        ("fine", 4000, 7500),
    ],
)
def test_dfg_mesh_levels_quality_and_invariants(level: str, min_tris: int, max_tris: int) -> None:
    geom = DFGGeometry()
    mesh = generate_dfg_mesh(level=level, geometry=geom)

    assert min_tris <= mesh.n_triangles <= max_tris
    _check_p2_invariants(mesh)
    _check_watertight_and_euler(mesh, expected_euler=0)

    areas, min_angle, max_aspect = _triangle_areas_and_min_angle(mesh)
    assert np.all(areas > 0.0)
    assert min_angle > 12.0, f"{level} min_angle={min_angle:.2f} deg"
    assert max_aspect < 6.0, f"{level} max_aspect={max_aspect:.2f}"

    # Boundary coordinates
    inlet_pts = mesh.nodes[mesh.boundary_nodes["inlet"]]
    outlet_pts = mesh.nodes[mesh.boundary_nodes["outlet"]]
    bottom_pts = mesh.nodes[mesh.boundary_nodes["bottom"]]
    top_pts = mesh.nodes[mesh.boundary_nodes["top"]]
    obs_pts = mesh.nodes[mesh.boundary_nodes["obstacle"]]

    assert np.allclose(inlet_pts[:, 0], 0.0, atol=1e-15)
    assert np.allclose(outlet_pts[:, 0], geom.L, atol=1e-15)
    assert np.allclose(bottom_pts[:, 1], 0.0, atol=1e-15)
    assert np.allclose(top_pts[:, 1], geom.H, atol=1e-15)
    assert np.max(geom.obstacle.distance_to_boundary(obs_pts)) < 1e-14

    # Curved triangles have strictly positive Jacobian det everywhere
    assert mesh.curved_triangles.size > 0
    det_j = _p2_jacobian_dets(mesh, mesh.curved_triangles)
    assert np.all(det_j > 0.0)


def test_dfg_elliptical_rotated_obstacle() -> None:
    geom = DFGGeometry(cx=0.22, cy=0.21, rx=0.06, ry=0.035, angle=0.4)
    mesh = generate_dfg_mesh(level="coarse", geometry=geom)
    _check_p2_invariants(mesh)
    _check_watertight_and_euler(mesh, expected_euler=0)

    obs_pts = mesh.nodes[mesh.boundary_nodes["obstacle"]]
    assert np.max(geom.obstacle.distance_to_boundary(obs_pts)) < 1e-13

    det_j = _p2_jacobian_dets(mesh, mesh.curved_triangles)
    assert np.all(det_j > 0.0)


def test_topology_hash_determinism_and_perturbation_invariance() -> None:
    m1 = generate_dfg_mesh(level="campaign")
    m2 = generate_dfg_mesh(level="campaign")
    assert m1.metadata["topology_hash"] == m2.metadata["topology_hash"]
    assert np.array_equal(m1.nodes, m2.nodes)
    assert np.array_equal(m1.triangles, m2.triangles)

    # Small perturbations of radius, y-position, ellipse aspect, rotation
    # must preserve exact topology and hash.
    perturbed = [
        ObstacleGeometry(cx=0.2, cy=0.2, rx=0.055, ry=0.045, angle=0.25),
        ObstacleGeometry(cx=0.21, cy=0.19, rx=0.048, ry=0.052, angle=-0.3),
    ]
    for obs in perturbed:
        mp = generate_dfg_mesh(level="campaign", geometry=obs)
        assert mp.metadata["topology_hash"] == m1.metadata["topology_hash"]
        assert np.array_equal(mp.triangles, m1.triangles)
        assert not np.allclose(mp.nodes, m1.nodes)


def test_unit_square_mesh() -> None:
    mesh = generate_unit_square_mesh(8, 6)
    assert mesh.n_triangles == 2 * 8 * 6
    assert mesh.curved_triangles.size == 0
    _check_p2_invariants(mesh)
    _check_watertight_and_euler(mesh, expected_euler=1)

    areas, min_angle, _ = _triangle_areas_and_min_angle(mesh)
    assert np.allclose(np.sum(areas), 1.0, atol=1e-14)
    assert min_angle > 30.0
    assert np.allclose(mesh.nodes[mesh.boundary_nodes["left"], 0], 0.0)
    assert np.allclose(mesh.nodes[mesh.boundary_nodes["right"], 0], 1.0)
    assert np.allclose(mesh.nodes[mesh.boundary_nodes["bottom"], 1], 0.0)
    assert np.allclose(mesh.nodes[mesh.boundary_nodes["top"], 1], 1.0)


@pytest.mark.parametrize("curved", [True, False])
def test_annulus_mesh(curved: bool) -> None:
    r_in, r_out = 0.25, 1.0
    mesh = generate_annulus_mesh(6, 24, r_in=r_in, r_out=r_out, curved=curved)
    assert mesh.n_triangles == 2 * 6 * 24
    _check_p2_invariants(mesh)
    _check_watertight_and_euler(mesh, expected_euler=0)

    areas, _, _ = _triangle_areas_and_min_angle(mesh)
    assert np.all(areas > 0.0)

    inner_r = np.hypot(
        mesh.nodes[mesh.boundary_nodes["inner"], 0],
        mesh.nodes[mesh.boundary_nodes["inner"], 1],
    )
    outer_r = np.hypot(
        mesh.nodes[mesh.boundary_nodes["outer"], 0],
        mesh.nodes[mesh.boundary_nodes["outer"], 1],
    )
    if curved:
        assert mesh.curved_triangles.size > 0
        assert np.allclose(inner_r, r_in, atol=1e-14)
        assert np.allclose(outer_r, r_out, atol=1e-14)
        det_j = _p2_jacobian_dets(mesh, mesh.curved_triangles)
        assert np.all(det_j > 0.0)
    else:
        assert mesh.curved_triangles.size == 0
