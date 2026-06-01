"""Compose CARLA V3 screenshots into a presentation-ready panel."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.image as mpimg
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_INPUT = PROJECT_ROOT / "output" / "carla_v3" / "figures" / "screenshots"
DEFAULT_OUTPUT = DEFAULT_INPUT

SCENES = [
    ("valid_handoff", "Valid handoff"),
    ("obstacle_late_trigger", "Obstacle-driven late TOR"),
    ("time_awareness_evidence_failure", "Mixed time + awareness + evidence"),
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    fig, axes = plt.subplots(2, 3, figsize=(15.5, 8.0))
    for col, (scenario, title) in enumerate(SCENES):
        for row, view in enumerate(["topdown", "chase"]):
            path = args.input / f"carla_v3_{scenario}_{view}.png"
            image = mpimg.imread(path)
            ax = axes[row, col]
            ax.imshow(image)
            ax.axis("off")
            if row == 0:
                ax.set_title(title, fontsize=13, fontweight="bold", pad=8)
            if col == 0:
                ax.text(
                    -0.03,
                    0.5,
                    "Top-down" if row == 0 else "Chase",
                    transform=ax.transAxes,
                    rotation=90,
                    va="center",
                    ha="right",
                    fontsize=11,
                    fontweight="bold",
                )
    fig.suptitle(
        "CARLA V3 Scenario Snapshots: waypoint kinematic replay, proximity horizons, no physical collision flags",
        fontsize=15,
        fontweight="bold",
        x=0.05,
        ha="left",
    )
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    args.output.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output / "fig_v3_carla_screenshot_panel.png", dpi=180, bbox_inches="tight")
    fig.savefig(args.output / "fig_v3_carla_screenshot_panel.pdf", bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {args.output / 'fig_v3_carla_screenshot_panel.png'}")


if __name__ == "__main__":
    main()

