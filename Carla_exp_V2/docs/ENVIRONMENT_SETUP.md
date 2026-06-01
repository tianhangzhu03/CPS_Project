# Environment Setup

This repository does not commit `.venv/`, `.venv-carla/`, or local CARLA packages.

Reason: Python virtual environments are machine-specific. The local `.venv` was created on macOS with Python 3.14.0 and contains absolute paths under `/Users/benjaminzth/...`. Copying it through Git is large, brittle, and not suitable for a CARLA workstation.

Use the reproducible setup below instead.

## Paper and RMMA Tools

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
python scripts/build_paper_html.py
```

Expected outputs:

```text
output/experiments/rmma_summary.md
output/paper_preview.html
```

## PDF Build

The PDF source is:

```text
output/paper_latex/paper.tex
```

Build from the LaTeX directory:

```bash
cd output/paper_latex
latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex
cd ../..
cp output/paper_latex/paper.pdf output/paper.pdf
```

## CARLA Workstation

Do not reuse the paper `.venv` for CARLA. CARLA's Python client must match the CARLA package and wheel installed on the simulator machine.

Use the CARLA guide instead:

```text
docs/CARLA_RMMA_IMPLEMENTATION_GUIDE.md
```

Recommended workflow:

1. Install CARLA `0.9.16` on the GPU machine.
2. Create a separate CARLA Python environment on that machine.
3. Install `carla==0.9.16` and client-side helpers into that environment.
4. Export CARLA-derived replay events into `output/carla/`.
5. Run the RMMA harness on the generated CSV.

Current Windows setup from the repository root:

```powershell
python -m venv .venv-carla
.\.venv-carla\Scripts\python.exe -m pip install carla==0.9.16 pygame numpy pyyaml
```

This keeps the paper/RMMA environment portable while avoiding CARLA version conflicts.
