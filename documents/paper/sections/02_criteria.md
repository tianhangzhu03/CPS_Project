<!--
file: 02_criteria.md
section: §II Capability-Bounded Handoff
status: DRAFT v11 — margin rationale, units, and observability clarified
last_revised: 2026-06-06
references_used: R02, R03, R05, R06, R07, R10, R12, R14, R18, R19, R20, R21, R23, R24, R25, R28, R38, R52
figures: Fig. 1 in compiled PDF (handoff gate, §II) — source file fig03.png
-->

## II. Capability-Bounded Handoff

Responsibility should move to a human only when three operational conditions hold at the trigger instant $t_0$: **time-to-takeover (TTT)**, **situational-awareness transfer (SAT)**, and **control feasibility (CF)**. They represent three irreducible stages of a dischargeable handoff: time to intervene, enough scene understanding to choose an action, and an action that can improve on the system fallback. These are necessary engineering conditions, not a complete test of legal liability. The trigger may be an L3 takeover request [R07] or an L4 escalation such as remote assistance, degraded-ODD exit, user-in-charge activation, no-user-in-charge boundary, or a post-MRM dispute [R12], [R13]. The L4 cases test whether a proposed human transfer can be rejected and responsibility retained within the vehicle-side organization; they do not treat an L4 passenger as an emergency DDT fallback user. Let $\Delta t \triangleq t^*-t_0$ be the available hazard horizon, where $t^*$ is the last instant at which human action can still alter the outcome. Let $D$ and $S$ denote the inferred driver state and scenario class. Section V converts the three conditions into signed margins and adds a separate evidence margin for auditability.

Fallback responsibility may transfer only under their conjunction:

$$\mathrm{Legit}(t_0) \triangleq \mathrm{TTT}(t_0) \land \mathrm{SAT}(t_0) \land \mathrm{CF}(t_0). \tag{1}$$

If $\neg\mathrm{Legit}(t_0)$, fallback responsibility remains with the system-side agents mapped in §IV and allocated in §V. The TOR timeline in Fig. 1 places SAT completion and authority grant before the final useful intervention point.

<figure style="text-align:center; margin:1.6em 0 0.6em;">
<img src="../../figures/paper/fig03.png" alt="Capability-bounded handoff gate at TOR onset: timeline and sequential TTT, SAT, CF checks" style="max-width:100%; height:auto;"/>
</figure>

*Fig. 1. Capability-bounded handoff gate at $t_0$. Failed TTT, SAT, or CF retains DDT fallback with system-side actors; CF failure corresponds to $u^* = u_M$ (Rule 3). The RSS/ISO 34502 label is a candidate deployment proxy; the experiments reconstruct CF from common planner/MRM rollouts.*

### II.A. Operational Predicates

Each predicate has a road-level meaning and a log-level proxy.

**Time-to-Takeover (TTT).** TTT asks whether the driver has enough lead time to regain informed control before $t^*$. Takeover latency $L(D,S)$ is random; $L_q(D,S)$ is a deployment-specified upper quantile conditioned on the observed driver state and scenario. It must be estimated from human-in-the-loop or accepted fleet data for the target ODD, not chosen as a universal reaction-time constant. Higher $q$ is appropriate when fatigue, adverse weather, low-confidence sensing, or unfamiliar geometry widens the latency distribution [R19], [R21]. The margin also includes an upper-bound platform timing budget:
$
\delta_M=\delta_{\mathrm{dyn}}+\delta_{\mathrm{net}}+\delta_{\mathrm{sched}}+\delta_{\mathrm{sync}}+\delta_{\mathrm{act}}+\delta_{\mathrm{log}}.
$
These terms cover vehicle-dynamics settling, blocking CAN/Ethernet delay, RTOS release and execution jitter, clock-alignment error, actuation latency, and any synchronous fail-safe record commit on the critical path. A deployed platform should replace the sum with a measured worst-case or high-quantile end-to-end bound when tasks overlap. Empirical studies motivate a conservative tail budget rather than median reaction time [R18], [R20], [R23].

**Situational-Awareness Transfer (SAT).** SAT asks whether the ADS has evidenced the scene content the driver needs before authority transfer, not merely displayed a warning. Checklist $\mathcal{I}$ covers object list, relevant-agent trajectories, ADS rationale and confidence, and the current ODD violation; $\mathrm{Del}_i(t)$ marks confirmed delivery through display plus gaze, acknowledgement, or response evidence. $\tau_{\mathrm{SAT}}$ is the first absolute event timestamp at which every item is confirmed. The corresponding awareness-completion delay is $d_{\mathrm{SAT}}\triangleq\tau_{\mathrm{SAT}}-t_0$, measured in seconds from the HMI/DMS state sequence [R14], [R23], [R25].

**Control Feasibility (CF).** CF asks whether a human-reachable action can materially improve expected outcome relative to the system's best MRM [R38]. $\mathcal{U}_H(t_0)$ contains actions feasible under lateral acceleration, friction, yaw-rate, and road-envelope constraints; $u_M$ is the system MRM. $J(u)$ is a scenario-normalized severity cost, so only differences computed by the same rollout or risk model are compared. The deadband $\epsilon>0$ should cover reconstruction uncertainty or the minimum practically meaningful improvement; it is not a legal threshold. Banks *et al.* [R24] illustrate the failure mode: driver input may increase risk when the feasible human action set is worse than the MRM.

The resulting tests are:

$$\begin{aligned}
\mathrm{TTT}(t_0) &\triangleq \Delta t \geq L_q(D,S) + \delta_M, \\
\tau_{\mathrm{SAT}} &\triangleq \inf\{t \geq t_0 : \forall i,\, \mathrm{Del}_i(t)=1\}, \\
\mathrm{SAT}(t_0) &\triangleq \tau_{\mathrm{SAT}} \leq t_0+L_q(D,S), \\
\mathrm{CF}(t_0) &\triangleq \exists u \in \mathcal{U}_H(t_0): J(u) < J(u_M) - \epsilon.
\end{aligned} \tag{2–5}$$

### II.B. Decision Rules

Equations (2)–(5) imply three operating rules. First, responsibility transfer is legitimate only if $\mathrm{Legit}(t_0)$ holds. Otherwise the system retains DDT fallback and must execute MRM or remain engaged with the accountable system-side agent. Tesla FSD PE25012 [R52], where the system initiated a traffic-rule violation while retaining control and $\Delta t\approx0$, is a TTT failure rather than a human handoff.

Second, authority cannot precede awareness. Let $t_h$ be the instant steering, throttle, or brake authority is granted; control may transfer only if $t_h \geq \tau_{\mathrm{SAT}}$. Earlier authority transfer is actuation handoff without responsibility transfer [R23].

Third, CF gates the fallback choice. When CF holds, the system may defer to human input; when CF fails, it must execute its MRM regardless of TOR status:

$$u^* \triangleq \begin{cases} \arg\min_{u \in \mathcal{U}_H(t_0)} J(u), & \mathrm{CF}(t_0), \\ u_M, & \neg\mathrm{CF}(t_0). \end{cases} \tag{6}$$

The forensic obligation is separate: whether transfer is valid or not, the EDR, DSSAD, HMI, DMS, and planner-intent records must reconstruct (2)–(6). Section V converts this audit duty into an evidence-completeness margin.

### II.C. Auditability

The gate can be embedded in ISO 21448 SOTIF triggers [R03], UL 4600 claim–argument–evidence [R06], ISO 26262 safety cases [R02], and ISO 34502 scenario validation [R05]. Post-incident, $\Delta t$ should come from the hazard or ODD-exit horizon; $L_q$ from the versioned latency model for $(D,S)$; $\tau_{\mathrm{SAT}}$ and $d_{\mathrm{SAT}}$ from HMI/DMS completion events; and $\mathcal{U}_H$ and $J(\cdot)$ from vehicle-dynamics and planner rollouts. EDR, DSSAD, clock-sync, and software-version records bind these signals to the same event timeline [R07], [R10], [R28]. Following Realising-MHC [R28], auditability is not an after-the-fact convenience: a transfer claim must be reconstructible from records fixed before the incident.

<!-- end of §II -->
