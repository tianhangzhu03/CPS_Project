# CARLA-to-RMMA Implementation Guide

Purpose: use CARLA as a replay-trace generator for Section VI's RMMA model. CARLA does not decide legal responsibility. It generates controlled driving traces from which RMMA parameters can be extracted, then the existing RMMA replay harness evaluates transfer validity and allocation behavior.

Official references:

- CARLA quickstart: https://carla.readthedocs.io/en/latest/start_quickstart/
- CARLA Python API: https://carla.readthedocs.io/en/latest/python_api/
- ScenarioRunner getting started: https://scenario-runner.readthedocs.io/en/latest/getting_started/
- ScenarioRunner scenario list: https://scenario-runner.readthedocs.io/en/latest/list_of_scenarios/

## 1. Scope

The deliverable is a small CARLA pilot dataset, not a full autonomous-driving stack.

Recommended target:

- 7 scenario families: 4 single-channel families plus 3 mixed-failure families.
- 10 seeds per scenario.
- Export a CARLA-derived RMMA event CSV with the same core fields as `output/experiments/rmma_replay_events.csv`.
- Run RMMA on those traces and compare behavior with the current synthetic replay suite.

Do not claim CARLA validates real crash rates or human cognition. The correct claim is:

> CARLA is used to instantiate replay-trace parameter extraction under controlled driving scenes. The validation remains functional, not statistical crash-rate validation.

## 2. Hardware and OS

CARLA is not recommended for native macOS. Use one of:

- Ubuntu 20.04 / 22.04 with NVIDIA GPU.
- Windows 10 / 11 with NVIDIA GPU.

Recommended hardware:

- NVIDIA GPU, preferably RTX 2070 or better.
- 8 GB VRAM or more.
- 20 GB+ disk space for CARLA package.
- Open TCP ports `2000` and `2001`.

If only a Mac is available, use a remote GPU workstation or cloud GPU machine for CARLA, then copy the generated CSV files back into this project.

## 3. CARLA Installation Smoke Test

On the GPU machine:

1. Download the CARLA package, preferably `0.9.16` on the UE4 line, from the official CARLA release page linked in the quickstart docs.

2. Extract it:

   ```bash
   tar -xzf CARLA_0.9.16.tar.gz
   cd CARLA_0.9.16
   ```

3. Start the simulator:

   ```bash
   ./CarlaUE4.sh -quality-level=Low
   ```

   On Windows, run the packaged executable instead.

4. In another terminal, install the matching CARLA Python API wheel:

   ```bash
   python3 -m pip install carla==0.9.16 pygame numpy pyyaml
   ```

   For this Windows workstation, the repository-local CARLA client environment is:

   ```powershell
   .\.venv-carla\Scripts\python.exe -m pip install carla==0.9.16 pygame numpy pyyaml
   ```

5. Run a basic client:

   ```bash
   python3 PythonAPI/examples/manual_control.py
   ```

Stop here if this does not work. Do not start RMMA integration until CARLA server-client connection is stable.

## 4. Recommended Project Layout

Keep CARLA code separate from the paper source.

Suggested files:

```text
scripts/experiments/carla/
  carla_rmma_probe.py
  carla_to_rmma_events.py
  run_rmma_on_carla_events.py
  scenarios.yaml
output/carla/
  raw_logs/
  carla_rmma_events.csv
  carla_rmma_results.csv
  carla_rmma_summary.md
```

The current synthetic RMMA harness is here:

```text
scripts/experiments/rmma_replay_validation.py
```

The current output schema is here:

```text
output/experiments/rmma_replay_events.csv
```

## 5. Scenario Families

Start with these controlled scenes.

### 5.1 Valid Handoff

Goal: produce nonnegative margins.

Setup:

- Straight multi-lane road.
- Moderate ego speed.
- Obstacle or ODD boundary far enough away.
- Trigger time `t0` occurs early.
- Simulated HMI checklist completes before `t0 + Lq`.
- Vehicle has feasible human candidate actions.
- All logs complete.

Expected:

- `M_T >= 0`
- `M_S >= 0`
- `M_C >= 0`
- `M_E >= 0`
- `V = 1`

### 5.2 Late Trigger

Goal: isolate TTT failure.

Setup:

- Straight or mildly curved road.
- Obstacle, stopped vehicle, or ODD-exit point close to ego vehicle.
- Trigger time `t0` is deliberately late.
- HMI delivery and evidence are otherwise complete.
- At least one evasive / braking option remains physically plausible if time were available.

Expected:

- `M_T < 0`
- Other margins mostly nonnegative.
- `V = 0`

### 5.3 Control Feasibility Failure

Goal: isolate CF failure.

Setup options:

- Tunnel-entry shoulder disappearance.
- Gore-like narrowing.
- Construction lane shift.
- Blocked shoulder or no lateral escape.

Expected:

- `M_C < 0`
- The best human-reachable action does not improve on system MRM.
- `V = 0`

### 5.4 Evidence Failure

Goal: isolate evidence margin failure.

Setup:

- Reuse any valid or near-valid replay.
- Artificially drop one critical record: planner-intent trace, DMS acknowledgement, HMI event, or DSSAD record.

Expected:

- `M_E < 0`
- `V = 0`

### 5.5 Mixed-Failure Cases

Goal: show that RMMA expresses shared system-side responsibility rather than only selecting one failed channel.

Start with:

- Late trigger + control infeasible: `M_T < 0` and `M_C < 0`.
- Control infeasible + missing evidence: `M_C < 0` and `M_E < 0`.
- Time + awareness + evidence failure: `M_T < 0`, `M_S < 0`, and `M_E < 0`.

Expected:

- `V = 0`
- More than one margin is negative.
- The allocation vector spreads across the predeclared actor-channel matrix instead of collapsing to a single actor label.

## 6. What CARLA Should Log

At each simulation tick, log:

```text
frame
sim_time
ego_x
ego_y
ego_z
ego_yaw
ego_speed
ego_accel
ego_control_throttle
ego_control_brake
ego_control_steer
lane_id
road_id
junction_flag
weather_id
distance_to_obstacle
distance_to_odd_exit
collision_flag
lane_invasion_flag
offroad_flag
trigger_flag
```

Also log event-level metadata:

```text
scenario_id
scenario_type
seed
t0
t_star
tau_sat
log_completeness_by_channel
missing_log_channel
candidate_action_costs
mrm_cost
```

## 7. RMMA Parameter Extraction

The CARLA converter should export one row per replay event.

Required fields:

```text
scenario_type
geometry
injected_channels
ground_truth_valid
delta_t
L50
Lq95
Lq99
delta_dyn
delta_net
delta_sched
delta_sync
delta_act
delta_log
tau_sat
m_c_raw
epsilon
E
E_min
```

Mapping:

| RMMA field | CARLA extraction method |
|---|---|
| `delta_t` | `t_star - t0` |
| `L50`, `Lq95`, `Lq99` | Literature / deployment calibration, not estimated by CARLA |
| `delta_dyn` | MRM braking / maneuver execution time proxy |
| `delta_net` | Fixed timing-interface budget or sampled delay |
| `delta_sched` | Fixed RTOS scheduling jitter budget or sampled delay |
| `delta_sync` | Clock synchronization error budget |
| `delta_act` | Actuation delay budget |
| `delta_log` | Log commit delay budget |
| `tau_sat` | Simulated HMI checklist completion timestamp |
| `m_c_raw` | `max[J(u_M) - J(u)]` over candidate human actions |
| `epsilon` | Noise exclusion threshold |
| `E` | Minimum completeness over required evidence channels |
| `E_min` | Required completeness threshold |

## 8. Computing `delta_t`

Define:

- `t0`: handoff trigger time.
- `t_star`: last useful intervention time.

For a first implementation:

```text
t_star = min(collision_time, ODD_exit_deadline, last_time_before_no_feasible_evasion)
delta_t = t_star - t0
```

Approximate collision time with TTC:

```text
TTC = distance_to_obstacle / max(ego_speed - obstacle_speed, small_number)
```

If no collision object exists, use ODD-exit distance:

```text
ODD_exit_time = distance_to_odd_exit / ego_speed
```

## 9. Computing `m_c_raw`

Use a simple cost proxy. Do not overbuild this.

Candidate actions:

```text
u_M: system MRM, usually controlled braking / in-lane stop
u_1: hard brake
u_2: keep lane with moderate brake
u_3: lane change / lateral escape if lane exists
u_4: shoulder stop if shoulder exists
```

Risk cost example:

```text
J(u) =
  100 * collision_flag
  + 20 * offroad_flag
  + 10 * lane_invasion_flag
  + max(0, 3.0 - min_TTC)
  + 0.5 * control_effort
```

Then:

```text
m_c_raw = max_u [J(u_M) - J(u)]
M_C = m_c_raw - epsilon
```

Interpretation:

- If some human-reachable action is safer than MRM by more than `epsilon`, `M_C >= 0`.
- If no human action improves on MRM, `M_C < 0`.

## 10. Evidence Completeness `E`

Define critical evidence channels:

```text
vehicle_record
interface_record
planner_record
timing_record
```

Example:

```text
E = min(e_vehicle, e_interface, e_planner, e_timing)
```

Completeness scores:

```text
1.00 = complete
0.75 = partial but reconstructible
0.00 = missing critical channel
```

For evidence-failure scenarios, set one channel to `0.0`.

## 11. Minimal CARLA Probe Pseudocode

```python
import carla
import csv

client = carla.Client("localhost", 2000)
client.set_timeout(10.0)
world = client.get_world()
world = client.load_world("Town04")

settings = world.get_settings()
settings.synchronous_mode = True
settings.fixed_delta_seconds = 0.05
world.apply_settings(settings)

# Spawn ego, traffic actors, sensors.
# Configure weather and route.
# Run until event end.

for frame in range(max_frames):
    world.tick()
    snapshot = world.get_snapshot()
    t = snapshot.timestamp.elapsed_seconds

    # Read ego transform, velocity, controls, lane waypoint.
    # Compute obstacle distance and ODD-exit distance.
    # Set trigger_flag when t == t0 or condition crosses threshold.
    # Write one row to raw log.
```

## 12. ScenarioRunner Option

After the manual Python probe works, ScenarioRunner can be used for cleaner scenario definitions.

Use it only after basic CARLA logging works.

Example from ScenarioRunner docs:

```bash
python scenario_runner.py --openscenario path/to/scenario.xosc
```

For this project, plain Python scenarios are acceptable and probably faster.

## 13. Integration with Current RMMA Harness

Recommended workflow:

1. Generate CARLA raw logs:

   ```text
   output/carla/raw_logs/*.csv
   ```

2. Convert to RMMA event rows:

   ```bash
   python scripts/experiments/carla/carla_to_rmma_events.py \
     --input output/carla/raw_logs \
     --output output/carla/carla_rmma_events.csv
   ```

3. Either:

   - adapt `scripts/experiments/rmma_replay_validation.py` to accept an input CSV, or
   - create a small `run_rmma_on_carla_events.py` that reuses the same RMMA equations.

4. Produce:

   ```text
   output/carla/carla_rmma_results.csv
   output/carla/carla_rmma_summary.md
   ```

## 14. What to Report Back

For each CARLA scenario family:

```text
number of seeds
mean delta_t
mean M_T, M_S, M_C, M_E
validity result V
dominant failed margin
top allocation actor
notes on extraction failures
```

Recommended table:

| CARLA scenario | Seeds | Expected failure | RMMA validity | Dominant margin | Allocation note |
|---|---:|---|---|---|---|
| Valid handoff | 10 | none | mostly valid | none | no system-side allocation |
| Late trigger | 10 | time | invalid | `M_T` | timing/planning-side allocation |
| Tunnel/gore CF failure | 10 | control | invalid | `M_C` | fallback-planner allocation |
| Evidence failure | 10 | evidence | invalid | `M_E` | logging/storage allocation |
| Late trigger + CF failure | 10 | time+control | invalid | mixed | shared allocation over timing and fallback-planning channels |
| CF + evidence failure | 10 | control+evidence | invalid | mixed | shared allocation over fallback-planning and evidence-control channels |
| Time + awareness + evidence failure | 10 | time+awareness+evidence | invalid | mixed | shared allocation over ADS, HMI/DMS, and evidence-control actors |

## 15. Common Pitfalls

- Do not spend time building a full ADS stack.
- Do not claim CARLA models human situational awareness.
- Do not treat CARLA's synthetic collision result as a real-world crash statistic.
- Do not estimate `W` from the incident. `W` must remain predeclared.
- Do not mix units. Store all times in seconds.
- Do not run asynchronous mode for trace extraction. Use synchronous mode and fixed time step.
- On Windows, ensure CARLA can create its user cache under `C:\Users\<user>\carlaCache`; localized `access denied` errors can surface in Python as `UnicodeDecodeError` during `get_world()` or `get_map()`.

## 16. Done Definition

This CARLA task is complete when the colleague provides:

- CARLA version and machine details.
- Scenario scripts or ScenarioRunner files.
- Raw logs.
- Converted RMMA event CSV.
- RMMA result CSV.
- One short summary table.
- Notes explaining which RMMA parameters came directly from CARLA and which were calibrated or synthetic.
