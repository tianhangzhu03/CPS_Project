# Project Overview

## Research Question

When can an automated-driving system reasonably transfer fallback
responsibility to a human, and how should a failed transfer be reconstructed
across the vehicle-side organization?

## Technical Structure

The paper uses one continuous model:

1. TTT, SAT, and CF determine whether the handoff is operationally valid.
2. RMMA expresses timing, awareness, control, and evidence as signed margins.
3. A minimum gate rejects a transfer when any required margin is negative.
4. A predeclared actor-channel matrix maps failed channels to a technical
   allocation prior for post-incident analysis.

For L3, the model tests whether a fallback-ready-user duty was dischargeable.
For L4, it supports internal allocation among ADS, fleet, remote-operation,
map/OTA, infrastructure, and logging actors without reviving a passenger
fallback duty.

## Validation

### Synthetic Replay

- 1,000 noisy events across 10 seeds.
- Single-channel and mixed-channel failures.
- Ablations for average fusion, median timing, evidence removal,
  timing-interface removal, and post-hoc actor weights.
- Final results: `experiments/synthetic/rmma_summary.md`.

### CARLA V3

- CARLA 0.9.16 waypoint-based replay.
- Eight scenario families, ten seeds, 80 event rows.
- 25,680 retained time-series rows.
- Obstacle and ODD-exit hazard horizons.
- Final report: `experiments/carla_v3/CARLA_EXP_V3_REPORT.pdf`.

The experiments validate model logic and trace reconstruction. They do not
estimate crash rates, prove closed-loop ADS safety, or determine final legal
liability.

## Final Deliverables

- `documents/paper/paper.pdf`
- `presentation/CPS_pre.pptx`
- `experiments/carla_v3/`
- `figures/paper/`
- `figures/carla_v3/`

V1 and V2 remain only as compressed data archives under
`experiments/archive/`.

