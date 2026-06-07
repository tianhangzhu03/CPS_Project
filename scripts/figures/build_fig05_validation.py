"""Build the paper validation figure from synthetic and CARLA V3 results.

Outputs:
  figures/paper/fig05_validation.png
  figures/paper/fig05_validation.pdf
  figures/paper/fig06_carla_snapshots.png
  figures/paper/fig06_carla_snapshots.pdf
"""
from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT_ROOT / "figures" / "paper"
CARLA_DATA_DIR = PROJECT_ROOT / "experiments" / "carla_v3" / "data"
CARLA_FIGURE_DIR = PROJECT_ROOT / "figures" / "carla_v3"

SCENARIOS = [
    "valid_handoff",
    "late_trigger",
    "obstacle_late_trigger",
    "cf_failure",
    "evidence_failure",
    "late_trigger_cf_failure",
    "cf_evidence_failure",
    "time_awareness_evidence_failure",
]

LABELS = {
    "valid_handoff": "Valid",
    "late_trigger": "Late ODD",
    "obstacle_late_trigger": "Late obs.",
    "cf_failure": "Control",
    "evidence_failure": "Evidence",
    "late_trigger_cf_failure": "Time+ctrl",
    "cf_evidence_failure": "Ctrl+evid.",
    "time_awareness_evidence_failure": "Time+SA+evid.",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def f(row: dict[str, str], key: str) -> float:
    return float(row[key])


def grouped_by_scenario(rows: list[dict[str, str]], events: dict[str, dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        scenario = events[row["event_id"]]["scenario_type"]
        grouped[scenario].append(row)
    return grouped


def style_axis(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color="#E5E7EB", linewidth=0.75)
    ax.set_axisbelow(True)


def format_normalized_margin(value: float, limit: float) -> str:
    if value >= limit:
        return r"$\geq 3$"
    if value <= -limit:
        return r"$\leq -3$"
    if abs(value) < 0.1:
        return f"{value:.2f}"
    return f"{value:.1f}"


def stacked_summary_bar(
    ax: plt.Axes,
    y: float,
    values: list[float],
    colors: list[str],
    labels: list[str],
    label_colors: list[str],
) -> None:
    left = 0.0
    for value, color, label, label_color in zip(values, colors, labels, label_colors):
        ax.barh(y, value, left=left, color=color, height=0.45)
        if value >= 8:
            label_size = 6 if value < 12 else 7
            ax.text(
                left + value / 2,
                y,
                label,
                ha="center",
                va="center",
                color=label_color,
                fontsize=label_size,
                fontweight="bold",
            )
        else:
            ax.text(left + value + 1.2, y, label, ha="left", va="center", color="#111827", fontsize=7, clip_on=False)
        left += value


def build() -> None:
    events = read_csv(CARLA_DATA_DIR / "carla_rmma_events.csv")
    results = read_csv(CARLA_DATA_DIR / "carla_rmma_results.csv")
    event_by_id = {row["event_id"]: row for row in events}
    grouped = grouped_by_scenario(results, event_by_id)

    margin_keys = ["MT", "MS", "MC", "ME"]
    margin_scales = np.array([10.0, 10.0, 0.25, 1.0])
    raw_margin_matrix = np.array(
        [[mean(f(row, key) for row in grouped[scenario]) for key in margin_keys] for scenario in SCENARIOS]
    )
    margin_matrix = raw_margin_matrix / margin_scales

    hazard_counts: dict[str, Counter[str]] = defaultdict(Counter)
    validity = []
    for scenario in SCENARIOS:
        rows = grouped[scenario]
        validity.append(mean(f(row, "V") for row in rows))
        for row in rows:
            hazard_counts[scenario][event_by_id[row["event_id"]]["hazard_source"]] += 1

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.titlesize": 8,
            "axes.labelsize": 7,
            "xtick.labelsize": 6.5,
            "ytick.labelsize": 6.5,
            "legend.fontsize": 7,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )

    fig = plt.figure(figsize=(3.55, 4.35), dpi=220)
    ax_heat = fig.add_axes([0.25, 0.42, 0.61, 0.50])
    ax_summary = fig.add_axes([0.17, 0.105, 0.79, 0.19])

    cmap = LinearSegmentedColormap.from_list("rmma_margin", ["#B42318", "#FFFFFF", "#087F8C"])
    color_limit = 3.0
    display_matrix = np.clip(margin_matrix, -color_limit, color_limit)
    norm = TwoSlopeNorm(vmin=-color_limit, vcenter=0.0, vmax=color_limit)
    im = ax_heat.imshow(display_matrix, aspect="auto", cmap=cmap, norm=norm)
    ax_heat.set_title("A. Normalized gate margins", loc="left", fontweight="bold", pad=6)
    ax_heat.set_xticks(range(len(margin_keys)), [r"$z_T$", r"$z_S$", r"$z_C$", r"$z_E$"])
    ax_heat.set_yticks(range(len(SCENARIOS)), [LABELS[s].replace("\n", " ") for s in SCENARIOS])
    ax_heat.tick_params(length=0)
    for i in range(margin_matrix.shape[0]):
        for j in range(margin_matrix.shape[1]):
            value = margin_matrix[i, j]
            color = "white" if abs(value) >= 2.0 else "#111827"
            ax_heat.text(
                j,
                i,
                format_normalized_margin(value, color_limit),
                ha="center",
                va="center",
                color=color,
                fontsize=6.5,
                fontweight="bold" if value < 0 else "normal",
            )
    ax_heat.axhline(0.5, color="white", linewidth=2.0)
    ax_heat.axhline(4.5, color="white", linewidth=2.0)
    for spine in ax_heat.spines.values():
        spine.set_visible(False)
    cbar = fig.colorbar(im, ax=ax_heat, fraction=0.047, pad=0.03, ticks=[-3, 0, 3])
    cbar.ax.tick_params(labelsize=5.5, length=2)
    cbar.ax.set_title(r"$z_j$", fontsize=6, pad=2)
    total_obstacle = sum(hazard_counts[s]["obstacle"] for s in SCENARIOS)
    total_odd = sum(hazard_counts[s]["odd_exit"] for s in SCENARIOS)
    total_valid = sum(validity) * 10.0
    total_invalid = len(results) - total_valid
    ax_summary.set_title("B. Trace composition", loc="left", fontweight="bold", pad=5)
    stacked_summary_bar(
        ax_summary,
        1.0,
        [total_obstacle, total_odd],
        ["#0E7490", "#A5F3FC"],
        [f"obstacle {int(total_obstacle)}", f"ODD exit {int(total_odd)}"],
        ["white", "#0F172A"],
    )
    stacked_summary_bar(
        ax_summary,
        0.25,
        [total_valid, total_invalid],
        ["#0891B2", "#B91C1C"],
        [f"valid {int(total_valid)}", f"invalid {int(total_invalid)}"],
        ["white", "white"],
    )
    ax_summary.set_xlim(0, len(results))
    ax_summary.set_yticks([1.0, 0.25], ["source", "gate"])
    ax_summary.set_xlabel("event rows (n=80)")
    ax_summary.spines["top"].set_visible(False)
    ax_summary.spines["right"].set_visible(False)
    ax_summary.spines["left"].set_visible(False)
    ax_summary.grid(axis="x", color="#E5E7EB", linewidth=0.6)
    ax_summary.set_axisbelow(True)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DIR / "fig05_validation.png", facecolor="white", dpi=260)
    fig.savefig(OUT_DIR / "fig05_validation.pdf", facecolor="white")
    plt.close(fig)
    print(f"Wrote {OUT_DIR / 'fig05_validation.png'}")
    print(f"Wrote {OUT_DIR / 'fig05_validation.pdf'}")

    screenshot_specs = [
        ("Valid handoff", CARLA_FIGURE_DIR / "screenshots" / "carla_v3_valid_handoff_chase.png"),
        ("Obstacle-driven late TOR", CARLA_FIGURE_DIR / "screenshots" / "carla_v3_obstacle_late_trigger_chase.png"),
    ]
    fig2 = plt.figure(figsize=(3.55, 3.85), dpi=220)
    axes = [
        fig2.add_axes([0.02, 0.535, 0.96, 0.43]),
        fig2.add_axes([0.02, 0.055, 0.96, 0.43]),
    ]
    for ax, (title, path) in zip(axes, screenshot_specs):
        image = mpimg.imread(path)
        ax.imshow(image)
        ax.set_axis_off()
        ax.text(
            0.02,
            0.94,
            title,
            transform=ax.transAxes,
            ha="left",
            va="top",
            fontsize=7.5,
            fontweight="bold",
            color="white",
            bbox={"facecolor": "#111827", "edgecolor": "none", "alpha": 0.82, "pad": 2.5},
        )
    fig2.savefig(OUT_DIR / "fig06_carla_snapshots.png", facecolor="white", dpi=260)
    fig2.savefig(OUT_DIR / "fig06_carla_snapshots.pdf", facecolor="white")
    plt.close(fig2)
    print(f"Wrote {OUT_DIR / 'fig06_carla_snapshots.png'}")
    print(f"Wrote {OUT_DIR / 'fig06_carla_snapshots.pdf'}")


if __name__ == "__main__":
    build()
