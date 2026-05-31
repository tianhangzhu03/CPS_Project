<!--
file: 01_introduction.md
section: §I Introduction
status: DRAFT v6 — contribution statement added; law/accountability framed as engineering evidence design
last_revised: 2026-05-27
references_used: R01, R04, R07, R10, R11, R12, R14, R37, R43, R51, R52, R53, R54
figures: none (§I text-only; Fig. 1 opens §II in compiled PDF)
-->

## I. Introduction

Passenger automated driving is first a cyber-physical system design problem, and those design choices shape later legal responsibility. Under SAE J3016 [R01], L3 automation expects a *fallback-ready user* who can take back the dynamic driving task (DDT) when the system requests help; L4 automation expects the *system itself* to execute fallback within its operational design domain (ODD). In practice, neither label names a single agent who can act, who can know what is happening, and who should be held accountable when handoff fails. The in-vehicle human, the on-vehicle ADS, the fleet operator, the remote supervisor, and the update and map services each hold part of the control loop and part of the scene picture at the moment of failure.

Humans should remain in the loop, but not as reflex safety nets. Their defensible roles are deliberate: **authority granter** (setting the scope of automated operation), **exception adjudicator** (making non-critical semantic judgements when time allows), and **forensic witness** (cooperating with post-incident reconstruction). Emergency physical takeover remains possible, but only as a *conditional* transfer of responsibility. That transfer is gated by three operational conditions developed in §II and visualized in Fig. 1: sufficient **Time-to-Takeover (TTT)**, successful **Situational-Awareness Transfer (SAT)**, and **Control Feasibility (CF)** — a human action that can materially improve the outcome. The same triad applies across levels, with different typical triggers: L3 **takeover requests** under transition-demand regimes such as UNECE R157 [R07]; L4 **remote assistance**, **degraded-ODD exits**, **user-in-charge (UiC)** moments, **post-MRM overrides**, and other ambiguous fallback boundaries where the system, not the driver, is nominally responsible for fallback.

Recent public records show the same fragmentation without carrying the engineering argument by themselves. NHTSA opened a fleet-level Tesla FSD investigation (PE25012) over traffic-rule violations while the system retained control [R52]; Waymo remediated a school-bus stop-arm reasoning defect across its driverless fleet by OTA update alone (25E084) [R53]; and *Benavides v. Tesla* apportioned fault between manufacturer and supervising driver rather than treating the case as purely driver error or purely product defect [R54]. Control, knowledge, repair, and liability were distributed before any courtroom allocation began.

This paper makes three contributions. First, it formulates emergency handoff as a **capability-bounded responsibility-transfer problem** rather than a default safety mechanism. Second, it defines **TTT/SAT/CF** as operational predicates that connect human factors, MRM feasibility, CPS timing constraints, and forensic auditability. Third, it proposes **robust minimum-margin attribution (RMMA)** as a margin-based technical allocation prior: a safety-case evidence structure that can support legal responsibility design without pretending to be a damages formula.

The domain is L3/L4 *passenger* road vehicles in open, adversarial traffic. Closed-domain AGVs and mining haulers appear in §V to separate transferable organizational primitives from non-transferable fallback architecture [R43], [R51]. Engineering limits on handoff draw on human-factors takeover studies, MRM standards [R04], and transition-demand rules [R07]; accountability mapping draws on U.S. federal and California AV practice [R10], [R11] and the U.K. Automated Vehicles Act 2024 [R12], [R37].

That order matters: criteria come before failure analysis, and failure analysis before responsibility allocation.
