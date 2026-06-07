# CARLA RMMA Experiment V3

V3 is the only active CARLA experiment retained in the project.

## Data

- `data/raw_logs/`: 80 raw trace logs from eight scenario families and ten seeds.
- `data/carla_rmma_events.csv`: reconstructed event rows with source fields.
- `data/carla_rmma_results.csv`: per-event RMMA outputs.
- `data/carla_rmma_summary.md`: scenario-level result summary.

The visual outputs are stored separately under `figures/carla_v3/`. The
reproducible code is under `scripts/experiments/carla/`.

## Scope

- CARLA 0.9.16, waypoint-based kinematic replay.
- Hazard horizons come from obstacle proximity or ODD exit.
- V3 reconstructs timing, awareness, control, and evidence margins from traces.
- Physical collision flags remain zero because the experiment evaluates the
  handoff gate before the point of no return.
- Actor allocation uses the predeclared RMMA actor-channel matrix; it is not a
  legal-liability determination.

## Main Results

- 80 event rows and 25,680 raw time-series rows.
- 52 obstacle-horizon events and 28 ODD-exit events.
- Valid handoffs pass all four margins.
- Invalid and mixed-failure scenarios fail the injected channels.

## Reproduction

With the retained event rows:

```bash
python scripts/experiments/carla/run_rmma_on_carla_events.py
python scripts/experiments/carla/build_v3_visuals.py
python scripts/figures/build_fig05_validation.py
```

Generating new raw CARLA traces requires a separate CARLA-compatible Python
environment. See `documents/project/CARLA_RMMA_IMPLEMENTATION_GUIDE.md`.

