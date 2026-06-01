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
DEFAULT_OUTPUT = PROJECT_ROOT / "output" / "carla" / "raw_logs"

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
    "collision_flag",
    "lane_invasion_flag",
    "offroad_flag",
    "trigger_flag",
    "scenario_id",
    "scenario_type",
    "seed",
    "t0",
    "t_star",
    "tau_sat",
    "log_completeness_by_channel",
    "missing_log_channel",
    "candidate_action_costs",
    "mrm_cost",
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


def meta_columns(scenario: dict[str, Any], seed: int) -> dict[str, Any]:
    return {
        "scenario_id": scenario["id"],
        "scenario_type": scenario["scenario_type"],
        "seed": seed,
        "t0": scenario["trigger_time_s"],
        "t_star": scenario["last_useful_time_s"],
        "tau_sat": scenario["tau_sat_s"],
        "log_completeness_by_channel": as_json(scenario["evidence_scores"]),
        "missing_log_channel": scenario.get("missing_log_channel", ""),
        "candidate_action_costs": as_json(scenario["candidate_action_costs"]),
        "mrm_cost": scenario["mrm_cost"],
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


def dry_run_rows(scenario: dict[str, Any], seed: int) -> list[dict[str, Any]]:
    rng = random.Random(seed)
    dt = float(scenario["fixed_delta_seconds"])
    frames = int(float(scenario["max_sim_time"]) / dt) + 1
    base_speed = float(scenario["ego_speed_mps"]) + rng.uniform(-0.35, 0.35)
    obstacle0 = float(scenario["obstacle_distance_m"]) + rng.uniform(-1.5, 1.5)
    odd0 = float(scenario["odd_exit_distance_m"]) + rng.uniform(-1.5, 1.5)
    meta = meta_columns(scenario, seed)
    rows = []
    prev_speed = base_speed
    for frame in range(frames):
        sim_time = frame * dt
        speed = max(0.0, base_speed - 0.03 * max(0.0, sim_time - float(scenario["trigger_time_s"])))
        accel = (speed - prev_speed) / dt if frame else 0.0
        prev_speed = speed
        distance = max(0.0, obstacle0 - speed * sim_time)
        odd_distance = max(0.0, odd0 - speed * sim_time)
        rows.append(
            {
                "frame": frame,
                "sim_time": f"{sim_time:.3f}",
                "ego_x": f"{speed * sim_time:.3f}",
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
                "collision_flag": "0",
                "lane_invasion_flag": "0",
                "offroad_flag": "0",
                "trigger_flag": int(math.isclose(sim_time, float(scenario["trigger_time_s"]), abs_tol=dt / 2)),
                **meta,
            }
        )
    return rows


def run_dry(args: argparse.Namespace, scenarios: list[dict[str, Any]]) -> None:
    selected = select_scenarios(scenarios, args.scenario)
    for scenario in selected:
        for seed_offset in range(args.seeds):
            seed = args.seed_start + seed_offset
            rows = dry_run_rows(scenario, seed)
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
            rows = run_carla_event(client, scenario, seed, reuse_current_world=args.reuse_current_world)
            out = args.output / f"{scenario['id']}_seed{seed:03d}.csv"
            write_rows(out, rows)
            print(f"Wrote CARLA log {out}")


def choose_blueprint(blueprints: Any, pattern: str, rng: random.Random) -> Any:
    matches = list(blueprints.filter(pattern))
    if not matches:
        matches = list(blueprints.filter("vehicle.*.*"))
    return rng.choice(matches)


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
        actors.append(ego)

        forward = spawn.get_forward_vector()
        obstacle_transform = carla.Transform(
            spawn.location + forward * float(scenario["obstacle_distance_m"]),
            spawn.rotation,
        )
        obstacle = world.try_spawn_actor(obstacle_bp, obstacle_transform)
        if obstacle:
            actors.append(obstacle)

        meta = meta_columns(scenario, seed)
        rows: list[dict[str, Any]] = []
        prev_speed = 0.0
        dt = float(scenario["fixed_delta_seconds"])
        frames = int(float(scenario["max_sim_time"]) / dt) + 1

        for frame_idx in range(frames):
            t = frame_idx * dt
            if t < float(scenario["trigger_time_s"]):
                ego.apply_control(carla.VehicleControl(throttle=0.35, brake=0.0, steer=0.0))
            else:
                ego.apply_control(carla.VehicleControl(throttle=0.0, brake=0.25, steer=0.0))

            snapshot = world.tick()
            transform = ego.get_transform()
            velocity = ego.get_velocity()
            control = ego.get_control()
            speed = math.sqrt(velocity.x**2 + velocity.y**2 + velocity.z**2)
            accel = (speed - prev_speed) / dt if frame_idx else 0.0
            prev_speed = speed

            waypoint = world.get_map().get_waypoint(transform.location, project_to_road=True)
            obstacle_distance = ""
            if obstacle:
                obstacle_distance = transform.location.distance(obstacle.get_transform().location)
            odd_distance = max(0.0, float(scenario["odd_exit_distance_m"]) - speed * t)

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
                    "distance_to_obstacle": obstacle_distance,
                    "distance_to_odd_exit": f"{odd_distance:.3f}",
                    "collision_flag": "0",
                    "lane_invasion_flag": "0",
                    "offroad_flag": "0",
                    "trigger_flag": int(math.isclose(t, float(scenario["trigger_time_s"]), abs_tol=dt / 2)),
                    **meta,
                }
            )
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
