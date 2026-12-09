# Verification & Benchmark Report (`uqfe`)

This document records the quantitative verification results across the finite-element solver ([`ufe`](../src/ufe/)), UQ library ([`uqkit`](../src/uqkit/)), and parallel scaling benchmarks.

---

## 1. Finite-Element Method-of-Manufactured-Solutions (MMS) Verification

All MMS and quadrature tests reside in [`tests/test_fem_mms.py`](../tests/test_fem_mms.py), [`tests/test_steady_dfg.py`](../tests/test_steady_dfg.py), and [`tests/test_unsteady_dfg.py`](../tests/test_unsteady_dfg.py).

| Test Case | Mesh / Refinement | Measured Convergence Orders | Expected | Status |
|---|---|---|---|---|
| **Quadrature Exactness** (`test_quadrature_exactness`) | Dunavant deg $1,2,4,5,6,8$; 1D Gauss deg 4 | Exact to $< 10^{-13}$ (2D) / $< 10^{-14}$ (1D) | Exact | PASS |
| **Newton Convection Jacobian** (`test_convection_jacobian_finite_difference`) | Unit square $4\times 4$ | Analytical vs FD $\text{atol}=10^{-6}, \text{rtol}=10^{-6}$ | Exact derivative | PASS |
| **Poisson $P_2$ MMS** (`test_mms_poisson_p2_convergence`) | $[0,1]^2$, $n \in \{4,8,16,32\}$ | **$L^2 = 2.999$**, **$H^1 = 1.997$** | $O(h^3)$ / $O(h^2)$ | PASS |
| **Stokes $P_2/P_1$ MMS** (`test_mms_stokes_p2_p1_convergence`) | $[0,1]^2$, $n \in \{4,8,16,32\}$ | **$\mathbf{u}\ L^2 = 2.997$**, **$\mathbf{u}\ H^1 = 1.997$**, **$p\ L^2 = 2.011$** | $O(h^3)$ / $O(h^2)$ / $O(h^2)$ | PASS |
| **Curved vs Straight Annulus** (`test_curved_boundary_restoration`) | $r \in [0.5, 1.0]$, $(n_r, n_\theta)$ up to $(16,128)$ | Straight: $L^2 = 2.022$ ($H^1 < 1.7$)<br>Curved $P_2$: **$L^2 = 3.023$**, **$H^1 > 1.95$** | Straight degrades; curved restores $O(h^3)$ | PASS |
| **Kovasznay Exact Steady NS** (`test_kovasznay_convergence`, $\mathrm{Re}=20$) | $[0,1]^2$, $n \in \{4,8,16\}$ | **$\mathbf{u}\ L^2 = 3.053$**, **$\mathbf{u}\ H^1 = 1.997$**, **$p\ L^2 = 2.050$** (residual $\le 10^{-11}$ in $\le 6$ iters) | $O(h^3)$ / $O(h^2)$ / $O(h^2)$ | PASS |
| **Taylor–Green Unsteady NS** (`test_taylor_green_temporal_order`, $\nu=0.05$) | $[0,1]^2$ ($16\times 16$), $\Delta t \in \{0.05, 0.025, 0.0125\}$ vs $\Delta t_{\text{ref}} = 0.0015625$ | **$O(\Delta t^2)$ temporal order $\ge 1.85$**; spatial+temporal error $< 10^{-4}$ | $O(\Delta t^2)$ | PASS |
| **Exact Restart & Config Hash** (`test_restart_and_config_hash_determinism`) | DFG `coarse`, 30 steps vs $15 + 15$ checkpoint | $\|\mathbf{u}_{\text{split}} - \mathbf{u}_{\text{cont}}\|_\infty < 10^{-12}$, $\|\Delta p\| < 10^{-12}$ | Machine precision | PASS |

---

## 2. DFG 2D-1 Steady Cylinder Benchmark ($\mathrm{Re} = 20$)

Reference intervals from **Schäfer & Turek (1996)** (consistent with **Nabh 1998** high-order reference: $C_D = 5.5795$, $C_L = 0.0106189$, $\Delta p = 0.117520$).

| Mesh Level | Triangles | $P_2$ / $P_1$ Nodes (NS DOFs) | Runtime (s) | $C_D$ | $C_L$ | $L_a$ | $\Delta p$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`coarse`** | 464 | 1,010 / 273 (2,293) | 0.390 | 5.686027 | 0.010302 | 0.078038 | 0.116084 |
| **`campaign`** | 1,856 | 3,876 / 1,010 (8,762) | 1.608 | 5.587576 | 0.010618 | 0.084376 | 0.116804 |
| **`fine`** | 7,168 | 14,656 / 3,744 (33,056) | ~11.8 | **5.579954** | **0.010613** | **0.084565** | **0.117342** |
| **S&T (1996) Bounds** | — | — | — | `[5.57, 5.59]` | `[0.0104, 0.0110]` | `[0.0842, 0.0852]` | `[0.1172, 0.1176]` |
| **`campaign` vs `fine` Dev.** | — | — | — | **+0.14%** | **+0.05%** | **-0.22%** | **-0.46%** |

- **`fine`** hits **all 4 Schäfer & Turek (1996) reference intervals** to high precision.
- **`campaign`** deviates from `fine` by **$< 0.5\%$** across all 4 QoIs at **$7.3\times$ lower cost** (`1.61 s` vs `11.8 s`), validating its use as the steady UQ campaign mesh.

---

## 3. DFG 2D-2 Unsteady Vortex-Shedding Benchmark ($\mathrm{Re} = 100$)

| Mesh Level | $\Delta t$ | $t_{\text{end}}$ | Runtime (s) | $C_{D,\max}$ | $C_{L,\max}$ | Strouhal $\mathrm{St}$ | $\Delta p$ |
|---|---|---|---|---:|---:|---:|---:|
| **`campaign`** (`test_dfg_2d2_campaign_shedding`) | `0.001` | `6.0` | ~30 | `[3.0, 3.3]` (PASS) | `[0.55, 1.10]` (PASS) | `[0.28, 0.31]` (PASS) | `[2.30, 2.60]` (PASS) |
| **`fine`** (`test_dfg_2d2_fine_schafer_turek`) | `0.000625` | `6.5` | 331.5 (687.8 CPU s) | **3.2213** | **0.9708** | **0.3004** | **2.4791** |
| **S&T (1996) Bounds** | — | — | — | `[3.22, 3.24]` | `[0.99, 1.01]` | `[0.295, 0.305]` | `[2.46, 2.50]` |

**Discretization Error Budget & `verify` Level Note:**
- On **`fine`** (`7,168` tris, `33,056` NS DOFs), 3 of 4 quantities ($C_{D,\max} = 3.2213$, $\mathrm{St} = 0.3004$, $\Delta p = 2.4791$) fall squarely inside the Schäfer & Turek (1996) intervals, while $C_{L,\max} = 0.9708$ is **~1.9% below** the lower bound `0.99` due to near-wake spatial resolution at $\mathrm{Re} = 100$.
- On **`campaign`**, the discretization error budget is wider (explicitly reflected in the fast test bounds $C_{L,\max} \in [0.55, 1.10]$), which is acceptable for UQ surrogate/sensitivity campaigns when paired with `fine` / `verify` reference checks.
- A higher-resolution **`verify`** mesh level (`11,840` triangles, `24,092` $P_2$ nodes, `6,126` $P_1$ nodes, `54,310` NS DOFs, `80` curved triangles, `topology_hash=4db738166357`) has been implemented and validated (`test_verify_mesh_level`) for tighter wake-resolution studies.

---

## 4. UQ Synthetic Known-Answer Verification (`uqkit`)

All UQ unit and known-answer tests reside in [`tests/test_uqkit_core.py`](../tests/test_uqkit_core.py), [`tests/test_uqkit_sa_cal.py`](../tests/test_uqkit_sa_cal.py), and [`tests/test_parametric_adapter.py`](../tests/test_parametric_adapter.py).

| Component | Known-Answer Test | Measured Verification Result | Status |
|---|---|---|---|
| **ParameterSpace** | Uniform, Normal, Lognormal, TruncNormal transforms + `log_pdf` | Round-trip `to_unit`/`to_reference` $< 10^{-10}$; `log_pdf` vs `scipy.stats` $< 10^{-12}$ | PASS |
| **StudyRunner / Dataset** | Parallel `max_workers=2`, `DIVERGED`, NaN $\to$ `FAILED`, resume | NaN downgraded to `FAILED`; resumed runs skip completed hashes | PASS |
| **WeightedPOD** | Non-uniform SPD weight matrix $W$ ($100\times$ vs $0.01\times$) | $\|\Phi^T W \Phi - I\|_\infty < 10^{-11}$; $W$-norm error strictly $<$ Euclidean PCA | PASS |
| **PCE (Legendre & Hermite)** | Degree-3 polynomial ($x_1, x_2$); analytic Sobol; sparse OMP | Max prediction error **$< 10^{-12}$** (Legendre) / **$< 10^{-11}$** (Hermite); exact mean ($1.0$), var ($6.0$), $S_1 = [1/6, 4/6]$ to $10^{-11}$ | PASS |
| **ARD Matérn-5/2 GP** | 2D Branin ($N=32$ Sobol); noisy 2D sinusoid ($N=64$) | Branin held-out $Q^2 > 0.95$; noisy 90%/95% coverage in $[0.80, 0.99]$ / $[0.85, 1.00]$ | PASS |
| **FieldSurrogate** | 2D parametric field with non-uniform $W$ | Held-out $Q^2 > 0.95$; 90%/95% coverage $\ge 0.75 / 0.80$ | PASS |
| **Ishigami Sobol Indices** | $N = 4096$, 300 bootstrap CIs | Analytic $S_1, S_T$ within $\le 0.03$ and inside 95% bootstrap CIs | PASS |
| **Morris Screening** | Linear + nonlinear + inactive ($30$ trajectories) | Inactive $\mu^* < 10^{-12}$; linear $\sigma < 10^{-10}$; exact ranking | PASS |
| **Field Sobol Maps** | Linear spatial blend $u(x) = \theta_0(1-x) + \theta_1 x$ | Direct & POD-surrogate maps match analytic $S_1$ at boundaries to $\le 0.03$ | PASS |
| **Conjugate Linear-Gaussian Calibration** | 2D Normal prior + 4D linear Gaussian likelihood + $\sigma_{\text{surr}}$ | Laplace exact to $< 10^{-4}$; Adaptive-MH $\hat{R} \le 1.0055$, $\text{ESS} = [979.3, 1475.8]$, mean/cov within $0.02 / 0.015$ | PASS |
| **Surrogate Variance Inflation** | Sparse 1D GP (`include_surrogate_variance=True` vs `False`) | Posterior $\sigma$ strictly larger when surrogate variance is included | PASS |
| **Parametric Geometry** | 108 combinations across `VALID_GEOMETRY_BOUNDS` | 108/108 identical `topology_hash`, $\min \det J \ge 2.80\times 10^{-5}$ | PASS |
| **Phase Invariance** | Synthetic periodic shedding shifted by arbitrary $\phi$ | `cd_mean/max/rms`, `cl_rms`, `strouhal`, `u_mean`, `tke_2d` invariant to phase | PASS |

---

## 5. Measured Cost, Parallel Scaling & Workstation Budget

Measured via [`scripts/benchmark_scaling.py`](../scripts/benchmark_scaling.py) on the 2-vCPU VM (`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`, 6 steady `campaign` runs with `include_fields=True`, excluding one-time Numba JIT warm-up):

| Workers | Total Wall Time (s) | Time / Run (s) | Throughput (runs/s) | Speedup | Parallel Efficiency |
|---:|---:|---:|---:|---:|---:|
| **1** | 9.741 | 1.624 | 0.616 | 1.000$\times$ | 100.0% |
| **2** | 7.725 | 1.288 | 0.777 | **1.261$\times$** | 63.1% *(shared 2-vCPU VM)* |

### 14-Core / 16 GB Workstation Extrapolation
Assuming 14 worker processes (`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`), conservative **75% parallel efficiency** (accounting for memory-bandwidth contention), and ~150 MB RAM per worker ($\sim 2.1\text{ GB} \ll 16\text{ GB}$ total):

| Regime & Mesh | 1-Core Time / Run | 14-Core Throughput (eff=75%) | 1-Hour Budget | 1-Day Budget |
|---|---:|---:|---:|---:|
| **Steady `campaign`** | 1.624 s | 6.47 runs/s | **~23,282 runs** | **~558,764 runs** |
| **Unsteady `campaign`** | ~25.0 s *(est.)* | 0.42 runs/s | **~1,512 runs** | **~36,288 runs** |
