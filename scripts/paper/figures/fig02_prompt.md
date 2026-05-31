# Fig. 2 source — seven-layer CPS stack (§IV.A; **Fig. 3** in compiled PDF)

> **How to use.**
> 1. Paste the **reusable preamble** from `STYLE_GUIDE.md §7.1` *first* into the image-gen tool.
> 2. Paste the **prompt body** below right after the preamble.
> 3. Iterate 6–10 attempts. **Expect** AI to misspell layer names, swap layer IDs, mis-route leader lines, or drop one block — pick the cleanest layout and re-typeset every label + redraw every leader line in Figma / Illustrator / Inkscape afterwards using `STYLE_GUIDE` palette hex codes.
>
> **Recommended tools.** GPT-Image-1 / Imagen-3 handle small in-image text best for this layout; Midjourney v7+ gives the cleanest academic block-diagram aesthetic but routinely garbles small labels.
>
> **For Midjourney**, also append: `--ar 3:4 --style raw --stylize 40 --no 3d, gradient, shadow, glow, photorealism, neon, purple, pink, green, emoji, clipart, marketing, isometric, perspective`.

---

## Prompt body (paste after preamble)

A flat 2D scientific block diagram for an IEEE academic paper, **portrait orientation, 3:4 aspect (taller than wide)**, pure white background, no axes, no gridlines, no tick marks. The diagram is a **vertical stack of six rounded rectangular blocks**, each representing one layer of an L4 autonomous-vehicle CPS architecture. All six inner blocks are **wrapped by a dashed amber (`#D97706`, 1 px stroke, 6-px dashes) rectangular envelope** with a soft-amber (`#FEF3C7`) translucent interior fill that extends 24 px outside the blocks on every side. This dashed envelope itself represents a seventh, cross-cutting layer.

**The six inner blocks**, top to bottom, are each drawn as a rounded rectangle (corner radius ≤3 px, border slate `#475569` 1 px, fill very-light gray `#F8FAFC`), identical width and height, separated by uniform 18-px vertical gaps. Inside each block, centered horizontally, place **one bold dark-slate (`#0F172A`) sans-serif label** with these exact strings, in this exact top-to-bottom order:

1. `Remote operator`
2. `V2X & HD-map infrastructure`
3. `OTA update channel`
4. `Foundation-model planner`
5. `On-vehicle ADS`
6. `Actuators + ECU`

**Layer-ID badges.** On the top-left corner of each block, half-overlapping the block's outer border, draw a small filled deep-blue (`#1E3A8A`) circle approximately 22 px in diameter, containing a single bold lowercase white sans-serif letter. Top-to-bottom order, one badge per block: `f`, `e`, `d`, `c`, `b`, `a`.

**Envelope title** (outside the dashed envelope, anchored just *above* its top edge, left-aligned): bold amber (`#D97706`) sans-serif `Governance envelope`, followed by smaller amber italic `, layer (g) — ASDE`.

**In-vehicle / off-board grouping.** Between the third block (`OTA update channel`) and the fourth block (`Foundation-model planner`), draw a **single horizontal thin dashed slate (`#475569`) line** spanning the full width of the inner stack. To the **left** of the stack, between the envelope's left edge and the blocks, draw two short vertical slate brackets and two slate italic sans-serif labels **rotated 90° counter-clockwise**: `off-board` (spanning blocks 1–3, above the separator), `in-vehicle` (spanning blocks 4–6, below the separator).

**Failure-mode annotations** — exactly one per block, placed **outside the block to its left**, between the block and the envelope's left edge, in crimson (`#B91C1C`) italic sans-serif, each connected to its block's left edge by a thin 1-px crimson straight leader line:

- Block `Remote operator` → `escalation latency`
- Block `V2X & HD-map infrastructure` → `stale map`
- Block `OTA update channel` → `silent regression`
- Block `Foundation-model planner` → `reasoning conflict`
- Block `On-vehicle ADS` → `perception failure`
- Block `Actuators + ECU` → `actuator fault`

**Accountable-agent annotations** — exactly one per block, placed **outside the block to its right**, between the block and the envelope's right edge, in deep-blue (`#1E3A8A`) italic sans-serif, each connected to its block's right edge by a thin 1-px deep-blue straight leader line:

- Block `Remote operator` → `NUiC operator`
- Block `V2X & HD-map infrastructure` → `infrastructure provider`
- Block `OTA update channel` → `ADS Developer`
- Block `Foundation-model planner` → `ADS Developer`
- Block `On-vehicle ADS` → `ADS Manufacturer`
- Block `Actuators + ECU` → `OEM`

**Absolutely no** figure-internal title, sub-title, footnote, caption, column header, axis, gridline, or decorative element other than the items listed above.

---

## Post-generation checklist

After AI returns a draft, verify in this exact order — fix in vector tool if any item fails:

1. **Block count + identity** — exactly six inner blocks within the dashed amber envelope. Verify exact label strings: `Remote operator`, `V2X & HD-map infrastructure`, `OTA update channel`, `Foundation-model planner`, `On-vehicle ADS`, `Actuators + ECU`. AI will frequently drop one block, merge two, or invent a phantom seventh inner block.
2. **Top-to-bottom order** — `Remote operator` is at the **top** of the inner stack; `Actuators + ECU` is at the **bottom**. AI often inverts.
3. **Layer-ID badges** — six deep-blue circles, exact top-to-bottom letters `f`, `e`, `d`, `c`, `b`, `a`, all lowercase, all white-on-deep-blue. AI will shuffle letters or use uppercase / Greek glyphs.
4. **Amber envelope** — *dashed* (not solid) amber rectangle, soft-amber translucent fill, fully wrapping all six blocks, with the label `Governance envelope, layer (g) — ASDE` **outside and above** the envelope.
5. **In-vehicle / off-board separator + bracket labels** — single horizontal slate dashed line between blocks 3 and 4; rotated-90° vertical italic labels `off-board` (top half) and `in-vehicle` (bottom half) on the left side, with thin slate brackets indicating their spans.
6. **Failure-mode annotations** — exactly six, all **left** of the stack, **all crimson italic**, exact strings as listed above, each with a short straight leader line to its block.
7. **Accountable-agent annotations** — exactly six, all **right** of the stack, **all deep-blue italic**, exact strings as listed above, each with a short straight leader line to its block.
8. **No figure-internal title / sub-title / footnote / column header / axes / gridlines.**
9. **Color fidelity** — verify hex values against `STYLE_GUIDE §3`. Recolor any drifted strokes / fills in Figma.
10. **Negative directives** — no 3D, no isometric, no perspective, no drop shadows, no gradient backgrounds, no marketing iconography, no emoji, no clipart, no neon, no purple/pink/green.

---

## Reference: data tuples (for re-typesetting in Figma)

The six inner-layer data tuples are summarized here so that, after picking the best AI draft, every text label can be re-typeset by hand against this single source of truth.

| ID  | Layer name                  | Failure mode (left, crimson italic) | Accountable agent (right, deep-blue italic) |
|-----|-----------------------------|-------------------------------------|---------------------------------------------|
| (f) | Remote operator             | escalation latency                  | NUiC operator                               |
| (e) | V2X & HD-map infrastructure | stale map                           | infrastructure provider                     |
| (d) | OTA update channel          | silent regression                   | ADS Developer                               |
| (c) | Foundation-model planner    | reasoning conflict                  | ADS Developer                               |
| (b) | On-vehicle ADS              | perception failure                  | ADS Manufacturer                            |
| (a) | Actuators + ECU             | actuator fault                      | OEM                                         |

The seventh layer is the cross-cutting **(g) Governance envelope — ASDE**, rendered as the dashed amber wrapper around the entire 6-block stack.

---

## Reference: Matplotlib draft

`scripts/paper/figures/build_fig02.py` produces a minimalist text-stripe layout (no inner block borders, no envelope wrapper, no ID badges, no leader lines) — i.e., the *opposite* aesthetic extreme from this AI prompt. The build script is retained in the repo as a *layout-reference only* (layer order, color palette, column positions); its outputs are not synced. The AI-generated `output/figures/fig02.png` is the source of truth for the paper.
