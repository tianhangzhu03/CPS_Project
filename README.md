# CPS Project

**Capability-Bounded Accountability for L3/L4 Autonomous Driving Handoffs**

This EE 464 course project studies when an automated-driving handoff can
reasonably transfer fallback responsibility to a human. It introduces the
TTT/SAT/CF capability gate and the RMMA margin-based audit model.

## Contents

- `documents/`: paper, project notes, course requirements, and references
- `experiments/`: synthetic replay, CARLA V3 results, and V1/V2 data archives
- `scripts/`: experiment, figure, and document-generation code
- `figures/`: paper, CARLA, and presentation visuals
- `presentation/`: final slides, scripts, outline, and defense Q&A

## Main Files

- Paper: `documents/paper/paper.pdf`
- Presentation: `presentation/CPS_pre.pptx`
- CARLA V3 report: `experiments/carla_v3/CARLA_EXP_V3_REPORT.pdf`
- Project overview: `documents/project/PROJECT_OVERVIEW.md`

## Reproduce

```bash
python -m pip install -r requirements.txt
python scripts/experiments/rmma_replay_validation.py
python scripts/experiments/carla/run_rmma_on_carla_events.py
python scripts/figures/build_fig05_validation.py
```

CARLA setup details are in
`documents/project/CARLA_RMMA_IMPLEMENTATION_GUIDE.md`.
