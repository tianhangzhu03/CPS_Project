<!--
file: 06_responsibility.md
section: §VI Responsibility Allocation
status: DRAFT v5 — RMMA clarified as audit-layer extension; micro-case and fail-safe logging added
target: ≈ 1100 words / 1.2–1.4 IEEE pages
last_revised: 2026-05-27
references_used: R06, R09, R10, R11, R12, R13, R37, R38
-->

## VI. Responsibility Allocation

Responsibility allocation should be computed from the same operational quantities that make a handoff valid. The TTT/SAT/CF gate in §II supplies the inputs; the allocation problem asks how far each condition was from satisfaction and which system actor controlled the failed channel. The resulting contribution is a **robust minimum-margin attribution (RMMA)** model. RMMA is the audit-layer extension of the §II gate: not a court damages formula, but a safety-case evidence structure and post-incident diagnostic prior that can inform responsibility design.

The model has two outputs. The first is a binary transfer-validity result: did the handoff satisfy time, awareness, control, and evidence requirements under the conservative quantile used in §II? The second is an allocation vector over system-side actors when transfer is invalid. A human may still be responsible for post-transfer conduct after a valid handoff, but a failed margin prevents the human from serving as a residual emergency actuator.

### VI.A. Capability-Margin State

Let $q$ be the takeover-latency quantile selected in §II, and let $E \in [0,1]$ denote reconstruction completeness. The buffer $\delta_M$ carries the platform timing-interface terms introduced in §II, so network delay, scheduling jitter, clock drift, actuation latency, and log-commit delay enter RMMA through $M_T$ rather than through a separate legal rule. $E$ is not an average quality score: it is the minimum completeness over critical evidence channels $\mathcal{K}$, so a missing DSSAD, HMI, DMS, planner, OTA, or remote-operation record cannot be hidden by strong evidence elsewhere. With $e_k \in [0,1]$ for channel $k$,

$$
\begin{aligned}
M_T &= \Delta t - \bigl(L_q(D,S)+\delta_M\bigr),\\
M_S &= t_0 + L_q(D,S) - \tau_{\mathrm{SAT}},\\
M_C &= \max_{u\in\mathcal{U}_H(t_0)}\bigl[J(u_M)-J(u)\bigr]-\epsilon,\\
M_E &= E-E_{\min},\qquad E=\min_{k\in\mathcal{K}} e_k .
\end{aligned}
\tag{7}
$$

$M_T$, $M_S$, and $M_C$ are the signed time, awareness, and control margins induced by §II. $M_E$ adds an evidence margin: even a physically valid transfer cannot be asserted if the party controlling the relevant logs cannot reconstruct it. RMMA assumes fail-safe logging: critical records are locally buffered, tamper-evident, and stamped against a monotonic clock before cloud upload. If DSSAD, HMI, DMS, planner, OTA, or remote-operation data are missing because of crash damage, network partition, failed upload, or Byzantine storage behavior, the affected channel is set to $e_k=0$ unless an independent redundant record verifies it. The negative $M_E$ is then attributed through $W$ to the actor controlling that communication or storage channel, not to the human occupant by default. For cross-channel comparison, each physical margin can be normalized by a scenario-scale denominator $s_j$ to obtain $\tilde{M}_j=M_j/s_j$; the sign determines validity, while magnitude determines failure severity.

Transfer validity is then a robust minimum test:

$$
V(t_0)=\mathbf{1}\left[\min\{\tilde{M}_T,\tilde{M}_S,\tilde{M}_C,M_E\}\geq 0\right].
\tag{8}
$$

The minimum operator is deliberate. A long lead time cannot compensate for absent situational awareness; complete HMI logs cannot compensate for an empty maneuver set. RMMA's novelty is the composition of four choices that are usually treated separately: signed safety margins, non-compensatory validity, evidence completeness as a first-class margin, and predeclared actor-channel weights.

**Tab. II — Capability-margin variables for responsibility allocation.** The table reports measurable variables rather than legal labels; the accountable locus is the actor that controlled the failed channel before the trigger.

| Model term | Quantitative test | Robustness role | Observable evidence | Controlled locus |
|---|---|---|---|---|
| Time margin $M_T$ | $M_T \ge 0$ | Uses conservative $L_q$ and platform timing-interface slack rather than mean reaction time | TOR timestamp, TTC, ODD-exit time, planner horizon, driver-state estimate, network/scheduler timestamps, clock-sync record | Perception, prediction, planning, ODD policy, timing architecture |
| Awareness margin $M_S$ | $M_S \ge 0$ | Requires confirmed delivery, not display-only warning | HMI sequence, gaze, acknowledgement, object/rationale/confidence delivery | HMI, driver monitoring, ADS explanation layer |
| Control margin $M_C$ | $M_C \ge 0$ | Tests feasible action set against MRM, not symbolic authority | MRM trace, candidate trajectories, RSS envelope [R38], actuation limits, road geometry | Fallback planner, ASDE, fleet safety policy |
| Evidence margin $M_E$ | $E \ge E_{\min}$ | Uses minimum channel completeness; missing critical logs fail the claim | DSSAD, EDR, HMI, DMS, planner-intent, OTA, remote-operation records | Party controlling the missing or degraded evidence |
| Attribution vector $A$ | $A_a \propto W_a\Phi$ | Weights must be predeclared in the safety case | Stack ownership map, update history, remote-operation logs, infrastructure dependency | ADS developer, ASDE, fleet operator, OTA/cyber owner, infrastructure provider |

### VI.B. Allocation Function

When $V(t_0)=0$, the severity of each failed channel is

$$
\Phi=\left([-\tilde{M}_T]_+,[-\tilde{M}_S]_+,[-\tilde{M}_C]_+,[-M_E]_+\right),
\tag{9}
$$

where $[x]_+=\max(x,0)$. Let $W_{a,j}\in[0,1]$ be the predeclared control weight linking actor $a$ to channel $j$, with $\sum_a W_{a,j}=1$. The system-side allocation score is

$$
A_a=\frac{\sum_j W_{a,j}\Phi_j}{\sum_b\sum_j W_{b,j}\Phi_j}.
\tag{10}
$$

Equation (10) makes three commitments. First, failure severity matters: a 12-second awareness deficit should not be treated like a 200-ms logging ambiguity. Second, allocation follows control authority, not proximity to the crash scene. A planner-layer failure, OTA regression, missing remote-operation log, or infrastructure dependency should map to the actor that controlled that channel in §IV. Third, $W$ must be fixed in the safety case before deployment, consistent with UL 4600's claim–argument–evidence structure [R06]. Otherwise the model would simply formalize post-incident blame shifting.

Robustness is reported as an interval rather than a single point estimate. Regulators or courts can evaluate $A_a(q,E_{\min},\epsilon)$ over a conservative range, for example $q\in[0.95,0.99]$ and deployment-specific values of $\epsilon$ and $E_{\min}$. If the ranking of responsible system-side actors changes across the interval, the technically honest result is shared system-side responsibility. If all margins are nonnegative, human post-transfer conduct may be evaluated from response latency, control input, and deviation from the safe trajectory, but that inquiry begins only after $V(t_0)=1$.

### VI.C. Tunnel-Entry Micro-Case

To instantiate RMMA, consider a passenger AV approaching a tunnel entrance in heavy rain. The ADS triggers a degraded-ODD handoff at $t_0$ because camera confidence and map alignment fall below threshold just as the shoulder disappears at the portal. A plausible replay shows $\Delta t=5.5$ s to the last useful intervention point, $L_q(D,S)=7.5$ s for the observed driver state and weather class, and $\delta_M=1.0$ s including timing-interface slack; hence $M_T=5.5-(7.5+1.0)=-3.0$ s. The HMI checklist completes at $t_0+6.8$ s, so $M_S=0.7$ s, and the DSSAD/EDR/HMI logs are complete enough to keep $M_E>0$. But the feasible human maneuver set contains no action that improves on the system's in-lane MRM once the shoulder is gone, so $M_C<0$. Equation (8) rejects the transfer because the minimum margin is negative. Equation (10) then starts allocation on the perception/ODD-policy and fallback-planner channels, not on the driver. If the same replay also lacked a planner-intent or DMS record, $M_E$ would add a communication/storage contribution rather than converting the event into presumed human fault.

### VI.D. Replay Validation and Ablation

RMMA can be validated through counterfactual replay rather than new human-subject testing. A replay harness takes a logged event, reconstructs $(M_T,M_S,M_C,M_E)$, computes $V(t_0)$ and $A$, then compares the result with four canonical replay cells: valid handoff $(+,+,+,+)$, late trigger $(-,+,+,+)$, infeasible maneuver $(+,+,-,+)$, and missing evidence $(+,+,+,-)$. A well-formed model returns $V=[1,0,0,0]$ on this suite and assigns the dominant failed channel to the actor that controlled it in the predeclared stack map.

The ablations test whether each RMMA design choice is doing work. A mean-latency ablation replaces $L_q$ with $L_{0.50}$ and should reveal unsafe transfers hidden by right-tail takeover latency. An average-fusion ablation replaces the minimum in (8) with a weighted average and should fail when one negative margin is masked by positive margins elsewhere. A no-evidence ablation removes $M_E$ and should validate transfers that cannot be audited. A post-hoc-weight ablation estimates $W$ after the incident and should expose sensitivity to blame-shifting assumptions. These are functional tests, not empirical crash-rate claims; their purpose is to show that the model rejects precisely the transfers that §II says are non-dischargeable.

### VI.E. Regulatory Cross-Walk

In U.S. terms, the margin model converts safety-case duties into a post-incident technical test. AV STEP asks developers and operators to explain how their systems manage safety [R09]; the Standing General Order shows that crash reconstruction already depends on structured incident data [R10]; California's rules make remote-operation roles visible rather than pretending that every relevant actor sits inside the vehicle [R11]. Equation (10) gives those records a use: they estimate margins, evidence completeness, and actor-channel weights.

In U.K. terms, the same model sharpens the transition-period logic of the Automated Vehicles Act 2024. If a UiC is expected to resume control, the ASDE should be able to show nonnegative $M_T$, $M_S$, $M_C$, and $M_E$, not just a formal demand [R12], [R37]. The Law Commission's remote-driving advice supplies the boundary condition: remote assistance may be a governance and supervision layer, but it should not be treated as a universal emergency fallback when communications latency, situational awareness, or actuation authority make real-time intervention non-dischargeable [R13].

<!-- end of §VI -->
