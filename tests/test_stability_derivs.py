"""Tests for exact parametric derivatives and linear stability / Hopf onset."""

from __future__ import annotations

import numpy as np

from ufe.derivatives import compute_parametric_derivatives
from ufe.mesh import generate_dfg_mesh
from ufe.stability import analyze_linear_stability, find_critical_reynolds
from ufe.steady import STATUS_OK, SteadyConfig, solve_steady_ns


def _rel_err(exact: float, fd: float) -> float:
    return abs(exact - fd) / max(abs(fd), 1e-12)


def test_parametric_derivatives_match_finite_differences_re20() -> None:
    """Verify exact implicit QoI derivatives wrt nu and u_max match central FD (< 1e-5)."""
    mesh = generate_dfg_mesh("coarse")
    nu0 = 1e-3
    u_max0 = 0.3

    base = solve_steady_ns(
        mesh, SteadyConfig(nu=nu0, u_max=u_max0, picard_iters=3, newton_max_iters=15, tol=1e-12)
    )
    assert base.status == STATUS_OK

    derivs = compute_parametric_derivatives(
        mesh, base.u, base.v, base.p, nu=nu0, u_max=u_max0
    )

    # Central FD wrt nu
    h_nu = 1e-6
    res_nu_p = solve_steady_ns(
        mesh,
        SteadyConfig(nu=nu0 + h_nu, u_max=u_max0, picard_iters=3, newton_max_iters=15, tol=1e-12),
    )
    res_nu_m = solve_steady_ns(
        mesh,
        SteadyConfig(nu=nu0 - h_nu, u_max=u_max0, picard_iters=3, newton_max_iters=15, tol=1e-12),
    )
    assert res_nu_p.status == STATUS_OK and res_nu_m.status == STATUS_OK

    for key, exact_val in [
        ("F_D", derivs.dF_D_dnu),
        ("F_L", derivs.dF_L_dnu),
        ("C_D", derivs.dC_D_dnu),
        ("C_L", derivs.dC_L_dnu),
        ("Delta_p", derivs.dDelta_p_dnu),
    ]:
        fd_val = (res_nu_p.qois[key] - res_nu_m.qois[key]) / (2.0 * h_nu)
        assert _rel_err(exact_val, fd_val) < 1e-5, f"d{key}/dnu: exact={exact_val}, fd={fd_val}"

    # Central FD wrt u_max
    h_u = 1e-5
    res_u_p = solve_steady_ns(
        mesh,
        SteadyConfig(nu=nu0, u_max=u_max0 + h_u, picard_iters=3, newton_max_iters=15, tol=1e-12),
    )
    res_u_m = solve_steady_ns(
        mesh,
        SteadyConfig(nu=nu0, u_max=u_max0 - h_u, picard_iters=3, newton_max_iters=15, tol=1e-12),
    )
    assert res_u_p.status == STATUS_OK and res_u_m.status == STATUS_OK

    for key, exact_val in [
        ("F_D", derivs.dF_D_dumax),
        ("F_L", derivs.dF_L_dumax),
        ("C_D", derivs.dC_D_dumax),
        ("C_L", derivs.dC_L_dumax),
        ("Delta_p", derivs.dDelta_p_dumax),
    ]:
        fd_val = (res_u_p.qois[key] - res_u_m.qois[key]) / (2.0 * h_u)
        assert _rel_err(exact_val, fd_val) < 1e-5, f"d{key}/du_max: exact={exact_val}, fd={fd_val}"


def test_linear_stability_stable_re20_and_unstable_hopf() -> None:
    """Verify Re=20 is linearly stable and supercritical Re is unstable with Hopf pair."""
    coarse = generate_dfg_mesh("coarse")

    # Re = 20: u_mean = 0.2, D = 0.1 -> nu = 1e-3
    res20 = solve_steady_ns(
        coarse, SteadyConfig(nu=1e-3, u_max=0.3, picard_iters=3, newton_max_iters=15, tol=1e-11)
    )
    assert res20.status == STATUS_OK
    stab20 = analyze_linear_stability(coarse, res20.u, res20.v, res20.p, nu=1e-3, u_max=0.3)
    assert stab20.is_stable
    assert stab20.growth_rate < 0.0

    # Campaign mesh brackets physical Hopf onset in [45, 60] (Re_c ~ 51.17)
    campaign = generate_dfg_mesh("campaign")
    nu_45 = 0.02 / 45.0
    res45 = solve_steady_ns(
        campaign,
        SteadyConfig(
            nu=nu_45,
            u_max=0.3,
            picard_iters=4,
            newton_max_iters=20,
            tol=1e-10,
            continuation_steps=[0.5, 1.0],
        ),
        extract_qois=False,
    )
    assert res45.status == STATUS_OK
    stab45 = analyze_linear_stability(campaign, res45.u, res45.v, res45.p, nu=nu_45, u_max=0.3)
    assert stab45.is_stable
    assert stab45.growth_rate < 0.0

    nu_60 = 0.02 / 60.0
    res60 = solve_steady_ns(
        campaign,
        SteadyConfig(
            nu=nu_60,
            u_max=0.3,
            picard_iters=4,
            newton_max_iters=20,
            tol=1e-10,
            continuation_steps=[0.35, 0.7, 1.0],
        ),
        extract_qois=False,
    )
    assert res60.status == STATUS_OK
    stab60 = analyze_linear_stability(campaign, res60.u, res60.v, res60.p, nu=nu_60, u_max=0.3)
    assert not stab60.is_stable
    assert stab60.growth_rate > 0.0
    assert abs(stab60.leading_eigenvalue.imag) > 0.5
    conj = stab60.leading_eigenvalue.conjugate()
    assert np.min(np.abs(stab60.eigenvalues - conj)) < 1e-4


def test_find_critical_reynolds_hopf_onset_coarse() -> None:
    """Locate critical Reynolds number Re_c and Strouhal number St_c on coarse mesh."""
    mesh = generate_dfg_mesh("coarse")
    crit = find_critical_reynolds(mesh, u_max=0.3, re_bounds=(90.0, 120.0), tol=1e-3)

    assert 90.0 <= crit.re_critical <= 120.0
    assert 0.15 <= crit.st_critical <= 0.45
    assert abs(crit.growth_rate) < 1e-3
    assert abs(crit.leading_eigenvalue.imag) > 0.5
