<!--
file: 03_engineering.md
section: §III Why Emergency Takeover Fails
status: DRAFT v4 — compressed as evidence chain for §II gate and §VI allocation
target: ≈ 800 words / ~1.2 IEEE double-column pages
last_revised: 2026-05-28
references_used: R03, R04, R07, R14, R15, R16, R17, R18, R19, R20, R21, R23, R25, R29, R30, R32, R38, R39, R52, R53, R55
figures: Fig. 2 (long-tail paradox curves, §III.C)

status_subparts:
  - III opening: DRAFT v2
  - III.A Cognitive Time Budget: DRAFT v2 (compressed)
  - III.B MRM-Geometry Coupling: DRAFT v2 (compressed) [Tab. I]
  - III.C Long-Tail Paradox: DRAFT v2 (compressed) [Fig. 2]
-->

## III. Why Emergency Takeover Fails

The §II gate fails in predictable regimes. Emergency takeover assumes enough time to re-engage, road geometry that permits a fallback maneuver, and a driver who stays responsive through long automation intervals. Under L3/L4 passenger operation, these assumptions often fail together. L3 exposes the problem through takeover requests and transition-demand budgets [R07]; L4 surfaces the same limits at degraded-ODD exits, remote-assistance escalations, UiC moments, and post-MRM boundaries.

---

### III.A. Cognitive Time Budget

The 10-second minimum transition demand of UNECE Regulation 157 [R07] brackets motor recovery, not informed recovery. Merat *et al.* found that lane keeping began to stabilize around 10 seconds after disengagement and required 35 to 40 seconds for full lateral stability [R18]. In public-road data, Pipkorn, Dozza and Tivesten observed that the first saccade after a takeover request went to the instrument cluster, and forward-road attention did not return to manual baseline for about 15 seconds [R23]. A nominal 10-second budget therefore reaches, at best, the onset of control.

The right tail matters more than the median. Zhang *et al.* aggregated 129 takeover studies and found faster takeovers mainly in favorable cases: low urgency, no visual distraction, prior takeover experience, and non-visual alerts [R21]. Fatigue and automation duration shift the distribution in the opposite direction [R20], while planned-handoff studies report longer times than much of the simulator literature [R19]. Lu, Coster and de Winter further show that visual layout awareness can recover in 7 to 12 seconds, but relative-speed judgment may remain unsaturated at 20 seconds [R25]. Thus TTT and SAT are coupled: a window that permits reflexive braking may still fail maneuver selection.

---

### III.B. MRM and Geometry

A feasible maneuver depends on road geometry at $t_0$. ISO 23793-1 distinguishes straight stop, in-lane stop, and road-shoulder stop MRMs, each conditional on a geometric envelope [R04]. UNECE R157 requires an MRM after failed transition but does not require proof that any class is feasible at that instant [R07]. The result is a CF gap: a takeover request can be formally valid in process while no human-reachable maneuver improves on the system MRM.

The cases that drive residual handoff are exactly those where the MRM set shrinks. Gore areas remove shoulder and in-lane envelopes near the attenuator, as in the 2018 Mountain View Tesla crash [R30]. Tunnel mouths remove shoulders just as sensor confidence degrades. Construction zones invalidate static lane models and become SOTIF triggering conditions [R03]. Table I keeps only the controlling geometry logic; admissibility remains a per-instant test over lateral envelope {a<sub>y</sub>, μ, ψ̇} and clearance forecast [R38].

**Tab. I — Geometry-driven MRM feasibility.** A compact map from road geometry to the CF failure mode.

| Road geometry class | MRM effect | CF implication |
|---|---|---|
| Highway merge / diverge (gore) | Straight, in-lane, and shoulder stop can all become infeasible near the gore apex [R30] | Human takeover may add authority without a better action |
| Tunnel / narrow shoulder boundary | Shoulder-stop class disappears while perception confidence may fall | MRM choice must be vehicle-side unless CF is proven |
| Construction or lane-shift zone | Static lane model and clearance forecast can be invalid [R03] | Feasible set $\mathcal{U}_H(t_0)$ must be reconstructed from logs |

---

### III.C. Long-Tail Paradox

As automation absorbs routine driving, Bainbridge's *Ironies of Automation* [R16] leave the human with residual exceptions that are rare, opaque, and least practised. TTT, SAT, and CF deteriorate together: out-of-the-loop time grows [R15], [R20], SA recovery shrinks [R23], [R25], and the MRM envelope degrades on the same surviving cases [R04], [R07]. NHTSA PE25012 [R52] and Waymo 25E084 [R53] illustrate the two tails: common-case supervisor lag and exceptional fleet-level reasoning defects invisible from the cabin. Koopman's heavy-tailed risk framing explains why mileage aggregates cannot resolve this distributional problem [R39].

Fig. 2 summarizes the paradox. Handoff requests become rarer as capability grows, but conditional human reliability on the surviving cases falls faster. A regime reliable on routine scenarios and unreliable on the exceptions automation cannot handle is not a safety net; it is a responsibility-transfer fiction. Section IV identifies which distributed CPS layers control those failed channels, and Section VI converts the same criteria into a responsibility-allocation model.

<figure style="text-align:center; margin:1.6em 0 1em;">
<img src="figures/fig01.png" alt="The long-tail paradox of automation" style="max-width:80%; height:auto;"/>
</figure>

*Fig. 2. The long-tail paradox of automation: handoff request rate (deep-blue) versus conditional human-takeover reliability (crimson) as ADS capability matures. The amber span marks the responsibility-gap regime in §III.C. Qualitative schematic; axes unitless.*

---

<!-- end of §III -->
