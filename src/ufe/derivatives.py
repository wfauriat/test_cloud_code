"""Exact implicit parametric derivatives for steady Navier-Stokes and DFG QoIs."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy import sparse
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import splu

from ufe.assembly import (
    FEContext,
    assemble_convection,
    assemble_convection_jacobian,
    assemble_divergence,
    assemble_stiffness_p2,
)
from ufe.bc import add_pressure_mean_constraint, apply_dirichlet_stokes, shift_pressure_zero_mean
from ufe.elements import MeshLike
from ufe.geometry import DFGGeometry
from ufe.qoi import compute_force_coefficients, compute_obstacle_forces, eval_pressure_at
from ufe.steady import _collect_dfg_dirichlet_bcs, _resolve_dfg_geometry, parabolic_inflow


@dataclass
class DerivativeResult:
    """Exact implicit state and QoI sensitivities with respect to ``nu`` and ``u_max``."""

    du_dnu: np.ndarray
    dv_dnu: np.ndarray
    dp_dnu: np.ndarray
    du_dumax: np.ndarray
    dv_dumax: np.ndarray
    dp_dumax: np.ndarray
    dF_D_dnu: float
    dF_L_dnu: float
    dF_D_dumax: float
    dF_L_dumax: float
    dC_D_dnu: float
    dC_L_dnu: float
    dDelta_p_dnu: float
    dC_D_dumax: float
    dC_L_dumax: float
    dDelta_p_dumax: float
    qoi_derivs: dict[str, dict[str, float]]


def compute_parametric_derivatives(
    mesh: MeshLike,
    u: np.ndarray,
    v: np.ndarray,
    p: np.ndarray,
    nu: float,
    u_max: float,
    inflow_asymmetry: float = 0.0,
    geometry: DFGGeometry | None = None,
    p_pin_dof: int | None = None,
    mean_zero_pressure: bool = False,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
    K: csr_matrix | None = None,
    Bx: csr_matrix | None = None,
    By: csr_matrix | None = None,
) -> DerivativeResult:
    """Compute exact implicit state and QoI derivatives wrt ``nu`` and ``u_max``.

    Solves ``J(u, v) * dz/dmu = -dR/dmu`` for ``mu in {nu, u_max}`` using a single
    sparse LU factorization of the steady Newton Jacobian ``J``.
    """
    fe = (
        ctx
        if (ctx is not None and ctx.quad_degree >= quad_degree)
        else FEContext.from_mesh(mesh, quad_degree=quad_degree)
    )
    if K is None:
        K = assemble_stiffness_p2(mesh, quad_degree=quad_degree, ctx=fe)
    if Bx is None or By is None:
        Bx, By = assemble_divergence(mesh, quad_degree=quad_degree, ctx=fe)

    geom = _resolve_dfg_geometry(mesh, geometry)
    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes

    u_dofs, _, v_dofs, _ = _collect_dfg_dirichlet_bcs(
        mesh, u_max=u_max, height=geom.H, asymmetry=inflow_asymmetry
    )

    c_uu, c_uv, c_vu, c_vv = assemble_convection_jacobian(
        mesh, u, v, quad_degree=quad_degree, ctx=fe
    )
    nu_K = nu * K
    J = sparse.bmat(
        [
            [nu_K + c_uu, c_uv, Bx.T],
            [c_vu, nu_K + c_vv, By.T],
            [Bx, By, None],
        ],
        format="csr",
    )

    # 1. RHS for mu = nu: -dR/dnu = [-K u, -K v, 0], zero on Dirichlet DOFs
    rhs_nu_raw = np.concatenate([-(K @ u), -(K @ v), np.zeros(n_p1, dtype=np.float64)])
    J_bc, rhs_nu = apply_dirichlet_stokes(
        J,
        rhs_nu_raw,
        n_p2=n_p2,
        u_dofs=u_dofs,
        u_values=0.0,
        v_dofs=v_dofs,
        v_values=0.0,
        p_pin_dof=p_pin_dof,
        p_pin_val=0.0,
        symmetric=False,
    )

    # 2. RHS for mu = u_max: -dR/du_max = 0 in interior, du_inlet/du_max on inlet u-DOFs
    du_dofs_parts: list[np.ndarray] = []
    du_vals_parts: list[np.ndarray] = []
    for tag in ("walls", "bottom", "top", "obstacle"):
        if tag in mesh.boundary_nodes and mesh.boundary_nodes[tag].size > 0:
            dofs = mesh.boundary_nodes[tag]
            du_dofs_parts.append(dofs)
            du_vals_parts.append(np.zeros(dofs.size, dtype=np.float64))
    if "inlet" in mesh.boundary_nodes and mesh.boundary_nodes["inlet"].size > 0:
        inlet_dofs = mesh.boundary_nodes["inlet"]
        y_in = mesh.nodes[inlet_dofs, 1]
        du_in = parabolic_inflow(y_in, u_max=1.0, height=geom.H, asymmetry=inflow_asymmetry)
        du_dofs_parts.append(inlet_dofs)
        du_vals_parts.append(du_in)

    du_u_dofs = np.concatenate(du_dofs_parts)
    du_u_vals = np.concatenate(du_vals_parts)
    _, rhs_umax = apply_dirichlet_stokes(
        J,
        np.zeros(2 * n_p2 + n_p1, dtype=np.float64),
        n_p2=n_p2,
        u_dofs=du_u_dofs,
        u_values=du_u_vals,
        v_dofs=v_dofs,
        v_values=0.0,
        p_pin_dof=p_pin_dof,
        p_pin_val=0.0,
        symmetric=False,
    )

    # Single LU factorization for both sensitivities
    if mean_zero_pressure and p_pin_dof is None:
        J_solve, rhs_nu_solve = add_pressure_mean_constraint(
            J_bc, rhs_nu, mesh, target_mean=0.0, quad_degree=quad_degree
        )
        _, rhs_umax_solve = add_pressure_mean_constraint(
            J_bc, rhs_umax, mesh, target_mean=0.0, quad_degree=quad_degree
        )
        lu = splu(J_solve.tocsc())
        sol_nu = lu.solve(rhs_nu_solve)
        sol_umax = lu.solve(rhs_umax_solve)
        du_dnu = sol_nu[:n_p2]
        dv_dnu = sol_nu[n_p2 : 2 * n_p2]
        dp_dnu = sol_nu[2 * n_p2 : 2 * n_p2 + n_p1]
        du_dumax = sol_umax[:n_p2]
        dv_dumax = sol_umax[n_p2 : 2 * n_p2]
        dp_dumax = sol_umax[2 * n_p2 : 2 * n_p2 + n_p1]
    else:
        lu = splu(J_bc.tocsc())
        sol_nu = lu.solve(rhs_nu)
        sol_umax = lu.solve(rhs_umax)
        du_dnu = sol_nu[:n_p2]
        dv_dnu = sol_nu[n_p2 : 2 * n_p2]
        dp_dnu = sol_nu[2 * n_p2 :]
        du_dumax = sol_umax[:n_p2]
        dv_dumax = sol_umax[n_p2 : 2 * n_p2]
        dp_dumax = sol_umax[2 * n_p2 :]
        if mean_zero_pressure:
            dp_dnu = shift_pressure_zero_mean(dp_dnu, mesh, quad_degree=quad_degree)
            dp_dumax = shift_pressure_zero_mean(dp_dumax, mesh, quad_degree=quad_degree)

    # Unconstrained momentum residual derivatives on obstacle nodes
    obs_nodes = mesh.boundary_nodes["obstacle"]
    J_uu = nu_K + c_uu
    J_vv = nu_K + c_vv

    drx_dnu = K @ u + J_uu @ du_dnu + c_uv @ dv_dnu + Bx.T @ dp_dnu
    dry_dnu = K @ v + c_vu @ du_dnu + J_vv @ dv_dnu + By.T @ dp_dnu
    dF_D_dnu = -float(np.sum(drx_dnu[obs_nodes]))
    dF_L_dnu = -float(np.sum(dry_dnu[obs_nodes]))

    drx_dumax = J_uu @ du_dumax + c_uv @ dv_dumax + Bx.T @ dp_dumax
    dry_dumax = c_vu @ du_dumax + J_vv @ dv_dumax + By.T @ dp_dumax
    dF_D_dumax = -float(np.sum(drx_dumax[obs_nodes]))
    dF_L_dumax = -float(np.sum(dry_dumax[obs_nodes]))

    # Force coefficients & chain rule on 1 / u_mean^2
    u_mean = (2.0 / 3.0) * u_max
    hx, hy = geom.obstacle.bounding_half_extents()
    diameter = 2.0 * hy
    denom = 0.5 * (u_mean ** 2) * diameter

    N = assemble_convection(mesh, u, v, quad_degree=quad_degree, ctx=fe)
    r_x0 = (nu_K + N) @ u + Bx.T @ p
    r_y0 = (nu_K + N) @ v + By.T @ p
    f_d0 = -float(np.sum(r_x0[obs_nodes]))
    f_l0 = -float(np.sum(r_y0[obs_nodes]))
    c_d0, c_l0 = compute_force_coefficients(f_d0, f_l0, u_mean=u_mean, diameter=diameter)
    _ = compute_obstacle_forces  # keep import used if needed

    dC_D_dnu = dF_D_dnu / denom
    dC_L_dnu = dF_L_dnu / denom
    dC_D_dumax = dF_D_dumax / denom - (2.0 / u_max) * c_d0
    dC_L_dumax = dF_L_dumax / denom - (2.0 / u_max) * c_l0

    # Pressure drop sensitivity: Delta_p = p_front - p_rear
    p_front_xy = (geom.cx - hx, geom.cy)
    p_rear_xy = (geom.cx + hx, geom.cy)
    dDelta_p_dnu = eval_pressure_at(mesh, dp_dnu, p_front_xy) - eval_pressure_at(
        mesh, dp_dnu, p_rear_xy
    )
    dDelta_p_dumax = eval_pressure_at(mesh, dp_dumax, p_front_xy) - eval_pressure_at(
        mesh, dp_dumax, p_rear_xy
    )

    qoi_derivs = {
        "nu": {
            "F_D": dF_D_dnu,
            "F_L": dF_L_dnu,
            "C_D": dC_D_dnu,
            "C_L": dC_L_dnu,
            "Delta_p": dDelta_p_dnu,
        },
        "u_max": {
            "F_D": dF_D_dumax,
            "F_L": dF_L_dumax,
            "C_D": dC_D_dumax,
            "C_L": dC_L_dumax,
            "Delta_p": dDelta_p_dumax,
        },
    }

    return DerivativeResult(
        du_dnu=du_dnu,
        dv_dnu=dv_dnu,
        dp_dnu=dp_dnu,
        du_dumax=du_dumax,
        dv_dumax=dv_dumax,
        dp_dumax=dp_dumax,
        dF_D_dnu=dF_D_dnu,
        dF_L_dnu=dF_L_dnu,
        dF_D_dumax=dF_D_dumax,
        dF_L_dumax=dF_L_dumax,
        dC_D_dnu=dC_D_dnu,
        dC_L_dnu=dC_L_dnu,
        dDelta_p_dnu=dDelta_p_dnu,
        dC_D_dumax=dC_D_dumax,
        dC_L_dumax=dC_L_dumax,
        dDelta_p_dumax=dDelta_p_dumax,
        qoi_derivs=qoi_derivs,
    )
