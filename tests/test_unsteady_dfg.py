"""Verification tests for unsteady Navier-Stokes solver, checkpointing, and DFG 2D-2."""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pytest

from ufe.assembly import compute_errors
from ufe.io import RunStatus, config_hash, load_checkpoint, save_checkpoint
from ufe.mesh import generate_dfg_mesh, generate_unit_square_mesh
from ufe.unsteady import (
    DFGUnsteadyConfig,
    solve_dfg_unsteady,
    solve_unsteady_ns,
)


def _tg_exact(nu: float):
    """Analytical Taylor-Green vortex on [0, 1]^2."""
    decay_u = 2.0 * nu * (math.pi**2)
    decay_p = 4.0 * nu * (math.pi**2)

    def u_ex(x: np.ndarray, y: np.ndarray, t: float) -> np.ndarray:
        return -np.cos(math.pi * x) * np.sin(math.pi * y) * math.exp(-decay_u * t)

    def v_ex(x: np.ndarray, y: np.ndarray, t: float) -> np.ndarray:
        return np.sin(math.pi * x) * np.cos(math.pi * y) * math.exp(-decay_u * t)

    def p_ex(x: np.ndarray, y: np.ndarray, t: float) -> np.ndarray:
        return -0.25 * (np.cos(2.0 * math.pi * x) + np.cos(2.0 * math.pi * y)) * math.exp(-decay_p * t)

    return u_ex, v_ex, p_ex


def test_taylor_green_temporal_order() -> None:
    """Verify 2nd-order temporal convergence O(dt^2) on Taylor-Green vortex."""
    nu = 0.05
    t_end = 0.5
    mesh = generate_unit_square_mesh(16, 16)
    u_ex, v_ex, _ = _tg_exact(nu)

    all_bdry = np.unique(
        np.concatenate(
            [
                mesh.boundary_nodes["left"],
                mesh.boundary_nodes["right"],
                mesh.boundary_nodes["bottom"],
                mesh.boundary_nodes["top"],
            ]
        )
    )

    u0 = u_ex(mesh.nodes[:, 0], mesh.nodes[:, 1], 0.0)
    v0 = v_ex(mesh.nodes[:, 0], mesh.nodes[:, 1], 0.0)

    ref = solve_unsteady_ns(
        mesh=mesh,
        nu=nu,
        dt=0.0015625,
        t_end=t_end,
        u_dofs=all_bdry,
        u_bc=u_ex,
        v_dofs=all_bdry,
        v_bc=v_ex,
        u0=u0,
        v0=v0,
        mean_zero_pressure=True,
        quad_degree=6,
    )
    assert ref.status == RunStatus.OK

    dts = [0.05, 0.025, 0.0125]
    errors: list[float] = []
    for dt in dts:
        res = solve_unsteady_ns(
            mesh=mesh,
            nu=nu,
            dt=dt,
            t_end=t_end,
            u_dofs=all_bdry,
            u_bc=u_ex,
            v_dofs=all_bdry,
            v_bc=v_ex,
            u0=u0,
            v0=v0,
            mean_zero_pressure=True,
            quad_degree=6,
        )
        assert res.status == RunStatus.OK
        temp_err = math.hypot(
            float(np.linalg.norm(res.u - ref.u)),
            float(np.linalg.norm(res.v - ref.v)),
        )
        errors.append(temp_err)

    err_u_ex, _ = compute_errors(mesh, ref.u, lambda x, y: u_ex(x, y, t_end), quad_degree=6)
    err_v_ex, _ = compute_errors(mesh, ref.v, lambda x, y: v_ex(x, y, t_end), quad_degree=6)
    assert math.hypot(err_u_ex, err_v_ex) < 1e-4

    orders = [math.log2(errors[i] / errors[i + 1]) for i in range(len(errors) - 1)]
    assert orders[-1] >= 1.85, f"Expected 2nd-order temporal convergence, got orders={orders}, errors={errors}"


def test_restart_and_config_hash_determinism(tmp_path: Path) -> None:
    """Verify continuous N1+N2 run matches N1 -> checkpoint -> load -> N2 to machine precision."""
    cfg1 = DFGUnsteadyConfig(level="coarse", dt=0.002, t_end=0.06, t_stats_start=0.0, t_ramp=0.2)
    cfg2 = DFGUnsteadyConfig(level="coarse", dt=0.002, t_end=0.06, t_stats_start=0.0, t_ramp=0.2)
    assert config_hash(cfg1) == config_hash(cfg2)

    # Continuous 30-step run
    res_cont = solve_dfg_unsteady(cfg1)
    assert res_cont.unsteady.status == RunStatus.OK
    assert res_cont.unsteady.step == 30

    # Split run: 15 steps -> checkpoint -> load -> 15 steps
    ckpt_path = tmp_path / "dfg_ckpt.npz"
    cfg_part1 = DFGUnsteadyConfig(level="coarse", dt=0.002, t_end=0.03, t_stats_start=0.0, t_ramp=0.2)
    res_part1 = solve_dfg_unsteady(cfg_part1, checkpoint_path=ckpt_path)
    assert res_part1.unsteady.step == 15

    loaded = load_checkpoint(ckpt_path)
    assert loaded.step == 15
    assert loaded.config_hash == config_hash(cfg_part1)

    res_part2 = solve_dfg_unsteady(cfg1, checkpoint=loaded)
    assert res_part2.unsteady.step == 30

    np.testing.assert_allclose(res_part2.unsteady.u, res_cont.unsteady.u, atol=1e-12, rtol=1e-12)
    np.testing.assert_allclose(res_part2.unsteady.v, res_cont.unsteady.v, atol=1e-12, rtol=1e-12)
    np.testing.assert_allclose(res_part2.unsteady.p, res_cont.unsteady.p, atol=1e-12, rtol=1e-12)
    for key in ("t", "cd", "cl", "dp"):
        np.testing.assert_allclose(
            res_part2.unsteady.history[key],
            res_cont.unsteady.history[key],
            atol=1e-12,
            rtol=1e-12,
        )

    # Also test direct save_checkpoint / load_checkpoint round-trip with None prev
    npz_p, json_p = save_checkpoint(
        tmp_path / "direct_ckpt",
        t=0.0,
        step=0,
        u=res_part1.unsteady.u,
        v=res_part1.unsteady.v,
        p=res_part1.unsteady.p,
        cfg_hash=res_cont.config_hash,
    )
    assert npz_p.exists() and json_p.exists()
    direct_loaded = load_checkpoint(npz_p)
    assert direct_loaded.u_prev is None
    assert direct_loaded.config_hash == res_cont.config_hash


def test_blowup_detection_returns_diverged() -> None:
    """Verify unstable huge dt aborts cleanly with RunStatus.DIVERGED."""
    mesh = generate_dfg_mesh("coarse")
    obs_dofs = mesh.boundary_nodes["obstacle"]
    all_u = np.unique(
        np.concatenate(
            [mesh.boundary_nodes["inlet"], mesh.boundary_nodes["walls"], obs_dofs]
        )
    )

    res = solve_unsteady_ns(
        mesh=mesh,
        nu=1e-3,
        dt=0.5,
        t_end=5.0,
        u_dofs=all_u,
        u_bc=lambda x, y, t: np.where(x < 1e-12, 4.0 * 1.5 * y * (0.41 - y) / (0.41**2), 0.0),
        v_dofs=all_u,
        v_bc=0.0,
        max_vel_limit=50.0,
    )
    assert res.status == RunStatus.DIVERGED
    assert res.status == "DIVERGED"


def test_dfg_2d2_campaign_shedding() -> None:
    """Verify periodic vortex shedding develops on DFG 2D-2 campaign mesh."""
    cfg = DFGUnsteadyConfig(
        level="campaign",
        dt=0.001,
        t_end=6.0,
        t_stats_start=4.0,
        t_ramp=0.2,
        quad_degree=5,
    )
    res = solve_dfg_unsteady(cfg)
    assert res.unsteady.status == RunStatus.OK
    assert res.stats is not None
    assert 3.0 <= res.stats.cd_max <= 3.3
    assert 0.55 <= res.stats.cl_max <= 1.10
    assert 0.28 <= res.stats.strouhal <= 0.31
    assert 2.30 <= res.stats.delta_p <= 2.60


@pytest.mark.slow
def test_dfg_2d2_fine_schafer_turek() -> None:
    """Verify all four DFG 2D-2 quantities on fine mesh against Schäfer & Turek (1996)."""
    cfg = DFGUnsteadyConfig(
        level="fine",
        dt=0.000625,
        t_end=6.5,
        t_stats_start=4.5,
        t_ramp=0.2,
        quad_degree=5,
    )
    res = solve_dfg_unsteady(cfg)
    assert res.unsteady.status == RunStatus.OK
    assert res.stats is not None
    assert 3.22 <= res.stats.cd_max <= 3.24, f"cd_max={res.stats.cd_max}"
    assert 0.99 <= res.stats.cl_max <= 1.01, f"cl_max={res.stats.cl_max}"
    assert 0.295 <= res.stats.strouhal <= 0.305, f"st={res.stats.strouhal}"
    assert 2.46 <= res.stats.delta_p <= 2.50, f"dp={res.stats.delta_p}"
