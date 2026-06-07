"""Functional replay validation for the RMMA model in Section VI.

This script deliberately runs a synthetic replay suite, not a crash-rate
experiment.  It validates whether the RMMA equations behave as intended under
single-channel failures, mixed failures, measurement noise, ablations, and
multi-seed sampling.

Outputs:
  experiments/synthetic/rmma_replay_events.csv
  experiments/synthetic/rmma_event_results.csv
  experiments/synthetic/rmma_seed_summary.csv
  experiments/synthetic/rmma_variant_summary.csv
  experiments/synthetic/rmma_summary.md

Run from the project root:
  python scripts/experiments/rmma_replay_validation.py
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
import csv
import itertools
import math
import random
from statistics import mean, stdev

import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT_ROOT / "experiments" / "synthetic"
OUT_DIR.mkdir(parents=True, exist_ok=True)

MASTER_SEED = 364464
N_SEEDS = 10
EVENTS_PER_SEED = 100

ACTORS = [
    "ADS developer",
    "HMI/DMS owner",
    "Fleet operator",
    "OTA/cyber owner",
    "Infrastructure provider",
]
CHANNELS = ["time", "awareness", "control", "evidence"]

# Columns correspond to CHANNELS and each column sums to one. These weights are
# intentionally predeclared and reused for every baseline event.
W_BASE = np.array(
    [
        [0.45, 0.10, 0.50, 0.05],  # ADS developer
        [0.05, 0.75, 0.00, 0.15],  # HMI/DMS owner
        [0.20, 0.05, 0.25, 0.25],  # Fleet operator
        [0.15, 0.05, 0.10, 0.25],  # OTA/cyber owner
        [0.15, 0.05, 0.15, 0.30],  # Infrastructure provider
    ],
    dtype=float,
)

EXPECTED_ACTOR_BY_CHANNEL = {
    "time": "ADS developer",
    "awareness": "HMI/DMS owner",
    "control": "ADS developer",
    "evidence": "Infrastructure provider",
}

VARIANTS = [
    "RMMA baseline",
    "median latency",
    "average fusion",
    "no evidence margin",
    "no timing-interface slack",
    "post-hoc weights",
]

S_T = 10.0
S_S = 10.0
S_C = 0.25


@dataclass(frozen=True)
class ReplayEvent:
    seed_id: int
    seed: int
    event_id: str
    scenario_type: str
    geometry: str
    injected_channels: str
    ground_truth_valid: int
    delta_t: float
    L50: float
    Lq95: float
    Lq99: float
    delta_dyn: float
    delta_net: float
    delta_sched: float
    delta_sync: float
    delta_act: float
    delta_log: float
    tau_sat: float
    m_c_raw: float
    epsilon: float
    E: float
    E_min: float
    noise_delta_t: float
    noise_tau_sat: float
    noise_m_c_raw: float
    noise_E: float

    @property
    def delta_M(self) -> float:
        return (
            self.delta_dyn
            + self.delta_net
            + self.delta_sched
            + self.delta_sync
            + self.delta_act
            + self.delta_log
        )

    @property
    def delta_M_no_interface(self) -> float:
        return self.delta_dyn + self.delta_act


@dataclass
class ModelResult:
    seed_id: int
    event_id: str
    variant: str
    V: int
    MT: float
    MS: float
    MC: float
    ME: float
    negative_margin_count: int
    dominant_channel: str
    top_actor: str
    allocation_ADS_developer: float
    allocation_HMI_DMS_owner: float
    allocation_Fleet_operator: float
    allocation_OTA_cyber_owner: float
    allocation_Infrastructure_provider: float


def _bounded_normal(rng: random.Random, mu: float, sigma: float, lo: float, hi: float) -> float:
    for _ in range(100):
        x = rng.gauss(mu, sigma)
        if lo <= x <= hi:
            return x
    return min(max(mu, lo), hi)


def _base_event_values(rng: random.Random) -> dict[str, float]:
    l50 = rng.uniform(4.0, 6.3)
    lq95 = l50 + rng.uniform(1.9, 3.4)
    lq99 = lq95 + rng.uniform(0.5, 1.4)
    delta_dyn = rng.uniform(0.45, 0.90)
    delta_net = rng.uniform(0.05, 0.22)
    delta_sched = rng.uniform(0.05, 0.18)
    delta_sync = rng.uniform(0.02, 0.08)
    delta_act = rng.uniform(0.20, 0.45)
    delta_log = rng.uniform(0.05, 0.20)
    epsilon = rng.uniform(0.04, 0.08)
    e_min = rng.uniform(0.86, 0.92)
    delta_m = delta_dyn + delta_net + delta_sched + delta_sync + delta_act + delta_log
    return {
        "L50": l50,
        "Lq95": lq95,
        "Lq99": lq99,
        "delta_dyn": delta_dyn,
        "delta_net": delta_net,
        "delta_sched": delta_sched,
        "delta_sync": delta_sync,
        "delta_act": delta_act,
        "delta_log": delta_log,
        "epsilon": epsilon,
        "E_min": e_min,
        "delta_t": lq95 + delta_m + rng.uniform(1.0, 4.0),
        "tau_sat": max(0.5, l50 - rng.uniform(0.25, 1.10)),
        "m_c_raw": epsilon + rng.uniform(0.08, 0.28),
        "E": min(1.0, e_min + rng.uniform(0.04, 0.10)),
    }


def _apply_channel_failure(rng: random.Random, vals: dict[str, float], channel: str) -> None:
    delta_m = (
        vals["delta_dyn"]
        + vals["delta_net"]
        + vals["delta_sched"]
        + vals["delta_sync"]
        + vals["delta_act"]
        + vals["delta_log"]
    )
    if channel == "time":
        vals["delta_t"] = vals["Lq95"] + delta_m - rng.uniform(0.05, 0.65)
    elif channel == "awareness":
        vals["tau_sat"] = vals["Lq95"] + rng.uniform(0.35, 2.40)
    elif channel == "control":
        vals["m_c_raw"] = vals["epsilon"] - rng.uniform(0.03, 0.18)
    elif channel == "evidence":
        vals["E"] = vals["E_min"] - rng.uniform(0.03, 0.18)
    else:
        raise ValueError(f"Unknown channel: {channel}")


def _apply_measurement_noise(rng: random.Random, vals: dict[str, float]) -> dict[str, float]:
    noise_delta_t = _bounded_normal(rng, 0.0, 0.12, -0.30, 0.30)
    noise_tau_sat = _bounded_normal(rng, 0.0, 0.16, -0.40, 0.40)
    noise_m_c_raw = _bounded_normal(rng, 0.0, 0.012, -0.035, 0.035)
    noise_E = _bounded_normal(rng, 0.0, 0.012, -0.035, 0.035)
    vals["delta_t"] += noise_delta_t
    vals["tau_sat"] += noise_tau_sat
    vals["m_c_raw"] += noise_m_c_raw
    vals["E"] = min(1.0, max(0.0, vals["E"] + noise_E))
    return {
        "noise_delta_t": noise_delta_t,
        "noise_tau_sat": noise_tau_sat,
        "noise_m_c_raw": noise_m_c_raw,
        "noise_E": noise_E,
    }


def generate_events_for_seed(seed_id: int, seed: int) -> list[ReplayEvent]:
    rng = random.Random(seed)
    scenario_plan = [
        ("valid_handoff", "straight motorway", [], 20),
        ("late_trigger", "short ODD-exit horizon", ["time"], 10),
        ("sat_failure", "dense traffic with opaque rationale", ["awareness"], 10),
        ("cf_failure", "tunnel mouth / gore / construction", ["control"], 10),
        ("evidence_failure", "network partition after TOR", ["evidence"], 10),
        ("time_sat_failure", "late TOR with incomplete HMI delivery", ["time", "awareness"], 10),
        ("control_evidence_failure", "gore approach with missing planner log", ["control", "evidence"], 10),
        ("time_control_evidence_failure", "tunnel-entry degraded ODD", ["time", "control", "evidence"], 10),
        ("awareness_evidence_failure", "opaque HMI with DMS log gap", ["awareness", "evidence"], 10),
    ]
    if sum(count for *_rest, count in scenario_plan) != EVENTS_PER_SEED:
        raise RuntimeError("Scenario plan must generate exactly EVENTS_PER_SEED events.")

    events: list[ReplayEvent] = []
    for scenario_type, geometry, channels, count in scenario_plan:
        for idx in range(count):
            vals = _base_event_values(rng)
            local_geometry = geometry
            for channel in channels:
                _apply_channel_failure(rng, vals, channel)
                if channel == "control":
                    local_geometry = rng.choice(["tunnel mouth", "highway gore", "construction lane shift"])
            noise = _apply_measurement_noise(rng, vals)
            events.append(
                ReplayEvent(
                    seed_id=seed_id,
                    seed=seed,
                    event_id=f"s{seed_id:02d}_{scenario_type}_{idx:02d}",
                    scenario_type=scenario_type,
                    geometry=local_geometry,
                    injected_channels="+".join(channels) if channels else "none",
                    ground_truth_valid=1 if not channels else 0,
                    delta_t=vals["delta_t"],
                    L50=vals["L50"],
                    Lq95=vals["Lq95"],
                    Lq99=vals["Lq99"],
                    delta_dyn=vals["delta_dyn"],
                    delta_net=vals["delta_net"],
                    delta_sched=vals["delta_sched"],
                    delta_sync=vals["delta_sync"],
                    delta_act=vals["delta_act"],
                    delta_log=vals["delta_log"],
                    tau_sat=vals["tau_sat"],
                    m_c_raw=vals["m_c_raw"],
                    epsilon=vals["epsilon"],
                    E=vals["E"],
                    E_min=vals["E_min"],
                    noise_delta_t=noise["noise_delta_t"],
                    noise_tau_sat=noise["noise_tau_sat"],
                    noise_m_c_raw=noise["noise_m_c_raw"],
                    noise_E=noise["noise_E"],
                )
            )
    return events


def generate_all_events() -> list[ReplayEvent]:
    events: list[ReplayEvent] = []
    for seed_id in range(N_SEEDS):
        seed = MASTER_SEED + 997 * seed_id
        events.extend(generate_events_for_seed(seed_id, seed))
    return events


def latency_quantile(event: ReplayEvent, q: float, variant: str) -> float:
    if variant == "median latency":
        return event.L50
    if q <= 0.95:
        return event.Lq95
    if q >= 0.99:
        return event.Lq99
    alpha = (q - 0.95) / 0.04
    return event.Lq95 + alpha * (event.Lq99 - event.Lq95)


def posthoc_weight_matrix(event_id: str) -> np.ndarray:
    local_seed = MASTER_SEED + sum((i + 1) * ord(ch) for i, ch in enumerate(event_id))
    rng = np.random.default_rng(local_seed)
    cols = [rng.dirichlet(np.ones(len(ACTORS))) for _ in CHANNELS]
    return np.column_stack(cols)


def run_model(
    event: ReplayEvent,
    variant: str,
    *,
    q: float = 0.95,
    e_min_override: float | None = None,
    epsilon_override: float | None = None,
    delta_m_scale: float = 1.0,
) -> ModelResult:
    lq = latency_quantile(event, q, variant)
    if variant == "no timing-interface slack":
        delta_m = event.delta_M_no_interface * delta_m_scale
    else:
        delta_m = event.delta_M * delta_m_scale
    e_min = event.E_min if e_min_override is None else e_min_override
    epsilon = event.epsilon if epsilon_override is None else epsilon_override

    mt = event.delta_t - (lq + delta_m)
    ms = lq - event.tau_sat
    mc = event.m_c_raw - epsilon
    me = event.E - e_min

    margins = np.array([mt / S_T, ms / S_S, mc / S_C, me], dtype=float)
    if variant == "no evidence margin":
        validity_margins = margins[:3]
        phi = np.array([max(-margins[0], 0.0), max(-margins[1], 0.0), max(-margins[2], 0.0), 0.0])
    else:
        validity_margins = margins
        phi = np.maximum(-margins, 0.0)

    if variant == "average fusion":
        v = int(float(np.mean(validity_margins)) >= 0.0)
    else:
        v = int(float(np.min(validity_margins)) >= 0.0)

    negative_margin_count = int(np.sum(phi > 0.0))
    if float(np.sum(phi)) > 0.0 and v == 0:
        dominant_idx = int(np.argmax(phi))
        dominant_channel = CHANNELS[dominant_idx]
        w = posthoc_weight_matrix(event.event_id) if variant == "post-hoc weights" else W_BASE
        allocation = w @ phi
        allocation = allocation / float(np.sum(allocation))
        top_actor = ACTORS[int(np.argmax(allocation))]
    else:
        dominant_channel = "none"
        top_actor = "none"
        allocation = np.zeros(len(ACTORS))

    return ModelResult(
        seed_id=event.seed_id,
        event_id=event.event_id,
        variant=variant,
        V=v,
        MT=mt,
        MS=ms,
        MC=mc,
        ME=me,
        negative_margin_count=negative_margin_count,
        dominant_channel=dominant_channel,
        top_actor=top_actor,
        allocation_ADS_developer=float(allocation[0]),
        allocation_HMI_DMS_owner=float(allocation[1]),
        allocation_Fleet_operator=float(allocation[2]),
        allocation_OTA_cyber_owner=float(allocation[3]),
        allocation_Infrastructure_provider=float(allocation[4]),
    )


def injected_channel_set(event: ReplayEvent) -> set[str]:
    if event.injected_channels == "none":
        return set()
    return set(event.injected_channels.split("+"))


def expected_actor_set(event: ReplayEvent) -> set[str]:
    return {EXPECTED_ACTOR_BY_CHANNEL[channel] for channel in injected_channel_set(event)}


def allocation_map(result: ModelResult) -> dict[str, float]:
    return {
        "ADS developer": result.allocation_ADS_developer,
        "HMI/DMS owner": result.allocation_HMI_DMS_owner,
        "Fleet operator": result.allocation_Fleet_operator,
        "OTA/cyber owner": result.allocation_OTA_cyber_owner,
        "Infrastructure provider": result.allocation_Infrastructure_provider,
    }


def is_shared_allocation(event: ReplayEvent, result: ModelResult, threshold: float = 0.15) -> bool:
    expected = expected_actor_set(event)
    if len(expected) < 2 or result.V != 0:
        return False
    shares = allocation_map(result)
    return sum(1 for actor in expected if shares[actor] >= threshold) >= 2


def evaluate_variant(events: list[ReplayEvent], variant: str) -> dict[str, float | str]:
    results = [run_model(event, variant) for event in events]
    pairs = list(zip(events, results))
    invalid_pairs = [(event, result) for event, result in pairs if event.ground_truth_valid == 0]
    valid_pairs = [(event, result) for event, result in pairs if event.ground_truth_valid == 1]
    mixed_pairs = [(event, result) for event, result in invalid_pairs if len(injected_channel_set(event)) >= 2]

    false_valid_rate = mean(1.0 if result.V == 1 else 0.0 for _, result in invalid_pairs)
    false_invalid_rate = mean(1.0 if result.V == 0 else 0.0 for _, result in valid_pairs)
    validity_accuracy = mean(1.0 if result.V == event.ground_truth_valid else 0.0 for event, result in pairs)

    channel_recall = mean(
        1.0 if (result.V == 0 and result.dominant_channel in injected_channel_set(event)) else 0.0
        for event, result in invalid_pairs
    )
    top_actor_accuracy = mean(
        1.0 if (result.V == 0 and result.top_actor in expected_actor_set(event)) else 0.0
        for event, result in invalid_pairs
    )
    mixed_shared_rate = (
        mean(1.0 if is_shared_allocation(event, result) else 0.0 for event, result in mixed_pairs)
        if mixed_pairs
        else math.nan
    )

    q_grid = [0.95, 0.97, 0.99]
    e_grid = [0.85, 0.90, 0.95]
    eps_grid = [0.02, 0.05, 0.10]
    dm_grid = [0.80, 1.00, 1.20]
    stable_events = []
    validity_flip_events = []
    for event, nominal in pairs:
        top_actors = []
        validity_values = []
        for q, e_min, eps, dm_scale in itertools.product(q_grid, e_grid, eps_grid, dm_grid):
            swept = run_model(
                event,
                variant,
                q=q,
                e_min_override=e_min,
                epsilon_override=eps,
                delta_m_scale=dm_scale,
            )
            validity_values.append(swept.V)
            if swept.V == 0:
                top_actors.append(swept.top_actor)
        if event.ground_truth_valid == 0 and nominal.V == 0:
            stable_events.append(1.0 if top_actors and all(actor == nominal.top_actor for actor in top_actors) else 0.0)
        validity_flip_events.append(1.0 if any(v != nominal.V for v in validity_values) else 0.0)

    return {
        "variant": variant,
        "events": float(len(events)),
        "false_valid_rate_invalid": false_valid_rate,
        "false_invalid_rate_valid": false_invalid_rate,
        "validity_accuracy": validity_accuracy,
        "injected_channel_recall": channel_recall,
        "top_actor_accuracy": top_actor_accuracy,
        "mixed_shared_allocation_rate": mixed_shared_rate,
        "stable_top_actor_rate": mean(stable_events) if stable_events else math.nan,
        "validity_flip_under_sweep": mean(validity_flip_events),
    }


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def pct(x: float) -> str:
    return f"{100.0 * x:.1f}%"


def pct_pm(mean_value: float, std_value: float) -> str:
    return f"{100.0 * mean_value:.1f} +/- {100.0 * std_value:.1f}%"


def aggregate_seed_rows(seed_rows: list[dict[str, float | str]]) -> list[dict[str, float | str]]:
    variants = list(dict.fromkeys(str(row["variant"]) for row in seed_rows))
    metrics = [
        "false_valid_rate_invalid",
        "false_invalid_rate_valid",
        "validity_accuracy",
        "injected_channel_recall",
        "top_actor_accuracy",
        "mixed_shared_allocation_rate",
        "stable_top_actor_rate",
        "validity_flip_under_sweep",
    ]
    aggregate_rows: list[dict[str, float | str]] = []
    for variant in variants:
        rows = [row for row in seed_rows if row["variant"] == variant]
        out: dict[str, float | str] = {"variant": variant, "seeds": float(len(rows)), "events_per_seed": float(EVENTS_PER_SEED)}
        for metric in metrics:
            vals = [float(row[metric]) for row in rows]
            out[f"{metric}_mean"] = mean(vals)
            out[f"{metric}_std"] = stdev(vals) if len(vals) > 1 else 0.0
        aggregate_rows.append(out)
    return aggregate_rows


def write_summary_md(aggregate_rows: list[dict[str, float | str]]) -> None:
    lines = [
        "# RMMA replay validation summary",
        "",
        f"Master seed: `{MASTER_SEED}`",
        f"Seeds: `{N_SEEDS}`",
        f"Events per seed: `{EVENTS_PER_SEED}`",
        "",
        "The suite contains 1,000 synthetic replay events across 10 seeds. Each seed contains 20 valid handoffs, 40 single-channel failures, and 40 mixed-failure cases. Small measurement noise is added to Delta t, tau_SAT, M_C reconstruction, and E before RMMA is evaluated. These are functional test cells, not empirical crash-rate samples.",
        "",
        "| Variant | False-valid rate | Channel recall | Top-actor accuracy | Mixed shared allocation | Stable top actor | Validity flip under sweep |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in aggregate_rows:
        lines.append(
            "| {variant} | {false_valid} | {channel_recall} | {top_actor} | {mixed_shared} | {stable} | {flip} |".format(
                variant=row["variant"],
                false_valid=pct_pm(float(row["false_valid_rate_invalid_mean"]), float(row["false_valid_rate_invalid_std"])),
                channel_recall=pct_pm(float(row["injected_channel_recall_mean"]), float(row["injected_channel_recall_std"])),
                top_actor=pct_pm(float(row["top_actor_accuracy_mean"]), float(row["top_actor_accuracy_std"])),
                mixed_shared=pct_pm(float(row["mixed_shared_allocation_rate_mean"]), float(row["mixed_shared_allocation_rate_std"])),
                stable=pct_pm(float(row["stable_top_actor_rate_mean"]), float(row["stable_top_actor_rate_std"])),
                flip=pct_pm(float(row["validity_flip_under_sweep_mean"]), float(row["validity_flip_under_sweep_std"])),
            )
        )
    (OUT_DIR / "rmma_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    if not np.allclose(W_BASE.sum(axis=0), np.ones(len(CHANNELS))):
        raise RuntimeError("Each actor-channel weight column must sum to 1.")

    events = generate_all_events()
    event_rows = []
    for event in events:
        row = asdict(event)
        row["delta_M"] = event.delta_M
        row["delta_M_no_interface"] = event.delta_M_no_interface
        event_rows.append(row)
    write_csv(OUT_DIR / "rmma_replay_events.csv", event_rows)

    result_rows = []
    for variant in VARIANTS:
        for event in events:
            result_rows.append(asdict(run_model(event, variant)))
    write_csv(OUT_DIR / "rmma_event_results.csv", result_rows)

    seed_summary_rows = []
    for seed_id in range(N_SEEDS):
        seed_events = [event for event in events if event.seed_id == seed_id]
        for variant in VARIANTS:
            row = evaluate_variant(seed_events, variant)
            row["seed_id"] = float(seed_id)
            row["seed"] = float(MASTER_SEED + 997 * seed_id)
            seed_summary_rows.append(row)
    write_csv(OUT_DIR / "rmma_seed_summary.csv", seed_summary_rows)

    aggregate_rows = aggregate_seed_rows(seed_summary_rows)
    write_csv(OUT_DIR / "rmma_variant_summary.csv", aggregate_rows)
    write_summary_md(aggregate_rows)

    print(f"Wrote {OUT_DIR / 'rmma_replay_events.csv'}")
    print(f"Wrote {OUT_DIR / 'rmma_event_results.csv'}")
    print(f"Wrote {OUT_DIR / 'rmma_seed_summary.csv'}")
    print(f"Wrote {OUT_DIR / 'rmma_variant_summary.csv'}")
    print(f"Wrote {OUT_DIR / 'rmma_summary.md'}")
    print()
    for row in aggregate_rows:
        print(
            f"{row['variant']}: false-valid="
            f"{pct_pm(float(row['false_valid_rate_invalid_mean']), float(row['false_valid_rate_invalid_std']))}, "
            f"channel recall="
            f"{pct_pm(float(row['injected_channel_recall_mean']), float(row['injected_channel_recall_std']))}, "
            f"shared allocation="
            f"{pct_pm(float(row['mixed_shared_allocation_rate_mean']), float(row['mixed_shared_allocation_rate_std']))}"
        )


if __name__ == "__main__":
    main()
