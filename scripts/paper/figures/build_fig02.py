"""Build Fig. 2 — 7-layer CPS stack of an L4 passenger AV (§III.A).

**Status: layout-reference only.** The source of truth for Fig. 2 is the AI
image-gen prompt at ``scripts/paper/figures/fig02_prompt.md``. This Matplotlib
draft is retained for two reasons:

1. as a *minimalist layout reference* (layer order, label palette, column
   positions) for iterating the AI prompt;
2. as a fallback render in case the AI pipeline is unavailable.

The intended visual aesthetic for the paper is the richer block-diagram with
dashed amber envelope, ID badges, and leader-lined annotations described in
``fig02_prompt.md`` — *not* the minimalist text-stripe rendered here.

Outputs (both written under ``output/figures/``):
* ``fig02_stack.pdf`` — fallback render only.
* ``fig02_stack.png`` — fallback render only; HTML preview points here until
  the AI render replaces it.

Run::

    .venv/bin/python scripts/paper/figures/build_fig02.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# --------------------------------------------------------------------------- #
# STYLE_GUIDE palette — identical to Fig. 1
# --------------------------------------------------------------------------- #
DEEP_BLUE = "#1E3A8A"
SLATE = "#475569"
AMBER = "#D97706"
CRIMSON = "#B91C1C"
AMBER_SOFT = "#FEF3C7"
TEXT = "#0F172A"

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": [
            "Inter",
            "Helvetica Neue",
            "Helvetica",
            "Arial",
            "DejaVu Sans",
        ],
        "font.size": 11,
        "axes.linewidth": 0.7,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.08,
    }
)

# --------------------------------------------------------------------------- #
# DATA — layers, top to bottom in the figure.
# Each label is a single precise term: no slashes, no "X / Y" disjunctions.
# Tuple: (layer_id, layer_name, failure_mode, accountable_agent, is_envelope)
# --------------------------------------------------------------------------- #
LAYERS = [
    ("(g)", "Governance envelope",        "policy gap",         "ASDE",                  True),
    ("(f)", "Remote operator",            "escalation latency", "NUiC operator",         False),
    ("(e)", "V2X & HD-map infrastructure", "stale map",         "infrastructure provider", False),
    ("(d)", "OTA update channel",         "silent regression",  "ADS Developer",         False),
    ("(c)", "Foundation-model planner",   "reasoning conflict", "ADS Developer",         False),
    ("(b)", "On-vehicle ADS",             "perception failure", "ADS Manufacturer",      False),
    ("(a)", "Actuators + ECU",            "actuator fault",     "OEM",                   False),
]

# --------------------------------------------------------------------------- #
# FIGURE
# --------------------------------------------------------------------------- #
fig, ax = plt.subplots(figsize=(6.4, 8.2))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")

# Layout constants
ROW_H = 1.30
Y_TOP = 9.40  # top edge of first (g) row
N = len(LAYERS)

# x positions (within 0–10 canvas)
X_PAD_L = 0.25
X_PAD_R = 9.75
X_ID = 0.45
X_NAME = 1.30
X_FMODE = 0.65
X_AGENT = X_PAD_R - 0.10

# --------------------------------------------------------------------------- #
# Pass 1: amber band for (g) envelope (drawn first so hairlines overlay)
# --------------------------------------------------------------------------- #
for i, (_, _, _, _, is_env) in enumerate(LAYERS):
    if not is_env:
        continue
    y_top = Y_TOP - i * ROW_H
    y_bot = y_top - ROW_H
    rect = mpatches.Rectangle(
        (X_PAD_L, y_bot), X_PAD_R - X_PAD_L, ROW_H,
        facecolor=AMBER_SOFT, edgecolor="none", zorder=1,
    )
    ax.add_patch(rect)

# --------------------------------------------------------------------------- #
# Pass 2: row hairlines (slate, thin) + amber border for (g)
# --------------------------------------------------------------------------- #
for i in range(N + 1):
    y = Y_TOP - i * ROW_H
    is_amber_edge = (
        (i < N and LAYERS[i][4])           # top edge of envelope row
        or (i > 0 and LAYERS[i - 1][4])    # bottom edge of envelope row
    )
    if is_amber_edge:
        ax.plot(
            [X_PAD_L, X_PAD_R], [y, y],
            color=AMBER, linewidth=1.0, zorder=3,
        )
    else:
        ax.plot(
            [X_PAD_L, X_PAD_R], [y, y],
            color=SLATE, linewidth=0.45, alpha=0.55, zorder=2,
        )

# --------------------------------------------------------------------------- #
# Pass 3: text (on top of fills & hairlines)
# --------------------------------------------------------------------------- #
for i, (lab, name, fmode, agent, is_env) in enumerate(LAYERS):
    y_top = Y_TOP - i * ROW_H
    cy_name = y_top - 0.42
    cy_annot = y_top - 0.92

    # Top line: layer ID + layer name
    ax.text(
        X_ID, cy_name, lab,
        ha="left", va="center",
        color=SLATE, fontsize=10.5, fontweight="bold", zorder=5,
    )
    ax.text(
        X_NAME, cy_name, name,
        ha="left", va="center",
        color=TEXT, fontsize=11.0, fontweight="bold", zorder=5,
    )

    # Bottom line: failure mode (left, crimson italic) +
    #              accountable agent (right, deep-blue italic)
    ax.text(
        X_FMODE, cy_annot, fmode,
        ha="left", va="center",
        color=CRIMSON, fontsize=9.5, fontstyle="italic", zorder=5,
    )
    ax.text(
        X_AGENT, cy_annot, agent,
        ha="right", va="center",
        color=DEEP_BLUE, fontsize=9.5, fontstyle="italic", zorder=5,
    )

# --------------------------------------------------------------------------- #
# OUTPUT
# --------------------------------------------------------------------------- #
OUT = Path(__file__).resolve().parents[3] / "output" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

fig.savefig(OUT / "fig02_stack.pdf", facecolor="white")
fig.savefig(OUT / "fig02_stack.png", facecolor="white", dpi=240)
print(f"Wrote {OUT / 'fig02_stack.pdf'}")
print(f"Wrote {OUT / 'fig02_stack.png'}")
