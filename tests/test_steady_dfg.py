"""Verification tests for steady Navier-Stokes solver and QoI extraction."""

from __future__ import annotations

import numpy as np
import pytest

from ufe.assembly import compute_errors
from ufe.mesh import generate_dfg_mesh, generate_unit_square_mesh
from ufe.steady import (
    STATUS_MESH_ERROR,
    STATUS_NON_CONVERGED,
    STATUS_OK,
    SteadyConfig,
    parabolic_inflow,
    solve_steady_ns,
)


def _kovasznay_solution(re: float = 20.0):
    """Exact Kovasznay (1948) steady Navier-Stokes solution on [0, 1]^2."""
    nu = 1.0 / re
    lam = 0.5 * re - np.sqrt(0.25 * re * re + 4.0 * np.pi * np.pi)
    p_mean = 0.5 - (np.exp(2.0 * lam) - 1.0) / (4.0 * lam)

    def u_ex(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return 1.0 - np.exp(lam * x) * np.cos(2.0 * np.pi * y)

    def v_ex(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return (lam / (2.0 * np.pi)) * np.exp(lam * x) * np.sin(2.0 * np.pi * y)

    def grad_u_ex(x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        du_dx = -lam * np.exp(lam * x) * np.cos(2.0 * np.pi * y)
        du_dy = 2.0 * np.pi * np.exp(lam * x) * np.sin(2.0 * np.pi * y)
        return du_dx, du_dy

    def p_ex(x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return 0.5 * (1.0 - np.exp(2.0 * lam * x)) - p_mean

    return nu, u_ex, v_ex, grad_u_ex, p_ex


def test_kovasznay_convergence() -> None:
    """Verify quadratic Newton convergence and P2/P1 orders on Kovasznay flow (Re=20)."""
    re = 20.0
    nu, u_ex, v_ex, grad_u_ex, p_ex = _kovasznay_solution(re=re)

    ns = [4, 8, 16]
    u_l2_errs: list[float] = []
    u_h1_errs: list[float] = []
    p_l2_errs: list[float] = []

    for n in ns:
        mesh = generate_unit_square_mesh(n, n)
        all_bdry = np.unique(
            np.concatenate([mesh.boundary_nodes[k] for k in ("left", "right", "bottom", "top")])
        )
        cfg = SteadyConfig(
            nu=nu,
            u_max=1.0,
            picard_iters=2,
            newton_max_iters=15,
            tol=1e-11,
        )
        res = solve_steady_ns(
            mesh,
            config=cfg,
            u_dofs=all_bdry,
            u_bc=u_ex,
            v_dofs=all_bdry,
            v_bc=v_ex,
            mean_zero_pressure=True,
            extract_qois=False,
        )
        assert res.status == STATUS_OK
        assert res.residual_norm <= 1e-11
        assert res.iterations <= 6

        # Verify superlinear/quadratic decay in the Newton residual history
        hist = res.residual_history
        assert len(hist) >= 2
        assert hist[-1] < 1e-11
        if len(hist) >= 3 and hist[0] > 1e-8 and hist[1] > 1e-12:
            # Quadratic step: r_{k+1} / r_k^2 should be modest, or ratio r_{k+1}/r_k << 1
            assert hist[2] / hist[1] < 0.05

        u_l2, u_h1 = compute_errors(mesh, res.u, u_ex, grad_u_ex, is_p1=False)
        p_l2, _ = compute_errors(mesh, res.p, p_ex, None, is_p1=True)
        u_l2_errs.append(u_l2)
        u_h1_errs.append(u_h1)
        p_l2_errs.append(p_l2)

    # Check convergence orders between finest two levels (8 -> 16)
    order_u_l2 = np.log2(u_l2_errs[-2] / u_l2_errs[-1])
    order_u_h1 = np.log2(u_h1_errs[-2] / u_h1_errs[-1])
    order_p_l2 = np.log2(p_l2_errs[-2] / p_l2_errs[-1])

    print(
        f"\nKovasznay orders (8->16): u_L2={order_u_l2:.3f}, "
        f"u_H1={order_u_h1:.3f}, p_L2={order_p_l2:.3f}"
    )
    assert order_u_l2 >= 2.85
    assert order_u_h1 >= 1.85
    assert order_p_l2 >= 1.85


def test_dfg_2d1_coarse_and_campaign() -> None:
    """Fast DFG 2D-1 verification on coarse and campaign meshes (Schäfer & Turek 1996)."""
    cfg = SteadyConfig(nu=1e-3, u_max=0.3, picard_iters=3, newton_max_iters=15, tol=1e-10)
    results = {}
    for level in ("coarse", "campaign"):
        mesh = generate_dfg_mesh(level)
        res = solve_steady_ns(mesh, config=cfg)
        assert res.status == STATUS_OK
        assert res.residual_norm <= 1e-10
        assert res.iterations <= 8
        for key in ("C_D", "C_L", "L_a", "Delta_p"):
            assert np.isfinite(res.qois[key])
        results[level] = res.qois
        print(
            f"\nDFG 2D-1 [{level}] (iters={res.iterations}, t={res.runtime_s:.3f}s): "
            f"C_D={res.qois['C_D']:.5f}, C_L={res.qois['C_L']:.6f}, "
            f"L_a={res.qois['L_a']:.5f}, Delta_p={res.qois['Delta_p']:.5f}"
        )

    # Campaign should already be within ~2% of the Schäfer & Turek 2D-1 reference
    camp = results["campaign"]
    assert 5.45 <= camp["C_D"] <= 5.70
    assert 0.008 <= camp["C_L"] <= 0.014
    assert 0.080 <= camp["L_a"] <= 0.090
    assert 0.114 <= camp["Delta_p"] <= 0.121


@pytest.mark.slow
def test_dfg_2d1_fine() -> None:
    """DFG 2D-1 benchmark on fine mesh against all 4 Schäfer & Turek (1996) intervals."""
    mesh = generate_dfg_mesh("fine")
    cfg = SteadyConfig(nu=1e-3, u_max=0.3, picard_iters=3, newton_max_iters=15, tol=1e-10)
    res = solve_steady_ns(mesh, config=cfg)

    assert res.status == STATUS_OK
    assert res.residual_norm <= 1e-10
    q = res.qois
    print(
        f"\nDFG 2D-1 [fine] (iters={res.iterations}, t={res.runtime_s:.3f}s): "
        f"C_D={q['C_D']:.6f}, C_L={q['C_L']:.6f}, "
        f"L_a={q['L_a']:.6f}, Delta_p={q['Delta_p']:.6f}"
    )

    assert 5.57 <= q["C_D"] <= 5.59
    assert 0.0104 <= q["C_L"] <= 0.0110
    assert 0.0842 <= q["L_a"] <= 0.0852
    assert 0.1172 <= q["Delta_p"] <= 0.1176


def test_continuation_and_inflow_asymmetry() -> None:
    """Verify continuation in Re and mean-preserving inflow asymmetry."""
    y = np.linspace(0.0, 0.41, 1001)
    u_sym = parabolic_inflow(y, u_max=0.3, height=0.41, asymmetry=0.0)
    u_asym = parabolic_inflow(y, u_max=0.3, height=0.41, asymmetry=0.2)
    assert np.isclose(np.trapezoid(u_asym, y), np.trapezoid(u_sym, y), rtol=1e-6)
    assert np.isclose(u_asym[0], 0.0) and np.isclose(u_asym[-1], 0.0)

    mesh = generate_dfg_mesh("coarse")
    cfg = SteadyConfig(
        nu=1e-3,
        u_max=0.3,
        inflow_asymmetry=0.1,
        picard_iters=2,
        newton_max_iters=10,
        tol=1e-10,
        continuation_steps=2,
    )
    res = solve_steady_ns(mesh, config=cfg)
    assert res.status == STATUS_OK
    assert res.qois["C_L"] != pytest.approx(0.0, abs=1e-4)


def test_solver_status_flags() -> None:
    """Verify explicit non-OK status flags on non-convergence and bad meshes."""
    mesh = generate_dfg_mesh("coarse")
    cfg_short = SteadyConfig(nu=1e-3, u_max=0.3, picard_iters=0, newton_max_iters=1, tol=1e-14)
    res_short = solve_steady_ns(mesh, config=cfg_short)
    assert res_short.status == STATUS_NON_CONVERGED

    # Inverted triangle triggers MESH_ERROR
    bad_mesh = generate_dfg_mesh("coarse")
    bad_mesh.triangles[0, 1], bad_mesh.triangles[0, 2] = (
        bad_mesh.triangles[0, 2],
        bad_mesh.triangles[0, 1],
    )
    bad_mesh.curved_triangles = np.empty(0, dtype=np.int64)
    res_bad = solve_steady_ns(bad_mesh, config=SteadyConfig())
    assert res_bad.status == STATUS_MESH_ERROR
    assert np.all(np.isnan(res_bad.u))
