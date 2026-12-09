"""Tests for ufe.postprocess (vorticity projection and P2 sub-triangulation)."""

from __future__ import annotations

import numpy as np

from ufe.mesh import generate_dfg_mesh, generate_unit_square_mesh
from ufe.postprocess import compute_vorticity, p2_subtriangles


def test_vorticity_exact_for_quadratic_field() -> None:
    """u = y^2, v = x^2 gives omega = 2x - 2y, exactly representable in P2."""
    mesh = generate_unit_square_mesh(6, 6)
    x, y = mesh.nodes[:, 0], mesh.nodes[:, 1]
    omega = compute_vorticity(mesh, y**2, x**2)
    np.testing.assert_allclose(omega, 2.0 * x - 2.0 * y, atol=1e-10)


def test_vorticity_solid_rotation_on_curved_dfg_mesh() -> None:
    """Rigid rotation (u, v) = (-y, x) has uniform vorticity 2, also on curved elements."""
    mesh = generate_dfg_mesh("coarse")
    x, y = mesh.nodes[:, 0], mesh.nodes[:, 1]
    omega = compute_vorticity(mesh, -y, x)
    np.testing.assert_allclose(omega, 2.0, atol=1e-9)


def test_vorticity_irrotational_shear_free_field_is_zero() -> None:
    """A uniform stream has zero vorticity."""
    mesh = generate_dfg_mesh("coarse")
    n = mesh.nodes.shape[0]
    omega = compute_vorticity(mesh, np.full(n, 1.5), np.zeros(n))
    np.testing.assert_allclose(omega, 0.0, atol=1e-10)


def test_p2_subtriangles_cover_domain_area() -> None:
    mesh = generate_dfg_mesh("coarse")
    sub = p2_subtriangles(mesh)
    assert sub.shape == (4 * mesh.n_triangles, 3)
    p = mesh.nodes[sub]
    area = 0.5 * np.abs(
        (p[:, 1, 0] - p[:, 0, 0]) * (p[:, 2, 1] - p[:, 0, 1])
        - (p[:, 2, 0] - p[:, 0, 0]) * (p[:, 1, 1] - p[:, 0, 1])
    )
    exact = 2.2 * 0.41 - np.pi * 0.05**2
    assert abs(area.sum() - exact) / exact < 5e-3
