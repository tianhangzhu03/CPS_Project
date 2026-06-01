# CARLA RMMA Experiment V1 Report

Date: 2026-06-01

This package documents Version 1 of the CARLA-based RMMA experiment for the CPS course project. The goal is to show that the RMMA pipeline can take CARLA-derived handoff traces, convert them into RMMA replay-event rows, and produce validity, margin, dominant-channel, and actor-allocation outputs. CARLA is used here as a controlled replay-trace generator. The results should not be presented as empirical crash-rate validation or as a legal responsibility determination.

## 1. Package Contents

The submission package is organized under `Carla_exp_V1/`.

| Path | Purpose |
|---|---|
| `CARLA_EXP_V1_REPORT.md` | This Markdown report. |
| `CARLA_EXP_V1_REPORT.pdf` | PDF version generated from this report. |
| `README.md` | Package manifest and reproduction notes. |
| `data/raw_logs/*.csv` | 70 CARLA raw trace logs, one per scenario-family and seed. |
| `data/carla_rmma_events.csv` | CARLA raw logs converted into RMMA replay-event rows. |
| `data/carla_rmma_results.csv` | RMMA outputs for the CARLA replay-event rows. |
| `data/carla_rmma_summary.md` | Auto-generated CARLA summary table. |
| `engineering/scripts/experiments/carla/` | CARLA probe, converter, runner, scenario config, and local README. |
| `engineering/scripts/experiments/rmma_replay_validation.py` | Core RMMA replay validation implementation reused by the CARLA runner. |
| `engineering/build_v1_report_pdf.py` | Utility script used to rebuild the PDF from this Markdown report. |
| `engineering/requirements.txt` | Python dependency reference from the project. |
| `docs/` | Project progress, environment, and CARLA implementation notes. |
| `reference_synthetic/` | Synthetic RMMA replay summary and variant summary used as the main functional validation reference. |

The CARLA simulator package (`.carla/`) and Python virtual environments (`.venv*`) are intentionally not included because they are large and machine-specific. The package includes the scripts and configuration needed to reproduce the run in a prepared local environment.

## 2. Environment

The V1 CARLA run was prepared on Windows using the UE4 CARLA line:

| Item | V1 setting |
|---|---|
| CARLA version | 0.9.16 |
| CARLA line | UE4 binary package |
| CARLA client environment | Python 3.12 virtual environment `.venv-carla` with `carla==0.9.16`, `pygame`, `numpy`, `pyyaml` |
| Compatibility fallback | Python 3.10 virtual environment `.venv-carla310` |
| RMMA analysis environment | Project `.venv` |
| CARLA cache note | Windows cache directories under `C:\Users\Benjamin_Zhu\carlaCache\0.9.16\Carla\...` were created to avoid the earlier map-cache access issue |

The completed V1 run used CARLA as a replay source through the local CARLA Python API. A Python 3.10 client environment remains available as a fallback if the Python 3.12 client shows CARLA API compatibility issues on another machine.

## 3. Experiment Design

V1 contains seven CARLA scenario families. Each family was executed across ten seeds, for 70 CARLA-derived trace files and 70 RMMA event rows.

| Scenario family | Expected injected failure | Scenario intent |
|---|---|---|
| `valid_handoff` | `none` | Positive-control case where the handoff should be accepted. |
| `late_trigger` | `time` | Trigger occurs too late relative to available horizon and latency/slack budget. |
| `cf_failure` | `control` | Control feasibility is violated because available candidate actions are not better than the MRM baseline after epsilon. |
| `evidence_failure` | `evidence` | Required evidence/log completeness is missing. |
| `late_trigger_cf_failure` | `time+control` | Mixed failure combining late trigger and control infeasibility. |
| `cf_evidence_failure` | `control+evidence` | Mixed failure combining control infeasibility and missing evidence. |
| `time_awareness_evidence_failure` | `time+awareness+evidence` | Mixed failure combining timing, awareness/interface saturation, and missing evidence. |

The three mixed-failure cases are especially important for the project claim. They test whether RMMA can express shared responsibility across more than one failure channel instead of forcing every invalid handoff into a single-cause explanation.

Default scenario settings include:

| Parameter | Value |
|---|---:|
| Town config label | `Town04` |
| Fixed simulation delta | 0.05 s |
| Max simulation time | 16.0 s |
| Ego speed | 12.0 m/s |
| Latency median `L50` | 5.2 s |
| Latency `Lq95` | 8.0 s |
| Latency `Lq99` | 9.0 s |
| Evidence threshold `E_min` | 0.90 |
| Control epsilon | 0.06 |

Important scope note: the V1 pilot used the current CARLA world as a replay-trace generation environment. Geometry labels such as tunnel, gore, and network partition are scenario-family/config labels, not a strict proof that the simulator was switched into every physical geometry during V1.

## 4. RMMA Computation Used

The CARLA converter extracts replay-event rows from each raw log. The RMMA runner then reuses the same model implementation as the synthetic replay validation.

The baseline RMMA margins are:

```text
M_T = delta_t - (L_q + delta_M)
M_S = L_q - tau_SAT
M_C = m_c_raw - epsilon
M_E = E - E_min
```

The normalized negative part of these margins defines the failure vector:

```text
phi = max(-normalized_margins, 0)
```

Validity is determined by the minimum normalized margin. A handoff is valid only when all required margins are non-negative:

```text
V = 1 if min(normalized_margins) >= 0 else 0
```

For invalid cases, RMMA maps the failure vector through the actor-channel responsibility matrix `W_BASE`. The resulting normalized actor allocation is used to report the top actor and whether the case has shared allocation. In this report, "shared" means multiple actors receive at least 15% allocation.

## 5. CARLA V1 Results

The CARLA V1 result table below is copied from `data/carla_rmma_summary.md`.

| CARLA scenario | Events | Expected failure | Validity rate | Mean M_T | Mean M_S | Mean M_C | Mean M_E | Dominant margin | Top actor mode | Shared actors >=15% | Mean allocation |
|---|---:|---|---:|---:|---:|---:|---:|---|---|---:|---|
| `cf_evidence_failure` | 10 | `control+evidence` | 0.00 | 1.69 | 2.70 | -0.26 | -0.90 | control | ADS developer | 4.0 | ADS 29%, HMI 7%, Fleet 25%, OTA 17%, Infra 22% |
| `cf_failure` | 10 | `control` | 0.00 | 1.69 | 2.70 | -0.26 | 0.10 | control | ADS developer | 3.0 | ADS 50%, Fleet 25%, OTA 10%, Infra 15% |
| `evidence_failure` | 10 | `evidence` | 0.00 | 1.69 | 2.70 | 5.04 | -0.90 | evidence | Infrastructure provider | 4.0 | ADS 5%, HMI 15%, Fleet 25%, OTA 25%, Infra 30% |
| `late_trigger_cf_failure` | 10 | `time+control` | 0.00 | -2.81 | 2.70 | -0.26 | 0.10 | control | ADS developer | 2.0 | ADS 49%, HMI 1%, Fleet 24%, OTA 11%, Infra 15% |
| `late_trigger` | 10 | `time` | 0.00 | -2.81 | 2.70 | 4.94 | 0.10 | time | ADS developer | 4.0 | ADS 45%, HMI 5%, Fleet 20%, OTA 15%, Infra 15% |
| `time_awareness_evidence_failure` | 10 | `time+awareness+evidence` | 0.00 | -2.81 | -1.50 | 4.94 | -0.90 | evidence | Infrastructure provider | 4.0 | ADS 14%, HMI 20%, Fleet 22%, OTA 21%, Infra 24% |
| `valid_handoff` | 10 | `none` | 1.00 | 1.69 | 2.60 | 5.14 | 0.10 | none | none | 0.0 | none |

### 5.1 Validity Behavior

The positive-control case behaves as expected. All ten `valid_handoff` rows are accepted, giving a validity rate of 1.00.

Every injected-failure scenario is rejected. All six invalid scenario families have validity rate 0.00. This is the minimum expected behavior for RMMA: an invalid handoff should not become valid merely because another margin looks strong.

### 5.2 Single-Channel Failures

The single-channel cases match their intended failure direction:

| Scenario | Intended channel | Observed negative margin |
|---|---|---|
| `late_trigger` | time | `M_T = -2.81` |
| `cf_failure` | control | `M_C = -0.26` |
| `evidence_failure` | evidence | `M_E = -0.90` |

This supports the basic channel-detection behavior of the replay pipeline. The top actor and allocation are not meant to be read as legal blame. They are a model-based causal allocation over the defined channels and actor matrix.

### 5.3 Mixed-Failure Cases

The mixed cases show the important Version 1 claim: RMMA can represent shared responsibility rather than assigning every invalid handoff to one isolated cause.

| Mixed scenario | Negative margins | Allocation pattern |
|---|---|---|
| `late_trigger_cf_failure` | `M_T < 0`, `M_C < 0` | ADS remains largest, but Fleet and Infra also receive meaningful shares. |
| `cf_evidence_failure` | `M_C < 0`, `M_E < 0` | ADS, Fleet, OTA, and Infra all exceed or approach meaningful shares. |
| `time_awareness_evidence_failure` | `M_T < 0`, `M_S < 0`, `M_E < 0` | Allocation is broadly distributed across HMI, Fleet, OTA, and Infra, with no single actor explaining the whole case. |

The mixed cases therefore support the project argument that RMMA can express shared responsibility. The evidence-mixed cases are particularly useful: `cf_evidence_failure` and `time_awareness_evidence_failure` show that missing evidence can change the dominant margin and top actor mode while still preserving contributions from other channels.

## 6. Reference Synthetic Validation

The CARLA V1 pilot is an engineering credibility layer. The stronger functional validation remains the synthetic replay suite in `reference_synthetic/`, which tests RMMA across 1,000 generated replay events:

| Suite item | Value |
|---|---:|
| Seeds | 10 |
| Events per seed | 100 |
| Total replay events | 1,000 |
| Valid handoffs per seed | 20 |
| Single-channel failures per seed | 40 |
| Mixed-failure cases per seed | 40 |

The synthetic baseline result is:

| Variant | False-valid rate | Channel recall | Top-actor accuracy | Mixed shared allocation |
|---|---:|---:|---:|---:|
| RMMA baseline | 0.8 +/- 0.9% | 99.2 +/- 0.9% | 98.6 +/- 1.5% | 82.0 +/- 7.3% |

The ablation results support the need for the full RMMA structure:

| Ablation | Key degradation |
|---|---|
| median latency | False-valid rate rises to 12.4 +/- 0.4%. |
| average fusion | False-valid rate rises to 83.1 +/- 2.6%, showing that averaging margins hides failures. |
| no evidence margin | False-valid rate rises to 13.2 +/- 0.9%. |
| no timing-interface slack | False-valid rate rises to 7.6 +/- 1.9%. |
| post-hoc weights | Top-actor accuracy drops to 27.6 +/- 4.9% and mixed shared allocation drops to 28.2 +/- 5.7%. |

Together, the synthetic replay suite and CARLA V1 traces support complementary claims: the synthetic suite validates the model behavior at scale, while CARLA V1 shows that the model can be connected to simulator-derived trace artifacts.

## 7. Conclusions

1. V1 successfully runs the CARLA-to-RMMA pipeline end to end.
2. The package contains 70 CARLA-derived raw logs across seven scenario families and ten seeds.
3. The RMMA runner correctly accepts all valid handoff cases and rejects all injected-failure CARLA V1 cases.
4. Single-channel failures produce the expected negative margin in the intended channel.
5. Mixed-failure cases produce multi-channel negative margins and shared actor allocation, supporting the "shared responsibility" claim.
6. The CARLA run should be described as replay-trace validation and engineering integration, not as crash-rate validation.
7. The synthetic replay suite remains the primary statistical/functional evidence for RMMA behavior across many controlled cases.

## 8. Limitations

These limitations should be stated clearly in the course report or GitHub README:

1. V1 uses CARLA as a replay-trace generator. It is not a legal responsibility engine.
2. The scenario families are controlled experiment cells. They are not exhaustive real-world ADS failures.
3. Some RMMA fields, including `t_star`, `tau_sat`, candidate action costs, and evidence completeness, are scenario-configured or calibrated in V1 rather than inferred fully from an autonomous driving stack.
4. Ten seeds demonstrate pipeline repeatability, but many core margin values are deterministic within each scenario family because the metadata configuration is fixed.
5. Geometry labels such as tunnel, gore, construction, or network partition should be treated as scenario labels for V1 unless a later run uses strict map/object placement verification for each physical geometry.
6. Actor allocation is a model-based causal allocation through `W_BASE`; it should not be overclaimed as legal fault assignment.

## 9. Recommended Claim Language

Strong and accurate claim:

> The CARLA V1 experiment demonstrates that RMMA can process simulator-derived handoff traces, reject invalid takeover requests across timing, awareness, control, and evidence margins, and express mixed failures through shared actor allocation.

Avoid overclaiming:

> CARLA proves the real-world legal responsibility of each actor.

Better phrasing:

> CARLA V1 provides an engineering integration and trace-replay validation layer. The causal and allocation conclusions are model outputs under the RMMA assumptions and scenario configuration.

## 10. Reproduction Commands

From the project root, with CARLA 0.9.16 already running:

```powershell
.\.venv-carla\Scripts\python.exe scripts\experiments\carla\carla_rmma_probe.py --seeds 10 --timeout 120 --reuse-current-world --output output\carla\raw_logs
```

Convert CARLA raw logs into RMMA replay-event rows:

```powershell
.\.venv\Scripts\python.exe scripts\experiments\carla\carla_to_rmma_events.py --input output\carla\raw_logs --output output\carla\carla_rmma_events.csv
```

Run the RMMA baseline on the CARLA-derived event rows:

```powershell
.\.venv\Scripts\python.exe scripts\experiments\carla\run_rmma_on_carla_events.py --input output\carla\carla_rmma_events.csv --results output\carla\carla_rmma_results.csv --summary output\carla\carla_rmma_summary.md
```

Run the synthetic reference validation:

```powershell
.\.venv\Scripts\python.exe scripts\experiments\rmma_replay_validation.py
```

For package-local inspection, use the data already stored under `Carla_exp_V1/data/`. The engineering scripts are mirrored under `Carla_exp_V1/engineering/scripts/experiments/...` for audit and reproduction.

## 11. Files Used for This Report

| Source | Used for |
|---|---|
| `data/carla_rmma_summary.md` | CARLA V1 result table. |
| `data/carla_rmma_results.csv` | Per-event RMMA outputs. |
| `data/carla_rmma_events.csv` | Converted CARLA event rows. |
| `data/raw_logs/*.csv` | Raw simulator-derived trace records. |
| `engineering/scripts/experiments/carla/scenarios.yaml` | Scenario definitions and injected failure channels. |
| `reference_synthetic/rmma_summary.md` | Synthetic RMMA baseline and ablation summary. |
