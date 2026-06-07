<!--
file: 07_experimental_validation.md
section: §VI Experimental Validation
status: DRAFT v3 — parameter calibration and scale limits stated
target: ≈ 850 words / 1.0 IEEE pages + Tab. III + Fig. 4
last_revised: 2026-06-06
references_used: R05, R56
figures: Fig. 4 (synthetic/CARLA validation summary)
-->

## VI. Experimental Validation

The experiments test whether RMMA can recover its four margins from event records and preserve the intended gate and allocation behavior under noise, mixed failures, and parameter changes. A controlled synthetic suite isolates model components; CARLA V3 then replaces hand-filled rows with simulator-derived hazard, interface, control, and logging traces. This validates the replay computation and its CPS observables, while crash-frequency and final legal-liability claims remain outside the experiment.

### VI.A. Synthetic Functional Replay

The synthetic replay suite contains 1,000 events: 10 seeds, 100 events per seed, with valid, single-failure, and mixed-failure cases. Each event is perturbed by measurement noise on $\Delta t$, the awareness-completion delay $d_{\mathrm{SAT}}$, the reconstructed control improvement, and $E$ to approximate timestamp error, HMI/DMS uncertainty, planner-rollout error, and log-completeness uncertainty. The exported `tau_sat` field stores $d_{\mathrm{SAT}}=\tau_{\mathrm{SAT}}-t_0$, not an absolute simulator clock value. The generator samples $L_{0.95}$, $\delta_M$, $\epsilon\in[.04,.08]$, and $E_{\min}\in[.86,.92]$ per event. The baseline uses $q=.95$, the conjunctive gate in (8), the evidence margin, predeclared $W$, and fixed reference scales $(s_T,s_S,s_C,s_E)=(10\ \mathrm{s},10\ \mathrm{s},.25,1)$.

**Tab. III — Synthetic replay ablation over 1,000 noisy events.** Values are mean +/- standard deviation across 10 seeds; key baseline outcomes are bold.

| Variant | False-valid invalid transfers | Failed-channel recall | Top-actor accuracy | Mixed shared allocation |
|---|---:|---:|---:|---:|
| **RMMA baseline** | **0.8 +/- 0.9%** | **99.2 +/- 0.9%** | **98.6 +/- 1.5%** | **82.0 +/- 7.3%** |
| Median-latency gate | 12.4 +/- 0.4% | 87.5 +/- 0.0% | 86.8 +/- 1.1% | 50.0 +/- 0.0% |
| Average-fusion gate | 83.1 +/- 2.6% | 16.9 +/- 2.6% | 16.9 +/- 2.6% | 29.8 +/- 4.6% |
| No evidence margin | 13.2 +/- 0.9% | 86.8 +/- 0.9% | 86.8 +/- 0.9% | 62.3 +/- 4.8% |
| No timing-interface slack | 7.6 +/- 1.9% | 92.4 +/- 1.9% | 91.6 +/- 2.5% | 68.0 +/- 5.2% |
| Post-hoc actor weights | 0.8 +/- 0.9% | 99.2 +/- 0.9% | 27.6 +/- 4.9% | 28.2 +/- 5.7% |

The ablations support the structure of the model rather than its deployment frequency. Replacing $L_{0.95}$ with median latency admits invalid transfers hidden by right-tail takeover time. Average fusion is much worse because positive values in unrelated channels cancel one failed requirement. Removing $M_E$ validates transfers that cannot be reconstructed. Removing timing-interface slack omits network, scheduling, synchronization, actuation, and record-commit effects represented in the synthetic timing path. Post-hoc weights preserve the gate result but sharply reduce actor-allocation accuracy, supporting the requirement to declare $W$ before an incident.

The parameter sweep uses $q\in\{.95,.97,.99\}$, $E_{\min}\in\{.85,.90,.95\}$, $\epsilon\in\{.02,.05,.10\}$, and $\delta_M$ multipliers $\{.8,1.0,1.2\}$. Validity changes for events close to a zero boundary, which is expected; these cases should be reported as parameter-sensitive rather than assigned a false point estimate. The present sweep does not vary the normalization scales $s_j$. Because the scales do not alter Eq. (8), this omission does not affect transfer validity, but it limits claims about the exact allocation percentages in Eq. (10).

### VI.B. CARLA V3 Trace Instantiation

The CARLA V3 experiment uses CARLA 0.9.16 on Town04 as a replay-trace generator [R56]. It runs waypoint-based kinematic scenarios, records trace horizons and log-channel statistics, converts them into RMMA event rows, and then applies the same equations used in the synthetic replay. The V3 package contains 8 scenario families with 10 seeds each, producing 80 event rows and 25,680 raw time-series rows. The scenario families include valid handoff, late trigger, obstacle late trigger, control-feasibility failure, evidence failure, and three mixed failures. Across the 80 traces, 52 hazard sources are obstacle-horizon events and 28 are ODD-exit events. The CARLA configuration uses $L_{0.95}=8.0$ s, $\epsilon=.06$, $E_{\min}=.90$, and a measured interface buffer assembled from dynamics, network, scheduling, synchronization, actuation, and logging fields. These values are transparent pilot settings, not fitted production thresholds.

Physical collision flags remain zero by design. RMMA evaluates whether a responsibility transfer was dischargeable before the point of no return, not the later collision impulse. The required artifacts are therefore hazard horizon, TOR timing, HMI/DMS readiness, relative MRM and human-action rollout costs, and channel-write continuity. Vehicle-damage dynamics would test a different claim.

The CARLA traces provide an engineering check that the model is not merely reverse-engineered from symbolic labels. The valid handoff family is accepted only when all four margins remain nonnegative. Every invalid family is rejected, and the failed margins match the injected channel types. The mixed cases also expose why RMMA should report an allocation vector, not only a dominant label: the late-trigger-plus-control case has both time and control failures, while the time-awareness-evidence case spreads responsibility across timing, interface, and evidence channels. RMMA can therefore be instantiated from simulator trace artifacts and remains sensitive to the CPS channel that fails; the experiment does not establish real-world crash risk, closed-loop ADS safety, or legal liability.

Every event row is generated from the same source tuple: trace horizon, HMI/DMS state machine, planner rollout, and log-channel statistics. Scenario labels do not set the result. The raw magnitudes also remain in their native units. Timing failures occur when the available horizon falls below $L_{0.95}+\delta_M$; awareness failures occur when measured readiness delay exceeds $L_{0.95}$; evidence failures cluster near $M_E=-.9$ when a critical record is nearly absent; and control failures occur when no human-reachable rollout improves on the MRM by $\epsilon$. Normalization is applied only afterward to compare failed-channel severity for allocation. A full incident report should retain the raw values, scales, and resulting allocation interval.

<figure style="text-align:center; margin:1.5em 0 1em;">
<img src="../../figures/paper/fig05_validation.png" alt="CARLA V3 normalized signed RMMA margins and trace coverage" style="max-width:58%; height:auto;"/>
</figure>

*Fig. 4. CARLA V3 trace instantiation. Panel A shows normalized gate margins $z_j=M_j/s_j$ by scenario family; negative cells fail the corresponding gate, and values beyond the displayed range are marked at $\pm3$. Panel B reports the designed trace composition across 80 events, not an empirical event-frequency estimate.*

<figure style="text-align:center; margin:1.5em 0 1em;">
<img src="../../figures/paper/fig06_carla_snapshots.png" alt="CARLA V3 simulator screenshots comparing valid handoff and obstacle-driven late takeover request scenes" style="max-width:58%; height:auto;"/>
</figure>

*Fig. 5. CARLA V3 simulator scenes used in trace instantiation. The scenes provide replay context for proximity-horizon events, not collision evidence.*

<!-- end of §VI -->
