<!--
file: 04_distributed_cps.md
section: §IV Distributed CPS Stack
status: DRAFT v5 — stack signals mapped to RMMA observables
target: ≈ 1000 words / ~1.3 IEEE double-column pages
last_revised: 2026-06-06
references_used: R09, R10, R11, R12, R13, R27, R28, R29, R30, R32, R37, R40, R41, R42, R43, R44, R45, R46, R47, R48, R49, R50, R51, R52, R53, R54
figures: Fig. 3 (7-layer CPS stack, §IV.A)

status_subparts:
  - IV opening: DRAFT v1
  - IV.A From Single Controller to Distributed CPS Stack: DRAFT v2 (compressed) [Fig. 3 DONE]
  - IV.B Accountability Vocabularies: DRAFT v2 (compressed)
  - IV.C Architectural Responsibility Failure: DRAFT v3 (compressed)
  - IV.D Lessons from AGV Operations: DRAFT v1 (merged from former §V)
-->

## IV. Distributed CPS Stack

Modern L4 driving is not a single-controller system. It is a federation of partially trusted, partially observable agents, each holding a fraction of control authority and evidence access at the moment of failure. Those authority and evidence channels later define the actor weights in §V.

---

### IV.A. Stack Architecture

A 2025 L3/L4 passenger AV is the runtime composition of at least seven CPS layers: physical actuators and ECUs; on-vehicle ADS perception, prediction, and planning; foundation-model or vision-language planners for long-tail scene reasoning [R40], [R41], [R50]; over-the-air update channels [R32]; off-board HD-map and V2X infrastructure [R45], [R50]; cloud-side remote or fleet operations [R43], [R44]; and the supervisory ODD-policy and cybersecurity envelope [R42].

These layers communicate through asynchronous timing interfaces rather than one global clock. Blocking CAN/Ethernet delay, RTOS task jitter, clock drift, and actuation latency consume $\delta_M$ on the handoff critical path. Stale map/V2X state or cloud-vehicle delay can also shorten the reconstructed hazard horizon or postpone an HMI update. The same stack supplies the four RMMA observables: perception and ODD monitors estimate $\Delta t$; HMI/DMS events measure $\tau_{\mathrm{SAT}}$; planner and vehicle-dynamics rollouts estimate the control improvement; and record-write statistics produce $E$. This mapping matters because each value must be traceable to the component that generated it.

Each layer adds a failure mode the others may not detect and a candidate accountable agent the others cannot substitute for. Waymo 25E084 illustrates a planner-layer reasoning conflict [R53]; Tesla FSD 23V-085 illustrates an OTA correction path where detection and repair sat above the driver's seat [R32]. Fig. 3 makes the accountability consequence explicit: detection, correction, and evidence ownership need not reside in the same layer.

<figure style="text-align:center; margin:1.6em 0 1em;">
<img src="../../figures/paper/fig02.png" alt="Seven-layer CPS stack of an L4 passenger AV" style="max-width:62%; height:auto;"/>
</figure>

*Fig. 3. Distributed L3/L4 passenger-AV stack. Rows identify layer, failure mode, and candidate accountable agent; layer (g) is the cross-cutting governance envelope.*

---

### IV.B. Accountability Vocabularies

The legal vocabularies only partially match this architecture. U.S. practice names ADS Developers, manufacturers, fleet operators, permit holders, and remote operators through NHTSA, AV STEP, California rules, and recall dockets [R09]-[R11], [R32], [R52], [R53]. The U.K. Automated Vehicles Act 2024 names the ASDE, NUiC operator, and UiC, with in-use regulatory monitoring [R12], [R37]. These categories are useful for assigning actors to channels, but they do not cleanly name foundation-model providers, OTA pipelines, or HD-map/V2X infrastructure. That mismatch is exactly why §V uses a predeclared actor-channel map $W$ rather than a binary driver-versus-manufacturer label. *Benavides v. Tesla* shows the legal consequence: courts may apportion fault when the available categories cannot absorb the full technical record [R54].

---

### IV.C. Architectural Responsibility Failure

When §III's time-and-geometry limits meet this multi-agent stack, fallback responsibility cannot be reduced to the vehicle or the driver alone. Authority, timing budget, and evidence are split across components that do not observe the same state at the same time. Santoni de Sio and Mecacci's four-gap account of AI responsibility frames the governance problem [R27]; Realising-MHC adds the engineering requirement that tracking and tracing be designed into the ADS stack before deployment [R28]. The NTSB Tempe Uber report is the early stacked example: perception, planner, supervisor, and regulator each contributed; none alone was sufficient [R29]. The L4 handoff is therefore not a clean transfer from system to human. It is the moment when already-distributed responsibility becomes legally visible.

---

### IV.D. Lessons from AGV Operations

Container-terminal AGVs and mining autonomous haulers are a bounded analogue, not a direct passenger-road template. Their value is to show how mature autonomous operations separate supervisory human input from emergency fallback.

Mining autonomous haulage has operated commercially for more than seventeen years and moved more than $10^9$ tons of material across major fleets [R51]. Container-terminal AGVs operate at more than forty deepwater terminals, including Rotterdam's Maasvlakte II, and are treated in operations-research literature as structured, schedulable CPSs [R46], [R47], [R49]. Across these deployments, the recurring governance pattern is not real-time human rescue. It is layered exception escalation: machine-side default, on-site coordinator, remote operator, field crew, and logged release or route decisions under bounded authority [R43], [R44], [R48].

The transfer to passenger AVs is therefore organizational rather than architectural. AGVs benefit from fenced or semi-closed ODDs, separated traffic, instrumented routes, low-speed or stopped exception states, and employment contracts that define operator authority. Passenger AVs face open traffic, occupants with legal interests, third-party road users, and kinetic states where in-lane stopping can itself create risk. Direct highway teleoperation also requires a control loop that public cellular networks cannot guarantee under packet loss; the U.K. Law Commission treats remote driving as a legally and technically fragile public-road fallback [R13].

The useful lesson for §V is measurement discipline. Authority boundaries, timing interfaces, remote interventions, and exception logs must be defined before deployment so that post-incident allocation is based on recorded margins rather than role labels. Emergency DDT fallback remains vehicle-side unless the §II TTT/SAT/CF gate shows that human transfer is actually dischargeable.

---

<!-- end of §IV -->
