"""Minimal CARLA replay-trace probe for RMMA event extraction.

This script is intentionally small. It is a trace generator for controlled
handoff scenes, not a full ADS stack. Use ``--dry-run`` to generate deterministic
pipeline-smoke logs without starting CARLA; those logs must not be reported as
CARLA results.

Typical usage after starting CARLA 0.9.16:

  .venv-carla/Scripts/python scripts/experiments/carla/carla_rmma_probe.py

Pipeline smoke test without CARLA:

  .venv-carla/Scripts/python scripts/experiments/carla/carla_rmma_probe.py --dry-run --output tmp/carla_smoke/raw_logs
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
from pathlib import Path
from typing import Any

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_SCENARIOS = PROJECT_ROOT / "scripts" / "experiments" / "carla" / "scenarios.yaml"
DEFAULT_OUTPUT = PROJECT_ROOT / "experiments" / "carla_v3" / "data" / "raw_logs"

RAW_FIELDS = [
    "frame",
    "sim_time",
    "ego_x",
    "ego_y",
    "ego_z",
    "ego_yaw",
    "ego_speed",
    "ego_accel",
    "ego_control_throttle",
    "ego_control_brake",
    "ego_control_steer",
    "lane_id",
    "road_id",
    "junction_flag",
    "weather_id",
    "distance_to_obstacle",
    "distance_to_odd_exit",
    "ego_progress_m",
    "ego_replay_mode",
    "hazard_source",
    "obstacle_spawn_success",
    "obstacle_actor_id",
    "obstacle_x",
    "obstacle_y",
    "obstacle_z",
    "obstacle_route_s",
    "min_distance_to_obstacle",
    "collision_flag",
    "collision_semantics",
    "lane_invasion_flag",
    "offroad_flag",
    "trigger_flag",
    "vehicle_record_written",
    "interface_record_written",
    "planner_record_written",
    "timing_record_written",
    "hmi_alert_active",
    "driver_gaze_available",
    "manual_control_ready",
    "lane_change_available",
    "shoulder_available",
    "lane_blocked",
    "scenario_id",
    "scenario_type",
    "seed",
    "seed_variation_json",
    "t0",
    "t_star",
    "tau_sat_config_s",
    "log_completeness_by_channel",
    "missing_log_channel",
    "candidate_action_costs",
    "mrm_cost",
    "manual_control_ready_delay_s",
    "driver_gaze_latency_s",
    "control_profile",
    "rollout_risk_bias",
    "log_write_rates_json",
    "geometry",
    "injected_channels",
    "ground_truth_valid",
    "L50",
    "Lq95",
    "Lq99",
    "delta_dyn",
    "delta_net",
    "delta_sched",
    "delta_sync",
    "delta_act",
    "delta_log",
    "epsilon",
    "E_min",
]


def load_scenarios(path: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    defaults = data.get("defaults", {})
    scenarios = []
    for scenario in data.get("scenarios", []):
        merged = {**defaults, **scenario}
        merged["evidence_scores"] = {
            **defaults.get("evidence_scores", {}),
            **scenario.get("evidence_scores", {}),
        }
        scenarios.append(merged)
    return defaults, scenarios


def as_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def split_channels(value: Any) -> set[str]:
    if value is None:
        return set()
    return {part.strip() for part in str(value).replace("+", ",").split(",") if part.strip()}


def truthy(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    return str(value).strip().lower() not in {"", "0", "false", "no", "none"}


def clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(upper, value))


def jittered(rng: random.Random, base: Any, span: Any, *, lower: float | None = None) -> float:
    value = float(base) + rng.uniform(-float(span), float(span))
    return max(value, lower) if lower is not None else value


def seed_rng(scenario: dict[str, Any], seed: int) -> random.Random:
    return random.Random(f"{scenario['id']}:{seed}")


def log_write_rates(scenario: dict[str, Any], rng: random.Random) -> dict[str, float]:
    missing = split_channels(scenario.get("missing_log_channel", ""))
    evidence_scores = scenario.get("evidence_scores", {})
    present_rate = float(scenario.get("log_present_rate", 0.992))
    present_jitter = float(scenario.get("log_present_rate_jitter", 0.006))
    missing_rate = float(scenario.get("log_missing_rate", 0.080))
    missing_jitter = float(scenario.get("log_missing_rate_jitter", 0.025))
    rates: dict[str, float] = {}
    for channel in ("vehicle_record", "interface_record", "planner_record", "timing_record"):
        score = float(evidence_scores.get(channel, 1.0))
        if channel in missing or score <= 0.0:
            rates[channel] = clamp(missing_rate + rng.uniform(-missing_jitter, missing_jitter), 0.0, 0.35)
        else:
            rates[channel] = clamp(present_rate + rng.uniform(-present_jitter, present_jitter), 0.90, 1.0)
    return rates


def apply_seed_variation(scenario: dict[str, Any], seed: int) -> dict[str, Any]:
    rng = seed_rng(scenario, seed)
    varied = {**scenario}
    varied["evidence_scores"] = dict(scenario.get("evidence_scores", {}))

    speed_span = float(scenario.get("seed_speed_jitter_mps", 0.45))
    obstacle_span = float(scenario.get("seed_obstacle_jitter_m", 2.5))
    odd_span = float(scenario.get("seed_odd_exit_jitter_m", 2.5))
    trigger_span = float(scenario.get("seed_trigger_jitter_s", 0.15))
    ready_span = float(scenario.get("seed_ready_jitter_s", 0.25))
    gaze_span = float(scenario.get("seed_gaze_jitter_s", 0.15))
    rollout_bias_span = float(scenario.get("seed_rollout_bias_jitter", 0.12))

    varied["ego_speed_mps"] = jittered(rng, scenario["ego_speed_mps"], speed_span, lower=2.0)
    varied["obstacle_distance_m"] = jittered(rng, scenario["obstacle_distance_m"], obstacle_span, lower=10.0)
    varied["odd_exit_distance_m"] = jittered(rng, scenario["odd_exit_distance_m"], odd_span, lower=10.0)
    varied["trigger_time_s"] = jittered(rng, scenario["trigger_time_s"], trigger_span, lower=0.5)
    varied["manual_control_ready_delay_s"] = jittered(
        rng,
        scenario.get("manual_control_ready_delay_s", scenario.get("tau_sat_s", 5.3)),
        ready_span,
        lower=0.5,
    )
    varied["driver_gaze_latency_s"] = jittered(
        rng,
        scenario.get("driver_gaze_latency_s", 0.8),
        gaze_span,
        lower=0.1,
    )
    varied["rollout_risk_bias"] = rng.uniform(-rollout_bias_span, rollout_bias_span)
    varied["log_write_rates"] = log_write_rates(scenario, rng)
    varied["seed_variation"] = {
        "ego_speed_mps": round(float(varied["ego_speed_mps"]), 4),
        "obstacle_distance_m": round(float(varied["obstacle_distance_m"]), 4),
        "odd_exit_distance_m": round(float(varied["odd_exit_distance_m"]), 4),
        "trigger_time_s": round(float(varied["trigger_time_s"]), 4),
        "manual_control_ready_delay_s": round(float(varied["manual_control_ready_delay_s"]), 4),
        "driver_gaze_latency_s": round(float(varied["driver_gaze_latency_s"]), 4),
        "rollout_risk_bias": round(float(varied["rollout_risk_bias"]), 4),
    }
    return varied


def meta_columns(scenario: dict[str, Any], seed: int) -> dict[str, Any]:
    return {
        "scenario_id": scenario["id"],
        "scenario_type": scenario["scenario_type"],
        "seed": seed,
        "seed_variation_json": as_json(scenario.get("seed_variation", {})),
        "t0": scenario["trigger_time_s"],
        "t_star": scenario["last_useful_time_s"],
        "tau_sat_config_s": scenario.get("tau_sat_s", scenario.get("manual_control_ready_delay_s", "")),
        "log_completeness_by_channel": as_json(scenario["evidence_scores"]),
        "missing_log_channel": scenario.get("missing_log_channel", ""),
        "candidate_action_costs": "",
        "mrm_cost": "",
        "manual_control_ready_delay_s": scenario.get("manual_control_ready_delay_s", scenario.get("tau_sat_s", 5.3)),
        "driver_gaze_latency_s": scenario.get("driver_gaze_latency_s", 0.8),
        "control_profile": scenario.get("control_profile", "nominal"),
        "rollout_risk_bias": scenario.get("rollout_risk_bias", 0.0),
        "log_write_rates_json": as_json(scenario.get("log_write_rates", {})),
        "geometry": scenario["geometry"],
        "injected_channels": scenario["injected_channels"],
        "ground_truth_valid": scenario["ground_truth_valid"],
        "L50": scenario["L50"],
        "Lq95": scenario["Lq95"],
        "Lq99": scenario["Lq99"],
        "delta_dyn": scenario["delta_dyn"],
        "delta_net": scenario["delta_net"],
        "delta_sched": scenario["delta_sched"],
        "delta_sync": scenario["delta_sync"],
        "delta_act": scenario["delta_act"],
        "delta_log": scenario["delta_log"],
        "epsilon": scenario["epsilon"],
        "E_min": scenario["E_min"],
    }


def write_rows(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=RAW_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def channel_write_flags(scenario: dict[str, Any], seed: int, frame: int) -> dict[str, int]:
    rates = scenario.get("log_write_rates", {})
    channels = {
        "vehicle_record_written": "vehicle_record",
        "interface_record_written": "interface_record",
        "planner_record_written": "planner_record",
        "timing_record_written": "timing_record",
    }
    flags: dict[str, int] = {}
    for field, channel in channels.items():
        rate = float(rates.get(channel, 1.0))
        local_rng = random.Random(f"{scenario['id']}:{seed}:{channel}:{frame}")
        flags[field] = int(local_rng.random() <= rate)
    return flags


def hmi_state_flags(scenario: dict[str, Any], sim_time: float) -> dict[str, int]:
    t0 = float(scenario["trigger_time_s"])
    ready_delay = float(scenario.get("manual_control_ready_delay_s", scenario.get("tau_sat_s", 5.3)))
    gaze_delay = float(scenario.get("driver_gaze_latency_s", min(ready_delay, 0.8)))
    alert_active = sim_time >= t0
    gaze_available = alert_active and sim_time >= t0 + gaze_delay
    manual_ready = gaze_available and sim_time >= t0 + ready_delay
    return {
        "hmi_alert_active": int(alert_active),
        "driver_gaze_available": int(gaze_available),
        "manual_control_ready": int(manual_ready),
    }


def control_artifact_flags(scenario: dict[str, Any]) -> dict[str, int]:
    return {
        "lane_change_available": int(truthy(scenario.get("lane_change_available", True))),
        "shoulder_available": int(truthy(scenario.get("shoulder_available", True))),
        "lane_blocked": int(truthy(scenario.get("lane_blocked", False))),
    }


def classify_hazard(distance_to_obstacle: float | None, distance_to_odd_exit: float, speed: float) -> str:
    speed = max(speed, 0.1)
    candidates: list[tuple[float, str]] = [(distance_to_odd_exit / speed, "odd_exit")]
    if distance_to_obstacle is not None and math.isfinite(distance_to_obstacle):
        candidates.append((distance_to_obstacle / speed, "obstacle"))
    return min(candidates, key=lambda item: item[0])[1]


def add_min_obstacle_distance(rows: list[dict[str, Any]]) -> None:
    distances = [
        float(row["distance_to_obstacle"])
        for row in rows
        if str(row.get("distance_to_obstacle", "")).strip() not in {"", "nan"}
    ]
    min_distance = min(distances) if distances else math.nan
    value = "" if math.isnan(min_distance) else f"{min_distance:.3f}"
    for row in rows:
        row["min_distance_to_obstacle"] = value


def dry_run_rows(scenario: dict[str, Any], seed: int) -> list[dict[str, Any]]:
    dt = float(scenario["fixed_delta_seconds"])
    frames = int(float(scenario["max_sim_time"]) / dt) + 1
    base_speed = float(scenario["ego_speed_mps"])
    obstacle0 = float(scenario["obstacle_distance_m"])
    odd0 = float(scenario["odd_exit_distance_m"])
    meta = meta_columns(scenario, seed)
    control_flags = control_artifact_flags(scenario)
    rows = []
    prev_speed = base_speed
    progress = 0.0
    for frame in range(frames):
        sim_time = frame * dt
        speed = max(0.0, base_speed - 0.03 * max(0.0, sim_time - float(scenario["trigger_time_s"])))
        accel = (speed - prev_speed) / dt if frame else 0.0
        prev_speed = speed
        if frame:
            progress += speed * dt
        distance = max(0.0, obstacle0 - progress)
        odd_distance = max(0.0, odd0 - progress)
        hazard_source = classify_hazard(distance, odd_distance, speed)
        rows.append(
            {
                "frame": frame,
                "sim_time": f"{sim_time:.3f}",
                "ego_x": f"{progress:.3f}",
                "ego_y": "0.000",
                "ego_z": "0.000",
                "ego_yaw": "0.000",
                "ego_speed": f"{speed:.3f}",
                "ego_accel": f"{accel:.3f}",
                "ego_control_throttle": "0.350",
                "ego_control_brake": "0.000",
                "ego_control_steer": "0.000",
                "lane_id": "1",
                "road_id": "0",
                "junction_flag": "0",
                "weather_id": "ClearNoon",
                "distance_to_obstacle": f"{distance:.3f}",
                "distance_to_odd_exit": f"{odd_distance:.3f}",
                "ego_progress_m": f"{progress:.3f}",
                "ego_replay_mode": "waypoint_kinematic_replay",
                "hazard_source": hazard_source,
                "obstacle_spawn_success": "1",
                "obstacle_actor_id": "dry_run",
                "obstacle_x": f"{obstacle0:.3f}",
                "obstacle_y": "0.000",
                "obstacle_z": "0.000",
                "obstacle_route_s": f"{obstacle0:.3f}",
                "min_distance_to_obstacle": "",
                "collision_flag": "0",
                "collision_semantics": "not_physical_collision_kinematic_proximity_hazard",
                "lane_invasion_flag": "0",
                "offroad_flag": "0",
                "trigger_flag": int(math.isclose(sim_time, float(scenario["trigger_time_s"]), abs_tol=dt / 2)),
                **channel_write_flags(scenario, seed, frame),
                **hmi_state_flags(scenario, sim_time),
                **control_flags,
                **meta,
            }
        )
    add_min_obstacle_distance(rows)
    return rows


def run_dry(args: argparse.Namespace, scenarios: list[dict[str, Any]]) -> None:
    selected = select_scenarios(scenarios, args.scenario)
    for scenario in selected:
        for seed_offset in range(args.seeds):
            seed = args.seed_start + seed_offset
            run_scenario = apply_seed_variation(scenario, seed)
            rows = dry_run_rows(run_scenario, seed)
            out = args.output / f"{scenario['id']}_seed{seed:03d}.csv"
            write_rows(out, rows)
            print(f"Wrote dry-run log {out}")


def select_scenarios(scenarios: list[dict[str, Any]], requested: str) -> list[dict[str, Any]]:
    if requested == "all":
        return scenarios
    selected = [scenario for scenario in scenarios if scenario["id"] == requested]
    if not selected:
        names = ", ".join(scenario["id"] for scenario in scenarios)
        raise SystemExit(f"Unknown scenario {requested!r}. Available: {names}")
    return selected


def run_carla(args: argparse.Namespace, scenarios: list[dict[str, Any]]) -> None:
    import carla

    selected = select_scenarios(scenarios, args.scenario)
    client = carla.Client(args.host, args.port)
    client.set_timeout(args.timeout)

    for scenario in selected:
        for seed_offset in range(args.seeds):
            seed = args.seed_start + seed_offset
            run_scenario = apply_seed_variation(scenario, seed)
            rows = run_carla_event(client, run_scenario, seed, reuse_current_world=args.reuse_current_world)
            out = args.output / f"{scenario['id']}_seed{seed:03d}.csv"
            write_rows(out, rows)
            print(f"Wrote CARLA log {out}")


def choose_blueprint(blueprints: Any, pattern: str, rng: random.Random) -> Any:
    matches = list(blueprints.filter(pattern))
    if not matches:
        matches = list(blueprints.filter("vehicle.*.*"))
    return rng.choice(matches)


def spawn_obstacle_ahead(world: Any, spawn: Any, obstacle_bp: Any, distance_m: float) -> tuple[Any, float] | None:
    import carla

    world_map = world.get_map()
    start_wp = world_map.get_waypoint(spawn.location, project_to_road=True, lane_type=carla.LaneType.Driving)
    if start_wp is None:
        return None

    for offset in (0.0, 3.0, -3.0, 6.0, -6.0, 10.0, -10.0):
        target_distance = max(5.0, distance_m + offset)
        candidates = start_wp.next(target_distance)
        if not candidates:
            continue
        transform = candidates[0].transform
        transform.location.z += 0.2
        actor = world.try_spawn_actor(obstacle_bp, transform)
        if actor is not None:
            try:
                actor.set_simulate_physics(False)
            except RuntimeError:
                pass
            return actor, target_distance
    return None


def route_transform_at(world_map: Any, start_wp: Any, progress_m: float) -> Any:
    if progress_m <= 0.0:
        return start_wp.transform
    candidates = start_wp.next(progress_m)
    return candidates[0].transform if candidates else start_wp.transform


def run_carla_event(
    client: Any,
    scenario: dict[str, Any],
    seed: int,
    *,
    reuse_current_world: bool = False,
) -> list[dict[str, Any]]:
    import carla

    rng = random.Random(seed)
    world = client.get_world() if reuse_current_world else client.load_world(str(scenario["town"]))
    settings = world.get_settings()
    original_sync = settings.synchronous_mode
    original_delta = settings.fixed_delta_seconds
    settings.synchronous_mode = True
    settings.fixed_delta_seconds = float(scenario["fixed_delta_seconds"])
    world.apply_settings(settings)

    actors = []
    try:
        blueprint_library = world.get_blueprint_library()
        vehicle_bp = choose_blueprint(blueprint_library, str(scenario["ego_blueprint_filter"]), rng)
        obstacle_bp = choose_blueprint(blueprint_library, str(scenario["obstacle_blueprint_filter"]), rng)
        spawn_points = world.get_map().get_spawn_points()
        spawn = spawn_points[int(scenario["spawn_index"]) % len(spawn_points)]
        ego = world.spawn_actor(vehicle_bp, spawn)
        try:
            ego.set_simulate_physics(False)
        except RuntimeError:
            pass
        actors.append(ego)
        world_map = world.get_map()
        start_wp = world_map.get_waypoint(spawn.location, project_to_road=True, lane_type=carla.LaneType.Driving)
        if start_wp is None:
            raise RuntimeError(f"Cannot find route waypoint for scenario={scenario['id']} seed={seed}")

        obstacle_result = spawn_obstacle_ahead(world, spawn, obstacle_bp, float(scenario["obstacle_distance_m"]))
        if obstacle_result is None:
            raise RuntimeError(
                f"Obstacle spawn failed for scenario={scenario['id']} seed={seed}; "
                "run rejected so invalid trace rows cannot enter RMMA."
            )
        obstacle, obstacle_route_s = obstacle_result
        actors.append(obstacle)

        meta = meta_columns(scenario, seed)
        control_flags = control_artifact_flags(scenario)
        rows: list[dict[str, Any]] = []
        prev_speed = float(scenario["ego_speed_mps"])
        progress = 0.0
        dt = float(scenario["fixed_delta_seconds"])
        frames = int(float(scenario["max_sim_time"]) / dt) + 1

        for frame_idx in range(frames):
            t = frame_idx * dt
            speed = max(
                0.0,
                float(scenario["ego_speed_mps"]) - 0.03 * max(0.0, t - float(scenario["trigger_time_s"])),
            )
            if frame_idx:
                progress += speed * dt
            target_transform = route_transform_at(world_map, start_wp, progress)
            target_transform.location.z += 0.1
            ego.set_transform(target_transform)
            snapshot = world.tick()
            transform = ego.get_transform()
            control = ego.get_control()
            accel = (speed - prev_speed) / dt if frame_idx else 0.0
            prev_speed = speed

            waypoint = world_map.get_waypoint(transform.location, project_to_road=True)
            current_obstacle_transform = obstacle.get_transform()
            obstacle_distance = max(0.0, obstacle_route_s - progress)
            odd_distance = max(0.0, float(scenario["odd_exit_distance_m"]) - progress)
            hazard_source = classify_hazard(obstacle_distance, odd_distance, speed)

            rows.append(
                {
                    "frame": snapshot,
                    "sim_time": f"{t:.3f}",
                    "ego_x": f"{transform.location.x:.3f}",
                    "ego_y": f"{transform.location.y:.3f}",
                    "ego_z": f"{transform.location.z:.3f}",
                    "ego_yaw": f"{transform.rotation.yaw:.3f}",
                    "ego_speed": f"{speed:.3f}",
                    "ego_accel": f"{accel:.3f}",
                    "ego_control_throttle": f"{control.throttle:.3f}",
                    "ego_control_brake": f"{control.brake:.3f}",
                    "ego_control_steer": f"{control.steer:.3f}",
                    "lane_id": waypoint.lane_id if waypoint else "",
                    "road_id": waypoint.road_id if waypoint else "",
                    "junction_flag": int(bool(waypoint and waypoint.is_junction)),
                    "weather_id": str(world.get_weather()),
                    "distance_to_obstacle": f"{obstacle_distance:.3f}",
                    "distance_to_odd_exit": f"{odd_distance:.3f}",
                    "ego_progress_m": f"{progress:.3f}",
                    "ego_replay_mode": "waypoint_kinematic_replay",
                    "hazard_source": hazard_source,
                    "obstacle_spawn_success": "1",
                    "obstacle_actor_id": obstacle.id,
                    "obstacle_x": f"{current_obstacle_transform.location.x:.3f}",
                    "obstacle_y": f"{current_obstacle_transform.location.y:.3f}",
                    "obstacle_z": f"{current_obstacle_transform.location.z:.3f}",
                    "obstacle_route_s": f"{obstacle_route_s:.3f}",
                    "min_distance_to_obstacle": "",
                    "collision_flag": "0",
                    "collision_semantics": "not_physical_collision_kinematic_proximity_hazard",
                    "lane_invasion_flag": "0",
                    "offroad_flag": "0",
                    "trigger_flag": int(math.isclose(t, float(scenario["trigger_time_s"]), abs_tol=dt / 2)),
                    **channel_write_flags(scenario, seed, frame_idx),
                    **hmi_state_flags(scenario, t),
                    **control_flags,
                    **meta,
                }
            )
        add_min_obstacle_distance(rows)
        return rows
    finally:
        for actor in actors:
            actor.destroy()
        restored = world.get_settings()
        restored.synchronous_mode = original_sync
        restored.fixed_delta_seconds = original_delta
        world.apply_settings(restored)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenarios", type=Path, default=DEFAULT_SCENARIOS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--scenario", default="all")
    parser.add_argument("--seeds", type=int, default=10)
    parser.add_argument("--seed-start", type=int, default=364464)
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", type=int, default=2000)
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--reuse-current-world", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    _, scenarios = load_scenarios(args.scenarios)
    if args.dry_run:
        run_dry(args, scenarios)
    else:
        run_carla(args, scenarios)


if __name__ == "__main__":
    main()
