# Environment Setup

## Paper and Analysis Environment

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Smoke tests:

```bash
python scripts/experiments/rmma_replay_validation.py
python scripts/utilities/build_paper_html.py
python scripts/figures/build_fig05_validation.py
```

## Paper Build

```bash
cd documents/paper
latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex
```

The final PDF remains at `documents/paper/paper.pdf`.

## CARLA Environment

Do not install CARLA into the paper environment. Use a separate environment
whose Python client matches CARLA 0.9.16 on the simulator workstation.

The retained V3 data can be analyzed without CARLA:

```bash
python scripts/experiments/carla/run_rmma_on_carla_events.py
python scripts/experiments/carla/build_v3_visuals.py
```

New simulator traces should be written to
`experiments/carla_v3/data/raw_logs/`. Detailed setup is in
`CARLA_RMMA_IMPLEMENTATION_GUIDE.md`.

