# CARLA V3 Pipeline

The scripts in this directory implement the retained CARLA V3 pipeline.

## Pipeline

```text
CARLA trace capture
    -> carla_to_rmma_events.py
    -> run_rmma_on_carla_events.py
    -> build_v3_visuals.py / build_v3_trace_animations.py
```

Canonical paths:

```text
experiments/carla_v3/data/raw_logs/
experiments/carla_v3/data/carla_rmma_events.csv
experiments/carla_v3/data/carla_rmma_results.csv
experiments/carla_v3/data/carla_rmma_summary.md
figures/carla_v3/
```

Run the retained event rows through RMMA:

```bash
python scripts/experiments/carla/run_rmma_on_carla_events.py
```

Regenerate static V3 figures and trace animations:

```bash
python scripts/experiments/carla/build_v3_visuals.py
python scripts/experiments/carla/build_v3_trace_animations.py
```

Capture scripts require CARLA 0.9.16 and a matching CARLA Python client:

```bash
python scripts/experiments/carla/carla_rmma_probe.py
python scripts/experiments/carla/capture_v3_screenshots.py
python scripts/experiments/carla/capture_v3_carla_animations.py
```

CARLA is used as a replay-trace generator. These scripts do not claim
closed-loop ADS safety or crash-rate validation.
