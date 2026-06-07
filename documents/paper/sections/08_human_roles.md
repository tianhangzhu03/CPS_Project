<!--
file: 08_human_roles.md
section: §VII Human Roles
status: DRAFT v4 — renumbered after experimental validation
target: ≈ 550 words / 0.75 IEEE page
last_revised: 2026-06-01
references_used: R02, R06, R10, R11, R12, R24, R26, R27, R28, R33, R34, R35, R36, R40, R41, R44
-->

## VII. Human Roles

Capability-bounded accountability does not remove the occupant from the system. It moves the occupant away from crash-time actuation. A driver or user-in-charge has a defensible role when the task is specified, time is available to understand it, and the record can later be checked. Three roles remain: granting operating authority before the trip, resolving non-urgent semantic exceptions, and participating in post-event evidence review.

### VII.A. Authority Granter

Before automation runs, the driver or user-in-charge can set the scope of operation: ODD class, OTA-update acceptance, data-collection permissions, and remote-operator intervention rules. That act is legally significant but under-specified in U.S. deployment practice. A defensible HMI should therefore do more than present a generic "agree" button. It should expose a scope-of-authority control, persist a tamper-evident consent log, and bind consent to OTA and data terms that may later change the vehicle's behavior.

Because this decision occurs before the emergency clock starts, it can be explained, refused, and audited. It also fits the U.K. AV Act 2024 user-in-charge framing [R12], the Realising-MHC reasons-responsiveness condition [R28], and California's permit-holder structure [R11].

### VII.B. Exception Adjudicator

During operation, human input is credible only when the system has time to ask a discrete semantic question, not when it needs a steering impulse. Examples include an ambiguous hand signal from a construction worker, a cyclist who may merge from the shoulder, or a blocked mapped entrance with a visible alternate entry. These are permission and interpretation problems, not millisecond control problems.

A VLM-mediated prompt can support this role only if it is constrained [R40], [R41]. The system should show a captioned scene, confidence state, and two or three bounded options within a non-critical time budget. The user's selection should be logged as an adjudication event. If the user declines, cannot understand the prompt, or the time budget is too short, the system should fall back to MRM or remote high-level guidance rather than direct remote driving [R44]. Moral Machine results [R33] and trolley-style AV ethics debates [R34]-[R36] caution against placing moral burden at crash time. The design implication is narrower: put such choices earlier, slower, and into auditable interfaces.

### VII.C. Forensic Witness

After an incident, the occupant's role is evidentiary. A human can testify, authorize release of in-cabin records, and contest automated reconstructions. That role complements, rather than substitutes for, the EDR/DSSAD-grounded reconstructibility framework of §II.C and the evidence margin in §V.

A practical interface would show a post-event trip summary, identify available and missing records, and allow consented sharing with NHTSA, California DMV, insurance, or counsel. NHTSA SGO data duties [R10], UL 4600 evidence structure [R06], ISO 26262 audit trails [R02], Realising-MHC tracing [R28], and Banks *et al.*'s Tesla-crash PCM forensic example [R24] all support this evidentiary role. If logs are missing or controlled by the actor under review, the occupant's ability to challenge the reconstruction becomes part of accountability design. The person is not a residual fault absorber; they are a contesting party with evidence rights.

<!-- end of §VII -->
