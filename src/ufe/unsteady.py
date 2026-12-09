"""Unsteady incompressible Navier-Stokes solver (BDF2-AB2) and DFG 2D-2 statistics."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from scipy import sparse
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import SuperLU, splu, spsolve

from ufe.assembly import (
    FEContext,
    assemble_divergence,
    assemble_mass_p2,
    assemble_stiffness_p2,
    assemble_vector_rhs,
    solve_stokes,
)
from ufe.bc import (
    _resolve_values,
    add_pressure_mean_constraint,
    shift_pressure_zero_mean,
)
from ufe.elements import MeshLike
from ufe.geometry import DFGGeometry
from ufe.io import CheckpointData, RunStatus, config_hash, save_checkpoint
from ufe.mesh import generate_dfg_mesh

BCValue = np.ndarray | float | Callable[[np.ndarray, np.ndarray, float], np.ndarray]
ForcingFunc = Callable[[np.ndarray, np.ndarray, float], np.ndarray] | None


def compute_convection_vector(
    fe: FEContext,
    u: np.ndarray,
    v: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Compute convective load vectors (c_x, c_y) = (N(u, v) u, N(u, v) v) without sparse assembly."""
    n_p2 = fe.mesh.nodes.shape[0]
    p2_tris = fe.mesh.triangles

    u_elem = u[p2_tris]
    v_elem = v[p2_tris]
    u_q = np.einsum("qa,ea->eq", fe.phi_q, u_elem)
    v_q = np.einsum("qa,ea->eq", fe.phi_q, v_elem)

    du_dx = np.einsum("eqa,ea->eq", fe.grad_phi[:, :, :, 0], u_elem)
    du_dy = np.einsum("eqa,ea->eq", fe.grad_phi[:, :, :, 1], u_elem)
    dv_dx = np.einsum("eqa,ea->eq", fe.grad_phi[:, :, :, 0], v_elem)
    dv_dy = np.einsum("eqa,ea->eq", fe.grad_phi[:, :, :, 1], v_elem)

    cx_q = u_q * du_dx + v_q * du_dy
    cy_q = u_q * dv_dx + v_q * dv_dy

    elem_cx = np.einsum("eq,eq,qa->ea", fe.w_q, cx_q, fe.phi_q)
    elem_cy = np.einsum("eq,eq,qa->ea", fe.w_q, cy_q, fe.phi_q)

    flat_dofs = p2_tris.ravel()
    cx = np.bincount(flat_dofs, weights=elem_cx.ravel(), minlength=n_p2)
    cy = np.bincount(flat_dofs, weights=elem_cy.ravel(), minlength=n_p2)
    return cx, cy


class P1PointEvaluator:
    """Fast cached P1 finite-element evaluator at fixed physical (x, y) probe points."""

    def __init__(self, mesh: MeshLike, points: np.ndarray) -> None:
        pts = np.asarray(points, dtype=np.float64)
        if pts.ndim != 2 or pts.shape[1] != 2:
            raise ValueError(f"Expected points of shape (n_pts, 2), got {pts.shape}.")

        p1_tris = mesh.triangles[:, :3]
        v0 = mesh.nodes[p1_tris[:, 0]]
        v1 = mesh.nodes[p1_tris[:, 1]]
        v2 = mesh.nodes[p1_tris[:, 2]]
        area2 = (v1[:, 0] - v0[:, 0]) * (v2[:, 1] - v0[:, 1]) - (v1[:, 1] - v0[:, 1]) * (
            v2[:, 0] - v0[:, 0]
        )
        inv_area2 = 1.0 / area2

        tri_indices = np.empty(pts.shape[0], dtype=np.int64)
        weights = np.empty((pts.shape[0], 3), dtype=np.float64)

        for k, (px, py) in enumerate(pts):
            lam1 = ((px - v0[:, 0]) * (v2[:, 1] - v0[:, 1]) - (py - v0[:, 1]) * (v2[:, 0] - v0[:, 0])) * inv_area2
            lam2 = ((v1[:, 0] - v0[:, 0]) * (py - v0[:, 1]) - (v1[:, 1] - v0[:, 1]) * (px - v0[:, 0])) * inv_area2
            lam0 = 1.0 - lam1 - lam2
            min_lam = np.minimum(lam0, np.minimum(lam1, lam2))
            best = int(np.argmax(min_lam))
            tri_indices[k] = best
            weights[k] = [lam0[best], lam1[best], lam2[best]]

        self.p1_dofs = p1_tris[tri_indices]  # (n_pts, 3)
        self.weights = weights  # (n_pts, 3)

    def __call__(self, p: np.ndarray) -> np.ndarray:
        return np.sum(self.weights * p[self.p1_dofs], axis=1)


def _dedup_bc_dofs(
    n_p2: int,
    u_dofs: np.ndarray,
    v_dofs: np.ndarray,
    p_pin_dof: int | None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return sorted unique global BC DOF indices and component counts."""
    u_arr = np.unique(np.asarray(u_dofs, dtype=np.int64).ravel())
    v_arr = np.unique(np.asarray(v_dofs, dtype=np.int64).ravel())
    parts = [u_arr, n_p2 + v_arr]
    if p_pin_dof is not None:
        parts.append(np.array([2 * n_p2 + int(p_pin_dof)], dtype=np.int64))
    all_dofs = np.concatenate(parts)
    return u_arr, v_arr, all_dofs


def _eval_bc_values(
    dofs: np.ndarray,
    bc_spec: BCValue,
    nodes: np.ndarray,
    t: float,
) -> np.ndarray:
    """Evaluate time-dependent or static Dirichlet BC values on `dofs`."""
    if dofs.size == 0:
        return np.empty(0, dtype=np.float64)
    if callable(bc_spec):
        coords = nodes[dofs]
        vals = np.asarray(bc_spec(coords[:, 0], coords[:, 1], t), dtype=np.float64)
        return np.broadcast_to(vals, (len(dofs),)).copy()
    return _resolve_values(dofs, bc_spec, nodes=nodes)


def _prepare_bc_operator(
    A: csr_matrix,
    bc_dofs: np.ndarray,
) -> tuple[csr_matrix, sparse.csc_matrix]:
    """Apply symmetric Dirichlet zeroing to `A` and extract `A[:, bc_dofs]` for RHS lifting."""
    n = A.shape[0]
    if bc_dofs.size == 0:
        return A, sparse.csc_matrix((n, 0), dtype=np.float64)

    A_cols = A[:, bc_dofs].tocsc()
    free_mask = np.ones(n, dtype=np.float64)
    free_mask[bc_dofs] = 0.0
    D_free = sparse.diags(free_mask, format="csr")
    D_bc = sparse.diags(1.0 - free_mask, format="csr")
    A_bc = (D_free @ A @ D_free + D_bc).tocsr()
    A_bc.eliminate_zeros()
    return A_bc, A_cols


def _solve_with_lifted_bc(
    lu: SuperLU | None,
    A_bc: csr_matrix,
    A_cols: sparse.csc_matrix,
    bc_dofs: np.ndarray,
    bc_vals: np.ndarray,
    rhs: np.ndarray,
) -> np.ndarray:
    """Apply symmetric Dirichlet lifting to `rhs` and solve."""
    b = rhs.copy()
    if bc_dofs.size > 0:
        b -= A_cols @ bc_vals
        b[bc_dofs] = bc_vals
    if lu is not None:
        return lu.solve(b)
    return spsolve(A_bc, b)


@dataclass
class UnsteadyResult:
    """Result container for general unsteady incompressible Navier-Stokes runs."""

    status: str
    t: float
    step: int
    u: np.ndarray
    v: np.ndarray
    p: np.ndarray
    u_prev: np.ndarray | None
    v_prev: np.ndarray | None
    history: dict[str, list[float]]
    config_hash: str


def solve_unsteady_ns(
    mesh: MeshLike,
    nu: float,
    dt: float,
    t_end: float,
    u_dofs: np.ndarray,
    u_bc: BCValue,
    v_dofs: np.ndarray,
    v_bc: BCValue,
    u0: np.ndarray | None = None,
    v0: np.ndarray | None = None,
    p0: np.ndarray | None = None,
    fx_func: ForcingFunc = None,
    fy_func: ForcingFunc = None,
    p_pin_dof: int | None = None,
    p_pin_val: float | Callable[[float], float] = 0.0,
    mean_zero_pressure: bool = False,
    quad_degree: int = 6,
    max_vel_limit: float = 1e4,
    checkpoint: CheckpointData | None = None,
    checkpoint_path: str | Path | None = None,
    checkpoint_every: int | None = None,
    obs_dofs: np.ndarray | None = None,
    force_scale: float = 1.0,
    probe_points: np.ndarray | None = None,
    cfg_hash: str = "",
) -> UnsteadyResult:
    """Solve unsteady incompressible Navier-Stokes using BDF2-AB2 with pre-factored `splu`.

    Supports seamless restart from a ``CheckpointData`` object.
    """
    if dt <= 0.0:
        raise ValueError(f"dt must be positive, got {dt}")

    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes
    fe = FEContext.from_mesh(mesh, quad_degree=quad_degree)

    M = assemble_mass_p2(mesh, quad_degree=quad_degree, ctx=fe)
    K = assemble_stiffness_p2(mesh, quad_degree=quad_degree, ctx=fe)
    Bx, By = assemble_divergence(mesh, quad_degree=quad_degree, ctx=fe)

    u_arr, v_arr, bc_dofs = _dedup_bc_dofs(n_p2, u_dofs, v_dofs, p_pin_dof)

    # Precompute obstacle weak-residual weights if requested
    has_forces = obs_dofs is not None and len(obs_dofs) > 0
    if has_forces:
        obs_arr = np.asarray(obs_dofs, dtype=np.int64)
        chi_obs = np.zeros(n_p2, dtype=np.float64)
        chi_obs[obs_arr] = 1.0
        chi_M = M @ chi_obs
        chi_K = K @ chi_obs
        chi_Bx = Bx @ chi_obs
        chi_By = By @ chi_obs
    else:
        obs_arr = np.empty(0, dtype=np.int64)
        chi_M = chi_K = chi_Bx = chi_By = np.empty(0, dtype=np.float64)

    probe_eval = P1PointEvaluator(mesh, probe_points) if probe_points is not None else None

    # Build and factorize BDF2 system once
    alpha2 = 1.5 / dt
    A2 = sparse.bmat(
        [
            [alpha2 * M + nu * K, None, Bx.T],
            [None, alpha2 * M + nu * K, By.T],
            [Bx, By, None],
        ],
        format="csr",
    )
    if mean_zero_pressure and p_pin_dof is None:
        A2, _ = add_pressure_mean_constraint(
            A2, np.zeros(2 * n_p2 + n_p1, dtype=np.float64), mesh, target_mean=0.0, quad_degree=quad_degree
        )
    A2_bc, A2_cols = _prepare_bc_operator(A2, bc_dofs)
    lu2 = splu(A2_bc.tocsc())
    n_sys = A2_bc.shape[0]
    has_lagrange = n_sys > 2 * n_p2 + n_p1

    # Initialize state (fresh or from checkpoint)
    if checkpoint is not None:
        t = float(checkpoint.t)
        step = int(checkpoint.step)
        u = checkpoint.u.copy()
        v = checkpoint.v.copy()
        p = checkpoint.p.copy()
        u_prev = None if checkpoint.u_prev is None else checkpoint.u_prev.copy()
        v_prev = None if checkpoint.v_prev is None else checkpoint.v_prev.copy()
        history: dict[str, list[float]] = {k: list(vals) for k, vals in checkpoint.history.items()}
    else:
        t = 0.0
        step = 0
        u = np.zeros(n_p2, dtype=np.float64) if u0 is None else np.asarray(u0, dtype=np.float64).copy()
        v = np.zeros(n_p2, dtype=np.float64) if v0 is None else np.asarray(v0, dtype=np.float64).copy()
        p = np.zeros(n_p1, dtype=np.float64) if p0 is None else np.asarray(p0, dtype=np.float64).copy()
        u_prev = None
        v_prev = None
        history = {"t": [], "max_vel": []}
        if has_forces:
            history["cd"] = []
            history["cl"] = []
        if probe_eval is not None:
            history["dp"] = []

    cx_curr, cy_curr = compute_convection_vector(fe, u, v)
    if u_prev is not None and v_prev is not None:
        cx_prev, cy_prev = compute_convection_vector(fe, u_prev, v_prev)
    else:
        cx_prev = np.zeros(n_p2, dtype=np.float64)
        cy_prev = np.zeros(n_p2, dtype=np.float64)

    n_target_steps = int(round((t_end - t) / dt))
    status: str = RunStatus.OK

    # Build BDF1 operator only if needed for step 0 -> 1
    A1_bc: csr_matrix | None = None
    A1_cols: sparse.csc_matrix | None = None
    if step == 0 and n_target_steps > 0:
        alpha1 = 1.0 / dt
        A1 = sparse.bmat(
            [
                [alpha1 * M + nu * K, None, Bx.T],
                [None, alpha1 * M + nu * K, By.T],
                [Bx, By, None],
            ],
            format="csr",
        )
        if mean_zero_pressure and p_pin_dof is None:
            A1, _ = add_pressure_mean_constraint(
                A1, np.zeros(2 * n_p2 + n_p1, dtype=np.float64), mesh, target_mean=0.0, quad_degree=quad_degree
            )
        A1_bc, A1_cols = _prepare_bc_operator(A1, bc_dofs)

    for _ in range(n_target_steps):
        t_next = t + dt
        step_next = step + 1

        # Evaluate forcing at t_next
        if fx_func is not None or fy_func is not None:
            fx_fn = (
                (lambda x, y, _t=t_next: fx_func(x, y, _t)) if fx_func is not None else None
            )
            fy_fn = (
                (lambda x, y, _t=t_next: fy_func(x, y, _t)) if fy_func is not None else None
            )
            Fx, Fy = assemble_vector_rhs(mesh, fx_fn, fy_fn, quad_degree=quad_degree, ctx=fe)
        else:
            Fx = np.zeros(n_p2, dtype=np.float64)
            Fy = np.zeros(n_p2, dtype=np.float64)

        # Evaluate Dirichlet BCs at t_next
        u_bc_vals = _eval_bc_values(u_arr, u_bc, mesh.nodes, t_next)
        v_bc_vals = _eval_bc_values(v_arr, v_bc, mesh.nodes, t_next)
        bc_parts = [u_bc_vals, v_bc_vals]
        if p_pin_dof is not None:
            pval = float(p_pin_val(t_next)) if callable(p_pin_val) else float(p_pin_val)
            bc_parts.append(np.array([pval], dtype=np.float64))
        bc_vals = np.concatenate(bc_parts) if bc_parts else np.empty(0, dtype=np.float64)

        rhs = np.zeros(n_sys, dtype=np.float64)
        if step == 0:
            # Startup step: BDF1-AB1
            assert A1_bc is not None and A1_cols is not None
            rhs[:n_p2] = Fx + (1.0 / dt) * (M @ u) - cx_curr
            rhs[n_p2 : 2 * n_p2] = Fy + (1.0 / dt) * (M @ v) - cy_curr
            sol = _solve_with_lifted_bc(None, A1_bc, A1_cols, bc_dofs, bc_vals, rhs)
        else:
            assert u_prev is not None and v_prev is not None
            rhs[:n_p2] = (
                Fx
                + (1.0 / dt) * (M @ (2.0 * u - 0.5 * u_prev))
                - (2.0 * cx_curr - cx_prev)
            )
            rhs[n_p2 : 2 * n_p2] = (
                Fy
                + (1.0 / dt) * (M @ (2.0 * v - 0.5 * v_prev))
                - (2.0 * cy_curr - cy_prev)
            )
            sol = _solve_with_lifted_bc(lu2, A2_bc, A2_cols, bc_dofs, bc_vals, rhs)

        u_next = sol[:n_p2]
        v_next = sol[n_p2 : 2 * n_p2]
        p_next = sol[2 * n_p2 : 2 * n_p2 + n_p1]
        if mean_zero_pressure and not has_lagrange:
            p_next = shift_pressure_zero_mean(p_next, mesh, quad_degree=quad_degree)

        if not (np.all(np.isfinite(u_next)) and np.all(np.isfinite(v_next)) and np.all(np.isfinite(p_next))):
            status = RunStatus.DIVERGED
            break

        max_vel = float(max(np.max(np.abs(u_next)), np.max(np.abs(v_next))))
        if max_vel > max_vel_limit:
            status = RunStatus.DIVERGED
            break

        cx_next, cy_next = compute_convection_vector(fe, u_next, v_next)

        if has_forces:
            if step == 0:
                du_dt = (u_next - u) / dt
                dv_dt = (v_next - v) / dt
            else:
                assert u_prev is not None and v_prev is not None
                du_dt = (3.0 * u_next - 4.0 * u + u_prev) / (2.0 * dt)
                dv_dt = (3.0 * v_next - 4.0 * v + v_prev) / (2.0 * dt)

            fd = -float(
                chi_M @ du_dt
                + nu * (chi_K @ u_next)
                + np.sum(cx_next[obs_arr])
                + chi_Bx @ p_next
                - np.sum(Fx[obs_arr])
            )
            fl = -float(
                chi_M @ dv_dt
                + nu * (chi_K @ v_next)
                + np.sum(cy_next[obs_arr])
                + chi_By @ p_next
                - np.sum(Fy[obs_arr])
            )
            history["cd"].append(force_scale * fd)
            history["cl"].append(force_scale * fl)

        if probe_eval is not None:
            p_probes = probe_eval(p_next)
            history["dp"].append(float(p_probes[0] - p_probes[1]))

        history["t"].append(float(t_next))
        history["max_vel"].append(max_vel)

        u_prev, v_prev = u, v
        u, v, p = u_next, v_next, p_next
        cx_prev, cy_prev = cx_curr, cy_curr
        cx_curr, cy_curr = cx_next, cy_next
        t = t_next
        step = step_next

        if checkpoint_path is not None and checkpoint_every is not None and step % checkpoint_every == 0:
            save_checkpoint(
                checkpoint_path,
                t=t,
                step=step,
                u=u,
                v=v,
                p=p,
                u_prev=u_prev,
                v_prev=v_prev,
                history=history,
                cfg_hash=cfg_hash,
                dt=dt,
                status=status,
            )

    if checkpoint_path is not None:
        save_checkpoint(
            checkpoint_path,
            t=t,
            step=step,
            u=u,
            v=v,
            p=p,
            u_prev=u_prev,
            v_prev=v_prev,
            history=history,
            cfg_hash=cfg_hash,
            dt=dt,
            status=status,
        )

    return UnsteadyResult(
        status=status,
        t=t,
        step=step,
        u=u,
        v=v,
        p=p,
        u_prev=u_prev,
        v_prev=v_prev,
        history=history,
        config_hash=cfg_hash,
    )


def _parabolic_peak(t_arr: np.ndarray, y_arr: np.ndarray, idx: int) -> tuple[float, float]:
    """Refine a discrete local maximum at `idx` using 3-point parabolic interpolation."""
    if idx <= 0 or idx >= len(y_arr) - 1:
        return float(t_arr[idx]), float(y_arr[idx])
    ym, y0, yp = float(y_arr[idx - 1]), float(y_arr[idx]), float(y_arr[idx + 1])
    denom = ym - 2.0 * y0 + yp
    if denom >= -1e-15:
        return float(t_arr[idx]), y0
    delta = np.clip(0.5 * (ym - yp) / denom, -0.5, 0.5)
    dt_local = 0.5 * float(t_arr[idx + 1] - t_arr[idx - 1])
    t_peak = float(t_arr[idx]) + float(delta) * dt_local
    y_peak = y0 - 0.25 * (ym - yp) * float(delta)
    return t_peak, float(y_peak)


@dataclass
class PeriodicStats:
    """Periodic limit-cycle statistics for DFG 2D-2 vortex shedding."""

    cd_max: float
    cl_max: float
    strouhal: float
    delta_p: float
    period: float
    frequency: float
    n_periods: int


def extract_periodic_stats(
    t: np.ndarray | list[float],
    cd: np.ndarray | list[float],
    cl: np.ndarray | list[float],
    dp: np.ndarray | list[float],
    D: float = 0.1,
    U_bar: float = 1.0,
    t_start: float | None = None,
) -> PeriodicStats:
    """Extract C_D,max, C_L,max, Strouhal number, and Delta p over periodic shedding cycles."""
    t_arr = np.asarray(t, dtype=np.float64)
    cd_arr = np.asarray(cd, dtype=np.float64)
    cl_arr = np.asarray(cl, dtype=np.float64)
    dp_arr = np.asarray(dp, dtype=np.float64)

    if t_start is not None:
        mask = t_arr >= t_start
        t_arr = t_arr[mask]
        cd_arr = cd_arr[mask]
        cl_arr = cl_arr[mask]
        dp_arr = dp_arr[mask]

    if len(t_arr) < 10:
        raise ValueError("Time series too short to extract periodic shedding statistics.")

    # Upward zero crossings of C_L(t) for shedding period T and Strouhal number
    crossings: list[float] = []
    for i in range(len(cl_arr) - 1):
        if cl_arr[i] <= 0.0 < cl_arr[i + 1]:
            frac = -cl_arr[i] / (cl_arr[i + 1] - cl_arr[i])
            crossings.append(float(t_arr[i] + frac * (t_arr[i + 1] - t_arr[i])))

    if len(crossings) < 2:
        raise ValueError("Fewer than two upward C_L zero-crossings found; shedding not periodic yet.")

    # Use the last full periods (up to 3 periods if available)
    n_periods = min(3, len(crossings) - 1)
    used_crossings = crossings[-(n_periods + 1) :]
    periods = np.diff(used_crossings)
    period = float(np.mean(periods))
    freq = 1.0 / period
    strouhal = D * freq / U_bar

    t_win_start = used_crossings[0]
    t_win_end = used_crossings[-1]
    win_mask = (t_arr >= t_win_start) & (t_arr <= t_win_end)
    t_w = t_arr[win_mask]
    cd_w = cd_arr[win_mask]
    cl_w = cl_arr[win_mask]

    cd_peak_idx = int(np.argmax(cd_w))
    cl_peak_idx = int(np.argmax(cl_w))
    _, cd_max = _parabolic_peak(t_w, cd_w, cd_peak_idx)
    _, cl_max = _parabolic_peak(t_w, cl_w, cl_peak_idx)

    # Find C_L maxima across the full post-transient window to evaluate Delta p at t0 + T/2
    cl_peaks_t: list[float] = []
    for i in range(1, len(cl_arr) - 1):
        if cl_arr[i] > 0.0 and cl_arr[i] >= cl_arr[i - 1] and cl_arr[i] > cl_arr[i + 1]:
            tp, _ = _parabolic_peak(t_arr, cl_arr, i)
            cl_peaks_t.append(tp)

    t_eval: float | None = None
    for tp in reversed(cl_peaks_t):
        candidate = tp + 0.5 * period
        if t_arr[0] <= candidate <= t_arr[-1]:
            t_eval = candidate
            break
    if t_eval is None:
        raise ValueError("Could not find a C_L maximum with t0 + T/2 inside recorded window.")

    delta_p = float(np.interp(t_eval, t_arr, dp_arr))
    return PeriodicStats(
        cd_max=cd_max,
        cl_max=cl_max,
        strouhal=strouhal,
        delta_p=delta_p,
        period=period,
        frequency=freq,
        n_periods=n_periods,
    )


@dataclass
class DFGUnsteadyConfig:
    """Configuration for DFG 2D-2 unsteady flow simulation."""

    level: str = "campaign"
    U_max: float = 1.5
    nu: float = 1e-3
    dt: float = 0.0025
    t_end: float = 8.0
    t_stats_start: float = 5.0
    t_ramp: float = 0.2
    quad_degree: int = 5
    geometry: dict[str, Any] = field(default_factory=lambda: DFGGeometry().to_dict())


@dataclass
class DFGUnsteadyResult:
    """Combined unsteady solver result and extracted DFG 2D-2 periodic QoIs."""

    unsteady: UnsteadyResult
    stats: PeriodicStats | None
    config_hash: str


def solve_dfg_unsteady(
    config: DFGUnsteadyConfig | None = None,
    *,
    checkpoint: CheckpointData | None = None,
    checkpoint_path: str | Path | None = None,
    checkpoint_every: int | None = None,
) -> DFGUnsteadyResult:
    """Run the DFG 2D-2 unsteady benchmark on a specified mesh level."""
    cfg = config or DFGUnsteadyConfig()
    cfg_h = config_hash(cfg)

    geom = DFGGeometry(**cfg.geometry)
    mesh = generate_dfg_mesh(level=cfg.level, geometry=geom)

    H = geom.H
    D = 2.0 * geom.rx
    U_bar = (2.0 / 3.0) * cfg.U_max
    force_scale = 2.0 / (U_bar * U_bar * D)

    inlet_dofs = mesh.boundary_nodes["inlet"]
    walls_dofs = mesh.boundary_nodes["walls"]
    obs_dofs = mesh.boundary_nodes["obstacle"]

    u_dofs = np.unique(np.concatenate([inlet_dofs, walls_dofs, obs_dofs]))
    v_dofs = u_dofs

    inlet_set = set(inlet_dofs.tolist())
    is_inlet_u = np.array([int(d) in inlet_set for d in u_dofs], dtype=bool)

    def u_bc_fn(x: np.ndarray, y: np.ndarray, t: float) -> np.ndarray:
        ramp = np.sin(0.5 * np.pi * min(t / cfg.t_ramp, 1.0)) if cfg.t_ramp > 0.0 else 1.0
        parab = 4.0 * cfg.U_max * y * (H - y) / (H * H)
        return np.where(is_inlet_u, ramp * parab, 0.0)

    def v_bc_fn(x: np.ndarray, y: np.ndarray, t: float) -> np.ndarray:
        return np.zeros_like(x)

    # Start from steady Stokes solution if t_ramp == 0, else zero initial condition
    if checkpoint is None and cfg.t_ramp <= 0.0:
        u0, v0, p0 = solve_stokes(
            mesh,
            nu=cfg.nu,
            fx_func=None,
            fy_func=None,
            u_dofs=u_dofs,
            u_bc=lambda x, y: u_bc_fn(x, y, 0.0),
            v_dofs=v_dofs,
            v_bc=0.0,
            quad_degree=cfg.quad_degree,
        )
    else:
        u0 = v0 = p0 = None

    probes = np.array([[geom.cx - geom.rx, geom.cy], [geom.cx + geom.rx, geom.cy]], dtype=np.float64)
    res = solve_unsteady_ns(
        mesh=mesh,
        nu=cfg.nu,
        dt=cfg.dt,
        t_end=cfg.t_end,
        u_dofs=u_dofs,
        u_bc=u_bc_fn,
        v_dofs=v_dofs,
        v_bc=v_bc_fn,
        u0=u0,
        v0=v0,
        p0=p0,
        max_vel_limit=100.0 * cfg.U_max,
        quad_degree=cfg.quad_degree,
        checkpoint=checkpoint,
        checkpoint_path=checkpoint_path,
        checkpoint_every=checkpoint_every,
        obs_dofs=obs_dofs,
        force_scale=force_scale,
        probe_points=probes,
        cfg_hash=cfg_h,
    )

    stats: PeriodicStats | None = None
    if res.status == RunStatus.OK and len(res.history.get("t", [])) >= 10:
        try:
            stats = extract_periodic_stats(
                res.history["t"],
                res.history["cd"],
                res.history["cl"],
                res.history["dp"],
                D=D,
                U_bar=U_bar,
                t_start=cfg.t_stats_start,
            )
        except ValueError:
            stats = None

    return DFGUnsteadyResult(unsteady=res, stats=stats, config_hash=cfg_h)
