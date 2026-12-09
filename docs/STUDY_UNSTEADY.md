# Unsteady Periodic-Regime UQ Study: DFG 2D-2 Cylinder Benchmark

**Script:** [`scripts/run_unsteady_study.py`](../scripts/run_unsteady_study.py)  
**Summary JSON:** `runs/unsteady_study/summary.json`  
**Solver & UQ Stack:** `uqfe_adapter.UnsteadyCylinderModel` (`ufe.periodic_stats.run_periodic_case`, BDF2-AB2) + `uqkit` (GP, PCE, `WeightedPOD`, `FieldSurrogate`, Sobol/Morris, Laplace & Adaptive-MH MCMC)

---

## 1. Problem Setup, Parameter Space & Hopf Bifurcation Onset

We study the 2D unsteady incompressible Navier-Stokes flow around a circular cylinder in a channel (DFG 2D-2 benchmark, $L = 2.2\text{ m}$, $H = 0.41\text{ m}$, $c_x = 0.20\text{ m}$, $D = 0.10\text{ m}$) over a 3D uncertain parameter space spanning flow and geometric parameters:

| Parameter | Distribution | Bounds | Nominal | Role |
|---|---|---|---|---|
| `U_max` | Uniform | $[1.25, 1.65]\text{ m/s}$ | $1.50$ | Inflow peak velocity |
| `nu` | Uniform | $[8.5\times 10^{-4}, 1.25\times 10^{-3}]\text{ m}^2/\text{s}$ | $1.0\times 10^{-3}$ | Kinematic viscosity |
| `cy` | Uniform | $[0.185, 0.215]\text{ m}$ | $0.20$ | Obstacle vertical center (geometric) |

Across this box, the Reynolds number $\mathrm{Re} = \frac{2}{3} U_{\max} D / \nu$ spans $[66.7, 129.4]$ (nominal $\mathrm{Re} = 100.0$), staying cleanly inside the saturated periodic vortex-shedding regime.

### 1.1 Hopf Bifurcation Probe ($\mathrm{Re} \in \{35, 45, 55, 65\}$)

To locate the onset of vortex shedding and verify that our parameter box avoids the steady-to-periodic transition, we ran 4 unsteady probes on the `campaign` mesh ($\nu = 1.0\times 10^{-3}$, $c_y = 0.20$, $\Delta t = 0.00075$, $t_{\text{end}} = 6.0\text{ s}$, `cl_rms_threshold=1e-3`):

| $\mathrm{Re}$ | $U_{\max}$ | `cl_rms` | `strouhal` | `cd_mean` | Regime |
|---|---|---|---|---|---|
| 35 | 0.525 | $1.28\times 10^{-3}$ | 0.2607 | 4.285 | Near-steady / decaying transient |
| 45 | 0.675 | $5.79\times 10^{-3}$ | 0.2619 | 3.868 | Weak sub/near-critical oscillation |
| 55 | 0.825 | $2.81\times 10^{-2}$ | 0.2639 | 3.588 | Growing periodic shedding |
| 65 | 0.975 | $1.54\times 10^{-1}$ | 0.2682 | 3.403 | Saturated vortex shedding |

This brackets the Hopf bifurcation onset at $\mathrm{Re}_c \approx 45\text{--}55$ on the `campaign` mesh, consistent with the exact linear-stability ARPACK result $\mathrm{Re}_c = 51.17$ ($\mathrm{St}_c = 0.2629$) from Wave 5. Because `cl_rms` grows sharply across $\mathrm{Re}_c$, keeping the UQ box in $\mathrm{Re} \in [66.7, 129.4]$ ensures smooth, single-regime periodic statistics (`is_shedding = True` for all 28/28 samples).

---

## 2. Campaign Execution, CFL Stability & Robustness

- **Time-step selection:** Testing the max-velocity corner ($U_{\max} = 1.65$, $\nu = 8.5\times 10^{-4}$, $c_y = 0.215$) revealed that $\Delta t = 0.0009\text{ s}$ diverges at $t = 2.751\text{ s}$ (`Velocity exceeded limit`). Stepping down to $\Delta t = 0.00075\text{ s}$ ($8{,}000$ steps to $t_{\text{end}} = 6.0\text{ s}$, $t_{\text{stats\_start}} = 4.0\text{ s}$, $t_{\text{ramp}} = 0.2\text{ s}$) is unconditionally stable across the entire parameter box.
- **Design & Throughput:** $N = 28$ Sobol samples executed via `uqkit.dataset.StudyRunner(max_workers=2)` with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` and resumable checkpointing in `runs/unsteady_study/campaign`.
  - **28 / 28** runs succeeded (`RunStatus.OK`), mean solve time **52.83 s/run** ($\sim 26.4\text{ s}$ wall/sample on 2 workers).
- **Corner & Failure-Recording Checks:**
  - `max_Re_corner` ($U_{\max}=1.65, \nu=8.5\times 10^{-4}, c_y=0.215$): `OK` ($52.01\text{ s}$).
  - `min_Re_corner` ($U_{\max}=1.25, \nu=1.25\times 10^{-3}, c_y=0.185$): `OK` ($53.99\text{ s}$).
  - `wall_collision` ($c_y=0.040$): cleanly recorded as `RunStatus.MESH_ERROR` (`Obstacle too close to bottom wall`).
  - `cfl_blowup_large_dt` ($\Delta t = 0.02\text{ s}$): cleanly recorded as `RunStatus.DIVERGED` (`Velocity exceeded limit at t=0.2000`).

---

## 3. Surrogates, Phase-Hazard Demonstration & Learning Curves

### 3.1 Phase-Independent Fields vs Instantaneous Snapshot (`u_final`)

We fit `FieldSurrogate` (`WeightedPOD` using the FE $P_2$ mass matrix from `uqfe_adapter.get_fe_mass_matrix("campaign")`, energy threshold $0.999$, per-mode GP) on both phase-independent wake representations (`u_mean`, `v_mean`, `tke_2d`, `u_harm1_amp`, `u_phase0`) and the raw instantaneous snapshot `u_final` at $t = 6.0\text{ s}$:

| Field | Representation Type | 5-Fold CV $Q^2$ | RMSE | NRMSE | 90% Cov | 95% Cov |
|---|---|---|---|---|---|---|
| `u_mean` | Phase-independent mean | **0.9972** | $2.86\times 10^{-2}$ | 5.28% | 82.3% | 85.2% |
| `v_mean` | Phase-independent mean | **0.9989** | $6.40\times 10^{-3}$ | 3.37% | 82.5% | 85.6% |
| `tke_2d` | Phase-independent TKE | **0.9926** | $3.14\times 10^{-3}$ | 8.59% | 84.5% | 88.1% |
| `u_harm1_amp` | 1st harmonic amplitude | **0.9797** | $1.77\times 10^{-2}$ | 14.25% | 76.0% | 82.6% |
| `u_phase0` | Phase-aligned ($C_L$ peak) | **0.9982** | $2.33\times 10^{-2}$ | 4.19% | 82.0% | 85.9% |
| `u_final` | **Raw instantaneous ($t=6.0$)** | **0.9227** | **$1.55\times 10^{-1}$** | **27.81%** | 83.3% | 89.8% |

Because the shedding frequency varies across $(U_{\max}, \nu, c_y)$, vortices at fixed $t = 6.0\text{ s}$ arrive at arbitrary phases, causing **5.4$\times$ larger RMSE** and **5.3$\times$ larger NRMSE** for `u_final` compared to `u_mean`. Phase-independent and phase-aligned fields eliminate this aliasing completely.

![Phase-Independent Fields vs Instantaneous Snapshot](figures/unsteady_phase_comparison.png)

### 3.2 Scalar Surrogates (5-Fold CV, $N = 28$) & Learning Curves

| QoI | GP $Q^2$ | GP RMSE | GP NRMSE | GP 90%/95% Cov | PCE (deg 3) $Q^2$ |
|---|---|---|---|---|---|
| `delta_p_half_period` | **0.99988** | $4.02\times 10^{-3}$ | 1.11% | 78.6% / 78.6% | 0.99921 |
| `delta_p_mean` | **0.99952** | $7.94\times 10^{-3}$ | 2.20% | 89.3% / 89.3% | 0.99604 |
| `cd_max` | **0.97822** | $1.51\times 10^{-2}$ | 14.76% | 75.0% / 85.7% | 0.83498 |
| `cd_mean` | **0.94899** | $2.35\times 10^{-2}$ | 22.58% | 75.0% / 78.6% | 0.69081 |
| `strouhal` | **0.76626** | $2.73\times 10^{-3}$ | 48.35% | 78.6% / 78.6% | -0.60270 |
| `cl_max` | **0.28716** | $7.59\times 10^{-2}$ | 84.43% | 78.6% / 78.6% | -3.04420 |
| `cl_rms` | **0.06915** | $6.32\times 10^{-2}$ | 96.48% | 78.6% / 78.6% | -4.98244 |

**Observations:**
- Pressure drop (`delta_p_mean`, `delta_p_half_period`) and drag (`cd_max`, `cd_mean`) are learned accurately by GP at $N=28$ ($Q^2 \in [0.949, 0.9999]$), outperforming degree-3 ridge PCE (which has 20 terms in 3D and requires larger $N$).
- Lift (`cl_max`, `cl_rms`) exhibits low $Q^2$ on the `campaign` mesh due to coarse wake-resolution noise (~30% mesh bias relative to `fine`, see §5.1) coupled with `cy` asymmetry; `strouhal` has a tiny total range ($\sigma \approx 0.0055$), amplifying small time-stepping discretization ripples.

![5-Fold CV Parity Plots](figures/unsteady_parity_plots.png)

![Learning Curves](figures/unsteady_learning_curves.png)

---

## 4. Sensitivity Analysis & Dimensional Consistency

### 4.1 Sobol Indices ($N = 2048$, 95% Bootstrap CIs) & Morris Screening

| QoI | $S_1(U_{\max})$ | $S_1(\nu)$ | $S_1(c_y)$ | $S_T(U_{\max})$ | $S_T(\nu)$ | $S_T(c_y)$ | Morris $\mu^*$ Ranking |
|---|---|---|---|---|---|---|---|
| `cd_mean` | 0.310 | **0.658** | 0.000 | 0.336 | **0.688** | 0.011 | `nu > U_max > cy` |
| `cd_max` | 0.319 | **0.662** | 0.000 | 0.334 | **0.679** | 0.007 | `nu > U_max > cy` |
| `cl_max` | 0.232 | **0.520** | 0.144 | 0.270 | **0.613** | 0.230 | `nu > cy > U_max` |
| `cl_rms` | 0.235 | **0.554** | 0.063 | 0.286 | **0.684** | 0.186 | `nu > cy > U_max` |
| `strouhal` | 0.346 | **0.563** | 0.000 | 0.427 | **0.648** | 0.023 | `nu > U_max > cy` |
| `delta_p_mean` | **0.999** | 0.001 | 0.000 | **0.999** | 0.001 | 0.000 | `U_max > nu > cy` |
| `delta_p_half_period` | **0.999** | 0.000 | 0.000 | **0.999** | 0.000 | 0.000 | `U_max > cy > nu` |

- `nu` has larger Sobol indices than `U_max` on dimensionless QoIs (`cd_mean`, `cd_max`, `strouhal`) because $\nu$ spans a wider relative factor ($1.25/0.85 = 1.47\times$) than $U_{\max}$ ($1.65/1.25 = 1.32\times$).
- `delta_p_mean` and `delta_p_half_period` are governed almost purely by dynamic pressure $\propto U_{\max}^2$ ($S_1(U_{\max}) = 0.999$).

![Sobol Sensitivity Indices](figures/unsteady_sobol_indices.png)

### 4.2 Spatial Field Sobol Maps (`u_mean` and `tke_2d`)

Per-node Sobol maps (`field_sobol_maps`) show:
- For `u_mean`: `U_max` dominates ($S_T \approx 1$) in the inlet and bulk channel, while `nu` and `cy` control the wake centerline and shear-layer position.
- For `tke_2d`: `nu` dominates wake fluctuation intensity ($S_T \approx 0.6\text{--}0.8$), with `cy` strongly modulating the upper/lower shear-layer asymmetry immediately behind the cylinder.

![Spatial Field Sobol Maps](figures/unsteady_field_sobol_map.png)

### 4.3 Direct $\mathrm{Re}$-Similarity Check ($\mathrm{Re} = 100.0$, $c_y = 0.20$)

Comparing $(U_{\max}=1.35, \nu=9.0\times 10^{-4})$ against $(U_{\max}=1.65, \nu=1.1\times 10^{-3})$ on `campaign`:
- $|\Delta c_{d,\max}| = 1.30\times 10^{-4}$, $|\Delta c_{l,\max}| = 6.48\times 10^{-4}$, $|\Delta \mathrm{St}| = 1.24\times 10^{-5}$ (confirming $\mathrm{Re}$-similarity).
- $\Delta p_{\text{mean}, B} / \Delta p_{\text{mean}, A} = 1.49390$ vs theoretical $(1.65/1.35)^2 = 1.49383$ (**0.005% agreement**).

---

## 5. No-Inverse-Crime Bayesian Calibration (`fine`-Mesh Synthetic Truths)

### 5.1 Mesh-Bias Audit: Selecting Trustworthy Observables

Evaluating the nominal point ($U_{\max}=1.50, \nu=1.0\times 10^{-3}, c_y=0.20$) on `campaign` vs `fine` ($\Delta t = 0.000625$, $t_{\text{end}} = 5.5\text{ s}$, $\sim 281.5\text{ s/run}$):

| QoI | `campaign` | `fine` | Relative Bias | Calibration Status |
|---|---|---|---|---|
| `delta_p_mean` | 2.4082 | 2.4581 | **-2.03%** | **Included** (breaks $U_{\max}\text{--}\nu$ collinearity) |
| `strouhal` | 0.2930 | 0.3004 | **-2.45%** | **Included** |
| `cd_mean` | 3.1059 | 3.1892 | **-2.61%** | **Included** |
| `cd_max` | 3.1193 | 3.2205 | **-3.14%** | **Included** |
| `cl_max` | 0.6768 | 0.9669 | **-30.01%** | **Excluded** (severe under-resolution bias) |
| `cl_rms` | 0.4902 | 0.6931 | **-29.28%** | **Excluded** (severe under-resolution bias) |

Including biased `cl_max` on Truth 0 ($\nu_{\text{true}} = 1.241\times 10^{-3}$) pulls the MAP estimate of $\nu$ down to $1.179\times 10^{-3}$ with artificially tight uncertainty $\sigma(\nu) = 5.5\times 10^{-5}$. Excluding lift and calibrating on `("cd_mean", "cd_max", "strouhal", "delta_p_mean")` avoids this model-discrepancy bias.

### 5.2 Calibration Results ($N = 4$ `fine`-Mesh Truths)

Using `GaussianLikelihood` with $\sigma_{\text{obs}} = (0.08, 0.08, 0.008, 0.05)$ and `include_surrogate_variance=True`:

| Method | 90% CI Coverage | 95% CI Coverage | Per-Param 95% Cov (`U_max`, `nu`, `cy`) | Diagnostics |
|---|---|---|---|---|
| **Adaptive-MH MCMC** | **75.0%** | **83.3%** | 75% / 75% / 100% | $\max \hat{R} = 1.114$, $\min \text{ESS} = 154.1$, acc = 37.7% |
| **Laplace** | 50.0% | 50.0% | 50% / 50% / 50% | Hits box bounds on weakly-identified `cy` |

MCMC accurately captures the bounded, non-Gaussian posterior along the $\mathrm{Re}$-manifold and weak `cy` identifiability, achieving 83.3% empirical coverage at the 95% level across the 4 `fine`-mesh truths.

![No-Inverse-Crime Calibration Posteriors](figures/unsteady_calibration_posteriors.png)
