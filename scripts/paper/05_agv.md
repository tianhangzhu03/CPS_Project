<!--
file: 05_agv.md
section: §V AGV Comparison
status: DRAFT v5 — compressed bounded analogue
target: ≈ 300 words / ~0.4 IEEE double-column page
last_revised: 2026-05-28
references_used: R13, R43, R44, R46, R47, R48, R49, R51

status_subparts:
  - V compressed section: DRAFT v5
-->

## V. AGV Comparison

Container-terminal AGVs and mining autonomous haulers are a bounded analogue, not a direct passenger-road template. Their value is to show how mature autonomous operations separate supervisory human input from emergency fallback.

---

Mining autonomous haulage has operated commercially for more than seventeen years and moved more than $10^9$ tons of material across major fleets [R51]. Container-terminal AGVs operate at more than forty deepwater terminals, including Rotterdam's Maasvlakte II, and are treated in operations-research literature as structured, schedulable CPSs [R46], [R47], [R49]. Across these deployments, the recurring governance pattern is not real-time human rescue. It is layered exception escalation: machine-side default, on-site coordinator, remote operator, field crew, and logged release or route decisions under bounded authority [R43], [R44], [R48].

The transfer to passenger AVs is therefore organizational rather than architectural. AGVs benefit from fenced or semi-closed ODDs, separated traffic, instrumented routes, low-speed or stopped exception states, and employment contracts that define operator authority. Passenger AVs face open traffic, occupants with legal interests, third-party road users, and kinetic states where in-lane stopping can itself create risk. Direct highway teleoperation also requires a control loop that public cellular networks cannot guarantee under packet loss; the U.K. Law Commission treats remote driving as a legally and technically fragile public-road fallback [R13].

The useful lesson for §VI is measurement discipline. Authority boundaries, timing interfaces, remote interventions, and exception logs must be defined before deployment so that post-incident allocation is based on recorded margins rather than role labels. Emergency DDT fallback remains vehicle-side unless the §II TTT/SAT/CF gate shows that human transfer is actually dischargeable.

---

<!-- end of §V -->
