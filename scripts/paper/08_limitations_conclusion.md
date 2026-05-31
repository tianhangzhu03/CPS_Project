<!--
file: 08_limitations_conclusion.md
section: §VIII Conclusion
status: DRAFT v3 — polished limitations and closing claims
target: ≈ 450 words / 0.65 IEEE page
last_revised: 2026-05-31
references_used: R19, R32, R39, R40, R41, R50, R52, R53, R54
-->

## VIII. Conclusion

### VIII.A. Limitations

This paper is a design and accountability argument, not a crash-rate study. Its empirical base is a single-author secondary synthesis; no new human-subject experiment or real-world crash replay dataset is reported, and the conclusions inherit the statistical limits of the cited takeover literature, especially the right-tail underrepresentation flagged by Eriksson and Stanton [R19]. The RMMA replay suite is functional and diagnostic: it tests whether the model rejects constructed invalid transfers and whether ablations break the intended logic. It should not be read as estimating real deployment risk.

The regulatory base is also intentionally narrow. U.S. and U.K. frameworks are modeled because they expose different responsibility vocabularies, while the EU AI Act, EU type approval beyond UNECE anchors, and PRC intelligent-connected-vehicle rules remain outside scope. Foundation-model behavior is non-stationary: DriveVLM, DriveLM, and V2X-VLM [R40], [R41], [R50] are 2024-2025 systems, and their dominant failure modes may not match deployment-scale failure modes beyond 2026. Finally, the TTT/SAT/CF triad is defended as necessary for legitimate responsibility transfer, not sufficient. Coercion, misleading marketing, unequal access to evidence, and jurisdiction-specific duties may still defeat responsibility transfer even when the engineering gate passes.

### VIII.B. Open Questions

Three open questions follow. First, SAT becomes harder when model-generated rationales enter the HMI. If an in-the-loop VLM hallucinates a plausible explanation and the HMI faithfully relays it, the driver's reliance may not be informed in the §II sense even though the display record is complete. Second, RMMA requires a predeclared actor-channel map $W$, but real supply chains may resist stable weights when OTA updates, map providers, remote operators, and foundation-model vendors change over time. Third, evidence rights remain underdeveloped. Tesla FSD 23V-085 [R32] and Waymo 25E084 [R53] show that fleet-level software remedies can moot driver-level fault, but they do not settle who gets access to the logs needed to contest that conclusion.

These questions point to the next stage of the project: replacing synthetic replay cells with simulator and field-log traces, testing sensitivity of $W$ under realistic ownership structures, and specifying a fail-safe logging interface that is useful to regulators, courts, insurers, and occupants rather than only to the ADS developer.

### VIII.C. Closing Remarks

Passenger L3/L4 handoff is a CPS design problem with legal consequences. SAE J3016 names a fallback-ready user at L3 and system-side fallback at L4, but those labels do not by themselves identify who can act, who knew what, or who controlled the evidence when a handoff fails. The paper's central claim is therefore capability-bounded: an emergency human duty is not dischargeable unless the transfer satisfies TTT, SAT, and CF under platform timing constraints and can be reconstructed from fail-safe logs.

The contribution is to connect that claim across layers. Section II defines the validity gate; Sections III-V explain why emergency takeover and industrial analogies cannot bypass it; Section VI converts the same quantities into RMMA, a margin-based allocation prior for invalid transfers; Section VII assigns humans roles that match consent, semantic judgment, and contestable evidence rather than reflexive collision avoidance. Responsibility design belongs in timing interfaces, authority boundaries, actor-channel maps, and evidence channels before deployment. It should not be improvised later as a binary driver-versus-system label after a crash.

<!-- end of §VIII -->
