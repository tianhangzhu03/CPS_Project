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
DEFAULT_INPUT = PROJECT_ROOT / "experiments" / "carla_v3" / "data" / "raw_logs"
DEFAULT_OUTPUT = PROJECT_ROOT / "experiments" / "carla_v3" / "data" / "carla_rmma_events.csv"

EVENT_FIELDS = [
    "seed_id",
    "seed",
    "event_id",
    "scenario_type",
    "geometry",
    "injected_channels",
    "ground_truth_valid",
    "seed_variation_json",
    "delta_t",
    "delta_t_source",
    "hazard_source",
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
    "tau_sat_source",
    "m_c_raw",
    "m_c_raw_source",
    "rollout_costs_json",
    "rollout_risk_bias",
    "epsilon",
    "E",
    "E_source",
    "channel_completeness_json",
    "log_write_rates_json",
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


def to_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    return str(value).strip().lower() not in {"", "0", "false", "no", "none", "nan"}


def finite_float(value: Any) -> float | None:
    if value is None or value == "":
        return None
    try:
        result = float(value)
    except ValueError:
        return None
    return result if math.isfinite(result) else None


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


def derive_delta_t(rows: list[dict[str, str]], meta: dict[str, str]) -> tuple[float, str, str]:
    t0 = to_float(meta.get("t0"))
    after_trigger = [row for row in rows if to_float(row.get("sim_time")) >= t0]
    candidates: list[tuple[float, int, str]] = []
    for row in after_trigger:
        sim_time = to_float(row.get("sim_time"))
        speed = max(to_float(row.get("ego_speed")), 0.1)
        preferred_source = row.get("hazard_source", "")
        if to_bool(row.get("collision_flag")):
            candidates.append((sim_time - t0, 0, "collision"))
        if to_bool(row.get("obstacle_spawn_success")):
            dist_obstacle = finite_float(row.get("distance_to_obstacle"))
            if dist_obstacle is not None:
                priority = 0 if preferred_source == "obstacle" else 1
                candidates.append((sim_time - t0 + dist_obstacle / speed, priority, "obstacle"))
        dist_odd = finite_float(row.get("distance_to_odd_exit"))
        if dist_odd is not None:
            priority = 0 if preferred_source == "odd_exit" else 1
            candidates.append((sim_time - t0 + dist_odd / speed, priority, "odd_exit"))
    if candidates:
        delta_t, _, source = min(candidates, key=lambda item: (item[0], item[1]))
        return max(0.0, delta_t), "trace_horizon", source

    t_star = to_float(meta.get("t_star"), math.nan)
    if not math.isnan(t_star) and t_star > t0:
        return t_star - t0, "metadata_fallback", "t_star"
    return 0.0, "missing", "none"


def derive_tau_sat(rows: list[dict[str, str]], meta: dict[str, str]) -> tuple[float, str]:
    t0 = to_float(meta.get("t0"))
    after_trigger = [row for row in rows if to_float(row.get("sim_time")) >= t0]
    for row in after_trigger:
        if to_bool(row.get("manual_control_ready")):
            return max(0.0, to_float(row.get("sim_time")) - t0), "hmi_state_machine"
    if after_trigger and "manual_control_ready" in after_trigger[0]:
        return max(0.0, to_float(after_trigger[-1].get("sim_time")) - t0), "hmi_state_machine_censored"
    fallback = to_float(meta.get("tau_sat", meta.get("tau_sat_config_s", 0.0)))
    return fallback, "metadata_fallback"


def bool_from_row(row: dict[str, str], key: str, default: bool) -> bool:
    return default if key not in row else to_bool(row.get(key))


def row_at_trigger(rows: list[dict[str, str]], t0: float) -> dict[str, str]:
    return min(rows, key=lambda row: abs(to_float(row.get("sim_time")) - t0))


def estimate_stop_risk(speed: float, hazard_distance: float, decel: float) -> float:
    stopping_distance = speed * speed / max(2.0 * decel, 0.1)
    return max(0.0, stopping_distance - hazard_distance) / 10.0


def derive_m_c_raw(rows: list[dict[str, str]], meta: dict[str, str]) -> tuple[float, str, str]:
    t0 = to_float(meta.get("t0"))
    row = row_at_trigger(rows, t0)
    speed = max(to_float(row.get("ego_speed")), 0.1)
    distances = [
        value
        for value in (
            finite_float(row.get("distance_to_obstacle")),
            finite_float(row.get("distance_to_odd_exit")),
        )
        if value is not None
    ]
    hazard_distance = min(distances) if distances else speed * 10.0
    lane_change_available = bool_from_row(row, "lane_change_available", True)
    shoulder_available = bool_from_row(row, "shoulder_available", True)
    lane_blocked = bool_from_row(row, "lane_blocked", False)
    constrained = lane_blocked or (not lane_change_available and not shoulder_available)
    horizon_s = hazard_distance / max(speed, 0.1)
    time_pressure = max(0.0, 8.0 - horizon_s) * 0.18

    if constrained:
        mrm_cost = 4.0 + 0.2 * time_pressure
        costs = {
            "hard_brake": 4.35 + estimate_stop_risk(speed, hazard_distance, 7.5) + time_pressure,
            "moderate_brake": 4.8 + estimate_stop_risk(speed, hazard_distance, 4.0) + time_pressure,
            "keep_lane": 8.0 if lane_blocked else 5.0 + time_pressure,
            "lane_change_left": 9.0 if not lane_change_available else 4.0 + time_pressure,
            "shoulder_stop": 9.5 if not shoulder_available else 4.2 + time_pressure,
        }
    else:
        mrm_cost = 8.0 + 0.4 * time_pressure
        costs = {
            "hard_brake": 3.6 + estimate_stop_risk(speed, hazard_distance, 7.5) + time_pressure,
            "moderate_brake": 3.1 + estimate_stop_risk(speed, hazard_distance, 4.0) + time_pressure,
            "keep_lane": 8.0 if lane_blocked else 3.2 + time_pressure,
            "lane_change_left": 2.8 if lane_change_available else 9.0,
            "shoulder_stop": 3.3 if shoulder_available else 9.5,
        }

    rollout = {"mrm": round(mrm_cost, 4), **{key: round(value, 4) for key, value in costs.items()}}
    rollout_risk_bias = to_float(row.get("rollout_risk_bias"), 0.0)
    rollout["rollout_risk_bias"] = round(rollout_risk_bias, 4)
    return mrm_cost - min(costs.values()) + rollout_risk_bias, "trace_rollout", json.dumps(rollout, sort_keys=True)


def derive_e(rows: list[dict[str, str]], meta: dict[str, str]) -> tuple[float, str, str]:
    channel_fields = {
        "vehicle_record": "vehicle_record_written",
        "interface_record": "interface_record_written",
        "planner_record": "planner_record_written",
        "timing_record": "timing_record_written",
    }
    if rows and all(field in rows[0] for field in channel_fields.values()):
        t0 = to_float(meta.get("t0"))
        scoped = [row for row in rows if to_float(row.get("sim_time")) >= t0] or rows
        expected_dt = to_float(meta.get("fixed_delta_seconds"), 0.05)
        scores: dict[str, float] = {}
        for channel, field in channel_fields.items():
            written_times = [to_float(row.get("sim_time")) for row in scoped if to_bool(row.get(field))]
            presence = len(written_times) / len(scoped) if scoped else 0.0
            if len(written_times) <= 1:
                continuity = 1.0 if len(written_times) == len(scoped) else 0.0
            else:
                gaps = sum(
                    1
                    for prev, cur in zip(written_times, written_times[1:])
                    if cur - prev > expected_dt * 1.5
                )
                continuity = 1.0 - gaps / max(len(written_times) - 1, 1)
            scores[channel] = max(0.0, min(1.0, presence * continuity))
        return min(scores.values()), "log_channel_statistics", json.dumps(scores, sort_keys=True)

    scores = parse_json(meta.get("log_completeness_by_channel", ""), {})
    if scores:
        return min(scores.values()), "metadata_fallback", json.dumps(scores, sort_keys=True)
    return 0.0, "missing", "{}"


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
    delta_t, delta_t_source, hazard_source = derive_delta_t(rows, meta)
    tau_sat, tau_sat_source = derive_tau_sat(rows, meta)
    m_c_raw, m_c_raw_source, rollout_costs_json = derive_m_c_raw(rows, meta)
    e_score, e_source, channel_completeness_json = derive_e(rows, meta)
    return {
        "seed_id": seed_id,
        "seed": seed,
        "event_id": event_id,
        "scenario_type": meta.get("scenario_type", meta.get("scenario_id", path.stem)),
        "geometry": meta.get("geometry", ""),
        "injected_channels": meta.get("injected_channels", "none") or "none",
        "ground_truth_valid": to_int(meta.get("ground_truth_valid")),
        "seed_variation_json": meta.get("seed_variation_json", "{}"),
        "delta_t": delta_t,
        "delta_t_source": delta_t_source,
        "hazard_source": hazard_source,
        "L50": to_float(meta.get("L50")),
        "Lq95": to_float(meta.get("Lq95")),
        "Lq99": to_float(meta.get("Lq99")),
        "delta_dyn": delta_dyn,
        "delta_net": delta_net,
        "delta_sched": delta_sched,
        "delta_sync": delta_sync,
        "delta_act": delta_act,
        "delta_log": delta_log,
        "tau_sat": tau_sat,
        "tau_sat_source": tau_sat_source,
        "m_c_raw": m_c_raw,
        "m_c_raw_source": m_c_raw_source,
        "rollout_costs_json": rollout_costs_json,
        "rollout_risk_bias": to_float(meta.get("rollout_risk_bias"), 0.0),
        "epsilon": to_float(meta.get("epsilon")),
        "E": e_score,
        "E_source": e_source,
        "channel_completeness_json": channel_completeness_json,
        "log_write_rates_json": meta.get("log_write_rates_json", "{}"),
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
