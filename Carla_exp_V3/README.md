# CARLA RMMA Experiment V3

This folder contains the Version 3 CARLA/RMMA experiment package.

Primary report:

- `CARLA_EXP_V3_REPORT.md`
- `CARLA_EXP_V3_REPORT.pdf`

Data:

- `data/raw_logs/*.csv`: 80 CARLA V3 raw trace logs.
- `data/carla_rmma_events.csv`: converted RMMA replay-event rows with source/provenance columns.
- `data/carla_rmma_results.csv`: RMMA per-event outputs.
- `data/carla_rmma_summary.md`: generated summary table.

Figures:

- `figures/data/`: paper-ready PNG/SVG charts for margins, validity, hazard source, actor allocation, seed variation, and trace horizons.
- `figures/screenshots/`: CARLA RGB camera screenshots and a combined screenshot panel.
- `figures/animations/`: trace-reconstruction GIF options for explaining V3 horizons, margins, evidence channels, and seed variation.
- `figures/carla_animations/`: CARLA RGB camera GIF companions for Option A and Option B, with high-resolution and slide-friendly small versions.

Engineering files:

- `engineering/scripts/experiments/carla/`: V3 CARLA probe, converter, RMMA runner, scenario config, and README.
- `engineering/scripts/experiments/carla/build_v3_visuals.py`: regenerates data figures.
- `engineering/scripts/experiments/carla/build_v3_trace_animations.py`: builds trace-reconstruction GIF options from V3 raw logs.
- `engineering/scripts/experiments/carla/capture_v3_screenshots.py`: captures CARLA platform screenshots.
- `engineering/scripts/experiments/carla/capture_v3_carla_animations.py`: captures CARLA RGB camera GIF companions for selected V3 scenarios.
- `engineering/scripts/experiments/carla/build_v3_screenshot_panel.py`: builds the combined screenshot panel.
- `engineering/scripts/experiments/rmma_replay_validation.py`: core RMMA implementation used by the runner.
- `engineering/build_v3_report_pdf.py`: rebuilds the PDF report from Markdown.
- `engineering/requirements.txt`: dependency reference.

V3 headline:

- 10 seeds now introduce controlled stochastic variation.
- `obstacle_late_trigger` adds obstacle-driven invalid timing.
- `collision_flag` remains 0; V3 reports proximity/horizon hazards, not physical collisions.
- Ego motion is waypoint-based kinematic replay, not closed-loop ADS.
- Actor allocation is a model-based allocation under `W_BASE`, not unique legal responsibility.

Quality checks:

- Obstacle spawn success: 80 / 80 files.
- Obstacle distance non-empty: 25,680 / 25,680 rows.
- ODD distance monotone non-increasing: 80 / 80 files.
- Obstacle distance monotone non-increasing: 80 / 80 files.
- Physical collision flags: 0 rows.
- Trace/runtime reconstruction sources: 80 / 80 event rows.
