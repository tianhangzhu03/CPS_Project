<!--
file: 07_legitimate_role.md
section: §VII Human Roles
status: DRAFT v3 — polished human-role design after RMMA
target: ≈ 550 words / 0.75 IEEE page
last_revised: 2026-05-31
references_used: R02, R06, R10, R11, R12, R24, R26, R27, R28, R33, R34, R35, R36, R40, R41, R44
-->

## VII. Human Roles

A capability-bounded framework narrows rather than erases the in-vehicle human's role. Its conclusion is not that occupants are irrelevant, but that the legitimate human role must be matched to human capability and to the system's evidence interface. The driver or user-in-charge should not be treated as the default actuator of last resort. Human responsibility is defensible when it is slow enough to be informed, bounded enough to be meaningful, and recorded enough to be contested.

### VII.A. Authority Granter

The first role is ex ante authority. Before automation runs, the driver or user-in-charge can consent to a specific scope of operation: ODD class, OTA-update acceptance, data-collection permissions, and remote-operator intervention rules. That act is legally significant but under-specified in U.S. deployment practice. A defensible HMI should therefore do more than present a generic "agree" button. It should expose a scope-of-authority control, persist a tamper-evident consent log, and bind consent to the OTA and data terms that can later change the vehicle's behavior.

This is the human role most compatible with meaningful human control. The decision occurs before the emergency clock starts; it can be explained, refused, and audited. It also fits the U.K. AV Act 2024 user-in-charge framing [R12], the Realising-MHC reasons-responsiveness condition [R28], and California's permit-holder structure [R11].

### VII.B. Exception Adjudicator

The second role is bounded semantic adjudication. Human judgment is most defensible in non-critical semantic cases rather than crash-time physical takeovers: a construction worker gives an ambiguous hand signal; a cyclist on the shoulder appears likely to merge; the mapped destination is blocked but the entrance is visible. These are not millisecond steering problems. They are permission, interpretation, and value-selection problems.

A VLM-mediated prompt can operationalize that role if it is constrained [R40], [R41]. The system should surface a captioned scene, confidence state, and a small set of bounded options within a non-critical time budget. The user's selection is then logged as an adjudication event. If the user declines, cannot understand the prompt, or the time budget is too short, the system should fall back to MRM or remote high-level guidance rather than direct remote driving [R44]. Moral Machine results [R33] and trolley-style AV ethics debates [R34]-[R36] caution against placing moral burden at crash time. The design lesson is to move value-sensitive human input earlier, slower, and into auditable interfaces.

### VII.C. Forensic Witness

The third role is post-incident evidence participation. A human can testify, authorize release of in-cabin records, and contest automated reconstructions. That role complements, rather than substitutes for, the EDR/DSSAD-grounded reconstructibility framework of §II.C and the evidence margin in §VI. If system logs are missing, ambiguous, or controlled by the same actor whose conduct is under review, the occupant's practical ability to challenge the reconstruction becomes part of accountability design.

A concrete interface would surface a post-event trip summary after any DSSAD-logged incident, show what records exist, and allow consented sharing with NHTSA, California DMV, insurance, or counsel. NHTSA SGO data duties [R10], UL 4600 evidence structure [R06], ISO 26262 audit trails [R02], Realising-MHC tracing [R28], and Banks *et al.*'s Tesla-crash PCM forensic example [R24] all support this evidentiary role. The person is not a residual fault absorber. They are a rights-bearing, contestable endpoint in the accountability chain.

<!-- end of §VII -->
