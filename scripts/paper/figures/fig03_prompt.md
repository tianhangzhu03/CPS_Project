# Fig. 3 source — handoff gate at TOR onset (§II; **Fig. 1** in compiled PDF)

> **How to use.**
> 1. Paste the **reusable preamble** from `STYLE_GUIDE.md §7.1` *first* into the image-gen tool.
> 2. Paste the **prompt body** below right after the preamble.
> 3. Iterate 6–10 attempts. **Expect** AI to scramble gate order, invert the timeline, or omit the `t_h ≥ τ_SAT` constraint — pick the best layout and re-typeset every label in Figma / Illustrator / Inkscape using `STYLE_GUIDE` palette hex codes.
>
> **Why not a Venn diagram?** Eq. (1) already states `Legit = TTT ∧ SAT ∧ CF`. This figure instead shows *when* each check runs, *what* is measured, and *where* responsibility goes on pass vs. fail — i.e., Rules 1–3 in engineering form.
>
> **Recommended tools.** GPT-Image-1 / Imagen-3 for small text; Midjourney v7+ for clean block-diagram aesthetics.
>
> **For Midjourney**, also append: `--ar 16:9 --style raw --stylize 40 --no 3d, gradient, shadow, glow, photorealism, neon, purple, pink, green, emoji, clipart, marketing, isometric, perspective, venn, circles`.

---

## Prompt body (paste after preamble)

A flat 2D scientific **two-panel** figure for an IEEE academic paper, **16:9 landscape**, pure white background, no photorealism, no decorative icons. A thin slate (`#475569`) horizontal divider separates an **upper timeline panel** from a **lower decision-flow panel**. Panel headers in semibold dark slate (`#0F172A`): upper = `Timeline at TOR onset (t₀)`; lower = `Sequential gate checks → outcome`.

### Upper panel — time axis

Draw one horizontal slate axis with arrowhead at the right. Four vertical tick marks with labels below (sans-serif, slate):

| Position (left → right) | Label |
|---|---|
| far left | `t₀  TOR` |
| ~35% | `τ_SAT  checklist complete` |
| ~55% | `t_h  authority grant` |
| far right | `t*  deadline` |

**TTT budget band** — soft teal fill (`#CFFAFE`) spanning from `t₀` to a vertical dashed teal line at ~70% of the axis labeled `t₀ + L₉₅ + δ_M`. Above this band, small teal bold label: `available lead time Δt`.

**SAT delivery band** — soft amber fill (`#FEF3C7`) from `t₀` to the `τ_SAT` tick only. Small amber label inside: `HMI delivery window`.

**Ordering constraint** — a thin deep-blue (`#1E3A8A`) bracket between `τ_SAT` and `t_h` with label `t_h ≥ τ_SAT` (Rule 2). The `t_h` tick must lie at or to the right of `τ_SAT`.

**Fail-fast cue** — if `t*` falls left of the `t₀ + L₉₅ + δ_M` dashed line, mark the gap with a small crimson (`#B91C1C`) italic label `TTT fail`.

### Lower panel — three gates + two outcomes

Three rounded rectangles in a row (left → right), equal size, teal border (`#0891B2`, 1 px), very light teal fill (`#CFFAFE`), connected by thin slate arrows. Each box contains **three lines** of text (bold acronym header, check line, proxy line):

1. **Gate 1 — TTT**  
   `Δt ≥ L₉₅(D,S) + δ_M`  
   `proxy: EDR / DSSAD lead-time`

2. **Gate 2 — SAT**  
   `τ_SAT ≤ t₀ + L₉₅`  
   `proxy: HMI log + gaze confirm`

3. **Gate 3 — CF**  
   `∃u ∈ U_H : J(u) < J(u_M) − ε`  
   `proxy: RSS + ISO 34502`

From each gate, a thin **crimson dashed arrow** drops to a shared crimson-soft rounded box (`#FEE2E2` fill, crimson border) spanning the lower-left area, labeled in two lines: `any gate fails` / `system retains DDT → execute u_M`.

From Gate 3 only, a **deep-blue solid arrow** continues right to an **amber-soft outcome box** (`#FEF3C7`, amber border `#D97706`) labeled: `all pass → Legit(t₀)` / `responsibility may transfer`.

Inside Gate 3 box, a small fork label (crimson italic): `if CF fail: u* = u_M` (Rule 3).

**Title** — omit a baked `Fig. N — …` banner on the canvas; panel subtitles only (`Timeline at TOR onset`, `Sequential gate at t₀`). Caption lives in LaTeX / markdown only.

---

## Post-generation checklist

1. **Two panels** present with divider; not a Venn diagram, not pie chart, not flowchart with more than 3 gate boxes.
2. **Timeline order** — `t₀` < `τ_SAT` ≤ `t_h` < `t*` left to right; `t_h ≥ τ_SAT` bracket visible.
3. **TTT band** ends at dashed `L₉₅ + δ_M` line; SAT band ends at `τ_SAT`, not at `t*`.
4. **Three gates** in fixed order TTT → SAT → CF with correct check strings.
5. **Two outcomes** — crimson system-retains path from failed gates; amber Legit path only after all three pass.
6. **Rule 3 fork** visible on CF gate (`u* = u_M` when CF fails).
7. **Color fidelity** — recolor against `STYLE_GUIDE §3` if AI drifts.
8. **Text accuracy** — re-typeset every label; verify subscripts and `≥`, not garbled symbols.

---

## Reference

Paper §II Eqs. (1)–(6); especially Rule 2 (`t_h ≥ τ_SAT`) and Rule 3 (`u*` cases). Output: `output/figures/fig03.png`. Caption in LaTeX only — do not duplicate long prose on the canvas.
