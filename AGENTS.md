# CPS Project Agent Instructions

## Project Context

This repository contains an academic CPS course project on responsibility
transfer in L3/L4 automated driving. The main artifacts include the paper,
experimental validation, CARLA traces, presentation materials, and defense
preparation.

Canonical project paths:

- Final paper and source: `documents/paper/`
- Paper section drafts: `documents/paper/sections/`
- Synthetic and CARLA V3 results: `experiments/`
- Reproducible code: `scripts/`
- Final visual assets: `figures/`
- Presentation and defense material: `presentation/`

Do not recreate the retired `output/` or `Carla_exp_V1/`, `Carla_exp_V2/`,
and `Carla_exp_V3/` directory trees. V1/V2 survive only as data archives under
`experiments/archive/`; V3 is canonical under `experiments/carla_v3/`.

When reviewing or revising the project:

- Preserve the distinction between engineering accountability and final legal
  liability.
- Keep Section II's TTT/SAT/CF gate consistent with the RMMA margins and
  allocation model.
- Treat synthetic replay as controlled model-logic validation and CARLA V3 as
  trace-based margin reconstruction, not as crash-rate or closed-loop ADS
  safety proof.
- Preserve the author's natural graduate-student voice. Avoid mechanical
  transitions, prompt-like narration, inflated claims, and generic AI prose.
- Flag unsupported technical, regulatory, standards, or company-practice
  claims instead of silently strengthening them.

## Preferred ECC Skills

ECC is cloned locally at:

`/Users/benjaminzth/Downloads/ECC`

When explicitly asked to use ECC skills, read the relevant instructions from:

`/Users/benjaminzth/Downloads/ECC/skills/<skill-name>/SKILL.md`

Preferred ECC skills for this project:

- `article-writing`: revise academic sections, strengthen argument structure,
  reduce repetition, and improve transitions.
- `deep-research`: develop literature framing, research questions, and citation
  plans. Do not use MCP unless the user explicitly requests it.
- `brand-voice`: preserve the author's natural graduate-student writing style
  and remove formulaic or AI-sounding language.
- `documentation-lookup`: identify technical, regulatory, standards-related,
  software, or product claims that require authoritative verification.
- `content-engine`: use only for presentation scripts, summaries, defense
  materials, or other public-facing versions. Do not use it as the default
  paper-revision skill.

## Skill Selection

- For a full-paper or section review, prefer `article-writing` together with
  `brand-voice`.
- Add `documentation-lookup` when the text contains standards, regulations,
  technical platform claims, or current industry practices.
- Add `deep-research` when the task concerns literature gaps, citation
  planning, novelty positioning, or research framing.
- Use `content-engine` only when the requested output is a presentation,
  summary, oral script, briefing, or public-facing adaptation.
- Read only the skill files needed for the current task.
- Follow each selected `SKILL.md` before performing the review.

## ECC MCP Restriction

Do not use ECC MCP servers unless the user explicitly requests them.

Local ECC skill files may be read and followed without enabling ECC MCP
servers.

## Review Output

For paper reviews, prioritize:

1. Logical gaps, unsupported claims, inconsistencies, and technical errors.
2. Alignment between equations, variables, experiments, figures, and prose.
3. CPS grounding, including timing interfaces, scheduling, communication,
   sensing, control, human factors, and evidence reconstruction.
4. Novelty and validation boundaries.
5. Repetition, awkward transitions, overly legalistic language, and AI-style
   phrasing.

Report findings by severity and include concrete file or section references.
Do not rewrite large sections unless the user asks for implementation.
