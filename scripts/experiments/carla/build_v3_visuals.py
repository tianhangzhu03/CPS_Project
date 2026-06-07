"""Build paper/presentation figures for the CARLA RMMA V3 experiment."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, pstdev
from typing import Any

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_INPUT = PROJECT_ROOT / "experiments" / "carla_v3" / "data"
DEFAULT_OUTPUT = PROJECT_ROOT / "figures" / "carla_v3" / "data"

SCENARIO_ORDER = [
    "valid_handoff",
    "late_trigger",
    "obstacle_late_trigger",
    "cf_failure",
    "evidence_failure",
    "late_trigger_cf_failure",
    "cf_evidence_failure",
    "time_awareness_evidence_failure",
]

SCENARIO_LABELS = {
    "valid_handoff": "Valid",
    "late_trigger": "Late TOR\nODD",
    "obstacle_late_trigger": "Late TOR\nObstacle",
    "cf_failure": "Control",
    "evidence_failure": "Evidence",
    "late_trigger_cf_failure": "Time+Control",
    "cf_evidence_failure": "Control+Evidence",
    "time_awareness_evidence_failure": "Time+Aware+Evidence",
}

MARGIN_COLORS = {
    "MT": "#2563EB",
    "MS": "#0891B2",
    "MC": "#D97706",
    "ME": "#DC2626",
}

ACTOR_COLORS = {
    "ADS developer": "#2563EB",
    "HMI/DMS owner": "#7C3AED",
    "Fleet operator": "#059669",
    "OTA/cyber owner": "#D97706",
    "Infrastructure provider": "#DC2626",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def f(row: dict[str, str], key: str) -> float:
    return float(row[key])


def scenario_rows(rows: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[row["scenario_type"]].append(row)
    return grouped


def setup_axes(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color="#E5E7EB", linewidth=0.8)
    ax.set_axisbelow(True)


def save_figure(fig: plt.Figure, output_dir: Path, name: str) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / f"{name}.png", dpi=220, bbox_inches="tight")
    fig.savefig(output_dir / f"{name}.svg", bbox_inches="tight")
    plt.close(fig)


def build_margin_distribution(results: list[dict[str, str]], output_dir: Path) -> None:
    grouped = defaultdict(list)
    for row in results:
        scenario = row["event_id"].split("_seed")[0].split("_", 2)[-1]
        grouped[scenario].append(row)

    fig, axes = plt.subplots(2, 2, figsize=(13.5, 7.8), sharex=True)
    for ax, margin in zip(axes.ravel(), ["MT", "MS", "MC", "ME"]):
        data = [[f(row, margin) for row in grouped[scenario]] for scenario in SCENARIO_ORDER]
        box = ax.boxplot(data, patch_artist=True, widths=0.62, showfliers=False)
        for patch in box["boxes"]:
            patch.set_facecolor(MARGIN_COLORS[margin])
            patch.set_alpha(0.22)
            patch.set_edgecolor(MARGIN_COLORS[margin])
        for element in ["whiskers", "caps", "medians"]:
            for artist in box[element]:
                artist.set_color("#334155")
                artist.set_linewidth(1.2)
        ax.axhline(0, color="#111827", linewidth=1.0)
        ax.set_title(f"{margin} distribution", loc="left", fontsize=12, fontweight="bold")
        ax.set_ylabel("Margin value")
        setup_axes(ax)
    axes[-1, 0].set_xticks(range(1, len(SCENARIO_ORDER) + 1), [SCENARIO_LABELS[s] for s in SCENARIO_ORDER], rotation=35, ha="right")
    axes[-1, 1].set_xticks(range(1, len(SCENARIO_ORDER) + 1), [SCENARIO_LABELS[s] for s in SCENARIO_ORDER], rotation=35, ha="right")
    fig.suptitle("V3 RMMA Margin Distributions Across Seed Variations", fontsize=15, fontweight="bold", x=0.08, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    save_figure(fig, output_dir, "fig_v3_margin_distributions")


def build_validity_hazard(events: list[dict[str, str]], results: list[dict[str, str]], output_dir: Path) -> None:
    event_by_id = {row["event_id"]: row for row in events}
    result_by_scenario: dict[str, list[dict[str, str]]] = defaultdict(list)
    hazard_by_scenario: dict[str, Counter[str]] = defaultdict(Counter)
    for row in results:
        event = event_by_id[row["event_id"]]
        result_by_scenario[event["scenario_type"]].append(row)
        hazard_by_scenario[event["scenario_type"]][event["hazard_source"]] += 1

    x = np.arange(len(SCENARIO_ORDER))
    validity = [mean(float(row["V"]) for row in result_by_scenario[scenario]) for scenario in SCENARIO_ORDER]
    obstacle = [hazard_by_scenario[scenario]["obstacle"] for scenario in SCENARIO_ORDER]
    odd = [hazard_by_scenario[scenario]["odd_exit"] for scenario in SCENARIO_ORDER]

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.4))
    axes[0].bar(x, validity, color=["#059669" if v > 0 else "#DC2626" for v in validity], width=0.65)
    axes[0].set_ylim(0, 1.08)
    axes[0].set_ylabel("Validity rate")
    axes[0].set_title("RMMA validity by scenario", loc="left", fontsize=12, fontweight="bold")
    axes[0].set_xticks(x, [SCENARIO_LABELS[s] for s in SCENARIO_ORDER], rotation=35, ha="right")
    setup_axes(axes[0])

    axes[1].bar(x, obstacle, color="#D97706", width=0.65, label="Obstacle horizon")
    axes[1].bar(x, odd, bottom=obstacle, color="#2563EB", width=0.65, label="ODD exit horizon")
    axes[1].set_ylabel("Event rows")
    axes[1].set_title("Trace-derived hazard source", loc="left", fontsize=12, fontweight="bold")
    axes[1].set_xticks(x, [SCENARIO_LABELS[s] for s in SCENARIO_ORDER], rotation=35, ha="right")
    axes[1].legend(frameon=False, loc="upper left")
    setup_axes(axes[1])

    fig.suptitle("V3 Validity and Hazard Source Checks", fontsize=15, fontweight="bold", x=0.08, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    save_figure(fig, output_dir, "fig_v3_validity_hazard")


def build_actor_allocation(events: list[dict[str, str]], results: list[dict[str, str]], output_dir: Path) -> None:
    event_by_id = {row["event_id"]: row for row in events}
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in results:
        grouped[event_by_id[row["event_id"]]["scenario_type"]].append(row)

    actor_fields = [
        ("ADS developer", "allocation_ADS_developer"),
        ("HMI/DMS owner", "allocation_HMI_DMS_owner"),
        ("Fleet operator", "allocation_Fleet_operator"),
        ("OTA/cyber owner", "allocation_OTA_cyber_owner"),
        ("Infrastructure provider", "allocation_Infrastructure_provider"),
    ]

    fig, ax = plt.subplots(figsize=(13.2, 5.0))
    x = np.arange(len(SCENARIO_ORDER))
    bottom = np.zeros(len(SCENARIO_ORDER))
    for actor, field in actor_fields:
        values = []
        for scenario in SCENARIO_ORDER:
            rows = grouped[scenario]
            values.append(mean(float(row[field]) for row in rows))
        ax.bar(x, values, bottom=bottom, width=0.68, color=ACTOR_COLORS[actor], label=actor)
        bottom += np.array(values)

    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Mean actor allocation")
    ax.set_xticks(x, [SCENARIO_LABELS[s] for s in SCENARIO_ORDER], rotation=35, ha="right")
    ax.set_title("Mean shared allocation under W_BASE", loc="left", fontsize=12, fontweight="bold")
    ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.20))
    setup_axes(ax)
    fig.tight_layout()
    save_figure(fig, output_dir, "fig_v3_actor_allocation")


def build_seed_variation(events: list[dict[str, str]], output_dir: Path) -> None:
    grouped = scenario_rows(events)
    metrics = ["delta_t", "tau_sat", "m_c_raw", "E"]
    labels = ["Delta t", "tau_SAT", "M_C raw", "E"]
    matrix = np.array(
        [
            [pstdev([f(row, metric) for row in grouped[scenario]]) for metric in metrics]
            for scenario in SCENARIO_ORDER
        ]
    )

    fig, ax = plt.subplots(figsize=(10.8, 5.8))
    im = ax.imshow(matrix, cmap="YlGnBu", aspect="auto")
    ax.set_xticks(range(len(metrics)), labels)
    ax.set_yticks(range(len(SCENARIO_ORDER)), [SCENARIO_LABELS[s].replace("\n", " ") for s in SCENARIO_ORDER])
    ax.set_title("Per-scenario standard deviation across 10 seeds", loc="left", fontsize=12, fontweight="bold")
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            ax.text(j, i, f"{matrix[i, j]:.3f}", ha="center", va="center", color="#111827", fontsize=9)
    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("Population standard deviation")
    fig.tight_layout()
    save_figure(fig, output_dir, "fig_v3_seed_variation_std")


def build_trace_horizons(input_dir: Path, output_dir: Path) -> None:
    traces = [
        ("valid_handoff", "valid_handoff_seed364464.csv"),
        ("late_trigger", "late_trigger_seed364464.csv"),
        ("obstacle_late_trigger", "obstacle_late_trigger_seed364464.csv"),
    ]
    fig, axes = plt.subplots(len(traces), 1, figsize=(10.8, 8.2), sharex=True)
    for ax, (scenario, file_name) in zip(axes, traces):
        rows = read_csv(input_dir / "raw_logs" / file_name)
        time = [f(row, "sim_time") for row in rows]
        obstacle = [f(row, "distance_to_obstacle") for row in rows]
        odd = [f(row, "distance_to_odd_exit") for row in rows]
        t0 = f(rows[0], "t0")
        ax.plot(time, obstacle, color="#D97706", linewidth=2, label="Obstacle distance")
        ax.plot(time, odd, color="#2563EB", linewidth=2, label="ODD exit distance")
        ax.axvline(t0, color="#111827", linestyle="--", linewidth=1.1, label="TOR t0")
        ax.set_ylabel("Distance (m)")
        ax.set_title(SCENARIO_LABELS[scenario].replace("\n", " "), loc="left", fontsize=11, fontweight="bold")
        setup_axes(ax)
    axes[0].legend(frameon=False, ncol=3, loc="upper right")
    axes[-1].set_xlabel("Simulation time (s)")
    fig.suptitle("Representative V3 Trace Horizons", fontsize=15, fontweight="bold", x=0.08, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    save_figure(fig, output_dir, "fig_v3_trace_horizons")


def write_manifest(output_dir: Path) -> None:
    lines = [
        "# V3 Data Figures",
        "",
        "| File | Use |",
        "|---|---|",
        "| `fig_v3_margin_distributions.png/svg` | RMMA margin distributions by scenario. |",
        "| `fig_v3_validity_hazard.png/svg` | Validity rates and trace-derived hazard sources. |",
        "| `fig_v3_actor_allocation.png/svg` | Mean actor allocation under W_BASE. |",
        "| `fig_v3_seed_variation_std.png/svg` | Per-scenario standard deviation across seeds. |",
        "| `fig_v3_trace_horizons.png/svg` | Representative distance-to-hazard traces. |",
    ]
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    events = read_csv(args.input / "carla_rmma_events.csv")
    results = read_csv(args.input / "carla_rmma_results.csv")
    build_margin_distribution(results, args.output)
    build_validity_hazard(events, results, args.output)
    build_actor_allocation(events, results, args.output)
    build_seed_variation(events, args.output)
    build_trace_horizons(args.input, args.output)
    write_manifest(args.output)
    print(f"Wrote figures to {args.output}")


if __name__ == "__main__":
    main()
