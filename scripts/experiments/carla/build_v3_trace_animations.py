"""Build presentation GIFs from CARLA RMMA V3 trace logs.

The animations are trace reconstructions from raw CSV logs. They are intended
for slides and paper supplements, not as proof of closed-loop ADS control or
physical collision simulation.
"""
from __future__ import annotations

import argparse
import csv
import gc
import math
import shutil
from pathlib import Path
from statistics import mean, pstdev
from typing import Any

from PIL import Image, ImageDraw, ImageFont


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_INPUT = PROJECT_ROOT / "output" / "carla_v3"
DEFAULT_OUTPUT = DEFAULT_INPUT / "figures" / "animations"
DEFAULT_PACKAGE_OUTPUT = PROJECT_ROOT / "Carla_exp_V3" / "figures" / "animations"

BG = "#F8FAFC"
PANEL = "#FFFFFF"
INK = "#0F172A"
MUTED = "#64748B"
GRID = "#E2E8F0"
BLUE = "#2563EB"
CYAN = "#0891B2"
ORANGE = "#D97706"
RED = "#DC2626"
GREEN = "#059669"
PURPLE = "#7C3AED"
SLATE = "#334155"
LIGHT_BLUE = "#DBEAFE"
LIGHT_ORANGE = "#FED7AA"
LIGHT_RED = "#FEE2E2"
LIGHT_GREEN = "#D1FAE5"

SCENARIO_LABELS = {
    "valid_handoff": "Valid handoff",
    "late_trigger": "Late TOR / ODD exit",
    "obstacle_late_trigger": "Obstacle-driven late TOR",
    "cf_failure": "Control infeasible",
    "evidence_failure": "Evidence failure",
    "late_trigger_cf_failure": "Time + control",
    "cf_evidence_failure": "Control + evidence",
    "time_awareness_evidence_failure": "Time + awareness + evidence",
}

MARGIN_COLORS = {
    "MT": BLUE,
    "MS": CYAN,
    "MC": ORANGE,
    "ME": RED,
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def as_float(row: dict[str, str], key: str, default: float = 0.0) -> float:
    value = row.get(key, "")
    if value == "":
        return default
    try:
        return float(value)
    except ValueError:
        return default


def as_int(row: dict[str, str], key: str, default: int = 0) -> int:
    value = row.get(key, "")
    if value == "":
        return default
    try:
        return int(float(value))
    except ValueError:
        return default


def raw_log_path(input_dir: Path, scenario: str, seed: int) -> Path:
    return input_dir / "raw_logs" / f"{scenario}_seed{seed}.csv"


def load_events_and_results(input_dir: Path) -> tuple[list[dict[str, str]], dict[str, dict[str, str]]]:
    events = read_csv(input_dir / "carla_rmma_events.csv")
    results = read_csv(input_dir / "carla_rmma_results.csv")
    return events, {row["event_id"]: row for row in results}


def event_for(events: list[dict[str, str]], scenario: str, seed: int) -> dict[str, str]:
    for event in events:
        if event["scenario_type"] == scenario and int(event["seed"]) == seed:
            return event
    raise KeyError(f"No event row for {scenario} seed {seed}")


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        Path("C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"),
        Path("C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size=size)
    return ImageFont.load_default()


FONT_12 = font(12)
FONT_13 = font(13)
FONT_14 = font(14)
FONT_15 = font(15)
FONT_16 = font(16)
FONT_18 = font(18, bold=True)
FONT_20 = font(20, bold=True)
FONT_24 = font(24, bold=True)
FONT_30 = font(30, bold=True)


def text_size(draw: ImageDraw.ImageDraw, text: str, text_font: ImageFont.ImageFont) -> tuple[int, int]:
    bbox = draw.textbbox((0, 0), text, font=text_font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def draw_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[float, float],
    text: str,
    fill: str = INK,
    text_font: ImageFont.ImageFont = FONT_14,
    anchor: str | None = None,
) -> None:
    draw.text(xy, text, fill=fill, font=text_font, anchor=anchor)


def draw_panel(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int], title: str | None = None) -> None:
    draw.rounded_rectangle(rect, radius=14, fill=PANEL, outline="#E5E7EB", width=1)
    if title:
        draw_text(draw, (rect[0] + 18, rect[1] + 14), title, INK, FONT_18)


def draw_header(draw: ImageDraw.ImageDraw, title: str, subtitle: str) -> None:
    draw_text(draw, (44, 28), title, INK, FONT_30)
    draw_text(draw, (44, 66), subtitle, MUTED, FONT_15)


def tint(hex_color: str, amount: float = 0.70) -> str:
    """Blend a hex color toward white."""
    hex_color = hex_color.lstrip("#")
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    r = int(r + (255 - r) * amount)
    g = int(g + (255 - g) * amount)
    b = int(b + (255 - b) * amount)
    return f"#{r:02X}{g:02X}{b:02X}"


def sample_indices(length: int, frame_count: int) -> list[int]:
    if length <= 1:
        return [0]
    count = max(2, min(frame_count, length))
    return [round(i * (length - 1) / (count - 1)) for i in range(count)]


def path_bounds(rows: list[dict[str, str]], extra_rows: list[dict[str, str]] | None = None) -> tuple[float, float, float, float]:
    all_rows = rows + (extra_rows or [])
    xs = [as_float(row, "ego_x") for row in all_rows]
    ys = [as_float(row, "ego_y") for row in all_rows]
    for row in all_rows:
        if as_int(row, "obstacle_spawn_success"):
            xs.append(as_float(row, "obstacle_x"))
            ys.append(as_float(row, "obstacle_y"))
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    margin_x = max(8.0, (max_x - min_x) * 0.12)
    margin_y = max(8.0, (max_y - min_y) * 0.12)
    return min_x - margin_x, max_x + margin_x, min_y - margin_y, max_y + margin_y


def project_xy(
    x: float,
    y: float,
    bounds: tuple[float, float, float, float],
    rect: tuple[int, int, int, int],
) -> tuple[float, float]:
    min_x, max_x, min_y, max_y = bounds
    left, top, right, bottom = rect
    span_x = max(1e-6, max_x - min_x)
    span_y = max(1e-6, max_y - min_y)
    scale = min((right - left) / span_x, (bottom - top) / span_y)
    used_w = span_x * scale
    used_h = span_y * scale
    offset_x = left + ((right - left) - used_w) / 2.0
    offset_y = top + ((bottom - top) - used_h) / 2.0
    px = offset_x + (x - min_x) * scale
    py = offset_y + (max_y - y) * scale
    return px, py


def line_points(
    rows: list[dict[str, str]],
    bounds: tuple[float, float, float, float],
    rect: tuple[int, int, int, int],
) -> list[tuple[float, float]]:
    return [project_xy(as_float(row, "ego_x"), as_float(row, "ego_y"), bounds, rect) for row in rows]


def draw_polyline(draw: ImageDraw.ImageDraw, points: list[tuple[float, float]], fill: str, width: int = 3) -> None:
    if len(points) >= 2:
        draw.line(points, fill=fill, width=width, joint="curve")


def closest_time_index(rows: list[dict[str, str]], target_time: float) -> int:
    return min(range(len(rows)), key=lambda i: abs(as_float(rows[i], "sim_time") - target_time))


def draw_vehicle_marker(
    draw: ImageDraw.ImageDraw,
    row: dict[str, str],
    bounds: tuple[float, float, float, float],
    rect: tuple[int, int, int, int],
    fill: str = BLUE,
) -> None:
    x, y = project_xy(as_float(row, "ego_x"), as_float(row, "ego_y"), bounds, rect)
    yaw = math.radians(as_float(row, "ego_yaw"))
    radius = 9
    draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=fill, outline="white", width=2)
    nose = (x + math.cos(yaw) * 22, y - math.sin(yaw) * 22)
    draw.line((x, y, nose[0], nose[1]), fill=fill, width=4)


def draw_obstacle_marker(
    draw: ImageDraw.ImageDraw,
    row: dict[str, str],
    bounds: tuple[float, float, float, float],
    rect: tuple[int, int, int, int],
) -> None:
    if not as_int(row, "obstacle_spawn_success"):
        return
    x, y = project_xy(as_float(row, "obstacle_x"), as_float(row, "obstacle_y"), bounds, rect)
    draw.rounded_rectangle((x - 13, y - 13, x + 13, y + 13), radius=4, fill=ORANGE, outline="white", width=2)
    draw_text(draw, (x + 18, y - 8), "obstacle", ORANGE, FONT_12)


def draw_map(
    draw: ImageDraw.ImageDraw,
    rows: list[dict[str, str]],
    idx: int,
    rect: tuple[int, int, int, int],
    title: str,
    bounds: tuple[float, float, float, float] | None = None,
    color: str = BLUE,
) -> None:
    draw_panel(draw, rect, title)
    plot_rect = (rect[0] + 24, rect[1] + 58, rect[2] - 24, rect[3] - 24)
    bounds = bounds or path_bounds(rows)
    points = line_points(rows, bounds, plot_rect)
    draw_polyline(draw, points, "#CBD5E1", width=4)
    draw_polyline(draw, points[: idx + 1], color, width=6)
    start = points[0]
    draw.ellipse((start[0] - 5, start[1] - 5, start[0] + 5, start[1] + 5), fill=GREEN)
    t0_idx = closest_time_index(rows, as_float(rows[0], "t0"))
    tor = points[t0_idx]
    draw.polygon([(tor[0], tor[1] - 9), (tor[0] + 9, tor[1]), (tor[0], tor[1] + 9), (tor[0] - 9, tor[1])], fill=SLATE)
    draw_text(draw, (tor[0] + 12, tor[1] + 8), "TOR", SLATE, FONT_12)
    draw_obstacle_marker(draw, rows[0], bounds, plot_rect)
    draw_vehicle_marker(draw, rows[idx], bounds, plot_rect, fill=color)


def draw_time_chart(
    draw: ImageDraw.ImageDraw,
    rows: list[dict[str, str]],
    idx: int,
    rect: tuple[int, int, int, int],
    title: str,
    series: list[tuple[str, str, str]],
    y_label: str = "meters",
) -> None:
    draw_panel(draw, rect, title)
    plot = (rect[0] + 55, rect[1] + 58, rect[2] - 24, rect[3] - 44)
    times = [as_float(row, "sim_time") for row in rows]
    max_time = max(times) or 1.0
    values = [[as_float(row, column) for row in rows] for _, column, _ in series]
    max_y = max(max(value_list) for value_list in values)
    max_y = max(1.0, max_y * 1.06)

    for tick in range(5):
        y = plot[3] - tick * (plot[3] - plot[1]) / 4
        draw.line((plot[0], y, plot[2], y), fill=GRID, width=1)
        label = f"{max_y * tick / 4:.0f}"
        draw_text(draw, (plot[0] - 8, y - 7), label, MUTED, FONT_12, anchor="ra")
    draw.line((plot[0], plot[3], plot[2], plot[3]), fill="#94A3B8", width=1)
    draw.line((plot[0], plot[1], plot[0], plot[3]), fill="#94A3B8", width=1)

    def point(t: float, v: float) -> tuple[float, float]:
        x = plot[0] + t / max_time * (plot[2] - plot[0])
        y = plot[3] - v / max_y * (plot[3] - plot[1])
        return x, y

    t0 = as_float(rows[0], "t0")
    t0_x = point(t0, 0)[0]
    for dash_y in range(int(plot[1]), int(plot[3]), 10):
        draw.line((t0_x, dash_y, t0_x, min(plot[3], dash_y + 5)), fill=SLATE, width=1)
    draw_text(draw, (t0_x + 4, plot[1] + 6), "t0", SLATE, FONT_12)

    current_t = times[idx]
    cursor_x = point(current_t, 0)[0]
    draw.line((cursor_x, plot[1], cursor_x, plot[3]), fill="#0F172A", width=1)

    legend_x = plot[0]
    for label, column, color in series:
        pts = [point(t, as_float(row, column)) for t, row in zip(times, rows)]
        draw_polyline(draw, pts, tint(color), width=2)
        draw_polyline(draw, pts[: idx + 1], color, width=4)
        px, py = pts[idx]
        draw.ellipse((px - 5, py - 5, px + 5, py + 5), fill=color, outline="white", width=2)
        draw.rectangle((legend_x, rect[3] - 28, legend_x + 14, rect[3] - 16), fill=color)
        draw_text(draw, (legend_x + 20, rect[3] - 30), label, MUTED, FONT_12)
        legend_x += 145
    draw_text(draw, (rect[0] + 18, rect[3] - 30), y_label, MUTED, FONT_12)


def draw_metric_pill(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    label: str,
    value: str,
    fill: str,
    width: int = 145,
) -> None:
    x, y = xy
    draw.rounded_rectangle((x, y, x + width, y + 42), radius=12, fill=fill)
    draw_text(draw, (x + 12, y + 7), label, MUTED, FONT_12)
    draw_text(draw, (x + 12, y + 22), value, INK, FONT_16)


def draw_status(
    draw: ImageDraw.ImageDraw,
    row: dict[str, str],
    event: dict[str, str],
    result: dict[str, str],
    rect: tuple[int, int, int, int],
    title: str,
) -> None:
    draw_panel(draw, rect, title)
    t = as_float(row, "sim_time")
    d_ob = as_float(row, "distance_to_obstacle")
    d_odd = as_float(row, "distance_to_odd_exit")
    trigger = as_int(row, "trigger_flag")
    manual_ready = as_int(row, "manual_control_ready")
    collision = as_int(row, "collision_flag")
    draw_metric_pill(draw, (rect[0] + 20, rect[1] + 58), "time", f"{t:.2f}s", LIGHT_BLUE)
    draw_metric_pill(draw, (rect[0] + 175, rect[1] + 58), "hazard", event["hazard_source"], LIGHT_ORANGE)
    draw_metric_pill(draw, (rect[0] + 330, rect[1] + 58), "validity", f"V={result['V']}", LIGHT_GREEN if result["V"] == "1" else LIGHT_RED)
    rows = [
        ("distance_to_obstacle", f"{d_ob:.1f} m"),
        ("distance_to_odd_exit", f"{d_odd:.1f} m"),
        ("TOR trigger", "active" if trigger else "waiting"),
        ("manual ready", "yes" if manual_ready else "no"),
        ("collision_flag", str(collision)),
        ("delta_t source", event["delta_t_source"]),
    ]
    x0, y0 = rect[0] + 22, rect[1] + 112
    for i, (label, value) in enumerate(rows):
        y = y0 + i * 22
        draw_text(draw, (x0, y), label, MUTED, FONT_13)
        draw_text(draw, (x0 + 190, y), value, INK, FONT_13)


def draw_margin_bars(
    draw: ImageDraw.ImageDraw,
    result: dict[str, str],
    rect: tuple[int, int, int, int],
    title: str,
) -> None:
    draw_panel(draw, rect, title)
    plot = (rect[0] + 58, rect[1] + 64, rect[2] - 30, rect[3] - 24)
    center_x = plot[0] + (plot[2] - plot[0]) * 0.50
    draw.line((center_x, plot[1] - 4, center_x, plot[3] + 4), fill="#94A3B8", width=1)
    values = [float(result[margin]) for margin in ["MT", "MS", "MC", "ME"]]
    max_abs = max(3.0, max(abs(value) for value in values))
    positive_span = max(1.0, plot[2] - center_x - 58)
    negative_span = max(1.0, center_x - plot[0])
    for i, margin in enumerate(["MT", "MS", "MC", "ME"]):
        y = plot[1] + i * 32
        value = float(result[margin])
        color = MARGIN_COLORS[margin]
        draw_text(draw, (plot[0] - 12, y - 8), margin, color, FONT_14, anchor="ra")
        span = positive_span if value >= 0 else negative_span
        bar_len = min(abs(value) / max_abs, 1.0) * span
        if value >= 0:
            draw.rounded_rectangle((center_x, y - 9, center_x + bar_len, y + 9), radius=5, fill=color)
            draw_text(draw, (center_x + bar_len + 8, y - 9), f"{value:+.2f}", INK, FONT_13)
        else:
            draw.rounded_rectangle((center_x - bar_len, y - 9, center_x, y + 9), radius=5, fill=color)
            label_fill = "white" if bar_len > 46 else INK
            draw_text(draw, (center_x - bar_len + 8, y - 9), f"{value:+.2f}", label_fill, FONT_13)


def make_frame_canvas(width: int, height: int) -> Image.Image:
    return Image.new("RGB", (width, height), BG)


def save_gif(frames: list[Image.Image], path: Path, duration_ms: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        path,
        save_all=True,
        append_images=frames[1:],
        duration=duration_ms,
        loop=0,
        optimize=True,
        disposal=2,
    )
    preview = path.with_name(path.stem + "_preview.png")
    frames[min(len(frames) - 1, len(frames) // 2)].save(preview)


def build_obstacle_horizon(
    input_dir: Path,
    output_dir: Path,
    events: list[dict[str, str]],
    result_by_event: dict[str, dict[str, str]],
    seed: int,
    frame_count: int,
    duration_ms: int,
    size: tuple[int, int],
) -> Path:
    scenario = "obstacle_late_trigger"
    rows = read_csv(raw_log_path(input_dir, scenario, seed))
    event = event_for(events, scenario, seed)
    result = result_by_event[event["event_id"]]
    indices = sample_indices(len(rows), frame_count)
    frames: list[Image.Image] = []
    bounds = path_bounds(rows)
    for idx in indices:
        image = make_frame_canvas(*size)
        draw = ImageDraw.Draw(image)
        draw_header(
            draw,
            "Option A: Obstacle-driven trace horizon",
            "Waypoint replay trace with TOR, obstacle distance, ODD exit distance, and RMMA validity metadata.",
        )
        draw_map(draw, rows, idx, (44, 106, 680, 674), "Top-down trace reconstruction", bounds, BLUE)
        draw_time_chart(
            draw,
            rows,
            idx,
            (710, 106, 1236, 404),
            "Trace-derived hazard horizons",
            [("obstacle", "distance_to_obstacle", ORANGE), ("ODD exit", "distance_to_odd_exit", BLUE)],
        )
        draw_status(draw, rows[idx], event, result, (710, 426, 1236, 674), "RMMA reconstruction status")
        frames.append(image)
    path = output_dir / "gif_v3_option_a_obstacle_horizon.gif"
    save_gif(frames, path, duration_ms)
    return path


def draw_comparison_panel(
    draw: ImageDraw.ImageDraw,
    rows: list[dict[str, str]],
    idx: int,
    event: dict[str, str],
    result: dict[str, str],
    rect: tuple[int, int, int, int],
    title: str,
    bounds: tuple[float, float, float, float],
    color: str,
) -> None:
    draw_panel(draw, rect, title)
    map_rect = (rect[0] + 18, rect[1] + 54, rect[2] - 18, rect[1] + 282)
    points = line_points(rows, bounds, map_rect)
    draw_polyline(draw, points, "#CBD5E1", 3)
    draw_polyline(draw, points[: idx + 1], color, 5)
    draw_obstacle_marker(draw, rows[0], bounds, map_rect)
    draw_vehicle_marker(draw, rows[idx], bounds, map_rect, color)
    t0_idx = closest_time_index(rows, as_float(rows[0], "t0"))
    tor = points[t0_idx]
    draw.polygon([(tor[0], tor[1] - 7), (tor[0] + 7, tor[1]), (tor[0], tor[1] + 7), (tor[0] - 7, tor[1])], fill=SLATE)

    y = rect[1] + 306
    draw_metric_pill(draw, (rect[0] + 18, y), "V", result["V"], LIGHT_GREEN if result["V"] == "1" else LIGHT_RED, width=78)
    draw_metric_pill(draw, (rect[0] + 108, y), "MT", f"{float(result['MT']):+.2f}", LIGHT_GREEN if float(result["MT"]) >= 0 else LIGHT_RED, width=104)
    draw_metric_pill(draw, (rect[0] + 224, y), "hazard", event["hazard_source"], LIGHT_ORANGE, width=134)
    draw_metric_pill(draw, (rect[0] + 370, y), "delta_t", f"{float(event['delta_t']):.2f}s", LIGHT_BLUE, width=112)
    draw_margin_bars(draw, result, (rect[0] + 18, rect[1] + 378, rect[2] - 18, rect[3] - 18), "RMMA margins")


def build_valid_vs_invalid(
    input_dir: Path,
    output_dir: Path,
    events: list[dict[str, str]],
    result_by_event: dict[str, dict[str, str]],
    seed: int,
    frame_count: int,
    duration_ms: int,
    size: tuple[int, int],
) -> Path:
    left_scenario = "valid_handoff"
    right_scenario = "obstacle_late_trigger"
    left_rows = read_csv(raw_log_path(input_dir, left_scenario, seed))
    right_rows = read_csv(raw_log_path(input_dir, right_scenario, seed))
    left_event = event_for(events, left_scenario, seed)
    right_event = event_for(events, right_scenario, seed)
    left_result = result_by_event[left_event["event_id"]]
    right_result = result_by_event[right_event["event_id"]]
    left_indices = sample_indices(len(left_rows), frame_count)
    right_indices = sample_indices(len(right_rows), frame_count)
    bounds = path_bounds(left_rows, right_rows)
    frames: list[Image.Image] = []
    for left_idx, right_idx in zip(left_indices, right_indices):
        image = make_frame_canvas(*size)
        draw = ImageDraw.Draw(image)
        draw_header(
            draw,
            "Option B: Valid handoff vs obstacle-driven invalid timing",
            "Side-by-side trace replay shows how the same RMMA pipeline separates positive and negative time margins.",
        )
        draw_comparison_panel(
            draw,
            left_rows,
            left_idx,
            left_event,
            left_result,
            (44, 106, 620, 674),
            "Valid handoff",
            bounds,
            GREEN,
        )
        draw_comparison_panel(
            draw,
            right_rows,
            right_idx,
            right_event,
            right_result,
            (660, 106, 1236, 674),
            "Obstacle-driven late TOR",
            bounds,
            RED,
        )
        frames.append(image)
    path = output_dir / "gif_v3_option_b_valid_vs_invalid.gif"
    save_gif(frames, path, duration_ms)
    return path


def draw_binary_timeline(
    draw: ImageDraw.ImageDraw,
    rows: list[dict[str, str]],
    idx: int,
    rect: tuple[int, int, int, int],
    title: str,
    channels: list[tuple[str, str, str]],
) -> None:
    draw_panel(draw, rect, title)
    plot = (rect[0] + 150, rect[1] + 58, rect[2] - 24, rect[3] - 38)
    max_time = max(as_float(row, "sim_time") for row in rows) or 1.0
    step = max(1, len(rows) // 240)
    for c_idx, (label, column, color) in enumerate(channels):
        y = plot[1] + c_idx * ((plot[3] - plot[1]) / max(1, len(channels) - 1))
        draw_text(draw, (rect[0] + 22, y - 8), label, MUTED, FONT_13)
        draw.line((plot[0], y, plot[2], y), fill=GRID, width=1)
        for row_idx in range(0, len(rows), step):
            row = rows[row_idx]
            x = plot[0] + as_float(row, "sim_time") / max_time * (plot[2] - plot[0])
            active = as_int(row, column)
            if row_idx <= idx:
                fill = color if active else RED
                width = 2
            else:
                fill = "#CBD5E1"
                width = 1
            draw.line((x, y - 8, x, y + 8), fill=fill, width=width)
    cursor_x = plot[0] + as_float(rows[idx], "sim_time") / max_time * (plot[2] - plot[0])
    draw.line((cursor_x, plot[1] - 22, cursor_x, plot[3] + 22), fill=INK, width=1)
    draw_text(draw, (cursor_x + 4, plot[1] - 22), f"{as_float(rows[idx], 'sim_time'):.1f}s", INK, FONT_12)


def build_evidence_channels(
    input_dir: Path,
    output_dir: Path,
    events: list[dict[str, str]],
    result_by_event: dict[str, dict[str, str]],
    seed: int,
    frame_count: int,
    duration_ms: int,
    size: tuple[int, int],
) -> Path:
    scenario = "time_awareness_evidence_failure"
    rows = read_csv(raw_log_path(input_dir, scenario, seed))
    event = event_for(events, scenario, seed)
    result = result_by_event[event["event_id"]]
    indices = sample_indices(len(rows), frame_count)
    bounds = path_bounds(rows)
    frames: list[Image.Image] = []
    for idx in indices:
        image = make_frame_canvas(*size)
        draw = ImageDraw.Draw(image)
        draw_header(
            draw,
            "Option C: Evidence margin from runtime artifacts",
            "Replay of log-channel completeness plus HMI/DMS state machine fields used to reconstruct E and tau_sat.",
        )
        draw_map(draw, rows, idx, (44, 106, 500, 674), "Mixed-failure trace", bounds, PURPLE)
        draw_binary_timeline(
            draw,
            rows,
            idx,
            (530, 106, 1236, 370),
            "Log channels written per frame",
            [
                ("vehicle", "vehicle_record_written", GREEN),
                ("interface", "interface_record_written", ORANGE),
                ("planner", "planner_record_written", BLUE),
                ("timing", "timing_record_written", CYAN),
            ],
        )
        draw_binary_timeline(
            draw,
            rows,
            idx,
            (530, 392, 1236, 566),
            "HMI/DMS replay states",
            [
                ("HMI alert", "hmi_alert_active", PURPLE),
                ("driver gaze", "driver_gaze_available", GREEN),
                ("manual ready", "manual_control_ready", BLUE),
            ],
        )
        draw_panel(draw, (530, 586, 1236, 674), "RMMA evidence summary")
        draw_metric_pill(draw, (552, 626), "E", f"{float(event['E']):.3f}", LIGHT_RED, width=112)
        draw_metric_pill(draw, (676, 626), "ME", f"{float(result['ME']):+.2f}", LIGHT_RED, width=112)
        draw_metric_pill(draw, (800, 626), "tau_sat", f"{float(event['tau_sat']):.2f}s", LIGHT_BLUE, width=134)
        draw_metric_pill(draw, (946, 626), "top actor", result["top_actor"], LIGHT_ORANGE, width=190)
        frames.append(image)
    path = output_dir / "gif_v3_option_c_evidence_channels.gif"
    save_gif(frames, path, duration_ms)
    return path


def build_seed_variation(
    input_dir: Path,
    output_dir: Path,
    events: list[dict[str, str]],
    seed: int,
    frame_count: int,
    duration_ms: int,
    size: tuple[int, int],
) -> Path:
    scenario = "obstacle_late_trigger"
    seeds = list(range(seed, seed + 10))
    traces = [(s, read_csv(raw_log_path(input_dir, scenario, s))) for s in seeds]
    event_rows = [event_for(events, scenario, s) for s in seeds]
    indices_by_trace = {s: sample_indices(len(rows), frame_count) for s, rows in traces}
    frames: list[Image.Image] = []
    max_time = max(as_float(rows[-1], "sim_time") for _, rows in traces)
    max_distance = max(as_float(row, "distance_to_obstacle") for _, rows in traces for row in rows)
    delta_ts = [float(event["delta_t"]) for event in event_rows]

    for frame_i in range(frame_count):
        image = make_frame_canvas(*size)
        draw = ImageDraw.Draw(image)
        draw_header(
            draw,
            "Option D: 10-seed obstacle horizon variation",
            "All seeds use the same scenario label but varied speed, trigger time, obstacle distance, readiness, and rollout bias.",
        )
        chart = (44, 106, 820, 674)
        draw_panel(draw, chart, "Distance-to-obstacle traces across seeds")
        plot = (chart[0] + 68, chart[1] + 62, chart[2] - 28, chart[3] - 54)
        for tick in range(6):
            y = plot[3] - tick * (plot[3] - plot[1]) / 5
            draw.line((plot[0], y, plot[2], y), fill=GRID, width=1)
            draw_text(draw, (plot[0] - 10, y - 7), f"{max_distance * tick / 5:.0f}", MUTED, FONT_12, anchor="ra")
        draw.line((plot[0], plot[3], plot[2], plot[3]), fill="#94A3B8", width=1)
        draw.line((plot[0], plot[1], plot[0], plot[3]), fill="#94A3B8", width=1)

        def chart_point(t: float, d: float) -> tuple[float, float]:
            x = plot[0] + t / max_time * (plot[2] - plot[0])
            y = plot[3] - d / max_distance * (plot[3] - plot[1])
            return x, y

        palette = [BLUE, ORANGE, GREEN, PURPLE, CYAN, RED, "#0F766E", "#9333EA", "#EA580C", "#475569"]
        for color_i, (s, rows) in enumerate(traces):
            pts = [chart_point(as_float(row, "sim_time"), as_float(row, "distance_to_obstacle")) for row in rows]
            draw_polyline(draw, pts, "#CBD5E1", 2)
            trace_idx = indices_by_trace[s][min(frame_i, len(indices_by_trace[s]) - 1)]
            draw_polyline(draw, pts[: trace_idx + 1], palette[color_i], 3)
            px, py = pts[trace_idx]
            draw.ellipse((px - 5, py - 5, px + 5, py + 5), fill=palette[color_i], outline="white", width=1)
        draw_text(draw, (plot[0], plot[3] + 24), "simulation time (s)", MUTED, FONT_12)
        draw_text(draw, (plot[0] - 50, plot[1] - 26), "meters", MUTED, FONT_12)

        summary = (850, 106, 1236, 674)
        draw_panel(draw, summary, "Seed-level reconstructed delta_t")
        mean_dt = mean(delta_ts)
        sd_dt = pstdev(delta_ts)
        draw_metric_pill(draw, (summary[0] + 20, summary[1] + 58), "mean", f"{mean_dt:.2f}s", LIGHT_BLUE, width=112)
        draw_metric_pill(draw, (summary[0] + 144, summary[1] + 58), "std", f"{sd_dt:.3f}", LIGHT_GREEN, width=112)
        draw_metric_pill(draw, (summary[0] + 268, summary[1] + 58), "rows", "10", LIGHT_ORANGE, width=76)
        bar_left = summary[0] + 74
        bar_top = summary[1] + 134
        bar_right = summary[2] - 34
        max_dt = max(delta_ts)
        for i, (s, dt) in enumerate(zip(seeds, delta_ts)):
            y = bar_top + i * 36
            draw_text(draw, (summary[0] + 22, y - 7), str(s), MUTED, FONT_12)
            width = (dt / max_dt) * (bar_right - bar_left)
            active = i <= int(frame_i / max(1, frame_count - 1) * 9)
            fill = palette[i] if active else "#CBD5E1"
            draw.rounded_rectangle((bar_left, y - 9, bar_left + width, y + 9), radius=5, fill=fill)
            draw_text(draw, (bar_right + 8, y - 7), f"{dt:.2f}s", INK, FONT_12)
        frames.append(image)
    path = output_dir / "gif_v3_option_d_seed_variation.gif"
    save_gif(frames, path, duration_ms)
    return path


def write_manifest(output_dir: Path, paths: list[Path]) -> None:
    lines = [
        "# V3 Trace Animations",
        "",
        "These GIFs are reconstructed from CARLA RMMA V3 raw trace logs. They are suitable for presentation and paper supplements.",
        "Use the wording `trace reconstruction` or `waypoint kinematic replay`; do not describe them as closed-loop ADS control or physical collision videos.",
        "",
        "| Option | File | Best use |",
        "|---|---|---|",
        "| A | `gif_v3_option_a_obstacle_horizon.gif` | Explain obstacle-driven hazard horizon and TOR timing. |",
        "| B | `gif_v3_option_b_valid_vs_invalid.gif` | Compare a valid handoff against an obstacle-driven invalid timing case. |",
        "| C | `gif_v3_option_c_evidence_channels.gif` | Show how E and tau_sat are reconstructed from runtime artifacts. |",
        "| D | `gif_v3_option_d_seed_variation.gif` | Show that V3 seeds introduce scenario variation, not only repeatability. |",
        "",
        "Preview PNGs are generated beside each GIF for quick slide browsing.",
        "",
        "Generated files:",
    ]
    for path in paths:
        lines.append(f"- `{path.name}`")
        lines.append(f"- `{path.stem}_preview.png`")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def copy_to_package(output_dir: Path, package_output: Path) -> None:
    package_output.mkdir(parents=True, exist_ok=True)
    for pattern in ("*.gif", "*_preview.png", "README.md"):
        for src in output_dir.glob(pattern):
            shutil.copy2(src, package_output / src.name)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--package-output", type=Path, default=DEFAULT_PACKAGE_OUTPUT)
    parser.add_argument("--seed", type=int, default=364464)
    parser.add_argument("--frames", type=int, default=72)
    parser.add_argument("--duration-ms", type=int, default=85)
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    events, result_by_event = load_events_and_results(args.input)
    size = (args.width, args.height)
    generated: list[Path] = []
    builders = [
        build_obstacle_horizon,
        build_valid_vs_invalid,
        build_evidence_channels,
    ]
    for builder in builders:
        generated.append(
            builder(
                args.input,
                args.output,
                events,
                result_by_event,
                args.seed,
                args.frames,
                args.duration_ms,
                size,
            )
        )
        gc.collect()
    generated.append(
        build_seed_variation(
            args.input,
            args.output,
            events,
            args.seed,
            args.frames,
            args.duration_ms,
            size,
        )
    )
    write_manifest(args.output, generated)
    if args.package_output:
        copy_to_package(args.output, args.package_output)
    print(f"Wrote {len(generated)} trace animations to {args.output}")
    if args.package_output:
        print(f"Copied animations to {args.package_output}")


if __name__ == "__main__":
    main()
