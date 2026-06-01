# CARLA RMMA Experiment V2

This folder contains the Version 2 CARLA/RMMA experiment package.

Primary report:

- `CARLA_EXP_V2_REPORT.md`
- `CARLA_EXP_V2_REPORT.pdf`

Data:

- `data/raw_logs/*.csv`: 70 CARLA V2 raw trace logs.
- `data/carla_rmma_events.csv`: converted RMMA replay-event rows with source/provenance columns.
- `data/carla_rmma_results.csv`: RMMA per-event outputs.
- `data/carla_rmma_summary.md`: generated RMMA summary table.

Engineering files:

- `engineering/scripts/experiments/carla/`: V2 CARLA probe, converter, RMMA runner, scenario config, and README.
- `engineering/scripts/experiments/rmma_replay_validation.py`: core RMMA implementation used by the runner.
- `engineering/build_v2_report_pdf.py`: rebuilds the PDF report from Markdown.
- `engineering/requirements.txt`: dependency reference.

V2 headline:

`delta_t`, `tau_sat`, `m_c_raw`, and `E` are reconstructed from CARLA traces or logged handoff artifacts. Thresholds and scenario labels remain configured.

Quality checks from this run:

- Obstacle spawn success: 70 / 70 files.
- Obstacle distance non-empty: 22,470 / 22,470 rows.
- ODD distance monotone non-increasing: 70 / 70 files.
- Obstacle distance monotone non-increasing: 70 / 70 files.
- Trace-derived `delta_t`: 70 / 70 event rows.

This is still a controlled replay experiment, not legal responsibility adjudication or empirical crash-rate validation.
