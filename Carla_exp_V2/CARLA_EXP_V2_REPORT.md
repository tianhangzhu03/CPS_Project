# CARLA RMMA Experiment V2 Report

Date: 2026-06-01

V2 moves the CARLA experiment from "CARLA trace plus configuration back-calculation" toward trace-supported RMMA margin reconstruction. The honest Section VI claim after this iteration is:

> RMMA margins are reconstructed from simulator traces and logged handoff artifacts, with model thresholds and scenario labels configured.

This is still a controlled course-project experiment, not a legal responsibility determination. The improvement over V1 is that `delta_t`, `tau_sat`, `m_c_raw`, and `E` are now reconstructed from runtime logs rather than directly copied from scenario metadata.

## 1. What Changed From V1

| Area | V1 behavior | V2 behavior |
|---|---|---|
| `delta_t` | Preferred `t_star - t0` metadata. | Reconstructed from trace horizon: obstacle, ODD exit, or collision horizon after TOR. |
| `tau_sat` | Read directly from `tau_sat_s`. | Reconstructed from HMI/DMS replay state: first `manual_control_ready` after TOR. |
| `m_c_raw` | Read from configured `mrm_cost` and `candidate_action_costs`. | Reconstructed by simplified rollout cost estimation from trace state and logged control artifacts. |
| `E` | Read from configured evidence scores. | Reconstructed from per-channel log write fields and timestamp continuity. |
| obstacle spawn | Direct forward-vector spawn; failed spawn could leave empty distances. | Waypoint-based spawn with hard failure if obstacle cannot spawn. |
| ODD distance | `odd_exit_distance - speed * t`, which can rebound under braking. | Cumulative route progress distance, monotone non-increasing. |

Configured values retained in V2:

- `t0`, the takeover request trigger time.
- RMMA thresholds/design parameters: `E_min`, `epsilon`, `Lq95`.
- Injected failure label and ground truth label for evaluation only.
- Scene-generation labels/artifacts such as missing log channel or lane availability, which are written into the raw runtime log and then consumed as logged artifacts rather than as final margins.

## 2. Experiment Setup

| Item | V2 setting |
|---|---|
| CARLA version | 0.9.16 |
| CARLA API host | `127.0.0.1:2000` |
| CARLA run mode | `--reuse-current-world` |
| Active CARLA world during V2 run | `Carla/Maps/Town10HD_Opt` |
| Scenario families | 7 |
| Seeds per family | 10 |
| Raw logs | 70 |
| Rows per raw log | 321 |
| Total raw rows | 22,470 |
| Fixed delta | 0.05 s |
| Ego replay mode | CARLA waypoint-based kinematic replay |

The kinematic replay is intentional for V2. It keeps the ego trajectory on CARLA waypoints while making horizon reconstruction deterministic and trace-readable. Obstacle actors are spawned in CARLA using the waypoint API, and obstacle distances are logged as route-progress distances to the spawned obstacle. The obstacle actor ID and world coordinates are also logged for audit.

## 3. Scenario Families

| Scenario family | Expected failure | V2 purpose |
|---|---|---|
| `valid_handoff` | `none` | Positive control; obstacle horizon is trace-derived but still leaves enough margin. |
| `late_trigger` | `time` | TOR is late relative to trace-derived horizon. |
| `cf_failure` | `control` | Logged lane/shoulder artifacts make rollout alternatives infeasible. |
| `evidence_failure` | `evidence` | Planner log channel is missing in raw artifacts. |
| `late_trigger_cf_failure` | `time+control` | Mixed timing and control infeasibility. |
| `cf_evidence_failure` | `control+evidence` | Mixed control infeasibility and missing evidence. |
| `time_awareness_evidence_failure` | `time+awareness+evidence` | Mixed timing, HMI/DMS awareness saturation, and missing evidence. |

## 4. Trace-Reconstruction Provenance

All 70 converted event rows use trace/runtime-log sources for the four key reconstructed quantities.

| Reconstructed quantity | V2 source | Count |
|---|---|---:|
| `delta_t` | `trace_horizon` | 70 |
| `tau_sat` | `hmi_state_machine` | 70 |
| `m_c_raw` | `trace_rollout` | 70 |
| `E` | `log_channel_statistics` | 70 |

`delta_t` hazard source distribution:

| Hazard source | Count |
|---|---:|
| `odd_exit` | 60 |
| `obstacle` | 10 |

The 10 obstacle-driven rows are the `valid_handoff` family. This satisfies the V2 validity criterion that at least one scenario family has `delta_t` genuinely affected by a CARLA-spawned obstacle horizon.

## 5. Data Quality Checks

| Check | Result |
|---|---:|
| Raw log files | 70 |
| Obstacle spawn success | 70 / 70 files |
| Obstacle distance non-empty | 22,470 / 22,470 rows |
| ODD distance monotone non-increasing | 70 / 70 files |
| Obstacle distance monotone non-increasing | 70 / 70 files |
| Files with obstacle horizon present in raw trace | 10 / 70 |

Per-scenario obstacle checks:

| Scenario | Files | Spawn success | Obstacle distance rows | Obstacle-horizon files |
|---|---:|---:|---:|---:|
| `cf_evidence_failure` | 10 | 10 | 3,210 / 3,210 | 0 |
| `cf_failure` | 10 | 10 | 3,210 / 3,210 | 0 |
| `evidence_failure` | 10 | 10 | 3,210 / 3,210 | 0 |
| `late_trigger` | 10 | 10 | 3,210 / 3,210 | 0 |
| `late_trigger_cf_failure` | 10 | 10 | 3,210 / 3,210 | 0 |
| `time_awareness_evidence_failure` | 10 | 10 | 3,210 / 3,210 | 0 |
| `valid_handoff` | 10 | 10 | 3,210 / 3,210 | 10 |

## 6. V2 RMMA Results

The summary below is generated from `data/carla_rmma_summary.md`.

| CARLA scenario | Events | Expected failure | Validity rate | Mean M_T | Mean M_S | Mean M_C | Mean M_E | Dominant margin | Top actor mode | Shared actors >=15% | Mean allocation |
|---|---:|---|---:|---:|---:|---:|---:|---|---|---:|---|
| `cf_evidence_failure` | 10 | `control+evidence` | 0.00 | 1.19 | 2.70 | -0.41 | -0.90 | control | ADS developer | 4.0 | ADS 34%, HMI 5%, Fleet 25%, OTA 15%, Infra 20% |
| `cf_failure` | 10 | `control` | 0.00 | 1.19 | 2.70 | -0.41 | 0.10 | control | ADS developer | 3.0 | ADS 50%, Fleet 25%, OTA 10%, Infra 15% |
| `evidence_failure` | 10 | `evidence` | 0.00 | 1.19 | 2.70 | 5.14 | -0.90 | evidence | Infrastructure provider | 4.0 | ADS 5%, HMI 15%, Fleet 25%, OTA 25%, Infra 30% |
| `late_trigger_cf_failure` | 10 | `time+control` | 0.00 | -8.73 | 2.70 | -1.74 | 0.10 | control | ADS developer | 3.0 | ADS 49%, Fleet 24%, OTA 11%, Infra 15% |
| `late_trigger` | 10 | `time` | 0.00 | -8.73 | 2.70 | 5.67 | 0.10 | time | ADS developer | 2.0 | ADS 45%, HMI 5%, Fleet 20%, OTA 15%, Infra 15% |
| `time_awareness_evidence_failure` | 10 | `time+awareness+evidence` | 0.00 | -8.73 | -1.50 | 5.67 | -0.90 | evidence | ADS developer | 5.0 | ADS 24%, HMI 15%, Fleet 21%, OTA 19%, Infra 21% |
| `valid_handoff` | 10 | `none` | 1.00 | 2.02 | 2.60 | 5.14 | 0.10 | none | none | 0.0 | none |

## 7. Conclusions

1. V2 fixes the largest V1 weakness: key RMMA margins are now reconstructed from simulator traces and logged handoff artifacts.
2. Obstacle spawn is now an experiment validity gate. The V2 run has 70 / 70 successful obstacle spawns and no empty obstacle-distance rows.
3. ODD and obstacle distances are monotone non-increasing across every raw log.
4. All valid handoff rows remain valid, and all injected-failure rows remain invalid.
5. The three mixed-failure cases still show shared responsibility patterns rather than collapsing every failure to a single cause.
6. The result can support the Section VI sentence: "RMMA margins are reconstructed from simulator traces and logged handoff artifacts, with only thresholds and scenario labels configured," with the caveat that this is still a controlled replay experiment.

## 8. Limitations

1. V2 uses waypoint-based kinematic replay rather than a full closed-loop ADS controller.
2. The active world was reused instead of strict per-scenario map loading, so geometry names remain scenario labels rather than proof of physical tunnel/gore/construction placement.
3. Control rollout is simplified. It uses trace state plus logged lane/shoulder artifacts, not a full planner.
4. DMS/HMI state is a replay state machine, not a learned driver model.
5. Actor allocation is a model-based causal allocation, not legal fault assignment.

## 9. Reproduction Commands

Start CARLA 0.9.16, then from the project root:

```powershell
.\.venv-carla\Scripts\python.exe -u scripts\experiments\carla\carla_rmma_probe.py --host 127.0.0.1 --seeds 10 --timeout 10 --reuse-current-world --output output\carla_v2\raw_logs
```

Convert raw logs into RMMA event rows:

```powershell
.\.venv\Scripts\python.exe scripts\experiments\carla\carla_to_rmma_events.py --input output\carla_v2\raw_logs --output output\carla_v2\carla_rmma_events.csv
```

Run RMMA:

```powershell
.\.venv\Scripts\python.exe scripts\experiments\carla\run_rmma_on_carla_events.py --input output\carla_v2\carla_rmma_events.csv --results output\carla_v2\carla_rmma_results.csv --summary output\carla_v2\carla_rmma_summary.md
```

