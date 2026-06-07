"""Compose CARLA V3 screenshots into a presentation-ready panel."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.image as mpimg
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_INPUT = PROJECT_ROOT / "figures" / "carla_v3" / "screenshots"
DEFAULT_OUTPUT = DEFAULT_INPUT

# obstacle_late_trigger and time_awareness_evidence_failure share the same Town10HD
# route/camera setup in V3 captures, so only two distinct scenes are shown.
SCENES = [
    ("valid_handoff", "Valid handoff"),
    ("obstacle_late_trigger", "Obstacle-driven late TOR"),
]

VIEWS = ("topdown", "chase")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--views",
        choices=("both", "topdown"),
        default="both",
        help="Use topdown only for a single-row IEEE-friendly panel.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    views = list(VIEWS) if args.views == "both" else ["topdown"]
    nrows, ncols = len(views), len(SCENES)
    width = 5.0 * ncols + 1.0
    height = 3.6 * nrows + (1.2 if len(views) > 1 else 0.8)
    fig, axes = plt.subplots(nrows, ncols, figsize=(width, height), squeeze=False)

    for col, (scenario, title) in enumerate(SCENES):
        for row, view in enumerate(views):
            path = args.input / f"carla_v3_{scenario}_{view}.png"
            image = mpimg.imread(path)
            ax = axes[row, col]
            ax.imshow(image)
            ax.axis("off")
            if row == 0:
                ax.set_title(title, fontsize=12, fontweight="bold", pad=6)
            if col == 0 and len(views) > 1:
                ax.text(
                    -0.04,
                    0.5,
                    "Top-down" if view == "topdown" else "Chase",
                    transform=ax.transAxes,
                    rotation=90,
                    va="center",
                    ha="right",
                    fontsize=10,
                    fontweight="bold",
                )

    fig.suptitle(
        "CARLA V3 snapshots (kinematic replay; proximity horizons; no collision flags)",
        fontsize=13,
        fontweight="bold",
        x=0.04,
        ha="left",
    )
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    args.output.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output / "fig_v3_carla_screenshot_panel.png", dpi=180, bbox_inches="tight")
    fig.savefig(args.output / "fig_v3_carla_screenshot_panel.pdf", bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {args.output / 'fig_v3_carla_screenshot_panel.png'}")


if __name__ == "__main__":
    main()
