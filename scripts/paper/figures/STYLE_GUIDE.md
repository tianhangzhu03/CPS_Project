# Paper-Wide Figure Style Guide

> Applies to **every** figure in `Beyond Reflex Time` (Fig. 1 – Fig. N).
> Every figure prompt under `scripts/paper/figures/figXX_prompt.md` **must** open with the line
> *"Follow `STYLE_GUIDE.md` (palette / typography / linework / negatives)."*
> and **must not** re-state those rules or invent its own palette.
>
> **Prompt brevity (hard rule).** Each `figXX_prompt.md` is **1–2 short paragraphs**, ≤ ~150 words total: one paragraph describing *what the figure shows and why* (intent + layout one-liner + which 2–3 palette roles it uses), and an optional second paragraph listing *the verbatim labels / numbers* that must appear. All style detail lives in this guide, never in the prompt.
>
> Goal: a single, cohesive visual identity in the style of **IEEE Transactions on Intelligent Vehicles**, **Nature Communications**, and **Cell**-tier scientific figures — flat 2D, information-dense, neutral, photocopy-safe.

---

## 1 · Stylistic baseline

| Axis | Choice |
|---|---|
| Geometry | flat 2D, vector-style, **no** isometric / perspective / 3-D / drop-shadow / glow / bevel |
| Lighting | none; matte solid fills only |
| Texture | none; no paper grain, no gradients except **at most** a single 0 → 15 % tint band for "uncertainty/contested" zones |
| Iconography | abstract glyphs only (rectangles, circles, arrows, dotted regions). **No** photoreal cars, faces, or 3-D vehicles. Simple top-down vehicle silhouettes are allowed where geometrically meaningful. |
| Density | high; figures should reward sustained reading, not just be a glance |
| Mood | clinical, analytic, calm; **not** marketing, **not** infographic, **not** cartoon |

Reference aesthetic: think *IEEE TIV* / *IEEE TITS* / *Nature Comms* / *CVPR/ICRA* Fig. 1 of a methods paper — never *Medium* article hero illustrations.

---

## 2 · Color palette (paper-wide; do **not** add other hues)

A 5-role palette, deliberately colour-blind-aware (Wong-style) and grayscale-distinguishable.

| Role | Name | Hex | Use |
|---|---|---|---|
| Primary | **Deep Science Blue** | `#1E3A8A` | system / authority / architecture; main lines, primary axis labels |
| Secondary | **Slate Neutral** | `#475569` | baseline, context, secondary axes, frames |
| Accent · transition | **Amber Ochre** | `#D97706` | handoff zone, transition demand, contested moment |
| Accent · data | **Teal** | `#0891B2` | secondary data series, criteria (TTT/SAT/CF) |
| Accent · failure | **Crimson** | `#B91C1C` | failure events, hard boundaries, "no-feasible-MRM" wedges, crash markers |

**Tints (allowed only as soft zone fills):**

| Tint | Hex | Use |
|---|---|---|
| Blue-soft | `#DBEAFE` | system-side zones (e.g. ADS authority band) |
| Amber-soft | `#FEF3C7` | contested / liminal zones |
| Teal-soft | `#CFFAFE` | criteria-evaluation zones |
| Crimson-soft | `#FEE2E2` | failure-mode highlight zones |
| Gray-soft | `#F3F4F6` | neutral container background |

**Backgrounds:**
- Canvas background: `#FFFFFF` (pure white). **Never** off-white, never tinted.
- Inner panel frames (if used): 1 px outline at `#E5E7EB`, 4 px rounded corners maximum.

**Text colors:**
- Primary text (titles, labels): `#0F172A`
- Secondary text (callouts, captions inside the figure): `#475569`
- Avoid pure black `#000000` for text — too heavy for IEEE column reproduction.

**Color use rules:**
- A single figure should use **at most three** of the five accent roles, plus the two text colors and one or two soft tints. Loading all five into one figure breaks coherence.
- The same semantic role gets the same color across every figure. *Failure = crimson, everywhere.*
- Do **not** introduce green, purple, pink, or any unlisted hue. If you need a fourth distinguishable line color, fall back to a **gray-on-gray dashed pattern**, not a new hue.

---

## 3 · Typography

| Element | Family | Weight | Size (relative) |
|---|---|---|---|
| Figure title (above figure) | Inter / Helvetica Neue / Arial | Bold | 1.00 × |
| Panel headers (inside figure) | same | Semibold | 0.85 × |
| Axis labels, large data labels | same | Regular | 0.75 × |
| Small annotations, callouts | same | Regular | 0.65 × |
| Math variables (TTT, SAT, CF, a_y, μ, ψ̇) | *Computer Modern Italic* or *Times Italic* | Regular italic | match label size |
| Reference tokens ([R52], [R54]) | sans-serif | Regular | 0.65 × |

- All text horizontal. Vertical text only for axis labels where unavoidable; rotate exactly 90°.
- Use **en-dashes** (–) and proper minus signs in numeric ranges (e.g. 10–35 s), not hyphens.
- Subscripts and superscripts respected (a<sub>y</sub>, MRM-1, R<sup>2</sup>).
- Avoid ALL CAPS except for axis-tick units and the three criterion acronyms (TTT, SAT, CF).

---

## 4 · Linework

| Element | Weight | Color | Style |
|---|---|---|---|
| Outer canvas frame | none | — | invisible |
| Panel borders | 1.0 pt | `#E5E7EB` | solid, optional |
| Axes | 1.4 pt | `#475569` | solid |
| Major gridlines | 0.4 pt | `#E5E7EB` | solid |
| Minor gridlines | 0.3 pt | `#F3F4F6` | dashed (4 px on / 3 px off) |
| Primary data line | 1.6 pt | role color | solid |
| Secondary data line | 1.2 pt | role color | dashed (5 px on / 3 px off) |
| Reference / target line | 1.0 pt | `#475569` | dotted (2 px on / 3 px off) |
| Annotation leader | 0.8 pt | `#475569` | solid, right-angle corners only |
| Arrowheads | filled triangle, base 5 px × height 6 px | role color | — |

Rounded corners on filled rectangles: 2–3 px radius maximum. Anything more reads as "infographic / consumer product."

---

## 5 · Composition

- **Aspect ratio**: IEEE double-column figure native ratios are 1:1 (single-column) and 2:1 / 16:9 (full-column-span). Pick one and lock it; do not crop later.
- **Margins**: at least 24 px of inner whitespace on all sides between content and edge.
- **Grid**: implicit 12-column responsive grid; align panel edges, axis origins, and column rules to the same vertical/horizontal anchors.
- **Hierarchy**: one *and only one* dominant visual element per figure. Everything else supports it.
- **Caption alignment**: figure caption sits **below** the image, justified left, italic for the first sentence (the bolded figure number convention is handled in LaTeX, not in the image itself).

---

## 6 · Allowed iconography vocabulary

- Rectangles (rounded ≤3 px) for layers, panels, agents.
- Circles for single entities, decision points, or "moments."
- Arrows: straight, right-angle, or single-curve only; no s-curves, no organic shapes.
- Dotted/dashed regions for "uncertain / contested / out-of-distribution" zones.
- Top-down minimalist vehicle silhouettes (small rectangle with a chamfered front) — **never** 3-D photoreal cars.
- Lane / road geometry: thin straight lines with regular dash patterns matching real lane markings (solid for boundaries, dashed for lane dividers).
- People / drivers represented only as small filled circles labelled by role; **never** as cartoon figures.

---

## 7 · Negative directives (paste into every prompt)

The following must be absent from every figure:

> "no 3-D, no isometric perspective, no drop shadows, no glow, no gradient backgrounds, no photorealism, no cartoon characters, no marketing-style hero illustration, no emoji, no clip-art, no skeuomorphic textures, no neon, no purple/pink/green palette additions, no faces, no full-vehicle photoreal renders, no busy decorative elements."

---

## 7.1 · Reusable prompt preamble (paste before every `figXX_prompt.md` body)

To keep each `figXX_prompt.md` ≤ ~150 words, copy this **45-word preamble verbatim** into the image-gen tool before pasting the figure-specific prompt:

> *Flat 2D scientific figure for an IEEE academic paper, 16:9, pure white background, Inter / Helvetica sans-serif typography, palette restricted to Deep Blue `#1E3A8A`, Slate `#475569`, Amber `#D97706`, Teal `#0891B2`, Crimson `#B91C1C` and their soft tints. No 3D, no perspective, no shadows, no gradients, no photorealism, no cartoon, no neon, no emoji.*

For Midjourney v6+ also append: `--ar 16:9 --style raw --stylize 50 --no 3d, gradient, shadow, glow, cartoon, photorealism, neon, purple, pink, green, emoji, clipart, marketing`.

---

## 8 · Source-of-truth philosophy

AI image generators (Midjourney, DALL-E 3, Imagen) produce strong **aesthetic** drafts but routinely miscount panels, mangle text, hallucinate axis values, and — most importantly for this paper — **misplace engineering geometry** (lane lines, attenuator orientation, envelope alignment). After verifying this empirically on the now-removed §II.B gore-MRM figure, the project adopts a strict split:

| Figure class | Pipeline | Examples |
|---|---|---|
| **Schematic / geometric** — meaning depends on precise placement of lanes, envelopes, vectors, axes | **Deterministic code only.** Write `scripts/paper/figures/build_figXX.py` (Matplotlib), commit the script as the source of truth. Re-renders are reproducible and diff-able. | Fig. 3 (TTT ∧ SAT ∧ CF gating diagram + 4-quadrant matrix) |
| **Conceptual / hero** — meaning carried by visual metaphor, exact pixel positions don't matter | **Image-gen draft → mandatory vector polish.** Use the `figXX_prompt.md` body with the §7.1 preamble; iterate; re-typeset every label in Figma / Illustrator against the prompt's reference data tuples. | Fig. 1 (long-tail curves — AI-gen via `fig01_prompt.md`, Matplotlib `build_fig01.py` retained as layout reference); Fig. 2 (7-layer CPS stack — AI-gen via `fig02_prompt.md`, Matplotlib `build_fig02.py` retained as layout reference) |

**Default to the deterministic-code path** unless the figure is clearly conceptual. Any figure whose argument depends on a quantitative or geometric relationship belongs in `build_figXX.py`.

For all figures, output both PDF (preferred for IEEE `\includegraphics`) and PNG (for HTML preview). Captions are written in LaTeX `\caption{...}`, never baked into the image.

---

## 9 · Figure inventory (running)

> §I is **deliberately text-only**. Current PDF figures appear in **document order**: **Fig. 1** §II (handoff gate, `fig03.png`), **Fig. 2** §III.C (long-tail, `fig01.png`), **Fig. 3** §IV.A (CPS stack, `fig02.png`). Fig. 4 is available as a §VI RMMA model asset (`fig04.png`) but is not yet inserted into the paper source. Tab. I is §III.B; Tab. II is §VI.

| # | Section | Role | Status |
|---|---|---|---|
| Fig. 1 | §II | Two-panel handoff gate at $t_0$: timeline ($\Delta t$, SAT window, Rule 2) + sequential TTT→SAT→CF checks with system-retain vs. $\mathrm{Legit}(t_0)$ outcomes | **DONE** — `output/figures/fig03.png` |
| Fig. 2 | §III.C | Long-tail paradox: handoff request rate vs. conditional human-takeover reliability; amber responsibility-gap band | **DONE** — `output/figures/fig01.png` |
| Fig. 3 | §IV.A | Seven-layer distributed CPS stack with governance envelope | **DONE** — `output/figures/fig02.png` |
| Fig. 4 | §VI | RMMA replay-to-allocation model: evidence replay, margin state, minimum gate, allocation prior, validation loop | **AVAILABLE** — `output/figures/fig04.png`; not yet inserted into paper source |
