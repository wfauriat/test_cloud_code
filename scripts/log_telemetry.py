#!/usr/bin/env python3
"""Append and summarize timestamped build/compute/agent telemetry entries."""

from __future__ import annotations

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path

DEFAULT_LOG = Path(__file__).resolve().parents[1] / "docs" / "telemetry.jsonl"


def append_entry(args: argparse.Namespace) -> None:
    entry = {
        "timestamp_utc": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "phase": args.phase,
        "agent": args.agent,
        "model": args.model,
        "event": args.event,
        "wall_seconds": args.wall_seconds,
        "cpu_seconds": args.cpu_seconds,
        "notes": args.notes,
    }
    log_path = Path(args.log)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")
    print(json.dumps(entry))


def summarize(args: argparse.Namespace) -> None:
    log_path = Path(args.log)
    if not log_path.exists():
        print("No telemetry entries yet.")
        return
    entries = [json.loads(line) for line in log_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    total_wall = sum(e.get("wall_seconds") or 0.0 for e in entries)
    total_cpu = sum(e.get("cpu_seconds") or 0.0 for e in entries)
    by_agent: dict[str, dict[str, float | int | str]] = {}
    for e in entries:
        ag = e["agent"]
        rec = by_agent.setdefault(ag, {"model": e["model"], "events": 0, "wall_s": 0.0, "cpu_s": 0.0})
        rec["events"] = int(rec["events"]) + 1
        rec["wall_s"] = float(rec["wall_s"]) + float(e.get("wall_seconds") or 0.0)
        rec["cpu_s"] = float(rec["cpu_s"]) + float(e.get("cpu_seconds") or 0.0)
    print(f"Total entries: {len(entries)} | Aggregated wall_s: {total_wall:.1f} | Aggregated cpu_s: {total_cpu:.1f}")
    for ag, rec in sorted(by_agent.items()):
        print(f"  - {ag} ({rec['model']}): events={rec['events']}, wall_s={rec['wall_s']:.1f}, cpu_s={rec['cpu_s']:.1f}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build telemetry logger")
    parser.add_argument("--log", default=str(DEFAULT_LOG))
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add")
    p_add.add_argument("--phase", required=True)
    p_add.add_argument("--agent", required=True)
    p_add.add_argument("--model", required=True)
    p_add.add_argument("--event", required=True)
    p_add.add_argument("--wall-seconds", type=float, default=0.0)
    p_add.add_argument("--cpu-seconds", type=float, default=0.0)
    p_add.add_argument("--notes", default="")
    p_add.set_defaults(func=append_entry)

    p_sum = sub.add_parser("summary")
    p_sum.set_defaults(func=summarize)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
