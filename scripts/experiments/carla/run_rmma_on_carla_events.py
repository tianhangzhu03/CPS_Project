"""Run the existing RMMA equations on CARLA-derived event rows."""
from __future__ import annotations

import argparse
import csv
import importlib.util
import sys
from dataclasses import asdict
from pathlib import Path
from statistics import mean
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[3]
RMMA_SCRIPT = PROJECT_ROOT / "scripts" / "experiments" / "rmma_replay_validation.py"
DEFAULT_INPUT = PROJECT_ROOT / "experiments" / "carla_v3" / "data" / "carla_rmma_events.csv"
DEFAULT_RESULTS = PROJECT_ROOT / "experiments" / "carla_v3" / "data" / "carla_rmma_results.csv"
DEFAULT_SUMMARY = PROJECT_ROOT / "experiments" / "carla_v3" / "data" / "carla_rmma_summary.md"


def load_rmma_module() -> Any:
    spec = importlib.util.spec_from_file_location("rmma_replay_validation", RMMA_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {RMMA_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def to_float(row: dict[str, str], key: str) -> float:
    return float(row[key])


def to_int(row: dict[str, str], key: str) -> int:
    return int(round(float(row[key])))


def read_events(path: Path, rmma: Any) -> list[Any]:
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    events = []
    for row in rows:
        events.append(
            rmma.ReplayEvent(
                seed_id=to_int(row, "seed_id"),
                seed=to_int(row, "seed"),
                event_id=row["event_id"],
                scenario_type=row["scenario_type"],
                geometry=row["geometry"],
                injected_channels=row["injected_channels"],
                ground_truth_valid=to_int(row, "ground_truth_valid"),
                delta_t=to_float(row, "delta_t"),
                L50=to_float(row, "L50"),
                Lq95=to_float(row, "Lq95"),
                Lq99=to_float(row, "Lq99"),
                delta_dyn=to_float(row, "delta_dyn"),
                delta_net=to_float(row, "delta_net"),
                delta_sched=to_float(row, "delta_sched"),
                delta_sync=to_float(row, "delta_sync"),
                delta_act=to_float(row, "delta_act"),
                delta_log=to_float(row, "delta_log"),
                tau_sat=to_float(row, "tau_sat"),
                m_c_raw=to_float(row, "m_c_raw"),
                epsilon=to_float(row, "epsilon"),
                E=to_float(row, "E"),
                E_min=to_float(row, "E_min"),
                noise_delta_t=to_float(row, "noise_delta_t"),
                noise_tau_sat=to_float(row, "noise_tau_sat"),
                noise_m_c_raw=to_float(row, "noise_m_c_raw"),
                noise_E=to_float(row, "noise_E"),
            )
        )
    return events


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def scenario_expected(event: Any) -> str:
    return "none" if event.injected_channels == "none" else event.injected_channels


def allocation_shares(result: Any) -> dict[str, float]:
    return {
        "ADS": result.allocation_ADS_developer,
        "HMI": result.allocation_HMI_DMS_owner,
        "Fleet": result.allocation_Fleet_operator,
        "OTA": result.allocation_OTA_cyber_owner,
        "Infra": result.allocation_Infrastructure_provider,
    }


def mean_allocation(results: list[Any]) -> dict[str, float]:
    labels = allocation_shares(results[0]).keys()
    return {label: mean(allocation_shares(result)[label] for result in results) for label in labels}


def format_allocation(shares: dict[str, float]) -> str:
    if sum(shares.values()) <= 0.0:
        return "none"
    return ", ".join(f"{label} {100.0 * share:.0f}%" for label, share in shares.items() if share >= 0.01)


def write_summary(path: Path, events: list[Any], results: list[Any]) -> None:
    pairs = list(zip(events, results))
    scenario_names = list(dict.fromkeys(event.scenario_type for event in events))
    lines = [
        "# CARLA RMMA pilot summary",
        "",
        "This table reports RMMA results on CARLA-derived replay event rows. CARLA is used as a replay-trace generator; this is not a crash-rate validation or a legal responsibility determination.",
        "",
        "| CARLA scenario | Events | Expected failure | Validity rate | Mean M_T | Mean M_S | Mean M_C | Mean M_E | Dominant margin | Top actor mode | Shared actors >=15% | Mean allocation |",
        "|---|---:|---|---:|---:|---:|---:|---:|---|---|---:|---|",
    ]
    for scenario in scenario_names:
        subset = [(event, result) for event, result in pairs if event.scenario_type == scenario]
        expected = scenario_expected(subset[0][0])
        validity_rate = mean(result.V for _, result in subset)
        mean_mt = mean(result.MT for _, result in subset)
        mean_ms = mean(result.MS for _, result in subset)
        mean_mc = mean(result.MC for _, result in subset)
        mean_me = mean(result.ME for _, result in subset)
        dominant_counts: dict[str, int] = {}
        actor_counts: dict[str, int] = {}
        for _, result in subset:
            dominant_counts[result.dominant_channel] = dominant_counts.get(result.dominant_channel, 0) + 1
            actor_counts[result.top_actor] = actor_counts.get(result.top_actor, 0) + 1
        dominant = max(dominant_counts, key=dominant_counts.get)
        top_actor = max(actor_counts, key=actor_counts.get)
        result_subset = [result for _, result in subset]
        shared_actor_count = mean(
            sum(1 for share in allocation_shares(result).values() if share >= 0.15)
            for result in result_subset
        )
        allocation = format_allocation(mean_allocation(result_subset))
        lines.append(
            f"| {scenario} | {len(subset)} | {expected} | {validity_rate:.2f} | {mean_mt:.2f} | {mean_ms:.2f} | {mean_mc:.2f} | {mean_me:.2f} | {dominant} | {top_actor} | {shared_actor_count:.1f} | {allocation} |"
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--results", type=Path, default=DEFAULT_RESULTS)
    parser.add_argument("--summary", type=Path, default=DEFAULT_SUMMARY)
    parser.add_argument("--variant", default="RMMA baseline")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rmma = load_rmma_module()
    events = read_events(args.input, rmma)
    results = [rmma.run_model(event, args.variant) for event in events]
    write_csv(args.results, [asdict(result) for result in results])
    write_summary(args.summary, events, results)
    print(f"Wrote {args.results}")
    print(f"Wrote {args.summary}")


if __name__ == "__main__":
    main()
