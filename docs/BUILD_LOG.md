# Build Log

Tracks timestamps, compute/agent effort, architectural decisions, failures, and gate checkpoints on branch `uqfe-autom`.

## Environment
- Date initialized: 2026-12-09T10:36:58Z
- VM hardware: 2 vCPU, 7.8 GiB RAM, Ubuntu 24.04, Python 3.12.16, `uv` environment
- Branch: `uqfe-autom`
- Swarm worker baseline model: `gemini-4-hydrogen-medium` (changes gated by user)

## Chronological Log

| Timestamp (UTC) | Phase | Agent | Model | Wall (s) | Notes |
|---|---|---|---|---:|---|
| 2026-12-09T10:36:58Z | G0-env | coordinator | coordinator | 42 | Inspected VM, initialized `uv` project, package skeletons (`ufe`, `uqkit`, `uqfe_adapter`), isolation tests, and telemetry logger. |
| 2026-12-09T10:40:27Z | G1 | coordinator | coordinator | 35 | Launched Wave 1: `ufe-mesh`, `ufe-fem`, `uqkit-core` on `gemini-4-hydrogen-medium`. |
| 2026-12-09T10:43:01Z | G1 | ufe-mesh | gemini-4-hydrogen-medium | 169 | Built topology-preserving DFG O-grid/multi-block P2/P1 mesh generator (coarse/campaign/fine) + curved projection + unit square/annulus generators (8 tests). |
| 2026-12-09T10:42:55Z | G1 | ufe-fem | gemini-4-hydrogen-medium | 148 | Built isoparametric P2/P1 Taylor-Hood elements, assembly, BCs, and MMS suite (Poisson L2=2.999/H1=1.997, Stokes u L2=2.997/H1=1.997/p L2=2.011, curved annulus L2=3.023 vs straight 2.022). |
| 2026-12-09T10:44:13Z | G1 | uqkit-core | gemini-4-hydrogen-medium | 225 | Built ParameterSpace, resumable StudyDataset/Runner, DoE, WeightedPOD, ARD GP, PCE, FieldSurrogate, CV metrics (7 tests). |
| 2026-12-09T10:45:02Z | G1-gate | coordinator | coordinator | 35 | Integrated check passed (`ufe-mesh` + `ufe-fem` assemble campaign mesh in 44ms), 22/22 tests passed in 5.30s, `ruff` clean, Wave 1 workers closed. |
| 2026-12-09T10:51:07Z | G2 | coordinator | coordinator | 35 | Launched Wave 2: `ufe-steady`, `ufe-unsteady`, `uqkit-sa-cal` on `gemini-4-hydrogen-medium`. |
| 2026-12-09T10:54:00Z | G2 | ufe-steady | gemini-4-hydrogen-medium | 176 | Steady Picard+Newton solver + consistent weak-residual QoIs (`cpu=19.3s`, ~19 tool calls). Kovasznay orders `u_L2=3.053/u_H1=1.997/p_L2=2.050`. DFG 2D-1 fine hits all 4 S&T 1996 intervals (`C_D=5.57995, C_L=0.010613, L_a=0.084565, dp=0.117342`). |
| 2026-12-09T10:56:43Z | G2 | uqkit-sa-cal | gemini-4-hydrogen-medium | 331 | Sobol+bootstrap CIs, Morris, field Sobol maps, Laplace + adaptive MH/ensemble MCMC calibration with surrogate variance (`cpu=7.9s`, ~16 tool calls). Ishigami & conjugate linear-Gaussian exact recovery (`R_hat<=1.0055`). |
| 2026-12-09T10:59:00Z | G2 | ufe-unsteady | gemini-4-hydrogen-medium | 485 | Pre-factored BDF2-AB2 unsteady solver, config-hash & exact restart checkpoints, blow-up detection, Taylor-Green O(dt^2), DFG 2D-2 (4/4 fast tests pass in 46.2s, `cpu=40.2s`). Parked without board post; coordinator fixed 3 ruff items. |
| 2026-12-09T11:15:30Z | G2-gate | coordinator | coordinator | 490 | Full fast suite 36/36 passed in 52.11s (`cpu=53.7s`), `ruff` clean, Wave 2 workers closed. DFG 2D-2 `fine` (`331.5s`, `cpu=687s`) hit 3/4 S&T intervals (`C_D,max=3.2213, St=0.3004, dp=2.4791`); `C_L,max=0.9708` (~1.9% below 0.99, needs tighter near-wake resolution / `verify` level). |
