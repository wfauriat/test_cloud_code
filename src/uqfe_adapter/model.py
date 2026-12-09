"""Thin picklable adapter exposing ufe steady/unsteady models to uqkit."""

from __future__ import annotations

import time
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any

import numpy as np
from scipy import sparse

from ufe.assembly import assemble_mass_p2
from ufe.geometry import DFGGeometry, ObstacleGeometry
from ufe.mesh import generate_dfg_mesh
from ufe.parametric import ParametricCase, build_validated_mesh
from ufe.periodic_stats import DEFAULT_CFL_SAFETY, run_periodic_case
from ufe.steady import SteadyConfig, solve_steady_ns
from uqkit.dataset import EvalResult, RunStatus, compute_config_hash


def _map_status(status_str: str) -> RunStatus:
    """Map ufe string status to ``uqkit.dataset.RunStatus``."""
    try:
        return RunStatus(status_str)
    except ValueError:
        return RunStatus.FAILED


def get_fe_mass_matrix(
    level: str = "campaign",
    geometry: DFGGeometry | ObstacleGeometry | dict[str, Any] | None = None,
    *,
    block_uv: bool = False,
    quad_degree: int = 5,
) -> sparse.csr_matrix:
    """Assemble the FE P2 velocity mass matrix ``M`` (or ``diag(M, M)``) for WeightedPOD.

    Parameters
    ----------
    level:
        DFG mesh level (``"coarse"``, ``"campaign"``, ``"fine"``, ``"verify"``).
    geometry:
        Optional geometry override; defaults to nominal DFG domain.
    block_uv:
        If True, return block-diagonal ``diag(M, M)`` of shape ``(2*n_p2, 2*n_p2)``
        for concatenated ``[u, v]`` velocity fields.
    quad_degree:
        Quadrature degree for mass matrix assembly.
    """
    mesh = generate_dfg_mesh(level=level, geometry=geometry)
    mass = assemble_mass_p2(mesh, quad_degree=quad_degree)
    if block_uv:
        return sparse.block_diag([mass, mass], format="csr")
    return mass


def get_fe_uv_mass_matrix(
    level: str = "campaign",
    geometry: DFGGeometry | ObstacleGeometry | dict[str, Any] | None = None,
    *,
    quad_degree: int = 5,
) -> sparse.csr_matrix:
    """Return block-diagonal ``diag(M, M)`` velocity mass matrix for ``[u, v]`` fields."""
    return get_fe_mass_matrix(
        level=level,
        geometry=geometry,
        block_uv=True,
        quad_degree=quad_degree,
    )


@dataclass
class SteadyCylinderModel:
    """Picklable callable wrapping ``ufe.steady.solve_steady_ns`` for ``uqkit.StudyRunner``."""

    level: str = "campaign"
    picard_iters: int = 3
    newton_max_iters: int = 15
    tol: float = 1e-10
    continuation_steps: int | Sequence[float] | None = None
    quad_degree: int = 6
    include_fields: bool = True
    fixed_params: dict[str, float] = field(default_factory=dict)

    def __call__(self, params: dict[str, float]) -> EvalResult:
        t0 = time.perf_counter()
        params_clean = {str(k): float(v) for k, v in params.items()}
        cfg_h = compute_config_hash(params_clean)

        merged = dict(self.fixed_params)
        merged.update(params_clean)
        case = ParametricCase.from_dict(merged)

        mres = build_validated_mesh(case, level=self.level, quad_degree=self.quad_degree)
        if not mres.ok or mres.mesh is None or mres.geometry is None:
            return EvalResult(
                params=params_clean,
                config_hash=cfg_h,
                status=RunStatus.MESH_ERROR,
                runtime_s=time.perf_counter() - t0,
                metadata={"level": self.level, "topology_hash": mres.topology_hash},
                error_message=mres.error_message,
            )

        cfg = SteadyConfig(
            nu=case.nu,
            u_max=case.U_max,
            inflow_asymmetry=case.inflow_asymmetry,
            picard_iters=self.picard_iters,
            newton_max_iters=self.newton_max_iters,
            tol=self.tol,
            continuation_steps=self.continuation_steps,
            quad_degree=self.quad_degree,
        )
        res = solve_steady_ns(
            mres.mesh,
            config=cfg,
            geometry=mres.geometry,
            extract_qois=True,
        )
        status = _map_status(res.status)

        scalars: dict[str, float] = {}
        fields: dict[str, np.ndarray] = {}
        err_msg = ""

        if status == RunStatus.OK:
            scalars = dict(res.qois)
            scalars["residual_norm"] = float(res.residual_norm)
            scalars["iterations"] = float(res.iterations)
            if self.include_fields:
                fields = {
                    "u": res.u,
                    "v": res.v,
                    "p": res.p,
                    "speed": np.hypot(res.u, res.v),
                    "uv": np.concatenate([res.u, res.v]),
                }
        else:
            err_msg = f"Steady solver ended with status={res.status}, residual={res.residual_norm:.3e}"

        return EvalResult(
            params=params_clean,
            config_hash=cfg_h,
            status=status,
            scalars=scalars,
            fields=fields,
            runtime_s=time.perf_counter() - t0,
            metadata={
                "level": self.level,
                "topology_hash": mres.topology_hash,
                "min_det_j": mres.min_det_j,
            },
            error_message=err_msg,
        )


@dataclass
class UnsteadyCylinderModel:
    """Picklable callable wrapping ``ufe.periodic_stats.run_periodic_case`` for ``uqkit``."""

    level: str = "coarse"
    dt: float | None = None
    t_end: float = 8.0
    t_stats_start: float = 5.0
    t_ramp: float = 0.2
    snapshot_stride: int | None = None
    quad_degree: int = 5
    cl_rms_threshold: float = 1e-3
    cfl_safety: float = DEFAULT_CFL_SAFETY
    include_fields: bool = True
    fixed_params: dict[str, float] = field(default_factory=dict)

    def __call__(self, params: dict[str, float]) -> EvalResult:
        t0 = time.perf_counter()
        params_clean = {str(k): float(v) for k, v in params.items()}
        cfg_h = compute_config_hash(params_clean)

        merged = dict(self.fixed_params)
        merged.update(params_clean)
        case = ParametricCase.from_dict(merged)

        res = run_periodic_case(
            case,
            level=self.level,
            dt=self.dt,
            t_end=self.t_end,
            t_stats_start=self.t_stats_start,
            t_ramp=self.t_ramp,
            snapshot_stride=self.snapshot_stride,
            quad_degree=self.quad_degree,
            cl_rms_threshold=self.cl_rms_threshold,
            cfl_safety=self.cfl_safety,
        )
        status = _map_status(res.status)

        scalars: dict[str, float] = {}
        fields: dict[str, np.ndarray] = {}
        if status == RunStatus.OK and res.outputs is not None:
            scalars = res.outputs.scalars_dict()
            if self.include_fields:
                fields = res.outputs.fields_dict()

        return EvalResult(
            params=params_clean,
            config_hash=cfg_h,
            status=status,
            scalars=scalars,
            fields=fields,
            runtime_s=time.perf_counter() - t0,
            metadata={
                "level": self.level,
                "topology_hash": res.topology_hash,
                "dt": res.dt,
            },
            error_message=res.error_message,
        )
