"""Capture CARLA RGB camera GIFs corresponding to V3 trace animations.

This script records simulator-camera views for the same V3 waypoint kinematic
replay scenes used by the trace animations. It is a visual companion for
presentation/paper material, not evidence of closed-loop ADS control or a
physical collision simulation.

Typical usage after starting CARLA 0.9.16:

  .\\.venv-carla\\Scripts\\python.exe scripts\\experiments\\carla\\capture_v3_carla_animations.py --reuse-current-world
"""
from __future__ import annotations

import argparse
import queue
import random
import shutil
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
DEFAULT_OUTPUT = PROJECT_ROOT / "output" / "carla_v3" / "figures" / "carla_animations"
DEFAULT_PACKAGE_OUTPUT = PROJECT_ROOT / "Carla_exp_V3" / "figures" / "carla_animations"

CAPTURE_SCENARIOS = ["valid_handoff", "obstacle_late_trigger"]


def require_pillow() -> tuple[Any, Any, Any]:
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError as exc:
        raise SystemExit(
            "Pillow is required to compose GIFs. Install it in the CARLA client env with:\n"
            r"  .\.venv-carla\Scripts\python.exe -m pip install pillow"
        ) from exc
    return Image, ImageDraw, ImageFont


def scenario_by_id(scenarios: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {scenario["id"]: scenario for scenario in scenarios}


def sample_times(duration_s: float, frame_count: int) -> list[float]:
    if frame_count <= 1:
        return [0.0]
    return [duration_s * i / (frame_count - 1) for i in range(frame_count)]


def progress_at_time(scenario: dict[str, Any], t: float) -> float:
    dt = float(scenario["fixed_delta_seconds"])
    t0 = float(scenario["trigger_time_s"])
    base_speed = float(scenario["ego_speed_mps"])
    steps = int(t / dt)
    progress = 0.0
    for step in range(1, steps + 1):
        current_t = step * dt
        speed = max(0.0, base_speed - 0.03 * max(0.0, current_t - t0))
        progress += speed * dt
    remainder = t - steps * dt
    if remainder > 1e-9:
        current_t = t
        speed = max(0.0, base_speed - 0.03 * max(0.0, current_t - t0))
        progress += speed * remainder
    return progress


def camera_transform(carla: Any, ego_transform: Any, obstacle_transform: Any, view: str) -> Any:
    if view == "topdown":
        center = carla.Location(
            x=(ego_transform.location.x + obstacle_transform.location.x) / 2.0,
            y=(ego_transform.location.y + obstacle_transform.location.y) / 2.0,
            z=52.0,
        )
        return carla.Transform(center, carla.Rotation(pitch=-90.0, yaw=ego_transform.rotation.yaw, roll=0.0))

    forward = ego_transform.get_forward_vector()
    chase_location = ego_transform.location - forward * 12.0
    chase_location.z += 4.4
    return carla.Transform(
        chase_location,
        carla.Rotation(pitch=-14.0, yaw=ego_transform.rotation.yaw, roll=0.0),
    )


def save_frame_from_camera(world: Any, camera: Any, image_queue: queue.Queue[Any], output_path: Path) -> None:
    world.tick()
    image = image_queue.get(timeout=8.0)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save_to_disk(str(output_path))


def capture_scenario_view(
    client: Any,
    scenario: dict[str, Any],
    seed: int,
    output_dir: Path,
    *,
    view: str,
    frame_count: int,
    duration_s: float,
    image_width: int,
    image_height: int,
    reuse_current_world: bool,
) -> list[Path]:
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
    written: list[Path] = []
    camera = None
    try:
        blueprints = world.get_blueprint_library()
        vehicle_bp = choose_blueprint(blueprints, str(scenario["ego_blueprint_filter"]), rng)
        obstacle_bp = choose_blueprint(blueprints, str(scenario["obstacle_blueprint_filter"]), rng)
        camera_bp = blueprints.find("sensor.camera.rgb")
        camera_bp.set_attribute("image_size_x", str(image_width))
        camera_bp.set_attribute("image_size_y", str(image_height))
        camera_bp.set_attribute("fov", "74")

        spawn_points = world.get_map().get_spawn_points()
        spawn = spawn_points[int(scenario["spawn_index"]) % len(spawn_points)]
        world_map = world.get_map()
        start_wp = world_map.get_waypoint(spawn.location, project_to_road=True, lane_type=carla.LaneType.Driving)
        if start_wp is None:
            raise RuntimeError(f"Cannot find waypoint for {scenario['id']}")

        ego = world.spawn_actor(vehicle_bp, spawn)
        ego.set_simulate_physics(False)
        actors.append(ego)

        obstacle_result = spawn_obstacle_ahead(world, spawn, obstacle_bp, float(scenario["obstacle_distance_m"]))
        if obstacle_result is None:
            raise RuntimeError(f"Obstacle spawn failed for {scenario['id']} seed={seed}")
        obstacle, obstacle_route_s = obstacle_result
        actors.append(obstacle)

        image_queue: queue.Queue[Any] = queue.Queue()
        first_progress = min(progress_at_time(scenario, 0.0), max(0.0, obstacle_route_s - 2.0))
        first_transform = route_transform_at(world_map, start_wp, first_progress)
        first_transform.location.z += 0.1
        ego.set_transform(first_transform)
        world.tick()

        camera = world.spawn_actor(
            camera_bp,
            camera_transform(carla, ego.get_transform(), obstacle.get_transform(), view),
        )
        camera.listen(image_queue.put)

        for index, t in enumerate(sample_times(duration_s, frame_count)):
            progress = min(progress_at_time(scenario, t), max(0.0, obstacle_route_s - 0.5))
            target_transform = route_transform_at(world_map, start_wp, progress)
            target_transform.location.z += 0.1
            ego.set_transform(target_transform)
            camera.set_transform(camera_transform(carla, target_transform, obstacle.get_transform(), view))
            path = output_dir / "frames" / f"{scenario['id']}_{view}" / f"frame_{index:04d}.png"
            save_frame_from_camera(world, camera, image_queue, path)
            written.append(path)
        return written
    finally:
        if camera is not None:
            camera.stop()
            camera.destroy()
        for actor in actors:
            actor.destroy()
        restored = world.get_settings()
        restored.synchronous_mode = original_sync
        restored.fixed_delta_seconds = original_delta
        world.apply_settings(restored)


def font(size: int, bold: bool = False) -> Any:
    _, _, ImageFont = require_pillow()
    candidates = [
        Path("C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"),
        Path("C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size=size)
    return ImageFont.load_default()


def label_frame(image: Any, title: str, subtitle: str) -> Any:
    Image, ImageDraw, _ = require_pillow()
    canvas = Image.new("RGB", (image.width, image.height + 74), "#F8FAFC")
    canvas.paste(image.convert("RGB"), (0, 74))
    draw = ImageDraw.Draw(canvas)
    draw.text((24, 16), title, fill="#0F172A", font=font(24, True))
    draw.text((24, 46), subtitle, fill="#475569", font=font(14))
    return canvas


def combine_side_by_side(left: Any, right: Any, title: str, subtitle: str) -> Any:
    Image, ImageDraw, _ = require_pillow()
    width = left.width + right.width
    height = max(left.height, right.height) + 84
    canvas = Image.new("RGB", (width, height), "#F8FAFC")
    draw = ImageDraw.Draw(canvas)
    draw.text((24, 14), title, fill="#0F172A", font=font(24, True))
    draw.text((24, 46), subtitle, fill="#475569", font=font(14))
    canvas.paste(left.convert("RGB"), (0, 84))
    canvas.paste(right.convert("RGB"), (left.width, 84))
    draw.rectangle((0, 84, width - 1, height - 1), outline="#CBD5E1", width=1)
    draw.line((left.width, 84, left.width, height), fill="#CBD5E1", width=2)
    draw.rectangle((18, 98, 220, 140), fill="#ECFDF5")
    draw.text((32, 108), "Valid handoff", fill="#065F46", font=font(18, True))
    draw.rectangle((left.width + 18, 98, left.width + 330, 140), fill="#FEE2E2")
    draw.text((left.width + 32, 108), "Obstacle-driven late TOR", fill="#991B1B", font=font(18, True))
    return canvas


def make_gif(frames: list[Any], output_path: Path, duration_ms: int) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        output_path,
        save_all=True,
        append_images=frames[1:],
        duration=duration_ms,
        loop=0,
        optimize=True,
        disposal=2,
    )
    frames[min(len(frames) - 1, len(frames) // 2)].save(output_path.with_name(output_path.stem + "_preview.png"))


def compose_gifs(output_dir: Path, frame_count: int, duration_ms: int) -> list[Path]:
    Image, _, _ = require_pillow()
    generated: list[Path] = []

    obstacle_frames = [
        Image.open(output_dir / "frames" / "obstacle_late_trigger_chase" / f"frame_{i:04d}.png").convert("RGB")
        for i in range(frame_count)
    ]
    option_a = [
        label_frame(
            frame,
            "CARLA Option A: obstacle-driven horizon",
            "Simulator RGB camera view for the same V3 obstacle_late_trigger trace used in Option A.",
        )
        for frame in obstacle_frames
    ]
    path_a = output_dir / "gif_v3_carla_option_a_obstacle_horizon_chase.gif"
    make_gif(option_a, path_a, duration_ms)
    generated.append(path_a)

    valid_frames = [
        Image.open(output_dir / "frames" / "valid_handoff_chase" / f"frame_{i:04d}.png").convert("RGB")
        for i in range(frame_count)
    ]
    side_by_side = [
        combine_side_by_side(
            left,
            right,
            "CARLA Option B: valid vs obstacle-driven invalid timing",
            "Matched simulator-camera replay for the two traces shown in Option B.",
        )
        for left, right in zip(valid_frames, obstacle_frames)
    ]
    path_b = output_dir / "gif_v3_carla_option_b_valid_vs_invalid_chase.gif"
    make_gif(side_by_side, path_b, duration_ms)
    generated.append(path_b)
    return generated


def write_manifest(output_dir: Path, generated: list[Path]) -> None:
    lines = [
        "# V3 CARLA Camera Animations",
        "",
        "These GIFs are captured from CARLA RGB camera sensors for the same V3 waypoint replay scenes used by Option A and Option B.",
        "Use them as simulator/platform visuals. Avoid describing them as closed-loop ADS driving or physical collision footage.",
        "",
        "| File | Use |",
        "|---|---|",
        "| `gif_v3_carla_option_a_obstacle_horizon_chase.gif` | CARLA chase view companion for trace Option A. |",
        "| `gif_v3_carla_option_b_valid_vs_invalid_chase.gif` | CARLA side-by-side companion for trace Option B. |",
        "",
        "Preview PNGs are generated beside each GIF.",
        "",
        "Generated files:",
    ]
    for path in generated:
        lines.append(f"- `{path.name}`")
        lines.append(f"- `{path.stem}_preview.png`")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def copy_to_package(output_dir: Path, package_output: Path, generated: list[Path]) -> None:
    package_output.mkdir(parents=True, exist_ok=True)
    for src in generated:
        shutil.copy2(src, package_output / src.name)
        preview = src.with_name(src.stem + "_preview.png")
        if preview.exists():
            shutil.copy2(preview, package_output / preview.name)
    readme = output_dir / "README.md"
    if readme.exists():
        shutil.copy2(readme, package_output / "README.md")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenarios", type=Path, default=DEFAULT_SCENARIOS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--package-output", type=Path, default=DEFAULT_PACKAGE_OUTPUT)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2000)
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--seed", type=int, default=364464)
    parser.add_argument("--frames", type=int, default=72)
    parser.add_argument("--duration-s", type=float, default=8.2)
    parser.add_argument("--duration-ms", type=int, default=85)
    parser.add_argument("--image-width", type=int, default=960)
    parser.add_argument("--image-height", type=int, default=540)
    parser.add_argument("--reuse-current-world", action="store_true")
    parser.add_argument("--scenario", action="append", choices=CAPTURE_SCENARIOS)
    parser.add_argument("--compose-only", action="store_true")
    return parser.parse_args()


def main() -> None:
    Image, _, _ = require_pillow()
    del Image

    args = parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    if not args.compose_only:
        import carla

        _, scenarios = load_scenarios(args.scenarios)
        by_id = scenario_by_id(scenarios)
        client = carla.Client(args.host, args.port)
        client.set_timeout(args.timeout)

        selected_scenarios = args.scenario or CAPTURE_SCENARIOS
        for scenario_id in selected_scenarios:
            scenario = apply_seed_variation(by_id[scenario_id], args.seed)
            capture_scenario_view(
                client,
                scenario,
                args.seed,
                args.output,
                view="chase",
                frame_count=args.frames,
                duration_s=args.duration_s,
                image_width=args.image_width,
                image_height=args.image_height,
                reuse_current_world=args.reuse_current_world,
            )

    generated = compose_gifs(args.output, args.frames, args.duration_ms)
    write_manifest(args.output, generated)
    if args.package_output:
        copy_to_package(args.output, args.package_output, generated)

    print(f"Wrote {len(generated)} CARLA camera animations to {args.output}")
    if args.package_output:
        print(f"Copied animations to {args.package_output}")


if __name__ == "__main__":
    main()
