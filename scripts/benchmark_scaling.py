"""Lightweight scaling benchmark for SteadyCylinderModel (1 vs 2 workers) + 14-core extrapolation."""

from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path
from typing import Any

from uqfe_adapter import SteadyCylinderModel
from uqkit.dataset import RunStatus, StudyRunner
from uqkit.doe import sample_sobol
from uqkit.space import Parameter, ParameterSpace


def _build_samples(n_runs: int) -> list[dict[str, float]]:
    space = ParameterSpace(
        [
            Parameter("U_max", "uniform", (0.22, 0.38)),
            Parameter("nu", "uniform", (8.5e-4, 1.25e-3)),
            Parameter("cy", "uniform", (0.185, 0.215)),
            Parameter("rx", "uniform", (0.045, 0.055)),
        ]
    )
    x = sample_sobol(space, n_runs, seed=2026)
    samples: list[dict[str, float]] = []
    for row in x:
        samples.append(
            {
                "U_max": float(row[0]),
                "nu": float(row[1]),
                "cx": 0.20,
                "cy": float(row[2]),
                "rx": float(row[3]),
                "ry": float(row[3]),
                "angle": 0.0,
            }
        )
    return samples


def run_benchmark(n_runs: int = 6) -> dict[str, Any]:
    """Run SteadyCylinderModel on campaign mesh with 1 and 2 workers."""
    samples = _build_samples(n_runs)
    model = SteadyCylinderModel(level="campaign", include_fields=True)

    # Warm up Numba JIT / BLAS once before timing so compile overhead is excluded
    _ = model(samples[0])

    timings: dict[int, dict[str, float]] = {}
    for workers in (1, 2):
        t0 = time.perf_counter()
        runner = StudyRunner(model, max_workers=workers)
        ds = runner.run(samples)
        wall_s = time.perf_counter() - t0

        n_ok = sum(1 for s in ds.statuses if s == RunStatus.OK)
        if n_ok != n_runs:
            raise RuntimeError(f"Expected {n_runs} OK runs, got {n_ok} for workers={workers}")

        mean_eval_s = float(sum(ds.runtimes_s) / len(ds.runtimes_s))
        timings[workers] = {
            "wall_s": wall_s,
            "s_per_run": wall_s / n_runs,
            "runs_per_s": n_runs / wall_s,
            "mean_eval_s": mean_eval_s,
        }

    t1 = timings[1]["wall_s"]
    t2 = timings[2]["wall_s"]
    speedup_2 = t1 / t2
    eff_2 = speedup_2 / 2.0

    # Extrapolation to a 14-core / 16 GB workstation (OPENBLAS_NUM_THREADS=1):
    # - Steady campaign run: ~t1 / n_runs per single-core eval
    # - Unsteady campaign run (e.g. dt=0.00125, t_end=6.0, 4800 steps): ~25 s single-core
    # - Conservative 14-worker parallel efficiency: 0.75 (accounts for memory-bandwidth contention)
    ws_cores = 14
    ws_eff = 0.75
    steady_s_per_run_1c = timings[1]["s_per_run"]
    steady_ws_runs_per_s = (ws_cores * ws_eff) / steady_s_per_run_1c

    unsteady_s_per_run_1c = 25.0
    unsteady_ws_runs_per_s = (ws_cores * ws_eff) / unsteady_s_per_run_1c

    return {
        "n_runs": n_runs,
        "env": {
            "OPENBLAS_NUM_THREADS": os.environ.get("OPENBLAS_NUM_THREADS", ""),
            "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS", ""),
        },
        "workers_1": timings[1],
        "workers_2": timings[2],
        "speedup_2": speedup_2,
        "efficiency_2": eff_2,
        "workstation_14core_extrapolation": {
            "cores": ws_cores,
            "assumed_parallel_efficiency": ws_eff,
            "steady_campaign_s_per_run_1core": steady_s_per_run_1c,
            "steady_runs_per_hour": steady_ws_runs_per_s * 3600.0,
            "steady_runs_per_day": steady_ws_runs_per_s * 86400.0,
            "unsteady_campaign_s_per_run_1core_est": unsteady_s_per_run_1c,
            "unsteady_runs_per_hour": unsteady_ws_runs_per_s * 3600.0,
            "unsteady_runs_per_day": unsteady_ws_runs_per_s * 86400.0,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark SteadyCylinderModel scaling.")
    parser.add_argument("--n-runs", type=int, default=6, help="Number of steady campaign runs.")
    parser.add_argument("--json-out", type=Path, default=None, help="Optional JSON output path.")
    args = parser.parse_args()

    res = run_benchmark(n_runs=args.n_runs)
    w1 = res["workers_1"]
    w2 = res["workers_2"]
    ws = res["workstation_14core_extrapolation"]

    print("=== SteadyCylinderModel Scaling Benchmark (campaign mesh) ===")
    print(f"Runs: {res['n_runs']} | OPENBLAS_NUM_THREADS={res['env']['OPENBLAS_NUM_THREADS']!r} "
          f"OMP_NUM_THREADS={res['env']['OMP_NUM_THREADS']!r}")
    print(f"1 worker : wall={w1['wall_s']:.3f}s | {w1['s_per_run']:.3f} s/run | {w1['runs_per_s']:.3f} runs/s")
    print(f"2 workers: wall={w2['wall_s']:.3f}s | {w2['s_per_run']:.3f} s/run | {w2['runs_per_s']:.3f} runs/s")
    print(f"Speedup (2 vs 1): {res['speedup_2']:.3f}x | Parallel efficiency: {100.0 * res['efficiency_2']:.1f}%")
    print("\n=== 14-Core / 16 GB Workstation Extrapolation (eff=75%) ===")
    print(
        f"Steady   (campaign, {ws['steady_campaign_s_per_run_1core']:.2f} s/run 1-core): "
        f"~{ws['steady_runs_per_hour']:,.0f} runs/hour | ~{ws['steady_runs_per_day']:,.0f} runs/day"
    )
    print(
        f"Unsteady (campaign, ~{ws['unsteady_campaign_s_per_run_1core_est']:.1f} s/run 1-core): "
        f"~{ws['unsteady_runs_per_hour']:,.0f} runs/hour | ~{ws['unsteady_runs_per_day']:,.0f} runs/day"
    )

    if args.json_out is not None:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
