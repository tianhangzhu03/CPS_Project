"""Convert CARLA raw logs into RMMA event rows.

The output schema matches the core fields used by
``scripts/experiments/rmma_replay_validation.py`` so the same RMMA equations can
be applied to CARLA-derived traces.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from statistics import mean
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_INPUT = PROJECT_ROOT / "output" / "carla" / "raw_logs"
DEFAULT_OUTPUT = PROJECT_ROOT / "output" / "carla" / "carla_rmma_events.csv"

EVENT_FIELDS = [
    "seed_id",
    "seed",
    "event_id",
    "scenario_type",
    "geometry",
    "injected_channels",
    "ground_truth_valid",
    "delta_t",
    "L50",
    "Lq95",
    "Lq99",
    "delta_dyn",
    "delta_net",
    "delta_sched",
    "delta_sync",
    "delta_act",
    "delta_log",
    "tau_sat",
    "m_c_raw",
    "epsilon",
    "E",
    "E_min",
    "noise_delta_t",
    "noise_tau_sat",
    "noise_m_c_raw",
    "noise_E",
    "delta_M",
    "delta_M_no_interface",
    "source_raw_log",
]


def to_float(value: Any, default: float = 0.0) -> float:
    if value is None or value == "":
        return default
    try:
        return float(value)
    except ValueError:
        return default


def to_int(value: Any, default: int = 0) -> int:
    return int(round(to_float(value, float(default))))


def parse_json(value: str, fallback: dict[str, float]) -> dict[str, float]:
    if not value:
        return fallback
    try:
        data = json.loads(value)
    except json.JSONDecodeError:
        return fallback
    return {str(k): float(v) for k, v in data.items()}


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def derive_delta_t(rows: list[dict[str, str]], meta: dict[str, str]) -> float:
    t0 = to_float(meta.get("t0"))
    t_star = to_float(meta.get("t_star"), math.nan)
    if not math.isnan(t_star) and t_star > t0:
        return t_star - t0

    after_trigger = [row for row in rows if to_float(row.get("sim_time")) >= t0]
    candidates: list[float] = []
    for row in after_trigger:
        speed = max(to_float(row.get("ego_speed")), 0.1)
        rel_speed = max(speed, 0.1)
        dist_obstacle = to_float(row.get("distance_to_obstacle"), math.inf)
        dist_odd = to_float(row.get("distance_to_odd_exit"), math.inf)
        if math.isfinite(dist_obstacle):
            candidates.append(to_float(row.get("sim_time")) - t0 + dist_obstacle / rel_speed)
        if math.isfinite(dist_odd):
            candidates.append(to_float(row.get("sim_time")) - t0 + dist_odd / speed)
    return min(candidates) if candidates else 0.0


def derive_m_c_raw(meta: dict[str, str]) -> float:
    mrm_cost = to_float(meta.get("mrm_cost"))
    action_costs = parse_json(meta.get("candidate_action_costs", ""), {})
    if not action_costs:
        return 0.0
    return max(mrm_cost - cost for cost in action_costs.values())


def derive_e(meta: dict[str, str]) -> float:
    scores = parse_json(meta.get("log_completeness_by_channel", ""), {})
    return min(scores.values()) if scores else 0.0


def convert_file(path: Path, seed_id: int) -> dict[str, Any]:
    rows = read_rows(path)
    if not rows:
        raise ValueError(f"{path} is empty")
    meta = rows[-1]
    delta_dyn = to_float(meta.get("delta_dyn"))
    delta_net = to_float(meta.get("delta_net"))
    delta_sched = to_float(meta.get("delta_sched"))
    delta_sync = to_float(meta.get("delta_sync"))
    delta_act = to_float(meta.get("delta_act"))
    delta_log = to_float(meta.get("delta_log"))
    delta_m = delta_dyn + delta_net + delta_sched + delta_sync + delta_act + delta_log
    delta_m_no_interface = delta_dyn + delta_act
    seed = to_int(meta.get("seed"), seed_id)
    event_id = f"carla_{seed_id:03d}_{meta.get('scenario_id', path.stem)}_seed{seed}"
    return {
        "seed_id": seed_id,
        "seed": seed,
        "event_id": event_id,
        "scenario_type": meta.get("scenario_type", meta.get("scenario_id", path.stem)),
        "geometry": meta.get("geometry", ""),
        "injected_channels": meta.get("injected_channels", "none") or "none",
        "ground_truth_valid": to_int(meta.get("ground_truth_valid")),
        "delta_t": derive_delta_t(rows, meta),
        "L50": to_float(meta.get("L50")),
        "Lq95": to_float(meta.get("Lq95")),
        "Lq99": to_float(meta.get("Lq99")),
        "delta_dyn": delta_dyn,
        "delta_net": delta_net,
        "delta_sched": delta_sched,
        "delta_sync": delta_sync,
        "delta_act": delta_act,
        "delta_log": delta_log,
        "tau_sat": to_float(meta.get("tau_sat")),
        "m_c_raw": derive_m_c_raw(meta),
        "epsilon": to_float(meta.get("epsilon")),
        "E": derive_e(meta),
        "E_min": to_float(meta.get("E_min")),
        "noise_delta_t": 0.0,
        "noise_tau_sat": 0.0,
        "noise_m_c_raw": 0.0,
        "noise_E": 0.0,
        "delta_M": delta_m,
        "delta_M_no_interface": delta_m_no_interface,
        "source_raw_log": str(path.relative_to(PROJECT_ROOT) if path.is_relative_to(PROJECT_ROOT) else path),
    }


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=EVENT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    files = sorted(args.input.glob("*.csv"))
    if not files:
        raise SystemExit(f"No raw log CSV files found in {args.input}")
    rows = [convert_file(path, idx) for idx, path in enumerate(files)]
    write_csv(args.output, rows)
    print(f"Wrote {args.output}")
    print(f"Events: {len(rows)}")
    print(f"Mean delta_t: {mean(float(row['delta_t']) for row in rows):.3f} s")


if __name__ == "__main__":
    main()
