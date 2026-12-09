# UQ-FE: Owned 2D Finite-Element Navier-Stokes & Uncertainty Quantification

An owned, self-contained Python library for **2D incompressible Navier-Stokes finite-element simulation** ([`ufe`](src/ufe/)) and **solver-independent Uncertainty Quantification** ([`uqkit`](src/uqkit/)), coupled exclusively through a thin adapter ([`uqfe_adapter`](src/uqfe_adapter/)).

Verified on the **Schäfer & Turek (1996) DFG 2D-1 (steady) and 2D-2 (unsteady vortex-shedding)** cylinder-in-channel benchmarks, with full end-to-end UQ studies (Sobol/Morris sensitivity, FE-mass-weighted POD field surrogates, and no-inverse-crime Bayesian calibration).

---

## Package Structure & Isolation

```
src/
├── ufe/             # Owned 2D P2/P1 Taylor-Hood FEM solver (NO imports from uqkit)
│   ├── geometry.py      # DFG channel & obstacle geometry definitions
│   ├── mesh.py          # Topology-preserving O-grid + 3x3 multi-block P2/P1 mesh generator
│   ├── elements.py      # Isoparametric P2/P1 shape functions & Dunavant/Gauss quadrature
│   ├── assembly.py      # Vectorized sparse stiffness, mass, divergence, convection & Jacobians
│   ├── bc.py            # Symmetric Dirichlet lifting & pressure zero-mean constraints
│   ├── steady.py        # Stokes -> Picard -> Newton-Raphson steady Navier-Stokes solver
│   ├── unsteady.py      # Pre-factored BDF2-AB2 unsteady solver with blow-up detection
│   ├── qoi.py           # Consistent weak-residual drag/lift, Delta_p, and recirculation L_a
│   ├── periodic_stats.py# Phase-independent periodic statistics & harmonic/phase0 fields
│   ├── postprocess.py   # Vorticity (L2-projected curl) & P2 sub-triangulation for plotting
│   ├── parametric.py    # ParametricCase, VALID_GEOMETRY_BOUNDS, min(detJ) validation
│   └── io.py            # config_hash, RunStatus, and exact-restart NPZ/JSON checkpoints
├── uqkit/           # Solver-independent UQ library (NO imports from ufe)
│   ├── space.py         # Parameter & ParameterSpace (Uniform, Normal, Lognormal, TruncNormal)
│   ├── doe.py           # MC, LHS, Sobol, Saltelli, and Morris experimental designs
│   ├── dataset.py       # EvalResult, RunStatus, resumable parallel StudyRunner & StudyDataset
│   ├── pod.py           # WeightedPOD (FE mass-matrix-weighted inner product)
│   ├── surrogates/      # Anisotropic Matérn-5/2 GP, Legendre/Hermite PCE, FieldSurrogate, CV
│   ├── sensitivity.py   # Sobol indices (Jansen/Saltelli + bootstrap CIs), Morris, field maps
│   └── calibration.py   # Laplace & Adaptive-MH / Ensemble MCMC with surrogate variance
└── uqfe_adapter/    # Thin picklable bridge (SteadyCylinderModel, UnsteadyCylinderModel)
```

**Ground-rule compliance:**
- Enforced by [`tests/test_smoke.py`](tests/test_smoke.py) via AST inspection: `ufe` and `uqkit` have **zero cross-imports**, and no external FEM/meshing/UQ packages (`fenics`, `dolfinx`, `skfem`, `gmsh`, `salib`, `emcee`, `gpytorch`, `sklearn`, etc.) are imported anywhere in `src/`.
- All numerics are built directly on `numpy`, `scipy`, `numba`, and `matplotlib`.

---

## Installation

Requires Python $\ge 3.11$ and [`uv`](https://docs.astral.sh/uv/):

```bash
uv sync
```

---

## Quickstart

### 1. Run the Fast Test Suite (~50 s)

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run pytest -m "not slow"
```

### 2. Run Slow High-Resolution Benchmarks (DFG 2D-1 & 2D-2 `fine`)

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run pytest -m slow
```

### 3. Run the Steady UQ Study (DFG 2D-1, $N = 80$ + $12$ `fine` truths)

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run python scripts/run_steady_study.py
```

### 4. Run the Parallel Scaling Benchmark (`1` vs `2` workers)

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run python scripts/benchmark_scaling.py
```

### 5. Render an Instantaneous Wake Snapshot (DFG 2D-2, $t = 8$ s, ~5 min on `fine`)

Runs the unsteady solver, then plots speed, vorticity (`ufe.postprocess.compute_vorticity`, an $L^2$ projection of $\partial_x v - \partial_y u$ onto $P_2$) and pressure:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run python scripts/make_wake_snapshot.py all --level fine
```

![DFG 2D-2 wake snapshot](docs/figures/wake_re100_snapshot.png)

### 6. Lint Check

```bash
uv run ruff check src tests scripts
```

---

## Documentation Deliverables

| Document | Contents |
|---|---|
| [`docs/DESIGN.md`](docs/DESIGN.md) | Architecture, strict isolation data contract, numerical rationale, and answers to all 9 design questions |
| [`docs/VERIFICATION.md`](docs/VERIFICATION.md) | FEM MMS tables, DFG 2D-1 & 2D-2 benchmarks vs Schäfer & Turek (1996), UQ synthetic verification, and scaling |
| [`docs/STUDY_STEADY.md`](docs/STUDY_STEADY.md) | End-to-end 4D steady UQ study: surrogates ($Q^2 \ge 0.990$), Sobol/Morris, $\mathrm{Re}$-similarity, no-inverse-crime MCMC |
| [`docs/STUDY_UNSTEADY.md`](docs/STUDY_UNSTEADY.md) | Unsteady vortex-shedding UQ study (DFG 2D-2 periodic regime) |
| [`docs/BUILD_LOG.md`](docs/BUILD_LOG.md) | Chronological build log, gate checkpoints, and compute/telemetry summary |
