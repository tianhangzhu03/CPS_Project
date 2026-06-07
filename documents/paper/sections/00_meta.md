<!--
file: 00_meta.md
purpose: paper-level metadata (title / author / abstract / keywords)
status: DRAFT v4 — section plan updated with experimental validation
-->

# Capability-Bounded Accountability for L3/L4 Autonomous Driving Handoffs

**Author.** Tianhang Zhu, EE464 Project, Northwestern University.

**Email.** tianhangzhu2027@u.northwestern.edu
**Course.** COMP\_ENG 364/464 Cyber-Physical Systems — Course Project, Spring 2026.

---

## Abstract

Emergency human takeover should not be treated as the default safety mechanism for future L3/L4 passenger automated vehicles. As automation improves, the remaining handoff cases become rarer, more complex, and less recoverable by humans. The human therefore remains in the system, but not as a reflex safety net: the defensible roles are authority granting, exception adjudication, and forensic witnessing. A capability-bounded accountability framework permits responsibility to transfer to a human only when three operational conditions hold together: sufficient time-to-takeover (TTT), successful situational-awareness transfer (SAT), and feasible human control (CF). For L3, the triad tests timed takeover requests; for L4, it is mainly an audit and allocation test for remote assistance, degraded-ODD exits, user-in-charge boundaries, and post-MRM disputes, not a presumption that passengers resume DDT fallback. Handoffs that fail the triad keep fallback responsibility with system-side actors. For post-incident analysis, the paper proposes robust minimum-margin attribution (RMMA), a safety-case evidence structure that converts TTT/SAT/CF and evidence completeness into a technical allocation prior for responsibility design.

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
| §IV Distributed CPS Stack + AGV Lessons | 1300 | 1.75 |
| §V Responsibility Allocation | 1000 | 1.25 |
| §VI Experimental Validation | 900 | 1.25 |
| §VII Human Roles | 500 | 0.75 |
| §VIII Conclusion | 450 | 0.65 |
| **Total (body)** | **6600** | **~9.5** |
| References | — | ~0.5–1.0 |
