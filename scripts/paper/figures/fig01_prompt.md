# Fig. 1 source — long-tail paradox (§III.C; **Fig. 2** in compiled PDF)

> **How to use.**
> 1. Paste the **reusable preamble** from `STYLE_GUIDE.md §7.1` *first* into the image-gen tool.
> 2. Paste the **prompt body** below right after the preamble.
> 3. Iterate 4–8 attempts. **Expect** AI to misalign curves, misspell axis labels, or drift colors — pick the best layout and re-typeset all text + recolor curves in Figma / Illustrator / Inkscape afterwards using `STYLE_GUIDE` palette hex codes.
>
> **Recommended tools.** GPT-Image-1 / Imagen-3 / Midjourney v7+ all handle this layout reasonably; Midjourney is best at clean academic chart aesthetics, GPT-Image-1 / Imagen are best at correct in-image text.
>
> **For Midjourney**, also append: `--ar 16:9 --style raw --stylize 50 --no 3d, gradient, shadow, glow, photorealism, neon, purple, pink, green, emoji, clipart, marketing, gridlines, tick marks, scatter points`.

---

## Prompt body (paste after preamble)

A single clean qualitative line chart, 16:9, pure white background, no gridlines, no axis tick marks, no numeric labels on either axis. Only the bottom and left axis spines are visible, both drawn in slate (`#475569`) with a small black arrowhead at the open end of each spine (pointing right for the x-axis and up for the y-axis); top and right spines are absent.

**X-axis label** (centered below the bottom spine, slate, sans-serif): "ADS capability  /  deployment maturity".
**Y-axis label** (rotated 90°, centered along the left spine, slate, sans-serif): "rate  /  reliability  (qualitative)".

**Curve A — Deep Blue (`#1E3A8A`), 4 px thick, rounded line caps.** A smooth monotonically-decreasing sigmoid that starts near the top of the y-axis on the left, decreases *gradually*, and ends about one third of the way up the y-axis on the right (the curve never reaches zero).

**Curve B — Crimson (`#B91C1C`), 4 px thick, rounded line caps.** A smooth monotonically-decreasing sigmoid that starts near the top of the y-axis on the left (slightly above Curve A's starting point), decreases *steeply* through the middle, and ends very close to zero on the right. Curve B and Curve A must cross exactly once, at roughly the one-quarter mark along the x-axis. After the crossover, Curve B stays below Curve A for the rest of the chart.

**Crossover marker.** At the crossing point of the two curves, draw a small white-filled circle with a thin slate (`#475569`) border, then immediately above it the small italic slate label "crossover".

**Amber band (`#FEF3C7` fill, `#D97706` thin border).** A vertical translucent rectangle spanning roughly the middle 30 % of the x-axis range, centered on the crossover point, drawn *behind* both curves. Inside this band, near the lower third, place two stacked centered labels: a bold amber (`#D97706`) heading "responsibility-gap regime" and immediately below it a smaller italic amber line "neither agent reliably executes fallback".

**Curve labels** (inline, right-hand side of the chart, color-matched, bold, two-line each):
- Above and just to the left of Curve A's right endpoint: deep-blue label "handoff request rate / (declines gradually)" with a short thin deep-blue leader line to the curve.
- Below and just to the left of Curve B's right endpoint: crimson label "conditional human-takeover reliability / (declines steeply)" with a short thin crimson leader line to the curve.

**Title**, dark slate (`#0F172A`), bold sans-serif, left-aligned above the chart: "Fig. 1 — the long-tail paradox of automation".

---

## Post-generation checklist

After AI returns a draft, verify in this exact order — fix in vector tool if any item fails:

1. **Curve count + identity** — exactly two curves; deep-blue is the *gradual* one, crimson is the *steep* one. AI often swaps the two.
2. **Crossover** — exactly one intersection, located roughly at the 1/4 x mark; after the crossover the crimson curve stays *below* the deep-blue curve.
3. **Monotonic decline** — both curves decrease monotonically; no wiggles, no minima/maxima inside the chart.
4. **No tick marks, no gridlines, no scatter points, no numeric axis values.**
5. **Axis arrowheads** — bottom spine ends in a right-pointing arrowhead, left spine ends in an up-pointing arrowhead.
6. **Amber band** — vertical rectangle behind the curves (not on top), straddles the crossover, contains the *two-line* label "responsibility-gap regime / neither agent reliably executes fallback".
7. **Text accuracy** — re-typeset every label by hand if AI introduces any spelling drift; verify exact strings "responsibility-gap regime", "crossover", "handoff request rate", "conditional human-takeover reliability".
8. **Color fidelity** — verify hex values against `STYLE_GUIDE §3`. AI rarely lands hexes exactly; recolor in Figma if drift is visible.
9. **Negative directives** — no 3D, no drop shadows, no gradient backgrounds, no marketing iconography, no emoji.

---

## Reference: Matplotlib draft

The Matplotlib render is retained at `output/figures/fig01_longtail.{pdf,png}` and is produced by `scripts/paper/figures/build_fig01.py`. Use it as a layout reference for proportions, curve shapes, and band positioning when iterating the AI prompt. The deterministic render carries the same engineering content but with a larger crossover-explanation callout that the AI prompt deliberately simplifies into an inline "crossover" label only — the longer explanation belongs in the §II.C narrative and Fig. 1 caption, not on the chart canvas.
