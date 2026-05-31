"""Build Fig. 1 — the long-tail paradox of automation (§II.C).

Two qualitative monotonically-declining curves on a shared unitless axis.

* **Deep-blue curve** — *handoff request rate*: gradual sigmoidal decline.
  Even at very mature ADS deployment the residual handoff rate does *not* go
  to zero; the long tail persists.
* **Crimson curve** — *conditional human-takeover reliability on the residual
  scenarios*: steeper sigmoidal decline.  As routine driving is absorbed by
  the system, the out-of-the-loop interval grows and the human's reliability
  on the surviving exceptional scenarios falls faster than the handoff rate
  itself.

The two curves cross in the lower-x region; an amber-shaded band labelled
*responsibility-gap regime* spans the crossover neighbourhood and marks the
range of ADS maturities in which neither the system nor the human is the
reliable agent of fallback — the inspirational core of §II.C.

Deterministic Matplotlib render that follows ``STYLE_GUIDE.md``.

Outputs (both written under ``output/figures/``):
* ``fig01_longtail.pdf`` — for IEEE LaTeX ``\\includegraphics``.
* ``fig01_longtail.png`` — for preview HTML / quick visual review.

Run::

    .venv/bin/python scripts/paper/figures/build_fig01.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------------------------------- #
# STYLE_GUIDE palette
# --------------------------------------------------------------------------- #
DEEP_BLUE = "#1E3A8A"
SLATE = "#475569"
AMBER = "#D97706"
CRIMSON = "#B91C1C"

AMBER_SOFT = "#FEF3C7"
GRAY_SOFT = "#F3F4F6"

TEXT = "#0F172A"
TEXT2 = "#475569"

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
        "font.size": 12,
        "axes.linewidth": 0.7,
        "savefig.bbox": "tight",
    }
)


# --------------------------------------------------------------------------- #
# Qualitative curve definitions
# --------------------------------------------------------------------------- #
def _sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-z))


def handoff_request_rate(x: np.ndarray) -> np.ndarray:
    """Deep-blue curve: monotonic, *gradual* decline; floors above zero."""
    return 0.85 - 0.55 * _sigmoid(4.0 * (x - 0.55))


def takeover_reliability(x: np.ndarray) -> np.ndarray:
    """Crimson curve: monotonic, *steeper* decline; falls close to zero."""
    return 0.99 - 0.97 * _sigmoid(9.0 * (x - 0.40))


# --------------------------------------------------------------------------- #
# Build figure
# --------------------------------------------------------------------------- #
fig, ax = plt.subplots(figsize=(13.0, 7.5), dpi=150)

x = np.linspace(0.0, 1.0, 600)
y_handoff = handoff_request_rate(x)
y_takeover = takeover_reliability(x)

# --------------------------------------------------------------------------- #
# (1) Amber "responsibility-gap" band — drawn first so curves overlay on top
# --------------------------------------------------------------------------- #
CROSS_LEFT, CROSS_RIGHT = 0.20, 0.50
ax.axvspan(
    CROSS_LEFT,
    CROSS_RIGHT,
    ymin=0.0,
    ymax=1.0,
    facecolor=AMBER_SOFT,
    edgecolor=AMBER,
    linewidth=1.2,
    alpha=0.95,
    zorder=1,
)

# Band title + subtitle, vertically centred low in the band so the curves
# above are unobstructed.  Title is big and bold; subtitle italic.
band_cx = (CROSS_LEFT + CROSS_RIGHT) / 2
ax.text(
    band_cx, 0.18,
    "responsibility-gap regime",
    color=AMBER, fontsize=14, weight="bold",
    ha="center", va="center", zorder=6,
)
ax.text(
    band_cx, 0.09,
    "neither the system nor the human\nis the reliable agent of fallback",
    color=AMBER, fontsize=11, style="italic",
    ha="center", va="center", zorder=6,
)

# --------------------------------------------------------------------------- #
# (2) The two curves
# --------------------------------------------------------------------------- #
ax.plot(x, y_handoff, color=DEEP_BLUE, lw=4.0, zorder=4, solid_capstyle="round")
ax.plot(x, y_takeover, color=CRIMSON, lw=4.0, zorder=4, solid_capstyle="round")

# --------------------------------------------------------------------------- #
# (3) Inline curve labels — anchored in the *right-hand half* where the
#     curves have spread apart, leaders kept short.
# --------------------------------------------------------------------------- #
# Curve labels — both anchored in the right-hand half, vertically stacked
# (handoff above, takeover below) so neither label nor leader crosses either
# curve.  Labels sit cleanly in the "between-curves" safe region at the right.

# Deep-blue label: above the handoff curve, leader drops to the right end.
ax.annotate(
    "handoff request rate\n(declines gradually)",
    xy=(0.92, float(handoff_request_rate(np.array([0.92]))[0])),
    xytext=(0.76, 0.80),
    color=DEEP_BLUE, fontsize=14, weight="bold",
    ha="center", va="center",
    arrowprops=dict(arrowstyle="-", color=DEEP_BLUE, lw=1.1),
    zorder=10,
)

# Crimson label: between the two curves (above the takeover curve, below the
# handoff curve), leader drops to the takeover curve's right end.
ax.annotate(
    "conditional human-takeover reliability\n(declines steeply)",
    xy=(0.92, float(takeover_reliability(np.array([0.92]))[0])),
    xytext=(0.76, 0.30),
    color=CRIMSON, fontsize=14, weight="bold",
    ha="center", va="center",
    arrowprops=dict(arrowstyle="-", color=CRIMSON, lw=1.1),
    zorder=10,
)

# --------------------------------------------------------------------------- #
# (4) Crossover marker + explanatory callout box
# --------------------------------------------------------------------------- #
diff = y_handoff - y_takeover
sign = np.sign(diff)
sign_changes = np.where(np.diff(sign) != 0)[0]
if len(sign_changes) > 0:
    i = sign_changes[0]
    cross_x = 0.5 * (x[i] + x[i + 1])
    cross_y = 0.5 * (y_handoff[i] + y_takeover[i])
    # White-filled crossover marker
    ax.plot(
        [cross_x], [cross_y],
        marker="o", markersize=14,
        markerfacecolor="white",
        markeredgecolor=SLATE, markeredgewidth=2.2,
        zorder=10,
    )
    # Callout box, anchored in the empty upper-left region of the figure
    ax.annotate(
        "crossover point — beyond which\n"
        "the human's takeover reliability on\n"
        "residual scenarios falls below the\n"
        "system's handoff request rate",
        xy=(cross_x, cross_y),
        xytext=(0.025, 0.94),
        color=TEXT, fontsize=11,
        ha="left", va="top",
        bbox=dict(
            boxstyle="round,pad=0.55",
            facecolor="white",
            edgecolor=SLATE,
            linewidth=0.9,
        ),
        arrowprops=dict(
            arrowstyle="-|>",
            color=SLATE,
            lw=1.1,
            connectionstyle="arc3,rad=-0.18",
        ),
        zorder=11,
    )


# --------------------------------------------------------------------------- #
# (5) Axes — qualitative, no ticks, explicit "low → high" direction labels,
#     with arrowheads drawn on the bottom and left spines.
# --------------------------------------------------------------------------- #
ax.set_xlim(0.0, 1.0)
ax.set_ylim(0.0, 1.0)
ax.set_xticks([])
ax.set_yticks([])

# Hide top and right spines; keep bottom and left in slate
for spine_name in ("top", "right"):
    ax.spines[spine_name].set_visible(False)
for spine_name in ("bottom", "left"):
    ax.spines[spine_name].set_color(SLATE)
    ax.spines[spine_name].set_linewidth(1.0)

# Arrowheads at the open ends of the bottom and left spines.  Drawn in axes
# fraction coordinates so they always align with the spine endpoints.
ax.annotate(
    "",
    xy=(1.015, 0.0),
    xytext=(0.985, 0.0),
    xycoords="axes fraction",
    arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.4, mutation_scale=18),
    annotation_clip=False,
    zorder=12,
)
ax.annotate(
    "",
    xy=(0.0, 1.015),
    xytext=(0.0, 0.985),
    xycoords="axes fraction",
    arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.4, mutation_scale=18),
    annotation_clip=False,
    zorder=12,
)

# Axis labels — concise; direction is already carried by the spine arrowheads
ax.set_xlabel(
    "ADS capability  /  deployment maturity",
    color=TEXT2, fontsize=14, labelpad=14,
)
ax.set_ylabel(
    "rate  /  reliability  (qualitative)",
    color=TEXT2, fontsize=14, labelpad=14,
)

# --------------------------------------------------------------------------- #
# (6) Title
# --------------------------------------------------------------------------- #
ax.set_title(
    "Fig. 1 — the long-tail paradox of automation",
    color=TEXT, fontsize=17, weight="bold",
    pad=22, loc="left",
)

fig.patch.set_facecolor("white")

# --------------------------------------------------------------------------- #
# Save
# --------------------------------------------------------------------------- #
PROJECT_ROOT = Path(__file__).resolve().parents[3]
OUT = PROJECT_ROOT / "output" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT / "fig01_longtail.pdf", facecolor="white")
fig.savefig(OUT / "fig01_longtail.png", facecolor="white", dpi=220)
print(f"Wrote {OUT / 'fig01_longtail.pdf'}")
print(f"Wrote {OUT / 'fig01_longtail.png'}")
