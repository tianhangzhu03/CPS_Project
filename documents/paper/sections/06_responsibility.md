<!--
file: 06_responsibility.md
section: §V Responsibility Allocation
status: DRAFT v7 — raw-unit gate separated from normalized allocation
target: ≈ 1000 words / 1.1–1.3 IEEE pages
last_revised: 2026-06-06
references_used: R06, R09, R10, R11, R12, R13, R37, R38
-->

## V. Responsibility Allocation

Responsibility allocation should be computed from the same operational quantities that make a handoff valid. The TTT/SAT/CF gate in §II supplies three capability questions: was there time, was the scene understood, and was a better action available? RMMA adds a fourth question: can those answers be reconstructed from the required records? **Robust minimum-margin attribution (RMMA)** extends the §II gate into an audit layer: a safety-case evidence structure and post-incident diagnostic prior, not a court damages formula.

RMMA returns a binary transfer-validity result and, when transfer is invalid, an allocation vector over system-side actors. In L3, validity asks whether a fallback-ready user duty was technically dischargeable. In L4, it is mostly a negative test: passenger fallback should not be presumed when the system cannot complete ODD fallback or remote-assistance escalation. A human may still be responsible for post-transfer conduct after a valid handoff, but a failed margin prevents the human from serving as a residual emergency actuator.

### V.A. Capability-Margin State

Let $q$ be the takeover-latency quantile selected in §II, and let $E \in [0,1]$ denote reconstruction completeness. The buffer $\delta_M$ carries the blocking timing-interface terms introduced in §II. $E$ is the minimum completeness over critical evidence channels $\mathcal{K}$, rather than an average that could hide one missing DSSAD, HMI, DMS, planner, OTA, or remote-operation record. With $e_k \in [0,1]$ for channel $k$,

$$
\begin{aligned}
M_T &= \Delta t - \bigl(L_q(D,S)+\delta_M\bigr),\\
M_S &= t_0+L_q(D,S) - \tau_{\mathrm{SAT}}
     = L_q(D,S)-d_{\mathrm{SAT}},\\
M_C &= J(u_M)-\min_{u\in\mathcal{U}_H(t_0)}J(u)-\epsilon,\\
M_E &= E-E_{\min},\qquad E=\min_{k\in\mathcal{K}} e_k .
\end{aligned}
\tag{7}
$$

$M_T$ and $M_S$ are measured in seconds. $M_C$ is measured in the dimensionless cost units of the common rollout model, and $M_E$ is a dimensionless completeness difference. Their units are intentionally not equated. The transfer gate uses only the sign of each raw margin:

$$
V(t_0)=\mathbf{1}\!\left[M_T\geq0\land M_S\geq0\land M_C\geq0\land M_E\geq0\right].
\tag{8}
$$

Equation (8) performs no addition or minimum across heterogeneous raw units; it is a conjunction of four zero-threshold tests. Equation (1) is the capability gate, while Eq. (8) is the auditable transfer gate. The first three margins test whether a human duty was physically and cognitively dischargeable; the fourth tests whether that claim is reconstructible. Because every $s_j$ introduced below is positive, Eq. (8) is equivalent to $\min_j z_j\geq0$ after normalization, but the conjunction makes the dimensional logic explicit. RMMA assumes fail-safe logging: critical records are locally buffered, tamper-evident, and stamped against a monotonic clock before cloud upload. If a critical record is missing because of crash damage, network partition, failed upload, or Byzantine storage behavior, its $e_k$ is set to zero unless an independent redundant record verifies it. A negative $M_E$ is attributed through $W$ to the actor controlling that communication or storage channel, not to the occupant by default.

**Tab. II — Units, reference settings, and reconstruction sources for RMMA margins.**

| Margin | Meaning and raw unit | Zero-threshold condition | Threshold / scale | Reconstruction source |
|---|---|---|---|---|
| Time $M_T$ | Remaining horizon after takeover and platform delay; s | $\Delta t\ge L_q+\delta_M$ | $q=.95$, $s_T=10$ s | Hazard/ODD horizon, TOR, timing trace |
| Awareness $M_S$ | Unused awareness budget; s | $\tau_{\mathrm{SAT}}\le t_0+L_q$ | $s_S=10$ s | HMI/DMS completion timestamp and delay |
| Control $M_C$ | Improvement over MRM; dimensionless cost | Improvement $\ge\epsilon$ | $\epsilon=.06$, $s_C=.25$ | Common planner/MRM rollout |
| Evidence $M_E$ | Critical-record completeness; unitless | $E\ge E_{\min}$ | $E_{\min}=.90$, $s_E=1$ | Minimum channel presence and continuity |

### V.B. Allocation Function

The allocation layer does compare failure magnitudes, so it first converts each margin to a dimensionless deficit. Let $s_j>0$ be a predeclared reference magnitude in the same unit as $M_j$, and define $z_j=M_j/s_j$. When $V(t_0)=0$,

$$
\Phi=\left([-z_T]_+,[-z_S]_+,[-z_C]_+,[-z_E]_+\right),\qquad z_j=\frac{M_j}{s_j},
\tag{9}
$$

where $[x]_+=\max(x,0)$. Let $W_{a,j}\in[0,1]$ be the predeclared control weight linking actor $a$ to channel $j$, with $\sum_a W_{a,j}=1$. The system-side allocation score is

$$
A_a=\frac{\sum_j W_{a,j}\Phi_j}{\sum_b\sum_j W_{b,j}\Phi_j}.
\tag{10}
$$

Positive $s_j$ values do not change Eq. (8); they affect only the relative contribution of failed channels in Eqs. (9)–(10). The pilot experiments use $s_T=s_S=10$ s, $s_C=.25$ cost units, and $s_E=1$. These are reference magnitudes chosen for the implemented replay ranges, not standards or fitted legal weights. A deployment should estimate them from versioned scenario distributions or uncertainty bounds and test whether actor rankings remain stable. Equation (10) then makes two further commitments. Allocation follows control authority, not proximity to the crash scene, and $W$ must be fixed in the safety case before deployment, consistent with UL 4600's claim–argument–evidence structure [R06]. Otherwise the model would formalize post-incident blame shifting.

Robustness is reported as an interval rather than a single point estimate. Regulators or incident investigators can evaluate $A_a(q,E_{\min},\epsilon,\mathbf{s})$ over conservative parameter ranges. If the responsible-actor ranking changes materially, the model should report shared or parameter-sensitive system-side responsibility rather than one precise percentage. If all margins are nonnegative, human post-transfer conduct may be evaluated from response latency, control input, and deviation from the safe trajectory, but that inquiry begins only after $V(t_0)=1$.

### V.C. Tunnel-Entry Micro-Case

Consider a passenger AV approaching a tunnel entrance in heavy rain. The ADS triggers a degraded-ODD handoff at $t_0$ because camera confidence and map alignment fall below threshold just as the shoulder disappears at the portal. A plausible replay shows $\Delta t=5.5$ s to the last useful intervention point, $L_q(D,S)=7.5$ s for the observed driver state and weather class, and $\delta_M=1.0$ s including timing-interface slack; hence $M_T=5.5-(7.5+1.0)=-3.0$ s. The HMI/DMS checklist completes at $\tau_{\mathrm{SAT}}=t_0+6.8$ s, so $d_{\mathrm{SAT}}=6.8$ s and $M_S=0.7$ s. The DSSAD/EDR/HMI logs are complete enough to keep $M_E>0$. But the feasible human maneuver set contains no action that improves on the system's in-lane MRM once the shoulder is gone, so $M_C<0$. Equation (8) rejects the transfer because at least one required margin is negative. Equation (10) then starts allocation on the perception/ODD-policy and fallback-planner channels, not on the driver. If the same replay also lacked a planner-intent or DMS record, $M_E$ would add a communication/storage contribution rather than converting the event into presumed human fault.

### V.D. Regulatory Cross-Walk

In U.S. terms, the margin model converts safety-case duties into a post-incident technical test. AV STEP asks developers and operators to explain how their systems manage safety [R09]; the Standing General Order shows that crash reconstruction already depends on structured incident data [R10]; California's rules make remote-operation roles visible rather than pretending that every relevant actor sits inside the vehicle [R11]. Equation (10) gives those records a use: they estimate margins, evidence completeness, and actor-channel weights.

In U.K. terms, the same model sharpens the transition-period logic of the Automated Vehicles Act 2024. If a UiC is expected to resume control, the ASDE should be able to show nonnegative $M_T$, $M_S$, $M_C$, and $M_E$, not just a formal demand [R12], [R37]. For no-user-in-charge operation, the same margins help allocate a failed L4 fallback internally among ASDE, fleet, remote-operation, OTA/map, infrastructure, and logging actors. The Law Commission's remote-driving advice supplies the boundary condition: remote assistance may be a governance and supervision layer, but it should not be treated as a universal emergency fallback when communications latency, situational awareness, or actuation authority make real-time intervention non-dischargeable [R13].

<!-- end of §V -->
