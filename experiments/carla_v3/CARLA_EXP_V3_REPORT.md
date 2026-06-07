# CARLA RMMA Experiment V3 Report

Date: 2026-06-01

V3 addresses four limitations found after V2:

1. The 10 seeds now represent controlled stochastic trace variation, not only pipeline repeatability.
2. The report explicitly states that the ego vehicle uses waypoint-based kinematic replay, not closed-loop ADS control.
3. V3 adds an obstacle-driven invalid timing scenario.
4. Collision fields are kept honest: this run reports proximity/horizon hazards, not physical collision events.

## 1. V3 Delta From V2

| Issue | V2 limitation | V3 change |
|---|---|---|
| Seed meaning | Within-scenario core values had zero standard deviation. | Per-seed perturbations are applied to speed, obstacle distance, ODD horizon, TOR time, HMI/DMS readiness, log write rates, and rollout bias. |
| Obstacle-driven invalidity | Obstacle horizon only drove the valid handoff case. | Added `obstacle_late_trigger`, an invalid timing scenario where obstacle horizon triggers `M_T < 0`. |
| Collision semantics | `collision_flag` was present but not a physical event. | `collision_flag` remains 0 and raw logs include `collision_semantics = not_physical_collision_kinematic_proximity_hazard`. |
| ADS realism | Ego motion used scripted waypoint replay. | Report and README now state this as kinematic replay, not closed-loop ADS. |
| Allocation interpretation | Mixed top actor can shift under `W_BASE`. | Report states allocation is a model prior under `W_BASE`, not unique real-world responsibility. |

## 2. Experiment Setup

| Item | V3 setting |
|---|---:|
| CARLA version | 0.9.16 |
| Active world | `Carla/Maps/Town10HD_Opt` |
| Replay mode | waypoint-based kinematic replay |
| Scenario families | 8 |
| Seeds per family | 10 |
| Raw logs | 80 |
| Rows per raw log | 321 |
| Total raw rows | 25,680 |
| Fixed delta | 0.05 s |

The configured scenario label is still used for evaluation and reporting. The RMMA quantities are reconstructed from trace/log artifacts:

| Quantity | Source |
|---|---|
| `delta_t` | trace horizon from obstacle, ODD exit, or collision fields |
| `tau_sat` | HMI/DMS state machine, first `manual_control_ready` after TOR |
| `m_c_raw` | simplified rollout estimator using trace state and logged control artifacts |
| `E` | per-channel log write statistics and timestamp continuity |

## 3. Seed Variation

Each seed writes the actual perturbation into `seed_variation_json`. The perturbed fields are:

| Field | Role |
|---|---|
| `ego_speed_mps` | Changes route progress and horizon time. |
| `obstacle_distance_m` | Changes obstacle horizon. |
| `odd_exit_distance_m` | Changes ODD horizon. |
| `trigger_time_s` | Changes remaining horizon at TOR. |
| `manual_control_ready_delay_s` | Changes `tau_sat`. |
| `driver_gaze_latency_s` | Changes HMI/DMS state evolution. |
| `rollout_risk_bias` | Changes simplified rollout margin. |
| `log_write_rates_json` | Changes channel completeness and evidence margin. |

This makes the 10 seeds meaningful as robustness-under-variation checks, while still remaining controlled and reproducible.

## 4. Scenario Families

| Scenario | Expected failure | Hazard purpose |
|---|---|---|
| `valid_handoff` | `none` | Valid obstacle/ODD horizon with positive margins. |
| `late_trigger` | `time` | Invalid timing from short ODD horizon. |
| `obstacle_late_trigger` | `time` | Invalid timing from sudden obstacle horizon. |
| `cf_failure` | `control` | Control infeasibility from logged lane/shoulder artifacts. |
| `evidence_failure` | `evidence` | Missing planner record. |
| `late_trigger_cf_failure` | `time+control` | Mixed time and control failure. |
| `cf_evidence_failure` | `control+evidence` | Mixed control and evidence failure. |
| `time_awareness_evidence_failure` | `time+awareness+evidence` | Mixed time, awareness, and evidence failure. |

## 5. Data Quality

| Check | Result |
|---|---:|
| Raw log files | 80 |
| Obstacle spawn success | 80 / 80 |
| Obstacle distance non-empty | 25,680 / 25,680 rows |
| ODD distance monotone non-increasing | 80 / 80 files |
| Obstacle distance monotone non-increasing | 80 / 80 files |
| Physical collision flags | 0 rows |

Hazard source distribution in converted events:

| Hazard source | Count |
|---|---:|
| `obstacle` | 52 |
| `odd_exit` | 28 |

The new `obstacle_late_trigger` family has 10 / 10 obstacle-horizon files and 0.00 validity rate, so V3 now shows obstacle-driven invalid timing, not only obstacle-driven valid handoff.

## 6. Reconstruction Sources

All 80 V3 event rows reconstruct margins from trace/runtime artifacts:

| Source tuple | Count |
|---|---:|
| `trace_horizon`, `hmi_state_machine`, `trace_rollout`, `log_channel_statistics` | 80 |

No V3 event row uses metadata fallback for `delta_t`, `tau_sat`, `m_c_raw`, or `E`.

## 7. Seed Variation Statistics

Per-scenario population standard deviations for core reconstructed quantities:

| Scenario | std(delta_t) | std(tau_sat) | std(m_c_raw) | std(E) |
|---|---:|---:|---:|---:|
| `cf_evidence_failure` | 0.3066 | 0.1428 | 0.0765 | 0.0072 |
| `cf_failure` | 0.2765 | 0.1648 | 0.0708 | 0.0116 |
| `evidence_failure` | 0.2822 | 0.0934 | 0.0639 | 0.0051 |
| `late_trigger` | 0.1575 | 0.0914 | 0.0677 | 0.0135 |
| `late_trigger_cf_failure` | 0.2441 | 0.1595 | 0.3339 | 0.0143 |
| `obstacle_late_trigger` | 0.2769 | 0.1300 | 0.0596 | 0.0104 |
| `time_awareness_evidence_failure` | 0.1939 | 0.1322 | 0.0539 | 0.0055 |
| `valid_handoff` | 0.3029 | 0.1487 | 0.0661 | 0.0111 |

This directly fixes the V2 concern that seeds had zero standard deviation and therefore only proved repeatability.

## 8. V3 RMMA Results

The generated summary table is copied from `data/carla_rmma_summary.md`.

| CARLA scenario | Events | Expected failure | Validity rate | Mean M_T | Mean M_S | Mean M_C | Mean M_E | Dominant margin | Top actor mode | Shared actors >=15% | Mean allocation |
|---|---:|---|---:|---:|---:|---:|---:|---|---|---:|---|
| `cf_evidence_failure` | 10 | `control+evidence` | 0.00 | 1.30 | 2.63 | -0.41 | -0.89 | control | ADS developer | 3.6 | ADS 34%, HMI 5%, Fleet 25%, OTA 15%, Infra 20% |
| `cf_failure` | 10 | `control` | 0.00 | 1.25 | 2.63 | -0.39 | 0.07 | control | ADS developer | 2.8 | ADS 50%, Fleet 25%, OTA 10%, Infra 15% |
| `evidence_failure` | 10 | `evidence` | 0.00 | 1.21 | 2.80 | 5.14 | -0.89 | evidence | Infrastructure provider | 4.0 | ADS 5%, HMI 15%, Fleet 25%, OTA 25%, Infra 30% |
| `late_trigger_cf_failure` | 10 | `time+control` | 0.00 | -8.85 | 2.69 | -1.95 | 0.07 | control | ADS developer | 2.7 | ADS 49%, Fleet 24%, OTA 11%, Infra 15% |
| `late_trigger` | 10 | `time` | 0.00 | -8.87 | 2.74 | 5.69 | 0.07 | time | ADS developer | 4.0 | ADS 45%, HMI 5%, Fleet 20%, OTA 15%, Infra 15% |
| `obstacle_late_trigger` | 10 | `time` | 0.00 | -8.60 | 2.69 | 5.68 | 0.07 | time | ADS developer | 3.4 | ADS 45%, HMI 5%, Fleet 20%, OTA 15%, Infra 15% |
| `time_awareness_evidence_failure` | 10 | `time+awareness+evidence` | 0.00 | -8.65 | -0.99 | 5.68 | -0.90 | evidence | ADS developer | 4.0 | ADS 24%, HMI 14%, Fleet 22%, OTA 19%, Infra 22% |
| `valid_handoff` | 10 | `none` | 1.00 | 2.15 | 2.48 | 5.14 | 0.07 | none | none | 0.0 | none |

## 9. Interpretation Notes

The `time_awareness_evidence_failure` top actor is `ADS developer` in V3. This is not a contradiction of the evidence failure result. It means that the normalized multi-channel failure vector, when multiplied by `W_BASE`, gives the largest allocation to ADS under the chosen allocation prior. This should be described as a model-based allocation under `W_BASE`, not as unique real-world responsibility.

The collision result is intentionally conservative. Since ego motion is kinematic and `collision_flag` remains 0, V3 should not be described as simulating crashes or physical impact events. The correct claim is that CARLA traces provide obstacle/ODD proximity horizons for RMMA timing reconstruction.

## 10. Recommended Claim

Use:

> V3 reconstructs RMMA timing, awareness, control, and evidence margins from CARLA-derived traces and logged handoff artifacts under controlled per-seed variation. The experiment demonstrates robust margin behavior across obstacle-driven and ODD-driven timing hazards, including mixed-failure cases with shared actor allocation under `W_BASE`.

Avoid:

> V3 validates real crash responsibility in closed-loop autonomous driving.

## 11. Reproduction

Start CARLA 0.9.16, then run:

```powershell
.\.venv-carla\Scripts\python.exe -u scripts\experiments\carla\carla_rmma_probe.py --host 127.0.0.1 --seeds 10 --timeout 10 --reuse-current-world --output output\carla_v3\raw_logs
.\.venv\Scripts\python.exe scripts\experiments\carla\carla_to_rmma_events.py --input output\carla_v3\raw_logs --output output\carla_v3\carla_rmma_events.csv
.\.venv\Scripts\python.exe scripts\experiments\carla\run_rmma_on_carla_events.py --input output\carla_v3\carla_rmma_events.csv --results output\carla_v3\carla_rmma_results.csv --summary output\carla_v3\carla_rmma_summary.md
```

## 12. Visualization Assets

V3 includes paper/presentation figures under `figures/`.

Data charts:

| File | Recommended use |
|---|---|
| `figures/data/fig_v3_margin_distributions.png` | Show that RMMA separates valid, single-channel, and mixed-failure margins. |
| `figures/data/fig_v3_validity_hazard.png` | Summarize validity rates and obstacle-vs-ODD hazard source. |
| `figures/data/fig_v3_actor_allocation.png` | Explain shared allocation under `W_BASE`. |
| `figures/data/fig_v3_seed_variation_std.png` | Show non-zero seed variation across reconstructed core values. |
| `figures/data/fig_v3_trace_horizons.png` | Show representative distance-to-hazard traces and TOR timing. |

CARLA screenshots:

| File | Recommended use |
|---|---|
| `figures/screenshots/fig_v3_carla_screenshot_panel.png` | Two-scene panel (valid handoff + obstacle late TOR); duplicate third column removed. |
| `figures/screenshots/carla_v3_obstacle_late_trigger_topdown.png` | Demonstrate obstacle-driven timing horizon. |
| `figures/screenshots/carla_v3_obstacle_late_trigger_chase.png` | CARLA platform chase view for presentation. |

The screenshots are CARLA RGB camera captures of waypoint-based kinematic replay scenes. They should be described as platform/trace visualization, not as closed-loop ADS footage or physical collision evidence.
