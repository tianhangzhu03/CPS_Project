"""Capture CARLA platform screenshots for the V3 RMMA experiment."""
from __future__ import annotations

import argparse
import queue
import random
from pathlib import Path
from typing import Any

from carla_rmma_probe import (
    apply_seed_variation,
    choose_blueprint,
    load_scenarios,
    route_transform_at,
    spawn_obstacle_ahead,
)


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_SCENARIOS = PROJECT_ROOT / "scripts" / "experiments" / "carla" / "scenarios.yaml"
DEFAULT_OUTPUT = PROJECT_ROOT / "output" / "carla_v3" / "figures" / "screenshots"

CAPTURE_SCENARIOS = [
    "valid_handoff",
    "obstacle_late_trigger",
    "time_awareness_evidence_failure",
]


def scenario_by_id(scenarios: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {scenario["id"]: scenario for scenario in scenarios}


def save_camera_image(world: Any, camera_bp: Any, transform: Any, output_path: Path, timeout: float = 8.0) -> None:
    image_queue: queue.Queue[Any] = queue.Queue()
    camera = world.spawn_actor(camera_bp, transform)
    try:
        camera.listen(image_queue.put)
        for _ in range(5):
            world.tick()
            try:
                image = image_queue.get(timeout=timeout)
                output_path.parent.mkdir(parents=True, exist_ok=True)
                image.save_to_disk(str(output_path))
                return
            except queue.Empty:
                continue
        raise RuntimeError(f"Camera did not produce image for {output_path}")
    finally:
        camera.stop()
        camera.destroy()


def capture_one(client: Any, scenario: dict[str, Any], seed: int, output_dir: Path) -> list[Path]:
    import carla

    rng = random.Random(seed)
    world = client.get_world()
    settings = world.get_settings()
    original_sync = settings.synchronous_mode
    original_delta = settings.fixed_delta_seconds
    settings.synchronous_mode = True
    settings.fixed_delta_seconds = float(scenario["fixed_delta_seconds"])
    world.apply_settings(settings)

    actors = []
    written: list[Path] = []
    try:
        blueprints = world.get_blueprint_library()
        vehicle_bp = choose_blueprint(blueprints, str(scenario["ego_blueprint_filter"]), rng)
        obstacle_bp = choose_blueprint(blueprints, str(scenario["obstacle_blueprint_filter"]), rng)
        camera_bp = blueprints.find("sensor.camera.rgb")
        camera_bp.set_attribute("image_size_x", "1600")
        camera_bp.set_attribute("image_size_y", "900")
        camera_bp.set_attribute("fov", "72")

        spawn_points = world.get_map().get_spawn_points()
        spawn = spawn_points[int(scenario["spawn_index"]) % len(spawn_points)]
        world_map = world.get_map()
        start_wp = world_map.get_waypoint(spawn.location, project_to_road=True, lane_type=carla.LaneType.Driving)
        if start_wp is None:
            raise RuntimeError(f"Cannot find waypoint for screenshot scene {scenario['id']}")

        ego = world.spawn_actor(vehicle_bp, spawn)
        ego.set_simulate_physics(False)
        actors.append(ego)

        obstacle_result = spawn_obstacle_ahead(world, spawn, obstacle_bp, float(scenario["obstacle_distance_m"]))
        if obstacle_result is None:
            raise RuntimeError(f"Obstacle spawn failed for screenshot scene {scenario['id']}")
        obstacle, obstacle_route_s = obstacle_result
        actors.append(obstacle)

        capture_time = float(scenario["trigger_time_s"])
        progress = min(
            max(0.0, float(scenario["ego_speed_mps"]) * capture_time),
            max(0.0, obstacle_route_s - 6.0),
        )
        ego_transform = route_transform_at(world_map, start_wp, progress)
        ego_transform.location.z += 0.1
        ego.set_transform(ego_transform)
        world.tick()

        ego_transform = ego.get_transform()
        obstacle_transform = obstacle.get_transform()
        center = carla.Location(
            x=(ego_transform.location.x + obstacle_transform.location.x) / 2.0,
            y=(ego_transform.location.y + obstacle_transform.location.y) / 2.0,
            z=max(45.0, ego_transform.location.distance(obstacle_transform.location) * 1.2),
        )

        topdown = carla.Transform(
            center,
            carla.Rotation(pitch=-90.0, yaw=ego_transform.rotation.yaw, roll=0.0),
        )
        forward = ego_transform.get_forward_vector()
        chase_location = ego_transform.location - forward * 11.0
        chase_location.z += 4.3
        chase = carla.Transform(
            chase_location,
            carla.Rotation(pitch=-14.0, yaw=ego_transform.rotation.yaw, roll=0.0),
        )

        for view_name, transform in (("topdown", topdown), ("chase", chase)):
            path = output_dir / f"carla_v3_{scenario['id']}_{view_name}.png"
            save_camera_image(world, camera_bp, transform, path)
            written.append(path)
        return written
    finally:
        for actor in actors:
            actor.destroy()
        restored = world.get_settings()
        restored.synchronous_mode = original_sync
        restored.fixed_delta_seconds = original_delta
        world.apply_settings(restored)


def write_manifest(paths: list[Path], output_dir: Path) -> None:
    lines = [
        "# V3 CARLA Screenshots",
        "",
        "These screenshots are generated from CARLA platform camera sensors using the V3 scenario configuration.",
        "They show waypoint-based kinematic replay scenes and should not be described as closed-loop ADS or physical collision footage.",
        "",
        "| File | View |",
        "|---|---|",
    ]
    for path in paths:
        lines.append(f"| `{path.name}` | {path.stem.replace('carla_v3_', '').replace('_', ' ')} |")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenarios", type=Path, default=DEFAULT_SCENARIOS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2000)
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--seed", type=int, default=364464)
    parser.add_argument("--scenario", action="append", choices=CAPTURE_SCENARIOS)
    return parser.parse_args()


def main() -> None:
    import carla

    args = parse_args()
    _, scenarios = load_scenarios(args.scenarios)
    by_id = scenario_by_id(scenarios)
    client = carla.Client(args.host, args.port)
    client.set_timeout(args.timeout)

    selected = args.scenario or CAPTURE_SCENARIOS
    written: list[Path] = []
    for scenario_id in selected:
        scenario = apply_seed_variation(by_id[scenario_id], args.seed)
        written.extend(capture_one(client, scenario, args.seed, args.output))
    write_manifest(written, args.output)
    print(f"Wrote screenshots to {args.output}")


if __name__ == "__main__":
    main()

