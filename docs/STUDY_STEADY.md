# Steady-Regime UQ Study: DFG 2D-1 Cylinder Benchmark

**Script:** [`scripts/run_steady_study.py`](../scripts/run_steady_study.py)  
**Summary JSON:** `runs/steady_study/summary.json`  
**Solver & UQ Stack:** `ufe.steady.solve_steady_ns` + `ufe.qoi.extract_dfg_qois` + `uqkit` (GP, PCE, `WeightedPOD`, `FieldSurrogate`, Sobol/Morris, Laplace & Adaptive-MH MCMC)

---

## 1. Problem Setup & Parameter Space

We study the 2D steady incompressible Navier-Stokes flow around a circular cylinder in a channel (Schäfer & Turek DFG 2D-1 benchmark, $L = 2.2\text{ m}$, $H = 0.41\text{ m}$, $c_x = 0.20\text{ m}$) over a 4D uncertain parameter space spanning both flow and geometric parameters:

| Parameter | Distribution | Bounds | Nominal | Role |
|---|---|---|---|---|
| `U_max` | Uniform | $[0.20, 0.40]\text{ m/s}$ | $0.30$ | Inflow peak velocity |
| `nu` | Uniform | $[8.0\times 10^{-4}, 1.3\times 10^{-3}]\text{ m}^2/\text{s}$ | $1.0\times 10^{-3}$ | Kinematic viscosity |
| `cy` | Uniform | $[0.185, 0.215]\text{ m}$ | $0.20$ | Obstacle vertical center |
| `rx` | Uniform | $[0.045, 0.055]\text{ m}$ | $0.05$ | Obstacle radius ($r_x = r_y$) |

Across this box, the Reynolds number $\mathrm{Re} = \frac{2}{3} U_{\max} (2 r_x) / \nu$ spans $[9.23, 36.67]$, remaining cleanly in the steady laminar regime well below the Hopf bifurcation ($\mathrm{Re}_c \approx 47\text{--}50$).

**Quantities of Interest (QoIs):**
- **Scalars:** Drag coefficient $C_D$, lift coefficient $C_L$, pressure drop $\Delta p = p_{\text{front}} - p_{\text{rear}}$, and recirculation length $L_a$.
- **Spatial Fields:** Velocity components $(u, v)$ on $P_2$ nodes ($3{,}876$ DOFs) and pressure $p$ on $P_1$ nodes ($1{,}010$ DOFs), evaluated on a topology-preserving O-grid + multi-block `campaign` mesh ($1{,}856$ triangles, identical `topology_hash` across all geometry perturbations).

---

## 2. Campaign Execution & Robustness

- **Design:** $N = 80$ Sobol quasi-Monte Carlo samples executed via `uqkit.dataset.StudyRunner(max_workers=2)` with resumable checkpointing in `runs/steady_study/campaign`.
- **Convergence:** **80 / 80** runs succeeded (`RunStatus.OK`), with mean solve time **2.19 s/run**.
- **Corner-of-box & failure-recording checks:**
  - All 4 extreme physical corners of the parameter box (`Re` min/max and `cy`/`rx` extremes) converged with `RunStatus.OK`.
  - An intentional out-of-domain wall-collision case (`cy=0.04, rx=0.05`) was cleanly caught and recorded as `RunStatus.FAILED` (`ValueError: Obstacle extends outside channel y-bounds [0, H].`).

---

## 3. Surrogate Validation & Learning Curves

### 3.1 5-Fold Cross-Validation ($N = 80$)

We trained owned anisotropic Matérn-5/2 Gaussian Process (`GaussianProcessSurrogate`) and degree-3 ridge Polynomial Chaos Expansion (`PCESurrogate`) models on all 4 scalar QoIs, and `FieldSurrogate` (`WeightedPOD` with FE mass matrices $M_{P_2}$ for $u, v$ and $M_{P_1}$ for $p$, energy threshold $0.999$, per-mode GP) on the spatial fields.

| Output | Model | $Q^2$ | RMSE | NRMSE | 90% Cov | 95% Cov |
|---|---|---|---|---|---|---|
| `C_D` | GP (Matérn 5/2) | **0.99997** | $4.57\times 10^{-3}$ | 0.58% | 88.8% | 92.5% |
| `C_D` | PCE (deg 3, ridge) | 0.99986 | $9.35\times 10^{-3}$ | 1.18% | — | — |
| `C_L` | GP (Matérn 5/2) | **0.99040** | $4.38\times 10^{-3}$ | 9.80% | 92.5% | 95.0% |
| `C_L` | PCE (deg 3, ridge) | 0.98872 | $4.74\times 10^{-3}$ | 10.62% | — | — |
| `Delta_p` | GP (Matérn 5/2) | 0.999997 | $7.17\times 10^{-5}$ | 0.18% | 98.8% | 98.8% |
| `Delta_p` | PCE (deg 3, ridge) | **0.9999998** | $1.97\times 10^{-5}$ | 0.05% | — | — |
| `L_a` | GP (Matérn 5/2) | **0.99979** | $4.12\times 10^{-4}$ | 1.45% | 72.5% | 78.8% |
| `L_a` | PCE (deg 3, ridge) | 0.99977 | $4.32\times 10^{-4}$ | 1.51% | — | — |
| `u` field ($P_2$) | `FieldSurrogate` ($M_{P_2}$) | **0.99989** | $1.15\times 10^{-3}$ | 1.03% | 89.9% | 93.6% |
| `v` field ($P_2$) | `FieldSurrogate` ($M_{P_2}$) | **0.99994** | $2.95\times 10^{-4}$ | 0.76% | 92.3% | 95.2% |
| `p` field ($P_1$) | `FieldSurrogate` ($M_{P_1}$) | **0.99993** | $2.38\times 10^{-4}$ | 0.86% | 90.6% | 94.5% |

![5-Fold CV Parity Plots](figures/steady_parity_plots.png)

### 3.2 Learning Curves ($N \in \{12, 20, 32, 48, 64\}$)

Evaluated on a fixed held-out test set ($N_{\text{test}} = 16$ Sobol points):
- **GP** achieves $Q^2 > 0.999$ by $N = 32$ for `C_D`, `Delta_p`, and `L_a`, and reaches $Q^2 = 0.9991$ at $N = 64$ for `C_L`.
- **Linear Regression** baseline plateaus at $Q^2 = 0.965$ (`C_D`), $0.630$ (`C_L`), $0.991$ (`Delta_p`), and $0.991$ (`L_a`), confirming strong nonlinearity in `C_L` due to coupled $c_y \times \mathrm{Re}$ effects.
- **PCE (degree 3, 35 terms)** requires $N \ge 48$ to overcome under-determination, after which it matches GP accuracy ($Q^2 = 0.99993$ for `C_D`, $0.9999999$ for `Delta_p`).

![Surrogate Learning Curves](figures/steady_learning_curves.png)

---

## 4. Sensitivity Analysis & Dimensional-Analysis Verification

### 4.1 Sobol Indices ($N = 2048$, 95% Bootstrap CIs) & Morris Screening

| QoI | $S_1(U_{\max})$ | $S_1(\nu)$ | $S_1(c_y)$ | $S_1(r_x)$ | $S_T(c_y)$ | Morris $\mu^*$ Ranking |
|---|---|---|---|---|---|---|
| `C_D` | **0.671** | 0.314 | 0.000 | 0.005 | 0.000 | `U_max > nu > rx > cy` |
| `C_L` | 0.060 | 0.031 | **0.481** | 0.009 | **0.864** | `cy > U_max > nu > rx` |
| `Delta_p` | **0.978** | 0.012 | 0.000 | 0.008 | 0.000 | `U_max > nu > rx > cy` |
| `L_a` | **0.623** | 0.328 | 0.002 | 0.040 | 0.002 | `U_max > nu > rx > cy` |

Key physical findings:
- **`C_D`, `Delta_p`, `L_a`** are nearly additive ($S_T \approx S_1$) and dominated by `U_max` and `nu` (with `Delta_p` almost purely controlled by $U_{\max}^2$, $S_1 = 0.978$).
- **`C_L`** is governed by vertical asymmetry `cy` ($S_1 = 0.481$), with substantial interaction with $\mathrm{Re}$ ($S_T(c_y) = 0.864$, $S_T(U_{\max}) = 0.338$).

![Sobol Sensitivity Indices](figures/steady_sobol_indices.png)

### 4.2 Spatial Field Sobol Map ($u$-velocity)

Per-node Sobol maps computed via `field_sobol_maps` on the `FieldSurrogate` for $u$ show:
- `U_max` dominates ($S_T \approx 1$) in the inlet and bulk channel.
- `nu` and `rx` gain strong local sensitivity ($S_T \approx 0.3\text{--}0.5$) in the cylinder wake and shear layers.
- `cy` exhibits localized high sensitivity directly above and below the cylinder where the displaced boundary layer shifts vertically.

![Spatial Field Sobol Map](figures/steady_field_sobol_map.png)

### 4.3 Dimensional-Analysis Verification

At fixed nominal geometry (`cy=0.20, rx=0.05`), dimensionless outputs depend on $(U_{\max}, \nu)$ solely through $\mathrm{Re} = \frac{2}{3} U_{\max} (2 r_x) / \nu$:
- **Direct solver check** at $\mathrm{Re} = 20.0$: comparing $(U_{\max} = 0.24, \nu = 8.0\times 10^{-4})$ against $(U_{\max} = 0.36, \nu = 1.2\times 10^{-3})$ yields:
  - $|\Delta C_D| = 3.55\times 10^{-15}$, $|\Delta C_L| = 1.03\times 10^{-15}$, $|\Delta L_a| = 1.67\times 10^{-16}$ (exact $\mathrm{Re}$-similarity to machine precision).
  - $\Delta p_B / \Delta p_A = 2.2500 = (0.36 / 0.24)^2$ (exact $U_{\max}^2$ dynamic pressure scaling).
- **Sobol box-width note:** Even though $C_D$ depends symmetrically on $U_{\max}/\nu$ through $\mathrm{Re}$, $S_1(U_{\max}) = 0.671 > S_1(\nu) = 0.314$ because $U_{\max}$ spans a wider relative factor ($0.40 / 0.20 = 2.0\times$) than $\nu$ ($1.3 / 0.8 = 1.625\times$).

---

## 5. No-Inverse-Crime Bayesian Calibration & Identifiability

### 5.1 Identifiability Check: Breaking $(U_{\max}, \nu)$ Collinearity

In 4D calibration of `(U_max, nu, cy, rx)`:
- **Without `Delta_p`** (observing only dimensionless `C_D, C_L, L_a`): `U_max` and `nu` are collinear along constant $\mathrm{Re}$, with $\text{corr}(U_{\max}, \nu) = 0.9995$ and large posterior uncertainty $\sigma(U_{\max}) = 0.0576\text{ m/s}$.
- **With `Delta_p`** included: dimensional pressure drop ($\propto U_{\max}^2$) breaks the collinearity, reducing $\sigma(U_{\max})$ by **17.6$\times$** (to $0.00327\text{ m/s}$) and $\sigma(\nu)$ by **15.0$\times$** (to $1.76\times 10^{-5}\text{ m}^2/\text{s}$).

### 5.2 Repeated Fine-Mesh Synthetic Truths ($N = 12$)

To avoid any inverse crime, synthetic observations (`C_D, C_L, Delta_p, L_a`) were generated on the **`fine` mesh** ($7{,}168$ triangles, $14{,}656$ $P_2$ nodes, $\sim 11.8\text{ s/run}$) for 12 LHS parameter truths `(U_max, cy, rx)` (with $\nu = 1.0\times 10^{-3}$) and perturbed with Gaussian observation noise $\sigma_{\text{obs}} = (0.03, 0.001, 0.002, 0.002)$. Calibration used the `campaign`-mesh GP surrogates with `include_surrogate_variance=True` in `CalibrationProblem`.

| Method | 90% CI Coverage (Overall) | 95% CI Coverage (Overall) | Per-Param 95% Coverage (`U_max`, `cy`, `rx`) | Diagnostics |
|---|---|---|---|---|
| **Laplace** | 69.4% | 72.2% | 75.0%, 66.7%, 75.0% | Multi-start L-BFGS-B + FD Hessian |
| **MCMC (Adaptive MH)** | **94.4%** | **94.4%** | **100.0%, 91.7%, 91.7%** | $\max\hat{R} = 1.028$, $\min\text{ESS} = 237.2$, acc $= 34.9\%$ |

MCMC achieves well-calibrated empirical coverage (**94.4%** at 95% nominal across 12 `fine`-mesh truths) with $\hat{R} < 1.03$, whereas the Gaussian Laplace approximation under-covers (72.2%) due to posterior skewness and uniform prior boundary effects.

![Calibration Posteriors and Coverage](figures/steady_calibration_posteriors.png)
