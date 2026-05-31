<!--
file: 04_distributed_cps.md
section: §IV Distributed CPS Stack
status: DRAFT v3 — compressed; Fig. 3 retained; accountable-subject table removed
target: ≈ 700 words / ~1 IEEE double-column page
last_revised: 2026-05-28
references_used: R09, R10, R11, R12, R27, R28, R29, R30, R32, R37, R40, R41, R42, R43, R44, R45, R50, R52, R53, R54
figures: Fig. 3 (7-layer CPS stack, §IV.A)

status_subparts:
  - IV opening: DRAFT v1
  - IV.A From Single Controller to Distributed CPS Stack: DRAFT v2 (compressed) [Fig. 3 DONE]
  - IV.B Accountability Vocabularies: DRAFT v2 (compressed)
  - IV.C Architectural Responsibility Failure: DRAFT v3 (compressed)
-->

## IV. Distributed CPS Stack

Modern L4 driving is not a single-controller system. It is a federation of partially trusted, partially observable agents, each holding a fraction of control authority and evidence access at the moment of failure. The point of this section is narrow: to identify the channels that later become actor weights in §VI.

---

### IV.A. Stack Architecture

A 2025 L3/L4 passenger AV is the runtime composition of at least seven CPS layers: physical actuators and ECUs; on-vehicle ADS perception, prediction, and planning; foundation-model or vision-language planners for long-tail scene reasoning [R40], [R41], [R50]; over-the-air update channels [R32]; off-board HD-map and V2X infrastructure [R45], [R50]; cloud-side remote or fleet operations [R43], [R44]; and the supervisory ODD-policy and cybersecurity envelope [R42].

These layers communicate through asynchronous timing interfaces rather than one global clock. CAN/Ethernet message delay, RTOS task jitter, clock drift, stale map/V2X state, and cloud-vehicle round-trip latency matter here for one reason: they consume the TTT/SAT budget in §II and help identify which layer controlled the failed channel in §VI.

Each layer adds a failure mode the others may not detect and a candidate accountable agent the others cannot substitute for. Waymo 25E084 illustrates a planner-layer reasoning conflict [R53]; Tesla FSD 23V-085 illustrates an OTA correction path where detection and repair sat above the driver's seat [R32]. Fig. 3 maps the stack layers to their characteristic failure modes and candidate accountable agents.

<figure style="text-align:center; margin:1.6em 0 1em;">
<img src="figures/fig02.png" alt="Seven-layer CPS stack of an L4 passenger AV" style="max-width:62%; height:auto;"/>
</figure>

*Fig. 3. Seven-layer CPS stack of an L3/L4 passenger AV. Each row pairs the layer with its characteristic failure mode and the candidate accountable agent. Layer (g) is the cross-cutting governance envelope.*

---

### IV.B. Accountability Vocabularies

The legal vocabularies only partially match this architecture. U.S. practice names ADS Developers, manufacturers, fleet operators, permit holders, and remote operators through NHTSA, AV STEP, California rules, and recall dockets [R09]-[R11], [R32], [R52], [R53]. The U.K. Automated Vehicles Act 2024 names the ASDE, NUiC operator, and UiC, with in-use regulatory monitoring [R12], [R37]. These categories are useful for assigning actors to channels, but they do not cleanly name foundation-model providers, OTA pipelines, or HD-map/V2X infrastructure. That mismatch is exactly why §VI uses a predeclared actor-channel map $W$ rather than a binary driver-versus-manufacturer label. *Benavides v. Tesla* shows the legal consequence: courts may apportion fault when the available categories cannot absorb the full technical record [R54].

---

### IV.C. Architectural Responsibility Failure

When §III's time-and-geometry limits meet this multi-agent stack, fallback responsibility cannot be reduced to the vehicle or the driver alone. Authority, timing budget, and evidence are split across components that do not observe the same state at the same time. Santoni de Sio and Mecacci's four-gap account of AI responsibility frames the governance problem [R27]; Realising-MHC adds the engineering requirement that tracking and tracing be designed into the ADS stack before deployment [R28]. The NTSB Tempe Uber report is the early stacked example: perception, planner, supervisor, and regulator each contributed; none alone was sufficient [R29]. The L4 handoff is therefore not a clean transfer from system to human. It is the moment when already-distributed responsibility becomes legally visible.

---

<!-- end of §IV -->
