"""Linear stability analysis and Hopf bifurcation (critical Reynolds) for steady NS."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
from scipy import sparse
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, eigs, splu

from ufe.assembly import (
    FEContext,
    assemble_convection_jacobian,
    assemble_divergence,
    assemble_mass_p2,
    assemble_stiffness_p2,
)
from ufe.bc import apply_dirichlet_stokes
from ufe.elements import MeshLike
from ufe.geometry import DFGGeometry
from ufe.steady import (
    STATUS_OK,
    _collect_dfg_dirichlet_bcs,
    _resolve_dfg_geometry,
    _solve_stage,
)


@dataclass
class StabilityResult:
    """Result of linear stability eigenvalue analysis around a steady base flow."""

    eigenvalues: np.ndarray
    eigenvectors: np.ndarray
    leading_eigenvalue: complex
    growth_rate: float
    frequency_rad: float
    strouhal: float
    is_stable: bool


@dataclass
class CriticalReynoldsResult:
    """Result of critical Reynolds number (Hopf onset) root-finding."""

    re_critical: float
    nu_critical: float
    st_critical: float
    omega_critical: float
    growth_rate: float
    leading_eigenvalue: complex
    evaluations: int
    base_flow: tuple[np.ndarray, np.ndarray, np.ndarray]


def assemble_linearized_operators(
    mesh: MeshLike,
    u0: np.ndarray,
    v0: np.ndarray,
    nu: float,
    u_max: float = 0.3,
    inflow_asymmetry: float = 0.0,
    geometry: DFGGeometry | None = None,
    p_pin_dof: int | None = None,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
    K: csr_matrix | None = None,
    M: csr_matrix | None = None,
    Bx: csr_matrix | None = None,
    By: csr_matrix | None = None,
) -> tuple[csr_matrix, csr_matrix]:
    """Assemble ``(J_bc, M_gen)`` for the generalized stability problem ``-J_bc phi = lam M_gen phi``.

    Dirichlet DOFs have identity rows in ``J_bc`` and zero rows/columns in ``M_gen``,
    enforcing ``delta_u = delta_v = 0`` on Dirichlet boundaries without spurious finite modes.
    """
    fe = (
        ctx
        if (ctx is not None and ctx.quad_degree >= quad_degree)
        else FEContext.from_mesh(mesh, quad_degree=quad_degree)
    )
    if K is None:
        K = assemble_stiffness_p2(mesh, quad_degree=quad_degree, ctx=fe)
    if M is None:
        M = assemble_mass_p2(mesh, quad_degree=quad_degree, ctx=fe)
    if Bx is None or By is None:
        Bx, By = assemble_divergence(mesh, quad_degree=quad_degree, ctx=fe)

    geom = _resolve_dfg_geometry(mesh, geometry)
    n_p2 = mesh.nodes.shape[0]
    n_p1 = mesh.n_p1_nodes
    n_tot = 2 * n_p2 + n_p1

    u_dofs, _, v_dofs, _ = _collect_dfg_dirichlet_bcs(
        mesh, u_max=u_max, height=geom.H, asymmetry=inflow_asymmetry
    )

    c_uu, c_uv, c_vu, c_vv = assemble_convection_jacobian(
        mesh, u0, v0, quad_degree=quad_degree, ctx=fe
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

    dummy_rhs = np.zeros(n_tot, dtype=np.float64)
    J_bc, _ = apply_dirichlet_stokes(
        J,
        dummy_rhs,
        n_p2=n_p2,
        u_dofs=u_dofs,
        u_values=0.0,
        v_dofs=v_dofs,
        v_values=0.0,
        p_pin_dof=p_pin_dof,
        p_pin_val=0.0,
        symmetric=False,
    )

    zero_p = csr_matrix((n_p1, n_p1), dtype=np.float64)
    M_full = sparse.block_diag((M, M, zero_p), format="csr")

    free_mask = np.ones(n_tot, dtype=np.float64)
    free_mask[u_dofs] = 0.0
    free_mask[n_p2 + v_dofs] = 0.0
    if p_pin_dof is not None:
        free_mask[2 * n_p2 + int(p_pin_dof)] = 0.0
    D_free = sparse.diags(free_mask, format="csr")
    M_gen = (D_free @ M_full @ D_free).tocsr()
    M_gen.eliminate_zeros()

    return J_bc, M_gen


def solve_leading_eigenvalues(
    J_bc: csr_matrix,
    M_gen: csr_matrix,
    k: int = 8,
    shifts: Sequence[complex] | None = None,
    tol: float = 1e-9,
    maxiter: int = 500,
) -> tuple[np.ndarray, np.ndarray]:
    """Compute rightmost eigenvalues of ``-J_bc phi = lambda M_gen phi`` via shift-invert ARPACK."""
    A = (-J_bc).tocsc()
    M_csc = M_gen.tocsc()
    n_tot = A.shape[0]
    k_eff = min(k, max(1, n_tot - 2))

    shift_list: list[complex] = list(shifts) if shifts is not None else [0.0]

    collected_vals: list[complex] = []
    collected_vecs: list[np.ndarray] = []

    for sigma in shift_list:
        is_complex = abs(np.imag(sigma)) > 1e-14
        if is_complex:
            A_s = A.astype(np.complex128)
            M_s = M_csc.astype(np.complex128)
            lu = splu((A_s - complex(sigma) * M_s).tocsc())
            op_inv = LinearOperator((n_tot, n_tot), matvec=lu.solve, dtype=np.complex128)
            vals, vecs = eigs(
                A_s,
                k=k_eff,
                M=M_s,
                sigma=complex(sigma),
                OPinv=op_inv,
                which="LM",
                tol=tol,
                maxiter=maxiter,
            )
        else:
            sigma_r = float(np.real(sigma))
            lu = splu((A - sigma_r * M_csc).tocsc())
            op_inv = LinearOperator((n_tot, n_tot), matvec=lu.solve, dtype=np.float64)
            vals, vecs = eigs(
                A,
                k=k_eff,
                M=M_csc,
                sigma=sigma_r,
                OPinv=op_inv,
                which="LM",
                tol=tol,
                maxiter=maxiter,
            )

        for idx in range(vals.size):
            lam = complex(vals[idx])
            if not (np.isfinite(lam.real) and np.isfinite(lam.imag)) or abs(lam) > 1e7:
                continue
            vec = vecs[:, idx]
            collected_vals.append(lam)
            collected_vecs.append(vec)
            if is_complex and abs(lam.imag) > 1e-8:
                collected_vals.append(lam.conjugate())
                collected_vecs.append(vec.conjugate())

    if not collected_vals:
        raise RuntimeError("ARPACK did not return any finite eigenvalues.")

    # Deduplicate eigenvalues within tolerance 1e-5
    unique_vals: list[complex] = []
    unique_vecs: list[np.ndarray] = []
    for lam, vec in zip(collected_vals, collected_vecs, strict=True):
        if not any(abs(lam - existing) < 1e-5 for existing in unique_vals):
            unique_vals.append(lam)
            unique_vecs.append(vec)

    vals_arr = np.asarray(unique_vals, dtype=np.complex128)
    vecs_arr = np.column_stack(unique_vecs)

    order = np.argsort(-np.real(vals_arr))
    return vals_arr[order], vecs_arr[:, order]


def analyze_linear_stability(
    mesh: MeshLike,
    u0: np.ndarray,
    v0: np.ndarray,
    p0: np.ndarray,
    nu: float,
    u_max: float = 0.3,
    inflow_asymmetry: float = 0.0,
    geometry: DFGGeometry | None = None,
    k: int = 8,
    omega_guess: float | None = None,
    p_pin_dof: int | None = None,
    quad_degree: int = 6,
    ctx: FEContext | None = None,
    K: csr_matrix | None = None,
    M: csr_matrix | None = None,
    Bx: csr_matrix | None = None,
    By: csr_matrix | None = None,
) -> StabilityResult:
    """Compute leading eigenvalues and Hopf stability metrics around ``(u0, v0, p0)``."""
    _ = p0  # Base-flow pressure does not enter the Jacobian directly
    geom = _resolve_dfg_geometry(mesh, geometry)
    _, hy = geom.obstacle.bounding_half_extents()
    diameter = 2.0 * hy
    u_mean = (2.0 / 3.0) * u_max

    if omega_guess is None:
        omega_guess = 2.0 * np.pi * 0.25 * u_mean / diameter

    J_bc, M_gen = assemble_linearized_operators(
        mesh=mesh,
        u0=u0,
        v0=v0,
        nu=nu,
        u_max=u_max,
        inflow_asymmetry=inflow_asymmetry,
        geometry=geom,
        p_pin_dof=p_pin_dof,
        quad_degree=quad_degree,
        ctx=ctx,
        K=K,
        M=M,
        Bx=Bx,
        By=By,
    )

    shifts: list[complex] = [0.0]
    if omega_guess > 0.0:
        shifts.append(1j * float(omega_guess))

    vals, vecs = solve_leading_eigenvalues(J_bc, M_gen, k=k, shifts=shifts)
    lead = complex(vals[0])
    growth_rate = float(lead.real)
    freq_rad = float(abs(lead.imag))
    strouhal = float(diameter * freq_rad / (2.0 * np.pi * u_mean))

    return StabilityResult(
        eigenvalues=vals,
        eigenvectors=vecs,
        leading_eigenvalue=lead,
        growth_rate=growth_rate,
        frequency_rad=freq_rad,
        strouhal=strouhal,
        is_stable=growth_rate < 0.0,
    )


def find_critical_reynolds(
    mesh: MeshLike,
    u_max: float = 0.3,
    re_bounds: tuple[float, float] = (30.0, 80.0),
    inflow_asymmetry: float = 0.0,
    geometry: DFGGeometry | None = None,
    k: int = 8,
    omega_guess: float | None = None,
    tol: float = 1e-3,
    newton_tol: float = 1e-10,
    quad_degree: int = 6,
    max_bracket_steps: int = 5,
) -> CriticalReynoldsResult:
    """Locate the critical Reynolds number ``Re_c`` where ``max Re(lambda) == 0``."""
    geom = _resolve_dfg_geometry(mesh, geometry)
    _, hy = geom.obstacle.bounding_half_extents()
    diameter = 2.0 * hy
    u_mean = (2.0 / 3.0) * u_max

    fe = FEContext.from_mesh(mesh, quad_degree=quad_degree)
    K = assemble_stiffness_p2(mesh, quad_degree=quad_degree, ctx=fe)
    M = assemble_mass_p2(mesh, quad_degree=quad_degree, ctx=fe)
    Bx, By = assemble_divergence(mesh, quad_degree=quad_degree, ctx=fe)
    n_p2 = mesh.nodes.shape[0]
    Fx = np.zeros(n_p2, dtype=np.float64)
    Fy = np.zeros(n_p2, dtype=np.float64)

    u_dofs, u_vals, v_dofs, v_vals = _collect_dfg_dirichlet_bcs(
        mesh, u_max=u_max, height=geom.H, asymmetry=inflow_asymmetry
    )

    cache: dict[float, tuple[np.ndarray, np.ndarray, np.ndarray, StabilityResult]] = {}

    def eval_re(re_val: float) -> float:
        re_f = float(re_val)
        if re_f in cache:
            return cache[re_f][3].growth_rate

        nu_val = u_mean * diameter / re_f

        # Warm-start from closest cached steady base flow if available
        u_init = v_init = p_init = None
        if cache:
            nearest_re = min(cache.keys(), key=lambda r: abs(r - re_f))
            u_init, v_init, p_init, _ = cache[nearest_re]

        u, v, p, status, _, _, _ = _solve_stage(
            mesh=mesh,
            fe=fe,
            K=K,
            Bx=Bx,
            By=By,
            Fx=Fx,
            Fy=Fy,
            nu=nu_val,
            u_dofs=u_dofs,
            u_vals=u_vals,
            v_dofs=v_dofs,
            v_vals=v_vals,
            p_pin_dof=None,
            p_pin_val=0.0,
            mean_zero_pressure=False,
            picard_iters=3 if u_init is None else 0,
            newton_max_iters=20,
            tol=newton_tol,
            quad_degree=quad_degree,
            u_init=u_init,
            v_init=v_init,
            p_init=p_init,
        )
        if status != STATUS_OK:
            # Fallback from fresh Stokes + Picard
            u, v, p, status, _, _, _ = _solve_stage(
                mesh=mesh,
                fe=fe,
                K=K,
                Bx=Bx,
                By=By,
                Fx=Fx,
                Fy=Fy,
                nu=nu_val,
                u_dofs=u_dofs,
                u_vals=u_vals,
                v_dofs=v_dofs,
                v_vals=v_vals,
                p_pin_dof=None,
                p_pin_val=0.0,
                mean_zero_pressure=False,
                picard_iters=4,
                newton_max_iters=25,
                tol=newton_tol,
                quad_degree=quad_degree,
            )
            if status != STATUS_OK:
                raise RuntimeError(f"Steady solver failed at Re={re_f:.3f} (status={status}).")

        stab = analyze_linear_stability(
            mesh=mesh,
            u0=u,
            v0=v,
            p0=p,
            nu=nu_val,
            u_max=u_max,
            inflow_asymmetry=inflow_asymmetry,
            geometry=geom,
            k=k,
            omega_guess=omega_guess,
            quad_degree=quad_degree,
            ctx=fe,
            K=K,
            M=M,
            Bx=Bx,
            By=By,
        )
        cache[re_f] = (u, v, p, stab)
        return stab.growth_rate

    re_lo, re_hi = float(re_bounds[0]), float(re_bounds[1])
    g_lo = eval_re(re_lo)
    for _ in range(max_bracket_steps):
        if g_lo < 0.0:
            break
        re_lo *= 0.7
        g_lo = eval_re(re_lo)

    g_hi = eval_re(re_hi)
    for _ in range(max_bracket_steps):
        if g_hi > 0.0:
            break
        re_hi *= 1.3
        g_hi = eval_re(re_hi)

    if not (g_lo < 0.0 and g_hi > 0.0):
        raise ValueError(
            f"Could not bracket Hopf bifurcation: g({re_lo:.2f})={g_lo:.3e}, "
            f"g({re_hi:.2f})={g_hi:.3e}."
        )

    re_c = float(brentq(eval_re, re_lo, re_hi, xtol=tol, rtol=1e-6))
    eval_re(re_c)
    u_c, v_c, p_c, stab_c = cache[re_c]
    nu_c = float(u_mean * diameter / re_c)

    return CriticalReynoldsResult(
        re_critical=re_c,
        nu_critical=nu_c,
        st_critical=stab_c.strouhal,
        omega_critical=stab_c.frequency_rad,
        growth_rate=stab_c.growth_rate,
        leading_eigenvalue=stab_c.leading_eigenvalue,
        evaluations=len(cache),
        base_flow=(u_c, v_c, p_c),
    )
