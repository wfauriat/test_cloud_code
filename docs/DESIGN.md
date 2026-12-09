# Design & Architecture (`uqfe`)

## 1. Architecture Overview & Strict Package Isolation

The codebase is organized into three strictly decoupled packages under `src/`:

```
  ┌───────────────────────────┐         ┌───────────────────────────┐
  │            ufe            │         │           uqkit           │
  │  Owned 2D P2/P1 FEM NS    │         │  Solver-Independent UQ    │
  │  (zero imports of uqkit)  │         │   (zero imports of ufe)   │
  └─────────────┬─────────────┘         └─────────────┬─────────────┘
                │                                     │
                └──────────────┬──────────────────────┘
                               ▼
                ┌─────────────────────────────┐
                │        uqfe_adapter         │
                │  SteadyCylinderModel        │
                │  UnsteadyCylinderModel      │
                │  get_fe_mass_matrix         │
                └─────────────────────────────┘
```

### 1.1 Isolation & Ground-Rule Enforcement
[`tests/test_smoke.py`](../tests/test_smoke.py) parses the AST of every Python file in `src/` and asserts:
- `ufe` has zero imports from `uqkit`.
- `uqkit` has zero imports from `ufe`.
- Neither `ufe`, `uqkit`, nor `uqfe_adapter` imports any forbidden external FEM, meshing, or UQ library (`fenics`, `dolfinx`, `skfem`, `gmsh`, `triangle`, `salib`, `emcee`, `gpytorch`, `sklearn`, etc.).

### 1.2 Data Contracts

1. **`ufe.mesh.Mesh` (P2/P1 Layout):**
   - `nodes`: `float64` array of shape `(n_p2, 2)`. Indices `0 .. n_p1_nodes - 1` are $P_1$ triangle vertices; indices `n_p1_nodes .. n_p2 - 1` are edge midpoints.
   - `triangles`: `int64` array of shape `(n_tri, 6)` with counter-clockwise $P_1$ vertices in columns `0..2` and edge midpoints for edges `(0,1), (1,2), (2,0)` in columns `3..5`.
   - `boundary_edges`: `dict[str, np.ndarray]` of `(n_e, 3)` `[v0, v1, mid]` per tag (`inlet`, `outlet`, `walls`, `obstacle`).
   - `boundary_nodes`: `dict[str, np.ndarray]` of sorted unique $P_2$ node indices per tag.
   - `curved_triangles`: sorted unique `int64` array of triangle indices touching a curved boundary, enabling fast affine shortcuts on straight interior elements and full isoparametric quadrature on curved boundary elements.
   - `metadata["topology_hash"]`: deterministic SHA-256 hash of `(n_p1_nodes, n_p2_nodes, triangles, boundary_edges, curved_triangles)` — **coordinate-independent**, guaranteeing identical DOF ordering across geometric perturbations.

2. **`uqkit.dataset.EvalResult`, `RunStatus`, & `config_hash`:**
   - `RunStatus` (`StrEnum`): `OK`, `FAILED`, `DIVERGED`, `NON_CONVERGED`, `MESH_ERROR`, `TIMEOUT`. Non-finite scalar/field outputs are automatically downgraded to `RunStatus.FAILED` by `StudyDataset`.
   - `compute_config_hash(params, extra)`: canonical sorted JSON SHA-256 prefix (16 hex chars) used by `StudyRunner` for resumable checkpointing (skipping already-evaluated parameter points on restart).
   - `ufe.io.config_hash(cfg)`: deterministic SHA-256 hash of unsteady solver configurations stored in NPZ/JSON restart checkpoints to prevent mismatched restarts.
   - `uqfe_adapter.model.SteadyCylinderModel` and `UnsteadyCylinderModel` are picklable `@dataclass` callables compatible with `ProcessPoolExecutor` inside `uqkit.dataset.StudyRunner`.

---

## 2. Numerical Choices & Rationale

| Component | Choice | Rationale |
|---|---|---|
| **Mesh** | Structured O-grid around obstacle + 3x3 multi-block channel | Preserves exact `topology_hash` under `(cx, cy, rx, ry, angle)` perturbations; avoids unstructured remeshing noise and keeps FE mass matrices consistent for `WeightedPOD`. |
| **FE Space** | Isoparametric Taylor–Hood $P_2/P_1$ | LBB inf-sup stable without stabilization tuning; $O(h^3)$ velocity $L^2$, $O(h^2)$ velocity $H^1$, $O(h^2)$ pressure $L^2$. Quadratic boundary midpoint projection restores optimal $O(h^3)$ on curved cylinders (annulus test: $3.023$ vs $2.022$ straight). |
| **Quadrature** | Dunavant triangle rules (degree 5–6) + 1D Gauss–Legendre | Exact integration of $P_2$ stiffness/mass/convection products on straight and curved isoparametric elements. |
| **Steady Solver** | Stokes init $\to$ Picard (3 iters) $\to$ Newton-Raphson (analytical convection Jacobian) | Picard provides a robust basin of attraction; Newton achieves quadratic convergence to $\|\mathbf{r}\|_2 \le 10^{-10}$ in $\le 8$ total iterations. Optional $\mathrm{Re}$-continuation handles higher-$\mathrm{Re}$ cases. |
| **Unsteady Solver** | Pre-factored BDF2-AB2 (`SuperLU` + matrix-free convection) | Linear system $( \frac{3}{2\Delta t} M + \nu K, B^T; B, 0 )$ is constant in time, factored **once** via `scipy.sparse.linalg.splu`. Time steps require only matrix-free `compute_convection_vector` + $O(\text{nnz})$ triangular solves. |
| **Force Extraction** | Consistent weak-residual $-\chi_{\text{obs}} \cdot \mathbf{r}$ | Evaluates $F_D, F_L$ directly from the discrete momentum residual on obstacle nodes, avoiding boundary-stress gradient trace loss and achieving full variational $O(h^3)$ accuracy. |
| **Field Reduction** | `WeightedPOD` with FE mass matrices $M_{P_2}$, $M_{P_1}$ | Optimizes $L^2(\Omega)$ projection error rather than unweighted Euclidean node error, preventing artificial over-weighting of clustered O-grid nodes near the cylinder. |
| **Surrogates** | Anisotropic ARD Matérn-5/2 GP & Legendre/Hermite PCE | Matérn-5/2 matches $C^2$ smoothness of Navier-Stokes QoIs and provides calibrated predictive variance $\sigma^2_{\text{surr}}(\theta)$; PCE gives analytic moments/Sobol indices and fast polynomial evaluation. |
| **Calibration** | Laplace + Adaptive-MH / Ensemble MCMC with $\sigma^2_{\text{obs}} + \sigma^2_{\text{surr}}$ | Accounting for surrogate uncertainty prevents overconfident posteriors in sparse regions; Adaptive-MH captures non-Gaussian skewness and uniform prior bounds where Laplace under-covers. |

---

## 3. Answers to the 9 Design & Open Questions (§7)

### Q1. How should geometry parameterization avoid remeshing noise and preserve POD compatibility?
**Answer:** Use a **topology-preserving O-grid + 3x3 multi-block mesh** (`ufe.mesh.generate_dfg_mesh`) paired with `ufe.parametric.build_validated_mesh`. Across all 108 tested combinations of `(cx, cy, rx, ry, angle)` within `VALID_GEOMETRY_BOUNDS` (`cx` $\in [0.15, 0.35]$, `cy` $\in [0.16, 0.25]$, `rx, ry` $\in [0.035, 0.065]$, `angle` $\in [-\pi/4, \pi/4]$), `topology_hash` is **100% identical** (`8d5e5401696c` on `campaign`, `1,856` triangles, `3,876` $P_2$ nodes, `1,010` $P_1$ nodes) and `min(det J)` stays strictly positive ($\ge 2.80 \times 10^{-5}$). Out-of-domain geometries return `RunStatus.MESH_ERROR` cleanly without crashing.

### Q2. Are curved isoparametric elements necessary for the circular cylinder?
**Answer:** **Yes.** Straight-sided triangles on a curved boundary introduce an $O(h^2)$ geometric approximation error that caps $P_2$ velocity convergence at $O(h^2)$ in $L^2$ and $O(h^{1.5})$ in $H^1$. In our annulus MMS test (`tests/test_fem_mms.py`), straight-sided meshes degraded to $L^2$ order `2.022`, whereas projecting boundary edge midpoints onto the exact geometry (`curved_triangles`) restored optimal **$L^2$ order `3.023` and $H^1$ order `~2.0`**.

### Q3. How do we balance accuracy and speed in the steady and unsteady solvers?
**Answer:**
- **Steady:** Hybrid Stokes $\to$ 3 Picard $\to$ Newton-Raphson with analytical convection Jacobian (`assemble_convection_jacobian`) converges to $\|\mathbf{r}\|_2 \le 10^{-10}$ in $\le 8$ iterations (~`1.62–2.19 s/run` on `campaign`).
- **Unsteady:** Pre-factored BDF2-AB2 (`splu` once at $t=0$, BDF1 startup on step 1, symmetric Dirichlet lifting `_prepare_bc_operator`, matrix-free `compute_convection_vector`) achieves exact $O(\Delta t^2)$ temporal convergence on Taylor–Green vortex and machine-precision ($< 10^{-12}$) restart equivalence via `(u, v, p, u_prev, v_prev)` checkpoints.

### Q4. Why use weak-residual force extraction instead of surface stress integration?
**Answer:** Direct integration of $\sigma(\mathbf{u}, p)\mathbf{n}$ along $\Gamma_{\text{obs}}$ differentiates $P_2$ velocities to discontinuous $P_1$-like traces on element edges, losing accuracy. Consistent weak-residual evaluation (`ufe.qoi.compute_obstacle_forces`: $F_D = -\chi_{\text{obs}} \cdot \mathbf{r}_x$, $F_L = -\chi_{\text{obs}} \cdot \mathbf{r}_y$) uses the volume weak form and achieves exact variational accuracy: on DFG 2D-1 `fine` (`7,168` tris, `33,056` NS DOFs), it hits **all 4 Schäfer & Turek (1996) / Nabh (1998) intervals** ($C_D = 5.579954$, $C_L = 0.010613$, $L_a = 0.084565$, $\Delta p = 0.117342$).

### Q5. How should unsteady vortex-shedding outputs be summarized for UQ without phase-mismatch artifacts?
**Answer:** Raw instantaneous snapshots $(\mathbf{u}(t_{\text{end}}), p(t_{\text{end}}))$ vary wildly with shedding phase $\phi$. `ufe.periodic_stats.compute_phase_independent_outputs` extracts:
1. Cycle-averaged statistics (`cd_mean`, `cd_max`, `cd_rms`, `cl_mean`, `cl_max`, `cl_rms`, `strouhal`, `delta_p_mean`, `delta_p_half_period`) using linear interpolation of upward $C_L(t) = 0$ crossings over integer shedding periods.
2. Phase-independent spatial fields: time-mean `(u_mean, v_mean, speed_mean)`, fluctuation RMS / 2D TKE (`u_rms, v_rms, tke_2d`), 1st-harmonic Fourier amplitudes (`u_harm1_amp, v_harm1_amp`), and phase-locked snapshots at $\phi = 0$ (`u_phase0, v_phase0, p_phase0`), verified phase-invariant in `tests/test_parametric_adapter.py`.

### Q6. Which mesh level should be used for UQ campaigns vs reference truth?
**Answer:**
- **`campaign` (`1,856` tris, `8,762` NS DOFs):** Optimal UQ workhorse. On DFG 2D-1, `campaign` is within $< 1\%$ of `fine` and runs in `1.62–2.19 s/run` (steady). On DFG 2D-2, `campaign` captures periodic shedding (`cd_max`, `strouhal`, `delta_p`) at manageable cost.
- **`fine` (`7,168` tris, `33,056` NS DOFs):** Used for reference verification and **no-inverse-crime calibration truths** (`11.8 s/run` steady; `331.5 s` DFG 2D-2 hitting 3/4 S&T 1996 intervals, with $C_{L,\max} = 0.9708$ ~1.9% below `[0.99, 1.01]`).
- **`verify` (`11,840` tris, `54,310` NS DOFs):** Available for high-resolution wake verification.

### Q7. How should POD and surrogates handle non-uniform FE meshes and mixed scalar/field QoIs?
**Answer:** `WeightedPOD` uses the exact FE mass matrix $W = M_{P_2}$ (or $\text{diag}(M_{P_2}, M_{P_2})$ for `[u, v]`, $M_{P_1}$ for $p$) via generalized Cholesky/eigendecomposition so modes are $W$-orthonormal ($\Phi^T W \Phi = I$). Anisotropic ARD Matérn-5/2 GPs and degree-3 PCEs trained on $N = 80$ steady `campaign` runs achieve 5-fold CV **$Q^2 \ge 0.990$** on all scalars (`C_D`: `0.99997`, `C_L`: `0.99040`, `Delta_p`: `0.999997`, `L_a`: `0.99979`) and **$Q^2 \ge 0.99989$** on `(u, v, p)` fields.

### Q8. How are Sobol sensitivity indices, dimensional consistency, and Bayesian calibration validated?
**Answer:**
- **Sensitivity:** `uqkit.sensitivity.sobol_indices` implements the Saltelli (2010) / Jansen (1999) variance estimators with bootstrap CIs and `nan_policy="omit"`, validated on the Ishigami function against exact analytic values. In DFG 2D-1, direct solver checks confirm $\mathrm{Re}$-similarity to machine precision ($|\Delta C_D| = 3.55\times 10^{-15}$) and exact $U_{\max}^2$ scaling of $\Delta p$.
- **Calibration:** Observing only dimensionless `(C_D, C_L, L_a)` leaves $(U_{\max}, \nu)$ collinear ($\rho = 0.9995$); adding $\Delta p$ breaks collinearity and reduces $\sigma(U_{\max})$ by **17.6$\times$**. Across 12 `fine`-mesh synthetic truths, `campaign`-GP MCMC (`include_surrogate_variance=True`) achieves **94.4% empirical 95%-CI coverage** ($\max \hat{R} = 1.028$), outperforming Gaussian Laplace (72.2%).

### Q9. What is the parallel scaling behavior and workstation (14-core / 16 GB) campaign budget?
**Answer:**
- Setting `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` prevents BLAS oversubscription inside `StudyRunner(max_workers=N)`.
- Measured on the 2-vCPU VM (`scripts/benchmark_scaling.py`, 6 steady `campaign` runs):
  - `1 worker`: `9.741 s` (`1.624 s/run`, `0.616 runs/s`)
  - `2 workers`: `7.725 s` (`1.288 s/run`, `0.777 runs/s`, **`1.261x`** speedup, `63.1%` efficiency while sharing VM with concurrent Wave 4 work)
- Extrapolating to a **14-core / 16 GB workstation** (at conservative `75%` parallel efficiency; `~150 MB/worker` $\implies \sim 2.1\text{ GB} \ll 16\text{ GB}$ RAM):
  - **Steady `campaign`:** `~23,282 runs/hour` (`~558,764 runs/day`)
  - **Unsteady `campaign` (~25 s/run 1-core):** `~1,512 runs/hour` (`~36,288 runs/day`)

---

## References
- Schäfer, M., & Turek, S. (1996). *Benchmark computations of laminar flow around a cylinder.* Flow Simulation with High-Performance Computers II, Notes on Numerical Fluid Mechanics, 52, 547–566.
- Nabh, G. (1998). *On higher order methods for the stationary incompressible Navier-Stokes equations.* PhD Thesis, Universität Heidelberg.
- Jansen, M. J. W. (1999). *Analysis of variance designs for model output.* Computer Physics Communications, 117(1–2), 35–43.
- Saltelli, A., et al. (2010). *Variance based sensitivity analysis of model output. Design and estimator for the total sensitivity index.* Computer Physics Communications, 181(2), 259–270.
