<!--
file: 00_meta.md
purpose: paper-level metadata (title / author / abstract / keywords)
status: DRAFT v3 — abstract aligned with RMMA contribution and CPS timing/evidence framing
-->

# Capability-Bounded Accountability for L3/L4 Autonomous Driving Handoffs

**Author.** Tianhang Zhu, Department of Electrical and Computer Engineering, Northwestern University.
**Course.** COMP\_ENG 364/464 Cyber-Physical Systems — Course Project, Spring 2026.

---

## Abstract

Emergency human takeover should not be treated as the default safety mechanism for future L3/L4 passenger automated vehicles. As automation improves, the remaining handoff cases become rarer, more complex, and less recoverable by humans. The human therefore remains in the system, but not as a reflex safety net: the defensible roles are authority granting, exception adjudication, and forensic witnessing. A capability-bounded accountability framework permits responsibility to transfer to a human only when three operational conditions hold together: sufficient time-to-takeover (TTT), successful situational-awareness transfer (SAT), and feasible human control (CF). The same triad applies under L3 timed takeover requests and under L4 remote assistance, degraded-ODD exits, user-in-charge moments, and ambiguous post-MRM boundaries. Handoffs that fail the triad keep fallback responsibility with system-side actors. For post-incident analysis, the paper proposes robust minimum-margin attribution (RMMA), a safety-case evidence structure that converts TTT/SAT/CF and evidence completeness into a technical allocation prior for responsibility design.

---

## Index Terms

Automated driving (L3/L4); cyber-physical systems; human-in-the-loop; takeover request; transition demand; minimum-risk maneuver (MRM); situational awareness; meaningful human control; responsibility allocation; user-in-charge.

---

## Page / Word Budget (single-author, IEEE double-column)

| Section | Target words | Target pages |
|---|---:|---:|
| §I Introduction | 550 | 0.75 |
| §II Capability-Bounded Handoff | 1000 | 1.50 |
| §III Why Emergency Takeover Fails | 1300 | 2.00 |
| §IV Distributed CPS Stack | 800 | 1.25 |
| §V AGV Comparison | 500 | 0.75 |
| §VI Responsibility Allocation | 650 | 1.00 |
| §VII Human Roles | 500 | 0.75 |
| §VIII Conclusion | 350 | 0.50 |
| **Total (body)** | **5650** | **~8.5** |
| References | — | ~0.5–1.0 |
