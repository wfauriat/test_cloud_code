"""Automatic (dt=None) time step of the unsteady DFG solver: formula and blow-up regressions.

The former rule ``0.5 * h_min / U_max`` diverged at Re = 100 on every mesh level
(``Velocity exceeded limit`` at t ~ 0.27 s, right after the inflow ramp).
"""

from __future__ import annotations

import pytest

from ufe.io import RunStatus
from ufe.mesh import generate_dfg_mesh
from ufe.parametric import ParametricCase
from ufe.periodic_stats import (
    DEFAULT_CFL_SAFETY,
    PEAK_VELOCITY_FACTOR,
    _estimate_cfl_safe_dt,
    run_periodic_case,
)


def _h_min(mesh) -> float:
    import numpy as np

    t = mesh.triangles[:, :3]
    p = mesh.nodes
    return float(
        min(np.hypot(*(p[t[:, i]] - p[t[:, j]]).T).min() for i, j in ((0, 1), (1, 2), (2, 0)))
    )


@pytest.mark.parametrize("level", ["coarse", "campaign", "fine"])
def test_auto_dt_formula_and_calibrated_bound(level: str) -> None:
    mesh = generate_dfg_mesh(level)
    h = _h_min(mesh)
    for u_max in (1.0, 1.5, 1.65):
        dt = _estimate_cfl_safe_dt(mesh, u_max)
        expected = min(0.005, DEFAULT_CFL_SAFETY * h / (PEAK_VELOCITY_FACTOR * u_max))
        assert dt == pytest.approx(expected)
        # Effective coefficient dt * U_max / h_min must stay below the smallest value that
        # diverged in calibration runs (0.21 at Re = 129 on the campaign mesh).
        assert dt * u_max / h < 0.2
    # Faster flow -> smaller step; low speed is capped by dt_max.
    assert _estimate_cfl_safe_dt(mesh, 1.65) < _estimate_cfl_safe_dt(mesh, 1.0)
    assert _estimate_cfl_safe_dt(mesh, 1e-3) == pytest.approx(0.005)


def test_auto_dt_survives_ramp_at_re100_campaign() -> None:
    """GUI/adapter default (dt=None) at Re = 100 must get past the post-ramp blow-up window."""
    res = run_periodic_case(
        ParametricCase(U_max=1.5, nu=1e-3), level="campaign", dt=None, t_end=0.6, t_stats_start=0.4
    )
    assert res.status == RunStatus.OK, res.error_message
    assert res.dt < 0.001


def test_previous_auto_dt_reproduces_blow_up() -> None:
    """Guards the regression test itself: the old rule's step does diverge in that window."""
    mesh = generate_dfg_mesh("campaign")
    old_dt = 0.5 * _h_min(mesh) / 1.5
    res = run_periodic_case(
        ParametricCase(U_max=1.5, nu=1e-3), level="campaign", dt=old_dt, t_end=0.6, t_stats_start=0.4
    )
    assert res.status == RunStatus.DIVERGED


@pytest.mark.slow
def test_auto_dt_stable_at_hardest_study_corner() -> None:
    """Re ~ 129, off-centre cylinder (unsteady study box corner) through developed shedding."""
    res = run_periodic_case(
        ParametricCase(U_max=1.65, nu=8.5e-4, cy=0.215),
        level="campaign",
        dt=None,
        t_end=4.0,
        t_stats_start=3.0,
    )
    assert res.status == RunStatus.OK, res.error_message
