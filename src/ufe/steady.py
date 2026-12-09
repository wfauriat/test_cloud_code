"""Steady incompressible Navier-Stokes solver (Stokes -> Picard -> Newton-Raphson)."""

from __future__ import annotations

import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve

from ufe.assembly import (
    FEContext,
    assemble_convection,
    assemble_convection_jacobian,
    assemble_divergence,
    assemble_stiffness_p2,
    assemble_vector_rhs,
)
from ufe.bc import add_pressure_mean_constraint, apply_dirichlet_stokes, shift_pressure_zero_mean
from ufe.elements import MeshLike
from ufe.geometry import DFGGeometry
from ufe.qoi import extract_dfg_qois

STATUS_OK = "OK"
STATUS_NON_CONVERGED = "NON_CONVERGED"
STATUS_DIVERGED = "DIVERGED"
STATUS_MESH_ERROR = "MESH_ERROR"


@dataclass
class SteadyConfig:
    """Configuration for the steady incompressible Navier-Stokes solver."""

    nu: float = 1e-3
    u_max: float = 0.3
    inflow_asymmetry: float = 0.0
    picard_iters: int = 3
    newton_max_iters: int = 15
    tol: float = 1e-10
    continuation_steps: int | Sequence[float] | None = None
    quad_degree: int = 6


@dataclass
class SteadyResult:
    """Result container returned by ``solve_steady_ns``."""

    u: np.ndarray
    v: np.ndarray
    p: np.ndarray
    status: str
    iterations: int
    residual_norm: float
    runtime_s: float
    qois: dict[str, float]
    residual_history: list[float] = field(default_factory=list)


def parabolic_inflow(
    y: np.ndarray,
    u_max: float,
    height: float = 0.41,
    asymmetry: float = 0.0,
) -> np.ndarray:
    """Parabolic channel inflow profile with optional mean-preserving asymmetry.

    u(0, y) = 4 * u_max * y * (H - y) / H^2 * (1 + asymmetry * (2*y/H - 1)).
    """
    y_arr = np.asarray(y, dtype=np.float64)
    base = 4.0 * u_max * y_arr * (height - y_arr) / (height * height)
    if asymmetry == 0.0:
        return base
    return base * (1.0 + asymmetry * (2.0 * y_arr / height - 1.0))


def _resolve_dfg_geometry(mesh: MeshLike, geometry: DFGGeometry | None) -> DFGGeometry:
    if geometry is not None:
        return geometry
    meta = getattr(mesh, "metadata", None)
    if isinstance(meta, dict) and isinstance(meta.get("geometry"), dict):
        gdict = meta["geometry"]
        if {"L", "H", "cx", "cy", "rx", "ry"}.issubset(gdict.keys()):
            return DFGGeometry(
                L=float(gdict["L"]),
                H=float(gdict["H"]),
                cx=float(gdict["cx"]),
                cy=float(gdict["cy"]),
                rx=float(gdict["rx"]),
                ry=float(gdict["ry"]),
                angle=float(gdict.get("angle", 0.0)),
            )
    return DFGGeometry()


def _collect_dfg_dirichlet_bcs(
    mesh: MeshLike,
    u_max: float,
    height: float,
    asymmetry: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Build (u_dofs, u_vals, v_dofs, v_vals) for the DFG channel-with-obstacle."""
    u_dof_parts: list[np.ndarray] = []
    u_val_parts: list[np.ndarray] = []
    v_dof_parts: list[np.ndarray] = []
    v_val_parts: list[np.ndarray] = []

    for tag in ("walls", "bottom", "top", "obstacle"):
        if tag in mesh.boundary_nodes:
            dofs = mesh.boundary_nodes[tag]
            if dofs.size > 0:
                u_dof_parts.append(dofs)
                u_val_parts.append(np.zeros(dofs.size, dtype=np.float64))
                v_dof_parts.append(dofs)
                v_val_parts.append(np.zeros(dofs.size, dtype=np.float64))

    if "inlet" in mesh.boundary_nodes:
        inlet_dofs = mesh.boundary_nodes["inlet"]
        if inlet_dofs.size > 0:
            y_in = mesh.nodes[inlet_dofs, 1]
            u_in = parabolic_inflow(y_in, u_max=u_max, height=height, asymmetry=asymmetry)
            u_dof_parts.append(inlet_dofs)
            u_val_parts.append(u_in)
            v_dof_parts.append(inlet_dofs)
            v_val_parts.append(np.zeros(inlet_dofs.size, dtype=np.float64))

    if not u_dof_parts:
        raise ValueError("Mesh has no Dirichlet boundary nodes for DFG problem.")

    return (
        np.concatenate(u_dof_parts),
        np.concatenate(u_val_parts),
        np.concatenate(v_dof_parts),
        np.concatenate(v_val_parts),
    )


def _solve_linear_step(
    A: sparse.csr_matrix,
    b: np.ndarray,
    mesh: MeshLike,
    mean_zero_pressure: bool,
    p_pin_dof: int | None,
    quad_degree: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes
    if mean_zero_pressure and p_pin_dof is None:
        A_aug, b_aug = add_pressure_mean_constraint(
            A, b, mesh, target_mean=0.0, quad_degree=quad_degree
        )
        sol = spsolve(A_aug, b_aug)
        return sol[:n_p2], sol[n_p2 : 2 * n_p2], sol[2 * n_p2 : 2 * n_p2 + n_p1]
    sol = spsolve(A, b)
    u = sol[:n_p2]
    v = sol[n_p2 : 2 * n_p2]
    p = sol[2 * n_p2 :]
    if mean_zero_pressure:
        p = shift_pressure_zero_mean(p, mesh, quad_degree=quad_degree)
    return u, v, p


def _solve_stage(
    mesh: MeshLike,
    fe: FEContext,
    K: sparse.csr_matrix,
    Bx: sparse.csr_matrix,
    By: sparse.csr_matrix,
    Fx: np.ndarray,
    Fy: np.ndarray,
    nu: float,
    u_dofs: np.ndarray,
    u_vals: np.ndarray,
    v_dofs: np.ndarray,
    v_vals: np.ndarray,
    p_pin_dof: int | None,
    p_pin_val: float,
    mean_zero_pressure: bool,
    picard_iters: int,
    newton_max_iters: int,
    tol: float,
    quad_degree: int,
    u_init: np.ndarray | None = None,
    v_init: np.ndarray | None = None,
    p_init: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, str, int, float, list[float]]:
    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes
    nu_K = nu * K
    b_full = np.concatenate([Fx, Fy, np.zeros(n_p1, dtype=np.float64)])

    # Free-DOF mask for residual norm evaluation
    free_mask = np.ones(2 * n_p2 + n_p1, dtype=bool)
    free_mask[u_dofs] = False
    free_mask[n_p2 + v_dofs] = False
    if p_pin_dof is not None:
        free_mask[2 * n_p2 + int(p_pin_dof)] = False

    if u_init is None or v_init is None or p_init is None:
        # 1. Stokes initial guess
        A_stokes = sparse.bmat(
            [[nu_K, None, Bx.T], [None, nu_K, By.T], [Bx, By, None]],
            format="csr",
        )
        A_bc, b_bc = apply_dirichlet_stokes(
            A_stokes,
            b_full,
            n_p2=n_p2,
            u_dofs=u_dofs,
            u_values=u_vals,
            v_dofs=v_dofs,
            v_values=v_vals,
            p_pin_dof=p_pin_dof,
            p_pin_val=p_pin_val,
            symmetric=True,
        )
        u, v, p = _solve_linear_step(
            A_bc, b_bc, mesh, mean_zero_pressure, p_pin_dof, quad_degree
        )
    else:
        u = u_init.copy()
        v = v_init.copy()
        p = p_init.copy()
        u[u_dofs] = u_vals
        v[v_dofs] = v_vals
        if p_pin_dof is not None:
            p[int(p_pin_dof)] = p_pin_val

    if not (np.all(np.isfinite(u)) and np.all(np.isfinite(v)) and np.all(np.isfinite(p))):
        return u, v, p, STATUS_DIVERGED, 0, float("nan"), []

    # 2. Picard iterations
    for _ in range(max(0, picard_iters)):
        N = assemble_convection(mesh, u, v, quad_degree=quad_degree, ctx=fe)
        A_mom = nu_K + N
        A_picard = sparse.bmat(
            [[A_mom, None, Bx.T], [None, A_mom, By.T], [Bx, By, None]],
            format="csr",
        )
        A_bc, b_bc = apply_dirichlet_stokes(
            A_picard,
            b_full,
            n_p2=n_p2,
            u_dofs=u_dofs,
            u_values=u_vals,
            v_dofs=v_dofs,
            v_values=v_vals,
            p_pin_dof=p_pin_dof,
            p_pin_val=p_pin_val,
            symmetric=False,
        )
        u, v, p = _solve_linear_step(
            A_bc, b_bc, mesh, mean_zero_pressure, p_pin_dof, quad_degree
        )
        if not (np.all(np.isfinite(u)) and np.all(np.isfinite(v)) and np.all(np.isfinite(p))):
            return u, v, p, STATUS_DIVERGED, 0, float("nan"), []

    # 3. Newton-Raphson iterations
    residual_history: list[float] = []
    res_norm = float("inf")
    iters_done = 0

    for _it in range(newton_max_iters):
        N = assemble_convection(mesh, u, v, quad_degree=quad_degree, ctx=fe)
        A_mom = nu_K + N
        r_u = A_mom @ u + Bx.T @ p - Fx
        r_v = A_mom @ v + By.T @ p - Fy
        r_p = Bx @ u + By @ v
        r_full = np.concatenate([r_u, r_v, r_p])
        res_norm = float(np.linalg.norm(r_full[free_mask]))
        residual_history.append(res_norm)

        if not np.isfinite(res_norm):
            return u, v, p, STATUS_DIVERGED, iters_done, res_norm, residual_history
        if res_norm <= tol:
            return u, v, p, STATUS_OK, iters_done, res_norm, residual_history
        if res_norm > 1e12:
            return u, v, p, STATUS_DIVERGED, iters_done, res_norm, residual_history

        c_uu, c_uv, c_vu, c_vv = assemble_convection_jacobian(
            mesh, u, v, quad_degree=quad_degree, ctx=fe
        )
        J = sparse.bmat(
            [
                [nu_K + c_uu, c_uv, Bx.T],
                [c_vu, nu_K + c_vv, By.T],
                [Bx, By, None],
            ],
            format="csr",
        )
        J_bc, rhs_bc = apply_dirichlet_stokes(
            J,
            -r_full,
            n_p2=n_p2,
            u_dofs=u_dofs,
            u_values=0.0,
            v_dofs=v_dofs,
            v_values=0.0,
            p_pin_dof=p_pin_dof,
            p_pin_val=0.0,
            symmetric=False,
        )
        du, dv, dp = _solve_linear_step(
            J_bc, rhs_bc, mesh, mean_zero_pressure, p_pin_dof, quad_degree
        )
        if not (np.all(np.isfinite(du)) and np.all(np.isfinite(dv)) and np.all(np.isfinite(dp))):
            return u, v, p, STATUS_DIVERGED, iters_done + 1, float("nan"), residual_history

        u = u + du
        v = v + dv
        p = p + dp
        iters_done += 1

    # Final residual check after last Newton update
    N = assemble_convection(mesh, u, v, quad_degree=quad_degree, ctx=fe)
    A_mom = nu_K + N
    r_u = A_mom @ u + Bx.T @ p - Fx
    r_v = A_mom @ v + By.T @ p - Fy
    r_p = Bx @ u + By @ v
    r_full = np.concatenate([r_u, r_v, r_p])
    res_norm = float(np.linalg.norm(r_full[free_mask]))
    residual_history.append(res_norm)

    if not np.isfinite(res_norm):
        status = STATUS_DIVERGED
    elif res_norm <= tol:
        status = STATUS_OK
    else:
        status = STATUS_NON_CONVERGED

    return u, v, p, status, iters_done, res_norm, residual_history


def solve_steady_ns(
    mesh: MeshLike,
    config: SteadyConfig | None = None,
    geometry: DFGGeometry | None = None,
    fx_func: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
    fy_func: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
    u_dofs: np.ndarray | None = None,
    u_bc: np.ndarray | float | Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
    v_dofs: np.ndarray | None = None,
    v_bc: np.ndarray | float | Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None,
    p_pin_dof: int | None = None,
    p_pin_val: float = 0.0,
    mean_zero_pressure: bool = False,
    extract_qois: bool = True,
) -> SteadyResult:
    """Solve the steady 2D incompressible Navier-Stokes equations on ``mesh``.

    By default (when ``u_dofs`` / ``v_dofs`` are None), configures the DFG
    channel-with-obstacle boundary conditions and extracts DFG QoIs.
    """
    t0 = time.perf_counter()
    cfg = config if config is not None else SteadyConfig()
    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes

    try:
        fe = FEContext.from_mesh(mesh, quad_degree=cfg.quad_degree)
    except ValueError:
        return SteadyResult(
            u=np.full(n_p2, np.nan),
            v=np.full(n_p2, np.nan),
            p=np.full(n_p1, np.nan),
            status=STATUS_MESH_ERROR,
            iterations=0,
            residual_norm=float("nan"),
            runtime_s=time.perf_counter() - t0,
            qois={},
        )

    K = assemble_stiffness_p2(mesh, quad_degree=cfg.quad_degree, ctx=fe)
    Bx, By = assemble_divergence(mesh, quad_degree=cfg.quad_degree, ctx=fe)
    Fx, Fy = assemble_vector_rhs(mesh, fx_func, fy_func, quad_degree=cfg.quad_degree, ctx=fe)

    is_dfg_mode = u_dofs is None and v_dofs is None
    geom = _resolve_dfg_geometry(mesh, geometry) if is_dfg_mode else geometry

    if is_dfg_mode:
        assert geom is not None
        d_u_dofs, d_u_vals, d_v_dofs, d_v_vals = _collect_dfg_dirichlet_bcs(
            mesh, u_max=cfg.u_max, height=geom.H, asymmetry=cfg.inflow_asymmetry
        )
    else:
        from ufe.bc import _resolve_values

        d_u_dofs = np.asarray(u_dofs if u_dofs is not None else [], dtype=np.int64).ravel()
        d_v_dofs = np.asarray(v_dofs if v_dofs is not None else [], dtype=np.int64).ravel()
        d_u_vals = (
            _resolve_values(d_u_dofs, 0.0 if u_bc is None else u_bc, nodes=mesh.nodes)
            if d_u_dofs.size > 0
            else np.empty(0, dtype=np.float64)
        )
        d_v_vals = (
            _resolve_values(d_v_dofs, 0.0 if v_bc is None else v_bc, nodes=mesh.nodes)
            if d_v_dofs.size > 0
            else np.empty(0, dtype=np.float64)
        )

    # Determine continuation schedule in Re (via scaling nu_stage = nu / scale)
    if cfg.continuation_steps is None:
        scales = [1.0]
    elif isinstance(cfg.continuation_steps, int):
        n_steps = max(1, cfg.continuation_steps)
        scales = list(np.linspace(1.0 / n_steps, 1.0, n_steps))
    else:
        scales = [float(s) for s in cfg.continuation_steps]
        if not scales or scales[-1] != 1.0:
            scales.append(1.0)

    u_curr: np.ndarray | None = None
    v_curr: np.ndarray | None = None
    p_curr: np.ndarray | None = None
    total_iters = 0
    all_hist: list[float] = []
    status = STATUS_OK
    res_norm = 0.0

    for idx, scale in enumerate(scales):
        is_last = idx == len(scales) - 1
        nu_stage = cfg.nu / max(scale, 1e-12)
        stage_tol = cfg.tol if is_last else max(cfg.tol, 1e-6)
        stage_picard = cfg.picard_iters if idx == 0 else 1

        u_curr, v_curr, p_curr, status, iters, res_norm, hist = _solve_stage(
            mesh=mesh,
            fe=fe,
            K=K,
            Bx=Bx,
            By=By,
            Fx=Fx,
            Fy=Fy,
            nu=nu_stage,
            u_dofs=d_u_dofs,
            u_vals=d_u_vals,
            v_dofs=d_v_dofs,
            v_vals=d_v_vals,
            p_pin_dof=p_pin_dof,
            p_pin_val=p_pin_val,
            mean_zero_pressure=mean_zero_pressure,
            picard_iters=stage_picard,
            newton_max_iters=cfg.newton_max_iters,
            tol=stage_tol,
            quad_degree=cfg.quad_degree,
            u_init=u_curr,
            v_init=v_curr,
            p_init=p_curr,
        )
        total_iters += iters
        all_hist.extend(hist)
        if status != STATUS_OK:
            break

    assert u_curr is not None and v_curr is not None and p_curr is not None

    if not (
        np.all(np.isfinite(u_curr))
        and np.all(np.isfinite(v_curr))
        and np.all(np.isfinite(p_curr))
        and np.isfinite(res_norm)
    ):
        status = STATUS_DIVERGED

    qois: dict[str, float] = {}
    if status == STATUS_OK and extract_qois and "obstacle" in mesh.boundary_nodes:
        qois = extract_dfg_qois(
            mesh=mesh,
            u=u_curr,
            v=v_curr,
            p=p_curr,
            nu=cfg.nu,
            u_max=cfg.u_max,
            geometry=geom,
            quad_degree=cfg.quad_degree,
            ctx=fe,
            K=K,
            Bx=Bx,
            By=By,
        )

    runtime_s = time.perf_counter() - t0
    return SteadyResult(
        u=u_curr,
        v=v_curr,
        p=p_curr,
        status=status,
        iterations=total_iters,
        residual_norm=res_norm,
        runtime_s=runtime_s,
        qois=qois,
        residual_history=all_hist,
    )
