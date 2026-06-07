<!--
file: 09_limitations_conclusion.md
section: §VIII Conclusion
status: DRAFT v4 — limitations updated after experimental validation
target: ≈ 450 words / 0.65 IEEE page
last_revised: 2026-06-01
references_used: R19, R32, R39, R40, R41, R50, R52, R53, R54
-->

## VIII. Conclusion

### VIII.A. Limitations

The evidence supports model logic and trace reconstruction, not crash-rate estimation. The takeover synthesis relies on existing studies rather than new human-subject data and therefore inherits their known right-tail limits [R19]. Synthetic ablations isolate RMMA behavior, while CARLA V3 tests whether the same margins can be reconstructed from simulator traces; neither estimates deployment risk.

The simulator scope is kinematic and event-reconstruction oriented. CARLA V3 uses waypoint replay with proximity and ODD-exit horizons rather than closed-loop ADS crash dynamics; its zero collision flags follow from evaluating the gate at the point of no return. The regulatory base is also narrow: U.S. and U.K. frameworks are modeled, while EU and PRC rules remain outside scope. Foundation-model behavior is non-stationary, and systems such as DriveVLM, DriveLM, and V2X-VLM [R40], [R41], [R50] may not match deployment-scale failures beyond 2026. Finally, TTT/SAT/CF is necessary, not sufficient. Coercion, misleading marketing, unequal evidence access, and jurisdiction-specific duties can still defeat responsibility transfer.

### VIII.B. Open Questions

Open issues concern explanation integrity, changing actor boundaries, and evidence access. Model-generated rationales may corrupt SAT if the HMI relays a plausible but false explanation. The predeclared actor-channel map $W$ must also survive changes in OTA software, map providers, remote operators, and foundation-model vendors. This is especially important for L4 service models, where the passenger is not the DDT fallback actor but the ASDE, fleet, remote-operation, map, OTA, and logging stack may all affect fallback performance. Evidence rights remain unsettled: Tesla FSD 23V-085 [R32] and Waymo 25E084 [R53] show that fleet-level software remedies can moot driver-level fault, but not who gets access to the logs needed to contest that conclusion.

The next stage is richer closed-loop ADS and field-log replay, sensitivity testing of $W$, and a fail-safe logging interface usable by regulators, courts, insurers, and occupants. For L4 deployment, future work should integrate RMMA into ASDE safety cases, ODD-exit playbooks, remote-assistance operating procedures, OTA/map governance, and evidence-access policies.

### VIII.C. Closing Remarks

Across the gate, architecture analysis, and replay experiments, one boundary remains consistent: emergency takeover is defensible only when a specific human can receive the scene, act before the hazard horizon closes, and improve on the vehicle's MRM. A failed timing, awareness, control, or evidence margin keeps fallback responsibility within the system-side organization and preserves the failed channel for later allocation.

For L3, this provides a technical test for when a fallback-ready-user duty is actually dischargeable. For L4, it supports allocation among ADS, fleet, remote-operation, map/OTA, infrastructure, and logging actors without reviving a passenger fallback duty. Embedding those tests in timing interfaces, authority boundaries, actor-channel maps, and fail-safe records makes accountability a CPS design property rather than a label assigned after a crash.

<!-- end of §VIII -->
