"""Build Fig. 4 — RMMA replay-to-allocation pipeline.

Deterministic Matplotlib render following STYLE_GUIDE.md. The figure is a
methods pipeline rather than a handoff gate or trend plot, so it complements
Figs. 1--3 without repeating their visual grammar.

Outputs:
  output/figures/fig04.png
  output/figures/fig04.pdf

Run from the project root:
  .venv/bin/python scripts/paper/figures/build_fig04.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import matplotlib.patches as patches


DEEP_BLUE = "#1E3A8A"
SLATE = "#475569"
AMBER = "#D97706"
TEAL = "#0891B2"
CRIMSON = "#B91C1C"
BLUE_SOFT = "#DBEAFE"
TEAL_SOFT = "#CFFAFE"
AMBER_SOFT = "#FEF3C7"
CRIMSON_SOFT = "#FEE2E2"
GRAY_SOFT = "#F3F4F6"
TEXT = "#0F172A"
TEXT2 = "#475569"
BORDER = "#E5E7EB"

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 10,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.06,
    }
)


def box(ax, xy, w, h, title, subtitle, fc, ec=SLATE, lw=1.0, title_color=TEXT, small=False):
    x, y = xy
    rect = patches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.018,rounding_size=0.035",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
    )
    ax.add_patch(rect)
    title_fs = 8.9 if small else 10.0
    subtitle_fs = 7.2 if small else 7.9
    ax.text(x + w / 2, y + h * 0.69, title, ha="center", va="center", color=title_color, fontsize=title_fs, weight="bold", linespacing=1.05)
    ax.text(x + w / 2, y + h * 0.32, subtitle, ha="center", va="center", color=TEXT2, fontsize=subtitle_fs, linespacing=1.12)
    return rect


def arrow(ax, start, end, color=SLATE, lw=1.15, style="-|>"):
    ax.annotate(
        "",
        xy=end,
        xytext=start,
        arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=12, shrinkA=4, shrinkB=4),
    )


def main() -> None:
    fig, ax = plt.subplots(figsize=(13.4, 7.2), dpi=180)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Header band
    ax.text(0.03, 0.95, "RMMA replay-to-allocation pipeline", color=TEXT, fontsize=15, weight="bold", va="center")
    ax.text(
        0.03,
        0.905,
        "Functional validation uses replay traces plus predeclared safety-case quantities; it does not estimate crash rates.",
        color=TEXT2,
        fontsize=9.5,
        va="center",
    )

    # Main pipeline boxes.
    y = 0.60
    h = 0.18
    w = 0.135
    xs = [0.035, 0.195, 0.355, 0.515, 0.675, 0.835]
    box(
        ax,
        (xs[0], y),
        w,
        h,
        "Replay logs",
        "EDR / DSSAD\nHMI / DMS\nplanner / OTA",
        GRAY_SOFT,
    )
    box(
        ax,
        (xs[1], y),
        w,
        h,
        "Parameter\nextraction",
        "Delta t, Lq, deltaM\ntauSAT, U_H, J\nE, W",
        BLUE_SOFT,
        ec=DEEP_BLUE,
        title_color=DEEP_BLUE,
    )
    box(
        ax,
        (xs[2], y),
        w,
        h,
        "Signed margins",
        "MT timing\nMS awareness\nMC control\nME evidence",
        TEAL_SOFT,
        ec=TEAL,
        title_color=TEAL,
    )
    box(
        ax,
        (xs[3], y),
        w,
        h,
        "Validity test",
        "V = 1[min{M} >= 0]\nminimum gate",
        AMBER_SOFT,
        ec=AMBER,
        title_color=AMBER,
    )
    box(
        ax,
        (xs[4], y),
        w,
        h,
        "Failure vector",
        "Phi = [-M]+\nchannel deficit\nseverity",
        CRIMSON_SOFT,
        ec=CRIMSON,
        title_color=CRIMSON,
    )
    box(
        ax,
        (xs[5], y),
        w,
        h,
        "Allocation\nprior",
        "A = W Phi / sum(W Phi)\nactor-channel\nresponsibility",
        BLUE_SOFT,
        ec=DEEP_BLUE,
        title_color=DEEP_BLUE,
    )
    for i in range(5):
        arrow(ax, (xs[i] + w, y + h / 2), (xs[i + 1], y + h / 2), color=SLATE)

    # Pass/fail branches.
    ax.plot([xs[3] + w * 0.50, xs[3] + w * 0.50], [y, 0.49], color=AMBER, lw=1.1, linestyle=(0, (4, 3)))
    box(
        ax,
        (xs[3] - 0.01, 0.365),
        w + 0.02,
        0.095,
        "All margins pass",
        "valid transfer\nV = 1",
        "white",
        ec=TEAL,
        title_color=TEAL,
    )
    ax.text(xs[3] + w * 0.50 + 0.012, 0.505, "pass", color=TEAL, fontsize=8.5, weight="bold", ha="left")
    ax.text(xs[4] - 0.020, y + h * 0.73, "fail", color=CRIMSON, fontsize=8.5, weight="bold", ha="right")

    # Validation loop.
    outer = patches.FancyBboxPatch(
        (0.035, 0.10),
        0.93,
        0.20,
        boxstyle="round,pad=0.018,rounding_size=0.035",
        facecolor="white",
        edgecolor=BORDER,
        linewidth=1.0,
    )
    ax.add_patch(outer)
    ax.text(0.055, 0.245, "Replay validation harness", color=TEXT, fontsize=11.5, weight="bold", ha="left", va="center")
    validation_items = [
        ("100 events", "valid / late / SAT\nCF / evidence"),
        ("Ablations", "median, average\nno evidence\nno timing slack"),
        ("Sensitivity", "q, Emin, epsilon\ndeltaM +/-20%"),
        ("Metrics", "false-valid\nchannel recall\nstability"),
    ]
    item_w = 0.205
    item_xs = [0.055, 0.295, 0.535, 0.755]
    for ix, (title, subtitle) in zip(item_xs, validation_items):
        box(ax, (ix, 0.118), item_w, 0.105, title, subtitle, GRAY_SOFT, ec=BORDER, lw=0.8, title_color=TEXT, small=True)
    for ix in item_xs[:-1]:
        arrow(ax, (ix + item_w, 0.172), (ix + 0.240, 0.172), color=SLATE, lw=0.9)

    # Feedback arrows from validation harness to model pieces.
    arrow(ax, (0.50, 0.28), (xs[2] + w / 2, y), color=TEAL, lw=1.0, style="-|>")
    arrow(ax, (0.82, 0.28), (xs[5] + w / 2, y), color=DEEP_BLUE, lw=1.0, style="-|>")
    ax.text(0.415, 0.305, "stress margins", color=TEAL, fontsize=8.5, ha="center")
    ax.text(0.825, 0.305, "stress allocation", color=DEEP_BLUE, fontsize=8.5, ha="center")

    out = Path(__file__).resolve().parents[3] / "output" / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "fig04.png", facecolor="white", dpi=260)
    fig.savefig(out / "fig04.pdf", facecolor="white")
    print(f"Wrote {out / 'fig04.png'}")
    print(f"Wrote {out / 'fig04.pdf'}")


if __name__ == "__main__":
    main()
