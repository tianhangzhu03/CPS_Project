# CARLA RMMA Pilot

Target version: CARLA `0.9.16` on the UE4 line.

V3 note: the CARLA probe now applies deterministic per-seed perturbations to
speed, obstacle distance, ODD horizon, TOR time, HMI/DMS readiness, channel
write rates, and rollout bias. The ten seeds are therefore controlled stochastic
trace variations, not only repeatability checks.

V2/V3 note: the CARLA probe reconstructs key RMMA inputs from trace/runtime
artifacts. `delta_t` comes from obstacle/ODD/collision horizon traces,
`tau_sat` from the HMI/DMS replay state, `m_c_raw` from simplified rollout
costs, and `E` from logged channel completeness. Scenario labels are used for
evaluation, not as RMMA margin inputs.

Important limitation: ego motion is waypoint-based kinematic replay via
`ego.set_transform()`, not a closed-loop ADS controller. `collision_flag` remains
0 in this experiment; V3 reports proximity/horizon hazards, not physical
collision events.

## Environments

Use the project `.venv` for paper/RMMA scripts and `.venv-carla` for CARLA.
`.venv-carla310` is available as a Python 3.10 compatibility fallback:

```powershell
.\.venv\Scripts\python.exe scripts\experiments\rmma_replay_validation.py
.\.venv-carla\Scripts\python.exe -c "import carla; print(hasattr(carla, 'Client'))"
.\.venv-carla310\python.exe -c "import carla; print(hasattr(carla, 'Client'))"
```

## Pipeline

After starting `CarlaUE4.exe -quality-level=Low`:

```powershell
.\.venv-carla\Scripts\python.exe -u scripts\experiments\carla\carla_rmma_probe.py --host 127.0.0.1 --seeds 10 --timeout 10 --reuse-current-world --output output\carla_v3\raw_logs
.\.venv\Scripts\python.exe scripts\experiments\carla\carla_to_rmma_events.py --input output\carla_v3\raw_logs --output output\carla_v3\carla_rmma_events.csv
.\.venv\Scripts\python.exe scripts\experiments\carla\run_rmma_on_carla_events.py --input output\carla_v3\carla_rmma_events.csv --results output\carla_v3\carla_rmma_results.csv --summary output\carla_v3\carla_rmma_summary.md
```

The original V1-style defaults still write under `output/carla/`:

```powershell
.\.venv-carla\Scripts\python.exe scripts\experiments\carla\carla_rmma_probe.py --host 127.0.0.1 --seeds 10 --timeout 10 --reuse-current-world
.\.venv\Scripts\python.exe scripts\experiments\carla\carla_to_rmma_events.py
.\.venv\Scripts\python.exe scripts\experiments\carla\run_rmma_on_carla_events.py
```

For a first smoke test, avoid map switching and reuse the simulator's currently
loaded world:

```powershell
.\.venv-carla\Scripts\python.exe scripts\experiments\carla\carla_rmma_probe.py --host 127.0.0.1 --scenario valid_handoff --seeds 1 --timeout 10 --reuse-current-world
```

Outputs:

```text
output/carla_v3/raw_logs/*.csv
output/carla_v3/carla_rmma_events.csv
output/carla_v3/carla_rmma_results.csv
output/carla_v3/carla_rmma_summary.md
```

V3 figures and animations:

```powershell
.\.venv\Scripts\python.exe scripts\experiments\carla\build_v3_visuals.py
.\.venv\Scripts\python.exe scripts\experiments\carla\build_v3_trace_animations.py
.\.venv-carla\Scripts\python.exe -m pip install pillow
.\.venv-carla\Scripts\python.exe scripts\experiments\carla\capture_v3_screenshots.py --reuse-current-world
.\.venv-carla\Scripts\python.exe scripts\experiments\carla\capture_v3_carla_animations.py --reuse-current-world --timeout 60
```

The trace GIFs are CSV reconstructions. The CARLA GIFs are RGB camera sensor
captures. For presentation, prefer the `*_small.gif` CARLA animation files when
PowerPoint or PDF export size matters.

For a no-CARLA smoke test only:

```powershell
.\.venv-carla\Scripts\python.exe scripts\experiments\carla\carla_rmma_probe.py --dry-run --output tmp\carla_smoke\raw_logs
.\.venv\Scripts\python.exe scripts\experiments\carla\carla_to_rmma_events.py --input tmp\carla_smoke\raw_logs --output tmp\carla_smoke\carla_rmma_events.csv
.\.venv\Scripts\python.exe scripts\experiments\carla\run_rmma_on_carla_events.py --input tmp\carla_smoke\carla_rmma_events.csv --results tmp\carla_smoke\carla_rmma_results.csv --summary tmp\carla_smoke\carla_rmma_summary.md
```

Dry-run logs are only for checking the CSV and RMMA pipeline. Do not report them
as CARLA results.

## Local Smoke Status

On the Windows workstation, the CARLA `0.9.16` server package was downloaded and
extracted under `.carla/`. The Python client can import `carla` and connect far
enough to read server version `0.9.16`.

Observed issue: before the user-level cache directories existed, `client.get_world()`
raised a `UnicodeDecodeError` because the CARLA server returned a localized
Windows `access denied` error while creating `C:\Users\Benjamin_Zhu\carlaCache`.
The cache subdirectories `Nav`, `OpenDrive`, and `TM` under
`C:\Users\Benjamin_Zhu\carlaCache\0.9.16\Carla\Maps` are required on this
machine.

Current smoke result: using `--reuse-current-world`, seven scenario families
including three mixed-failure cases can generate raw logs and RMMA outputs under
`output/carla/`.
