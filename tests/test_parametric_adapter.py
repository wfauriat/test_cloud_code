"""Tests for parametric geometry bounds, phase-independent unsteady stats, and uqfe_adapter."""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pytest

from ufe.mesh import generate_dfg_mesh
from ufe.parametric import (
    VALID_GEOMETRY_BOUNDS,
    ParametricCase,
    build_validated_mesh,
)
from ufe.periodic_stats import compute_phase_independent_outputs, run_periodic_case
from ufe.steady import STATUS_MESH_ERROR
from uqfe_adapter import (
    SteadyCylinderModel,
    UnsteadyCylinderModel,
    get_fe_mass_matrix,
    get_fe_uv_mass_matrix,
)
from uqkit.dataset import RunStatus, StudyRunner
from uqkit.pod import WeightedPOD


def test_valid_geometry_perturbations_preserve_topology_and_detj() -> None:
    """Circle, ellipse, y-offset, and rotation share exact topology_hash and detJ > 0."""
    cases = [
        ParametricCase(),
        ParametricCase(cx=0.22, cy=0.17, rx=0.04, ry=0.06, angle=0.3),
        ParametricCase(cx=0.16, cy=0.24, rx=0.065, ry=0.035, angle=-math.pi / 4.0),
        ParametricCase(cx=0.34, cy=0.20, rx=0.055, ry=0.045, angle=math.pi / 4.0),
    ]
    ref_hash = None
    ref_n_p1 = None
    ref_n_p2 = None
    ref_tris = None

    for case in cases:
        res = build_validated_mesh(case, level="campaign")
        assert res.ok, f"Expected valid mesh for {case}, got {res.error_message}"
        assert res.mesh is not None
        assert res.min_det_j > 0.0
        if ref_hash is None:
            ref_hash = res.topology_hash
            ref_n_p1 = res.mesh.n_p1_nodes
            ref_n_p2 = res.mesh.n_p2_nodes
            ref_tris = res.mesh.triangles
        else:
            assert res.topology_hash == ref_hash
            assert res.mesh.n_p1_nodes == ref_n_p1
            assert res.mesh.n_p2_nodes == ref_n_p2
            assert np.array_equal(res.mesh.triangles, ref_tris)

    assert VALID_GEOMETRY_BOUNDS["cy"] == (0.16, 0.25)


def test_verify_mesh_level() -> None:
    """Verify level exists with ~11k-13k tris and positive detJ."""
    mesh = generate_dfg_mesh(level="verify")
    assert 11000 <= mesh.n_triangles <= 13000
    res = build_validated_mesh(ParametricCase(), level="verify")
    assert res.ok
    assert res.min_det_j > 0.0


@pytest.mark.parametrize(
    "bad_case",
    [
        ParametricCase(cy=0.39, ry=0.05),
        ParametricCase(cy=0.02, ry=0.05),
        ParametricCase(cx=0.02, rx=0.05),
        ParametricCase(rx=-0.01, ry=0.05),
        ParametricCase(cx=0.2, cy=0.2, rx=0.05, ry=0.05, U_max=-1.0),
    ],
)
def test_invalid_geometry_returns_mesh_error(bad_case: ParametricCase) -> None:
    """Out-of-bounds or invalid geometries return MESH_ERROR cleanly without crashing."""
    mres = build_validated_mesh(bad_case, level="coarse")
    assert not mres.ok
    assert mres.status == STATUS_MESH_ERROR
    assert mres.mesh is None

    model = SteadyCylinderModel(level="coarse")
    eres = model(bad_case.to_dict())
    assert eres.status == RunStatus.MESH_ERROR
    assert eres.error_message != ""


def test_steady_model_study_runner_parallel_and_resume(tmp_path: Path) -> None:
    """Run SteadyCylinderModel in StudyRunner(max_workers=2) with failing sample and resume."""
    ckpt = tmp_path / "steady_study"
    model = SteadyCylinderModel(
        level="coarse",
        picard_iters=2,
        newton_max_iters=10,
        tol=1e-9,
        include_fields=True,
    )
    samples = [
        {"U_max": 0.3, "nu": 1e-3, "cx": 0.2, "cy": 0.2, "rx": 0.05, "ry": 0.05, "angle": 0.0},
        {"U_max": 0.3, "nu": 1e-3, "cx": 0.22, "cy": 0.22, "rx": 0.045, "ry": 0.055, "angle": 0.2},
        {"U_max": 0.3, "nu": 1e-3, "cx": 0.2, "cy": 0.39, "rx": 0.05, "ry": 0.05, "angle": 0.0},
    ]

    runner = StudyRunner(model, checkpoint_path=ckpt, max_workers=2)
    ds = runner.run(samples)
    assert len(ds) == 3
    assert ds.statuses[0] == RunStatus.OK
    assert ds.statuses[1] == RunStatus.OK
    assert ds.statuses[2] == RunStatus.MESH_ERROR

    x_ok, cd_ok = ds.get_valid_scalars("C_D")
    assert x_ok.shape == (2, 7)
    assert np.all(np.isfinite(cd_ok))

    # WeightedPOD compatibility with FE mass matrix
    _, uv_ok = ds.get_valid_fields("uv")
    mass_uv = get_fe_uv_mass_matrix(level="coarse")
    assert mass_uv.shape == (uv_ok.shape[1], uv_ok.shape[1])
    pod = WeightedPOD(n_components=2, weight_matrix=mass_uv)
    pod.fit(uv_ok)
    assert pod.reconstruction_error(uv_ok) < 1e-10

    mass_scalar = get_fe_mass_matrix(level="coarse")
    assert mass_scalar.shape[0] * 2 == mass_uv.shape[0]

    # Resume with same samples + 1 new sample: completed hashes are skipped
    samples_resumed = [
        *samples,
        {"U_max": 0.3, "nu": 1e-3, "cx": 0.21, "cy": 0.18, "rx": 0.05, "ry": 0.05, "angle": 0.0},
    ]
    ds2 = runner.run(samples_resumed)
    assert len(ds2) == 4
    assert ds2.statuses[3] == RunStatus.OK


def test_phase_invariance_synthetic_periodic_signal() -> None:
    """Shifting a periodic signal by an arbitrary phase leaves periodic outputs invariant."""
    period = 0.32
    freq = 1.0 / period
    omega = 2.0 * math.pi * freq
    n_dof = 24

    t_hist = np.linspace(0.0, 4.0 * period, 600)
    t_snaps = np.linspace(0.5 * period, 3.8 * period, 80)

    rng = np.random.default_rng(42)
    u0_bg = rng.normal(0.5, 0.2, size=n_dof)
    u1_amp = rng.uniform(0.05, 0.4, size=n_dof)
    u1_phi = rng.uniform(-math.pi, math.pi, size=n_dof)
    v0_bg = rng.normal(0.0, 0.1, size=n_dof)
    v1_amp = rng.uniform(0.05, 0.3, size=n_dof)
    v1_phi = rng.uniform(-math.pi, math.pi, size=n_dof)

    def make_outputs(phase_shift: float):
        cd = 3.2 + 0.04 * np.cos(2.0 * omega * t_hist + phase_shift)
        cl = 0.05 + 0.9 * np.sin(omega * t_hist + phase_shift)
        dp = 2.4 + 0.1 * np.cos(omega * t_hist + phase_shift)

        arg_s = omega * t_snaps[:, None] + phase_shift
        u_s = u0_bg[None, :] + u1_amp[None, :] * np.cos(arg_s + u1_phi[None, :])
        v_s = v0_bg[None, :] + v1_amp[None, :] * np.cos(arg_s + v1_phi[None, :])
        p_s = np.cos(arg_s[:, :1]) * np.ones((1, 10))

        return compute_phase_independent_outputs(
            t_hist,
            cd,
            cl,
            dp,
            t_snaps,
            u_s,
            v_s,
            p_s,
            D=0.1,
            U_bar=1.0,
            t_start=0.5 * period,
        )

    out0 = make_outputs(0.0)
    out1 = make_outputs(1.37)

    assert out0.is_shedding and out1.is_shedding
    assert np.isclose(out0.strouhal, out1.strouhal, rtol=1e-3)
    assert np.isclose(out0.cl_rms, out1.cl_rms, rtol=1e-3)
    assert np.isclose(out0.cd_mean, out1.cd_mean, rtol=1e-3)
    assert np.allclose(out0.u_mean, out1.u_mean, atol=5e-3)
    assert np.allclose(out0.u_rms, out1.u_rms, atol=5e-3)
    assert np.allclose(out0.u_harm1_amp, out1.u_harm1_amp, atol=5e-3)
    assert np.allclose(out0.u_harm1_amp, u1_amp, atol=5e-3)


def test_run_periodic_case_and_unsteady_model_coarse() -> None:
    """Verify run_periodic_case and UnsteadyCylinderModel on coarse mesh."""
    res = run_periodic_case(
        ParametricCase(U_max=0.3, nu=1e-3),
        level="coarse",
        dt=0.01,
        t_end=0.4,
        t_stats_start=0.2,
        t_ramp=0.1,
    )
    assert res.status == RunStatus.OK
    assert res.outputs is not None
    assert not res.outputs.is_shedding
    assert np.isfinite(res.outputs.cd_mean)
    assert res.outputs.u_mean.shape == (1010,)
    assert res.outputs.tke_2d.shape == (1010,)

    umodel = UnsteadyCylinderModel(
        level="coarse",
        dt=0.01,
        t_end=0.3,
        t_stats_start=0.15,
        t_ramp=0.05,
    )
    eres = umodel({"U_max": 0.3, "nu": 1e-3})
    assert eres.status == RunStatus.OK
    assert "cd_mean" in eres.scalars
    assert "u_harm1_amp" in eres.fields
