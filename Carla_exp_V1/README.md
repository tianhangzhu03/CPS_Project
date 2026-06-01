# CARLA RMMA Experiment V1

This folder is the Version 1 submission package for the CARLA-based RMMA experiment.

Primary report files:

- `CARLA_EXP_V1_REPORT.md`
- `CARLA_EXP_V1_REPORT.pdf`

Data files:

- `data/raw_logs/*.csv`: 70 CARLA raw trace logs.
- `data/carla_rmma_events.csv`: converted RMMA replay-event rows.
- `data/carla_rmma_results.csv`: RMMA per-event outputs.
- `data/carla_rmma_summary.md`: generated summary table.

Engineering files:

- `engineering/scripts/experiments/carla/`: CARLA probe, converter, RMMA runner, scenario config, and README.
- `engineering/scripts/experiments/rmma_replay_validation.py`: core RMMA replay validation code.
- `engineering/build_v1_report_pdf.py`: rebuilds `CARLA_EXP_V1_REPORT.pdf` from the Markdown report.
- `engineering/requirements.txt`: dependency reference.

Reference material:

- `reference_synthetic/rmma_summary.md`: main synthetic replay validation summary.
- `reference_synthetic/rmma_variant_summary.csv`: synthetic variant and ablation metrics.
- `docs/`: environment, progress, and implementation notes.

CARLA 0.9.16, local virtual environments, and generated simulator caches are not included because they are large and machine-specific. Reproduce the run from the project root with CARLA 0.9.16 running:

```powershell
.\.venv-carla\Scripts\python.exe scripts\experiments\carla\carla_rmma_probe.py --seeds 10 --timeout 120 --reuse-current-world --output output\carla\raw_logs
.\.venv\Scripts\python.exe scripts\experiments\carla\carla_to_rmma_events.py --input output\carla\raw_logs --output output\carla\carla_rmma_events.csv
.\.venv\Scripts\python.exe scripts\experiments\carla\run_rmma_on_carla_events.py --input output\carla\carla_rmma_events.csv --results output\carla\carla_rmma_results.csv --summary output\carla\carla_rmma_summary.md
```

The correct interpretation is that CARLA V1 provides simulator-derived trace replay evidence for RMMA. It is not a legal responsibility determination or empirical crash-rate validation.
