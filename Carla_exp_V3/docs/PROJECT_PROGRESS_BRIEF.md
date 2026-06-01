# CPS Course Project Progress Brief

Project: **Capability-Bounded Accountability for L3/L4 Autonomous Driving Handoffs**

Author: Tianhang Zhu, Northwestern University ECE.

Date: 2026-05-28.

## 1. One-Sentence Thesis

Emergency human takeover should not be treated as the default safety mechanism for L3/L4 passenger automated vehicles. A human responsibility transfer is legitimate only when time-to-takeover, situational-awareness transfer, and control feasibility all hold, and invalid transfers should be audited through margin-based system-side allocation.

## 2. Current Paper Structure

The paper is organized as:

| Section | Current role |
|---|---|
| I. Introduction | States the CPS/accountability problem and paper contributions |
| II. Capability-Bounded Handoff | Defines the TTT/SAT/CF validity gate |
| III. Why Emergency Takeover Fails | Explains human time budget, MRM geometry, and long-tail automation failure |
| IV. Distributed CPS Stack | Maps responsibility across ADS, planner, OTA, map/V2X, fleet, and governance layers |
| V. AGV Comparison | Uses AGVs as a bounded analogue for escalation tiers and measurement discipline |
| VI. Responsibility Allocation | Defines RMMA and validates it through replay experiments |
| VII. Human Roles | Reframes humans as authority granter, exception adjudicator, and forensic witness |
| VIII. Conclusion | States limitations and closes around CPS design with legal consequences |

## 3. Core Technical Contribution

The paper has two linked frameworks, not two unrelated theories:

1. **Section II validity gate**

   ```text
   Legit(t0) = TTT(t0) AND SAT(t0) AND CF(t0)
   ```

   If any condition fails, emergency fallback responsibility should not transfer to the human.

2. **Section VI RMMA audit layer**

   RMMA converts the same quantities into signed margins:

   ```text
   M_T = time margin
   M_S = awareness margin
   M_C = control feasibility margin
   M_E = evidence completeness margin
   ```

   Transfer validity:

   ```text
   V(t0) = 1[min{M_T, M_S, M_C, M_E} >= 0]
   ```

   Invalid transfers are mapped through a predeclared actor-channel matrix:

   ```text
   A = W Phi / sum(W Phi)
   ```

## 4. Current Experiment Status

The current experiment is implemented in:

```text
scripts/experiments/rmma_replay_validation.py
```

Generated outputs:

```text
output/experiments/rmma_replay_events.csv
output/experiments/rmma_event_results.csv
output/experiments/rmma_seed_summary.csv
output/experiments/rmma_variant_summary.csv
output/experiments/rmma_summary.md
```

Current design:

- 10 random seeds.
- 100 replay events per seed.
- 1,000 total synthetic replay events.
- Per seed:
  - 20 valid handoffs.
  - 40 single-channel failures.
  - 40 mixed-failure cases.
- Measurement noise is injected into:
  - `Delta t`
  - `tau_SAT`
  - `M_C` reconstruction
  - `E`

This is a **functional replay validation**, not a crash-rate validation.

## 5. Current Experiment Results

Latest summary:

| Variant | False-valid rate | Channel recall | Top-actor accuracy | Mixed shared allocation |
|---|---:|---:|---:|---:|
| RMMA baseline | `0.8 +/- 0.9%` | `99.2 +/- 0.9%` | `98.6 +/- 1.5%` | `82.0 +/- 7.3%` |
| median latency | `12.4 +/- 0.4%` | `87.5 +/- 0.0%` | `86.8 +/- 1.1%` | `50.0 +/- 0.0%` |
| average fusion | `83.1 +/- 2.6%` | `16.9 +/- 2.6%` | `16.9 +/- 2.6%` | `29.8 +/- 4.6%` |
| no evidence margin | `13.2 +/- 0.9%` | `86.8 +/- 0.9%` | `86.8 +/- 0.9%` | `62.3 +/- 4.8%` |
| no timing-interface slack | `7.6 +/- 1.9%` | `92.4 +/- 1.9%` | `91.6 +/- 2.5%` | `68.0 +/- 5.2%` |
| post-hoc weights | `0.8 +/- 0.9%` | `99.2 +/- 0.9%` | `27.6 +/- 4.9%` | `28.2 +/- 5.7%` |

Interpretation:

- Baseline RMMA rejects almost all invalid handoffs while tolerating small measurement noise.
- Average fusion fails badly, supporting the non-compensatory minimum operator.
- Removing evidence margin validates unauditable transfers.
- Removing timing-interface slack hides tight TTT failures.
- Post-hoc weights preserve validity but corrupt allocation, supporting predeclared `W`.

## 6. Figures

Current figures:

```text
output/figures/fig01.png  long-tail paradox
output/figures/fig02.png  distributed CPS stack
output/figures/fig03.png  TTT/SAT/CF gate
output/figures/fig04.png  RMMA model figure
```

Fig. 4 has been manually revised as an AI-generated model diagram and should be used instead of the earlier deterministic flowchart.

Recommended Fig. 4 caption:

> RMMA replay-to-allocation model. Replay evidence reconstructs signed margins; a non-compensatory minimum gate determines transfer validity; invalid transfers are mapped through the predeclared actor-channel matrix to an allocation prior. Replay validation stress-tests margins and allocation by ablation and sensitivity sweeps.

## 7. Build Commands

Regenerate the synthetic replay experiment:

```bash
.venv/bin/python scripts/experiments/rmma_replay_validation.py
```

Regenerate HTML preview:

```bash
.venv/bin/python scripts/build_paper_html.py
```

Compile paper PDF:

```bash
cd output/paper_latex
latexmk -pdf -interaction=nonstopmode paper.tex
cd ../..
cp output/paper_latex/paper.pdf output/paper.pdf
```

## 8. Important Writing Constraints

Use careful language:

- Say **functional replay validation**, not empirical crash-rate validation.
- Say **technical allocation prior**, not legal damages formula.
- Say **predeclared actor-channel matrix**, not fitted blame assignment.
- Say **CARLA replay-trace generation**, not CARLA legal responsibility validation.

Avoid overclaiming:

- RMMA does not prove real-world crash liability.
- Synthetic replay events are controlled test cells.
- CARLA can instantiate trace extraction, but cannot validate human situation awareness by itself.

## 9. Current Technical Risk

The main risk is that the experiment can look self-confirming if described poorly. This has been reduced by:

- mixed-failure cases,
- measurement noise,
- 10-seed reporting,
- mean +/- std metrics,
- ablation comparisons.

The remaining limitation is that events are still synthetic. A small CARLA pilot can improve engineering credibility by showing that RMMA parameters can be extracted from simulated replay traces.

## 10. Recommended CARLA Add-On

The colleague should implement a small CARLA pilot, not a full ADS stack.

Target:

- Valid handoff.
- Late trigger.
- Control feasibility failure at tunnel/gore/construction geometry.
- Evidence failure by dropped logs.
- Mixed late-trigger + control-infeasible failure.
- Mixed control-infeasible + missing-evidence failure.
- Mixed time + awareness + evidence failure.
- 10 seeds per scenario family.

Deliverables:

```text
output/carla/raw_logs/*.csv
output/carla/carla_rmma_events.csv
output/carla/carla_rmma_results.csv
output/carla/carla_rmma_summary.md
```

See:

```text
docs/CARLA_RMMA_IMPLEMENTATION_GUIDE.md
```

Local setup decision on 2026-05-31: use CARLA `0.9.16` on the UE4 line for Python 3.12 compatibility, with a separate `.venv-carla` client environment. Initial scaffold lives under:

```text
scripts/experiments/carla/
```

## 11. Immediate Next Tasks

For the colleague:

1. Set up CARLA on a GPU machine.
2. Run a smoke test with `manual_control.py`.
3. Implement a minimal CARLA probe in synchronous mode.
4. Generate 7 scenario families, including 3 mixed-failure cases.
5. Export CARLA-derived RMMA event rows.
6. Run RMMA equations on those rows.
7. Report whether CARLA-derived margins match the expected failure channel.
8. Report the allocation vector for mixed failures to show shared responsibility.

For paper integration:

1. Insert Fig. 4 into Section VI.
2. Add a compact replay-validation table.
3. Add a paragraph explaining multi-seed mixed-failure synthetic replay.
4. Optionally add CARLA pilot results if completed in time.

## 12. File Map

Main paper source:

```text
scripts/paper/00_meta.md
scripts/paper/01_introduction.md
scripts/paper/02_criteria.md
scripts/paper/03_engineering.md
scripts/paper/04_distributed_cps.md
scripts/paper/05_agv.md
scripts/paper/06_responsibility.md
scripts/paper/07_legitimate_role.md
scripts/paper/08_limitations_conclusion.md
scripts/paper/99_references.md
```

Compiled paper:

```text
output/paper.pdf
output/paper_latex/paper.tex
```

Experiment:

```text
scripts/experiments/rmma_replay_validation.py
output/experiments/
```

Figures:

```text
output/figures/
```
