"""Phase-independent periodic statistics and field representations for unsteady NS flows."""

from __future__ import annotations

import math
import time
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

from ufe.assembly import (
    FEContext,
    assemble_divergence,
    assemble_mass_p2,
    assemble_stiffness_p2,
    solve_stokes,
)
from ufe.elements import MeshLike
from ufe.io import RunStatus
from ufe.parametric import ParametricCase, build_validated_mesh
from ufe.unsteady import (
    P1PointEvaluator,
    _dedup_bc_dofs,
    _eval_bc_values,
    _parabolic_peak,
    _prepare_bc_operator,
    _solve_with_lifted_bc,
    compute_convection_vector,
)


@dataclass
class PhaseIndependentOutputs:
    """Phase-independent scalar and field summaries of an unsteady periodic run."""

    is_shedding: bool
    cd_mean: float
    cd_max: float
    cd_rms: float
    cl_mean: float
    cl_max: float
    cl_rms: float
    strouhal: float
    delta_p_mean: float
    delta_p_half_period: float
    period: float
    frequency: float
    n_periods: int
    u_mean: np.ndarray
    v_mean: np.ndarray
    speed_mean: np.ndarray
    u_rms: np.ndarray
    v_rms: np.ndarray
    tke_2d: np.ndarray
    u_harm1_amp: np.ndarray
    v_harm1_amp: np.ndarray
    u_phase0: np.ndarray
    v_phase0: np.ndarray
    p_phase0: np.ndarray

    def scalars_dict(self) -> dict[str, float]:
        """Return scalar outputs as a flat float dictionary."""
        return {
            "is_shedding": 1.0 if self.is_shedding else 0.0,
            "cd_mean": float(self.cd_mean),
            "cd_max": float(self.cd_max),
            "cd_rms": float(self.cd_rms),
            "cl_mean": float(self.cl_mean),
            "cl_max": float(self.cl_max),
            "cl_rms": float(self.cl_rms),
            "strouhal": float(self.strouhal),
            "delta_p_mean": float(self.delta_p_mean),
            "delta_p_half_period": float(self.delta_p_half_period),
            "period": float(self.period),
            "frequency": float(self.frequency),
            "n_periods": float(self.n_periods),
        }

    def fields_dict(self) -> dict[str, np.ndarray]:
        """Return phase-independent field arrays."""
        return {
            "u_mean": self.u_mean,
            "v_mean": self.v_mean,
            "speed_mean": self.speed_mean,
            "u_rms": self.u_rms,
            "v_rms": self.v_rms,
            "tke_2d": self.tke_2d,
            "u_harm1_amp": self.u_harm1_amp,
            "v_harm1_amp": self.v_harm1_amp,
            "u_phase0": self.u_phase0,
            "v_phase0": self.v_phase0,
            "p_phase0": self.p_phase0,
            "uv_mean": np.concatenate([self.u_mean, self.v_mean]),
        }


@dataclass
class PeriodicCaseResult:
    """Complete result returned by ``run_periodic_case``."""

    status: str
    case: ParametricCase
    level: str
    dt: float
    t_end: float
    runtime_s: float
    topology_hash: str = ""
    history: dict[str, list[float]] = field(default_factory=dict)
    outputs: PhaseIndependentOutputs | None = None
    error_message: str = ""


def _find_upward_crossings(t: np.ndarray, y: np.ndarray, level: float = 0.0) -> list[float]:
    """Return linearly interpolated upward crossings of ``y(t) == level``."""
    yc = y - level
    crossings: list[float] = []
    for i in range(len(yc) - 1):
        if yc[i] <= 0.0 < yc[i + 1]:
            denom = yc[i + 1] - yc[i]
            frac = -yc[i] / denom if denom > 0.0 else 0.0
            crossings.append(float(t[i] + frac * (t[i + 1] - t[i])))
    return crossings


def _interp_snapshots(
    t_snaps: np.ndarray,
    snaps: np.ndarray,
    t_query: np.ndarray | float,
) -> np.ndarray:
    """Vectorized linear interpolation of ``snaps`` (n_snap, n_dof) at ``t_query``."""
    scalar = np.ndim(t_query) == 0
    tq = np.atleast_1d(np.asarray(t_query, dtype=np.float64))
    if len(t_snaps) == 1:
        out = np.repeat(snaps[:1], len(tq), axis=0)
        return out[0] if scalar else out

    tq_clipped = np.clip(tq, t_snaps[0], t_snaps[-1])
    idx = np.searchsorted(t_snaps, tq_clipped, side="right") - 1
    idx = np.clip(idx, 0, len(t_snaps) - 2)
    dt_seg = t_snaps[idx + 1] - t_snaps[idx]
    w = np.where(dt_seg > 0.0, (tq_clipped - t_snaps[idx]) / dt_seg, 0.0)[:, None]
    out = (1.0 - w) * snaps[idx] + w * snaps[idx + 1]
    return out[0] if scalar else out


def compute_phase_independent_outputs(
    t_hist: np.ndarray | list[float],
    cd_hist: np.ndarray | list[float],
    cl_hist: np.ndarray | list[float],
    dp_hist: np.ndarray | list[float],
    t_snaps: np.ndarray | list[float],
    u_snaps: np.ndarray,
    v_snaps: np.ndarray,
    p_snaps: np.ndarray,
    *,
    D: float = 0.1,
    U_bar: float = 1.0,
    t_start: float | None = None,
    cl_rms_threshold: float = 1e-3,
) -> PhaseIndependentOutputs:
    """Compute phase-independent scalar QoIs and field representations.

    When periodic vortex shedding is detected (``cl_rms > cl_rms_threshold`` and
    at least 2 upward crossings of ``cl - cl_mean``), scalars and fields are
    averaged/DFT-projected over an integer number of shedding periods so that
    arbitrary phase shifts leave the outputs invariant.
    """
    t_arr = np.asarray(t_hist, dtype=np.float64)
    cd_arr = np.asarray(cd_hist, dtype=np.float64)
    cl_arr = np.asarray(cl_hist, dtype=np.float64)
    dp_arr = np.asarray(dp_hist, dtype=np.float64)

    t_s = np.asarray(t_snaps, dtype=np.float64)
    u_s = np.asarray(u_snaps, dtype=np.float64)
    v_s = np.asarray(v_snaps, dtype=np.float64)
    p_s = np.asarray(p_snaps, dtype=np.float64)

    if t_start is not None:
        mask = t_arr >= t_start
        t_arr = t_arr[mask]
        cd_arr = cd_arr[mask]
        cl_arr = cl_arr[mask]
        dp_arr = dp_arr[mask]

        smask = t_s >= t_start
        if np.any(smask):
            t_s = t_s[smask]
            u_s = u_s[smask]
            v_s = v_s[smask]
            p_s = p_s[smask]

    if len(t_arr) < 4:
        raise ValueError("Time series too short to compute periodic outputs.")
    if len(t_s) < 1:
        raise ValueError("At least one field snapshot is required.")

    cl_center = float(np.mean(cl_arr))
    raw_cl_rms = float(np.std(cl_arr))
    crossings = _find_upward_crossings(t_arr, cl_arr, level=cl_center)
    is_shedding = (raw_cl_rms > cl_rms_threshold) and (len(crossings) >= 2)

    if not is_shedding:
        u_mean = np.mean(u_s, axis=0)
        v_mean = np.mean(v_s, axis=0)
        speed_mean = np.mean(np.hypot(u_s, v_s), axis=0)
        u_rms = np.std(u_s, axis=0)
        v_rms = np.std(v_s, axis=0)
        tke_2d = 0.5 * (u_rms**2 + v_rms**2)
        zeros_p2 = np.zeros_like(u_mean)
        return PhaseIndependentOutputs(
            is_shedding=False,
            cd_mean=float(np.mean(cd_arr)),
            cd_max=float(np.max(cd_arr)),
            cd_rms=float(np.std(cd_arr)),
            cl_mean=float(np.mean(cl_arr)),
            cl_max=float(np.max(cl_arr)),
            cl_rms=raw_cl_rms,
            strouhal=0.0,
            delta_p_mean=float(np.mean(dp_arr)),
            delta_p_half_period=float(np.mean(dp_arr)),
            period=0.0,
            frequency=0.0,
            n_periods=0,
            u_mean=u_mean,
            v_mean=v_mean,
            speed_mean=speed_mean,
            u_rms=u_rms,
            v_rms=v_rms,
            tke_2d=tke_2d,
            u_harm1_amp=zeros_p2,
            v_harm1_amp=zeros_p2.copy(),
            u_phase0=u_s[-1].copy(),
            v_phase0=v_s[-1].copy(),
            p_phase0=p_s[-1].copy(),
        )

    # Periodic shedding regime: use integer number of periods from upward crossings
    n_periods = min(3, len(crossings) - 1)
    used_crossings = crossings[-(n_periods + 1) :]
    t_a = used_crossings[0]
    t_b = used_crossings[-1]
    period = float(np.mean(np.diff(used_crossings)))
    freq = 1.0 / period
    strouhal = float(D * freq / U_bar)

    # Uniform resampling over [t_a, t_b) for phase-invariant scalar moments
    n_h = max(256, 64 * n_periods)
    t_h_grid = np.linspace(t_a, t_b, n_h, endpoint=False)
    cd_u = np.interp(t_h_grid, t_arr, cd_arr)
    cl_u = np.interp(t_h_grid, t_arr, cl_arr)
    dp_u = np.interp(t_h_grid, t_arr, dp_arr)

    cd_mean = float(np.mean(cd_u))
    cd_rms = float(np.std(cd_u))
    cl_mean = float(np.mean(cl_u))
    cl_rms = float(np.std(cl_u))
    delta_p_mean = float(np.mean(dp_u))

    win_mask = (t_arr >= t_a) & (t_arr <= t_b)
    t_w = t_arr[win_mask]
    cd_w = cd_arr[win_mask]
    cl_w = cl_arr[win_mask]
    _, cd_max = _parabolic_peak(t_w, cd_w, int(np.argmax(cd_w)))
    _, cl_max = _parabolic_peak(t_w, cl_w, int(np.argmax(cl_w)))

    # Delta p at t_peak + T/2
    cl_peaks_t: list[float] = []
    for i in range(1, len(cl_arr) - 1):
        if cl_arr[i] > cl_mean and cl_arr[i] >= cl_arr[i - 1] and cl_arr[i] > cl_arr[i + 1]:
            tp, _ = _parabolic_peak(t_arr, cl_arr, i)
            cl_peaks_t.append(tp)

    t_eval: float | None = None
    for tp in reversed(cl_peaks_t):
        cand = tp + 0.5 * period
        if t_arr[0] <= cand <= t_arr[-1]:
            t_eval = cand
            break
    if t_eval is None and cl_peaks_t:
        # Wrap modulo period into [t_a, t_b]
        t_eval = t_a + ((cl_peaks_t[-1] + 0.5 * period - t_a) % period)
    delta_p_half_period = (
        float(np.interp(t_eval, t_arr, dp_arr)) if t_eval is not None else delta_p_mean
    )

    # Select integer-period window inside snapshot range [t_s[0], t_s[-1]]
    snap_crossings = [c for c in crossings if t_s[0] <= c <= t_s[-1]]
    if len(snap_crossings) >= 2:
        k_f = min(3, len(snap_crossings) - 1)
        t_fa = snap_crossings[-(k_f + 1)]
        t_fb = snap_crossings[-1]
    else:
        k_f = 1
        t_fa = float(t_s[0])
        t_fb = float(t_s[-1])

    n_f = max(64, 32 * k_f)
    t_f_grid = np.linspace(t_fa, t_fb, n_f, endpoint=False)
    u_grid = _interp_snapshots(t_s, u_s, t_f_grid)
    v_grid = _interp_snapshots(t_s, v_s, t_f_grid)

    u_mean = np.mean(u_grid, axis=0)
    v_mean = np.mean(v_grid, axis=0)
    speed_mean = np.mean(np.hypot(u_grid, v_grid), axis=0)
    u_rms = np.std(u_grid, axis=0)
    v_rms = np.std(v_grid, axis=0)
    tke_2d = 0.5 * (u_rms**2 + v_rms**2)

    # Fundamental harmonic amplitude at f_1 = 1 / T (exact k_f-th DFT bin on k_f periods)
    phase = 2.0 * math.pi * k_f * np.arange(n_f, dtype=np.float64) / n_f
    cos_p = np.cos(phase)
    sin_p = np.sin(phase)
    u_harm1_amp = np.hypot((2.0 / n_f) * (cos_p @ u_grid), (2.0 / n_f) * (sin_p @ u_grid))
    v_harm1_amp = np.hypot((2.0 / n_f) * (cos_p @ v_grid), (2.0 / n_f) * (sin_p @ v_grid))

    # Canonical phase-aligned snapshot: last C_L peak inside [t_s[0], t_s[-1]], else t_fa
    t_phase0 = t_fa
    for tp in reversed(cl_peaks_t):
        if t_s[0] <= tp <= t_s[-1]:
            t_phase0 = tp
            break

    u_phase0 = _interp_snapshots(t_s, u_s, t_phase0)
    v_phase0 = _interp_snapshots(t_s, v_s, t_phase0)
    p_phase0 = _interp_snapshots(t_s, p_s, t_phase0)

    return PhaseIndependentOutputs(
        is_shedding=True,
        cd_mean=cd_mean,
        cd_max=cd_max,
        cd_rms=cd_rms,
        cl_mean=cl_mean,
        cl_max=cl_max,
        cl_rms=cl_rms,
        strouhal=strouhal,
        delta_p_mean=delta_p_mean,
        delta_p_half_period=delta_p_half_period,
        period=period,
        frequency=freq,
        n_periods=n_periods,
        u_mean=u_mean,
        v_mean=v_mean,
        speed_mean=speed_mean,
        u_rms=u_rms,
        v_rms=v_rms,
        tke_2d=tke_2d,
        u_harm1_amp=u_harm1_amp,
        v_harm1_amp=v_harm1_amp,
        u_phase0=u_phase0,
        v_phase0=v_phase0,
        p_phase0=p_phase0,
    )


# Automatic time step for the BDF2-AB2 scheme (explicit AB2 convection):
#   dt = DEFAULT_CFL_SAFETY * h_min / (PEAK_VELOCITY_FACTOR * U_max)
# The peak speed around the cylinder is ~1.45 U_max in the DFG channel. Calibrated on
# DFG 2D-2: runs survived with dt * U_max / h_min <= 0.175-0.28 (coarse to fine, Re 100-129)
# and blew up from 0.21 (Re 129) / 0.32 (Re 100); 0.25 / 1.5 gives ~0.17.
DEFAULT_CFL_SAFETY = 0.25
PEAK_VELOCITY_FACTOR = 1.5


def _estimate_cfl_safe_dt(
    mesh: MeshLike,
    u_max: float,
    cfl_safety: float = DEFAULT_CFL_SAFETY,
    dt_max: float = 0.005,
) -> float:
    """Estimate a conservative time step from the minimum P1 edge length and peak flow speed.

    ``dt = cfl_safety * h_min / (PEAK_VELOCITY_FACTOR * u_max)``, clipped to ``[1e-5, dt_max]``.
    """
    tris = mesh.triangles[:, :3]
    p0 = mesh.nodes[tris[:, 0]]
    p1 = mesh.nodes[tris[:, 1]]
    p2 = mesh.nodes[tris[:, 2]]
    e01 = np.hypot(p1[:, 0] - p0[:, 0], p1[:, 1] - p0[:, 1])
    e12 = np.hypot(p2[:, 0] - p1[:, 0], p2[:, 1] - p1[:, 1])
    e20 = np.hypot(p0[:, 0] - p2[:, 0], p0[:, 1] - p2[:, 1])
    h_min = float(min(np.min(e01), np.min(e12), np.min(e20)))
    u_peak = PEAK_VELOCITY_FACTOR * max(float(u_max), 1e-6)
    dt_cfl = cfl_safety * h_min / u_peak
    return float(min(dt_max, max(1e-5, dt_cfl)))


def run_periodic_case(
    case: ParametricCase | Mapping[str, Any] | None = None,
    *,
    level: str = "coarse",
    dt: float | None = None,
    t_end: float = 8.0,
    t_stats_start: float = 5.0,
    t_ramp: float = 0.2,
    snapshot_stride: int | None = None,
    quad_degree: int = 5,
    cl_rms_threshold: float = 1e-3,
    cfl_safety: float = DEFAULT_CFL_SAFETY,
    max_vel_limit: float | None = None,
) -> PeriodicCaseResult:
    """Run an unsteady BDF2-AB2 simulation and extract phase-independent periodic outputs."""
    t0 = time.perf_counter()
    if case is None:
        pcase = ParametricCase(U_max=1.5)
    elif isinstance(case, Mapping):
        pcase = ParametricCase.from_dict(case)
    else:
        pcase = case

    mres = build_validated_mesh(pcase, level=level, quad_degree=quad_degree)
    if not mres.ok or mres.mesh is None or mres.geometry is None:
        return PeriodicCaseResult(
            status=RunStatus.MESH_ERROR,
            case=pcase,
            level=level,
            dt=float(dt) if dt is not None else 0.0,
            t_end=t_end,
            runtime_s=time.perf_counter() - t0,
            topology_hash=mres.topology_hash,
            error_message=mres.error_message,
        )

    mesh = mres.mesh
    geom = mres.geometry
    dt_eff = float(dt) if dt is not None else _estimate_cfl_safe_dt(mesh, pcase.U_max, cfl_safety)
    if dt_eff <= 0.0:
        raise ValueError(f"dt must be positive, got {dt_eff}")

    H = geom.H
    _, hy = geom.obstacle.bounding_half_extents()
    hx, _ = geom.obstacle.bounding_half_extents()
    D = 2.0 * hy
    U_bar = (2.0 / 3.0) * pcase.U_max
    force_scale = 2.0 / (U_bar * U_bar * D)
    vel_limit = float(max_vel_limit) if max_vel_limit is not None else 100.0 * pcase.U_max

    inlet_dofs = mesh.boundary_nodes["inlet"]
    walls_dofs = mesh.boundary_nodes["walls"]
    obs_dofs = mesh.boundary_nodes["obstacle"]
    u_dofs = np.unique(np.concatenate([inlet_dofs, walls_dofs, obs_dofs]))
    v_dofs = u_dofs

    inlet_set = set(inlet_dofs.tolist())
    is_inlet_u = np.array([int(d) in inlet_set for d in u_dofs], dtype=bool)
    asym = pcase.inflow_asymmetry

    def u_bc_fn(x: np.ndarray, y: np.ndarray, t: float) -> np.ndarray:
        ramp = math.sin(0.5 * math.pi * min(t / t_ramp, 1.0)) if t_ramp > 0.0 else 1.0
        parab = 4.0 * pcase.U_max * y * (H - y) / (H * H)
        if asym != 0.0:
            parab = parab * (1.0 + asym * (2.0 * y / H - 1.0))
        return np.where(is_inlet_u, ramp * parab, 0.0)

    def v_bc_fn(x: np.ndarray, y: np.ndarray, t: float) -> np.ndarray:
        return np.zeros_like(x)

    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes
    fe = FEContext.from_mesh(mesh, quad_degree=quad_degree)
    M = assemble_mass_p2(mesh, quad_degree=quad_degree, ctx=fe)
    K = assemble_stiffness_p2(mesh, quad_degree=quad_degree, ctx=fe)
    Bx, By = assemble_divergence(mesh, quad_degree=quad_degree, ctx=fe)

    u_arr, v_arr, bc_dofs = _dedup_bc_dofs(n_p2, u_dofs, v_dofs, None)
    obs_arr = np.asarray(obs_dofs, dtype=np.int64)
    chi_obs = np.zeros(n_p2, dtype=np.float64)
    chi_obs[obs_arr] = 1.0
    chi_M = M @ chi_obs
    chi_K = K @ chi_obs
    chi_Bx = Bx @ chi_obs
    chi_By = By @ chi_obs

    probes = np.array([[geom.cx - hx, geom.cy], [geom.cx + hx, geom.cy]], dtype=np.float64)
    probe_eval = P1PointEvaluator(mesh, probes)

    alpha2 = 1.5 / dt_eff
    A2 = sparse.bmat(
        [
            [alpha2 * M + pcase.nu * K, None, Bx.T],
            [None, alpha2 * M + pcase.nu * K, By.T],
            [Bx, By, None],
        ],
        format="csr",
    )
    A2_bc, A2_cols = _prepare_bc_operator(A2, bc_dofs)
    lu2 = splu(A2_bc.tocsc())
    n_sys = A2_bc.shape[0]

    if t_ramp <= 0.0:
        u, v, p = solve_stokes(
            mesh,
            nu=pcase.nu,
            fx_func=None,
            fy_func=None,
            u_dofs=u_dofs,
            u_bc=lambda x, y: u_bc_fn(x, y, 0.0),
            v_dofs=v_dofs,
            v_bc=0.0,
            quad_degree=quad_degree,
        )
    else:
        u = np.zeros(n_p2, dtype=np.float64)
        v = np.zeros(n_p2, dtype=np.float64)
        p = np.zeros(n_p1, dtype=np.float64)

    u_prev: np.ndarray | None = None
    v_prev: np.ndarray | None = None
    cx_curr, cy_curr = compute_convection_vector(fe, u, v)
    cx_prev = np.zeros(n_p2, dtype=np.float64)
    cy_prev = np.zeros(n_p2, dtype=np.float64)

    n_steps = max(1, int(round(t_end / dt_eff)))
    if snapshot_stride is None:
        n_post = max(1, int(round(max(t_end - t_stats_start, dt_eff) / dt_eff)))
        stride = max(1, n_post // 60)
    else:
        stride = max(1, int(snapshot_stride))

    alpha1 = 1.0 / dt_eff
    A1 = sparse.bmat(
        [
            [alpha1 * M + pcase.nu * K, None, Bx.T],
            [None, alpha1 * M + pcase.nu * K, By.T],
            [Bx, By, None],
        ],
        format="csr",
    )
    A1_bc, A1_cols = _prepare_bc_operator(A1, bc_dofs)

    history: dict[str, list[float]] = {"t": [], "max_vel": [], "cd": [], "cl": [], "dp": []}
    snap_t: list[float] = []
    snap_u: list[np.ndarray] = []
    snap_v: list[np.ndarray] = []
    snap_p: list[np.ndarray] = []

    t = 0.0
    status = RunStatus.OK
    err_msg = ""

    for step in range(n_steps):
        t_next = t + dt_eff
        u_bc_vals = _eval_bc_values(u_arr, u_bc_fn, mesh.nodes, t_next)
        v_bc_vals = _eval_bc_values(v_arr, v_bc_fn, mesh.nodes, t_next)
        bc_vals = np.concatenate([u_bc_vals, v_bc_vals])

        rhs = np.zeros(n_sys, dtype=np.float64)
        if step == 0:
            rhs[:n_p2] = (1.0 / dt_eff) * (M @ u) - cx_curr
            rhs[n_p2 : 2 * n_p2] = (1.0 / dt_eff) * (M @ v) - cy_curr
            sol = _solve_with_lifted_bc(None, A1_bc, A1_cols, bc_dofs, bc_vals, rhs)
        else:
            assert u_prev is not None and v_prev is not None
            rhs[:n_p2] = (1.0 / dt_eff) * (M @ (2.0 * u - 0.5 * u_prev)) - (2.0 * cx_curr - cx_prev)
            rhs[n_p2 : 2 * n_p2] = (1.0 / dt_eff) * (M @ (2.0 * v - 0.5 * v_prev)) - (
                2.0 * cy_curr - cy_prev
            )
            sol = _solve_with_lifted_bc(lu2, A2_bc, A2_cols, bc_dofs, bc_vals, rhs)

        u_next = sol[:n_p2]
        v_next = sol[n_p2 : 2 * n_p2]
        p_next = sol[2 * n_p2 : 2 * n_p2 + n_p1]

        if not (
            np.all(np.isfinite(u_next))
            and np.all(np.isfinite(v_next))
            and np.all(np.isfinite(p_next))
        ):
            status = RunStatus.DIVERGED
            err_msg = f"Non-finite state encountered at step {step + 1}, t={t_next:.4f}"
            break

        max_vel = float(max(np.max(np.abs(u_next)), np.max(np.abs(v_next))))
        if max_vel > vel_limit:
            status = RunStatus.DIVERGED
            err_msg = f"Velocity exceeded limit ({max_vel:.3e} > {vel_limit:.3e}) at t={t_next:.4f}"
            break

        cx_next, cy_next = compute_convection_vector(fe, u_next, v_next)
        if step == 0:
            du_dt = (u_next - u) / dt_eff
            dv_dt = (v_next - v) / dt_eff
        else:
            assert u_prev is not None and v_prev is not None
            du_dt = (3.0 * u_next - 4.0 * u + u_prev) / (2.0 * dt_eff)
            dv_dt = (3.0 * v_next - 4.0 * v + v_prev) / (2.0 * dt_eff)

        fd = -float(
            chi_M @ du_dt + pcase.nu * (chi_K @ u_next) + np.sum(cx_next[obs_arr]) + chi_Bx @ p_next
        )
        fl = -float(
            chi_M @ dv_dt + pcase.nu * (chi_K @ v_next) + np.sum(cy_next[obs_arr]) + chi_By @ p_next
        )
        p_probes = probe_eval(p_next)

        history["t"].append(float(t_next))
        history["max_vel"].append(max_vel)
        history["cd"].append(force_scale * fd)
        history["cl"].append(force_scale * fl)
        history["dp"].append(float(p_probes[0] - p_probes[1]))

        if t_next >= t_stats_start - 1e-12 and ((step + 1) % stride == 0 or step == n_steps - 1):
            snap_t.append(float(t_next))
            snap_u.append(u_next.copy())
            snap_v.append(v_next.copy())
            snap_p.append(p_next.copy())

        u_prev, v_prev = u, v
        u, v, p = u_next, v_next, p_next
        cx_prev, cy_prev = cx_curr, cy_curr
        cx_curr, cy_curr = cx_next, cy_next
        t = t_next

    if status != RunStatus.OK:
        return PeriodicCaseResult(
            status=status,
            case=pcase,
            level=level,
            dt=dt_eff,
            t_end=t_end,
            runtime_s=time.perf_counter() - t0,
            topology_hash=mres.topology_hash,
            history=history,
            outputs=None,
            error_message=err_msg,
        )

    if not snap_t:
        snap_t.append(float(t))
        snap_u.append(u.copy())
        snap_v.append(v.copy())
        snap_p.append(p.copy())

    outputs = compute_phase_independent_outputs(
        history["t"],
        history["cd"],
        history["cl"],
        history["dp"],
        snap_t,
        np.stack(snap_u, axis=0),
        np.stack(snap_v, axis=0),
        np.stack(snap_p, axis=0),
        D=D,
        U_bar=U_bar,
        t_start=t_stats_start,
        cl_rms_threshold=cl_rms_threshold,
    )

    return PeriodicCaseResult(
        status=RunStatus.OK,
        case=pcase,
        level=level,
        dt=dt_eff,
        t_end=t_end,
        runtime_s=time.perf_counter() - t0,
        topology_hash=mres.topology_hash,
        history=history,
        outputs=outputs,
        error_message="",
    )
