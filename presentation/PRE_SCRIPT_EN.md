# CPS Course Project Presentation Script

Topic: Capability-Bounded Responsibility Transfer in L3/L4 Passenger Automated Vehicles

Aligned with: planned `presentation/CPS_pre.pptx` 17-slide deck, with a new regulatory-baseline slide after Slide 1 and a margin-calculation slide after RMMA Definition.

Target duration: about 10.5 minutes

Use note: The English paragraph is the presentation script. The Chinese paragraph is a meaning-aligned rehearsal aid, not a second script to read aloud.

Core line:

> This project asks when an emergency handoff is a real transfer of capability, and when it is only a transfer of blame.

---

## Slide 1. Title

Time: 35 seconds

English:

This project started from a responsibility gap in automated driving. L3 makes that gap visible because the system drives, but the human may still be asked to recover. L4 seems cleaner because the system should handle fallback inside its ODD, but "the system is responsible" is still not a technical allocation. So the question I study is: when fallback fails, was responsibility really transferable, and if not, which system-side channel failed?

中文：

这个项目的起点，是自动驾驶中的一个责任缺口。L3 把这个缺口暴露得很明显：系统在开车，但人仍然可能被要求接管。L4 看起来更清楚，因为系统应该在 ODD 内处理 fallback，但“系统负责”仍然不是一个技术上的责任分配答案。所以我研究的问题是：当 fallback 失败时，责任是否真的可以转移？如果不能，到底是哪一个系统侧通道失败了？

---

## Slide 2. Regulatory Baseline

Time: 45 seconds

English:

The regulatory baseline is useful, but it also shows the gap. In the common SAE/NHTSA framing, Level 3 means the system drives, but the human must be available to take over when requested. Level 4 means that, when the feature is engaged inside its operating domain, the human driver is not needed to operate the vehicle. The UK Automated Vehicles Act goes one step further: for authorised self-driving vehicles, responsibility shifts away from the human user, and entities such as the ASDE and no-user-in-charge operator become central. My project starts from this baseline, then asks a more engineering-specific question: how do we diagnose the failed channel behind that responsibility shift?

中文：

现有规范给了一个很有用的起点，但也暴露了问题。按 SAE/NHTSA 的常见表述，L3 是系统驾驶，但人必须在系统请求时准备接管；L4 是功能在 ODD 内启用时，人类驾驶员不需要操作车辆。英国 Automated Vehicles Act 又进一步说明：对于授权的 self-driving vehicle，责任会从车内人转移出去，ASDE 和 no-user-in-charge operator 这类实体变得关键。我的项目就是从这个 baseline 出发，进一步问一个更工程化的问题：责任转移背后的失败通道到底如何诊断？

---

## Slide 3. Motivating Scenario

Time: 50 seconds

English:

Think about a rainy night near a school construction zone. An L4 robotaxi approaches an intersection. The lead vehicle stops after a temporary traffic signal. There are cones, a school bus, wet pavement, and delayed V2X. The vehicle is not blind: the camera and VLM see the gesture with low confidence, radar sees the lead vehicle and cones, the map still says the lane is open, and remote assistance connects four seconds later. Then the robotaxi brakes too late and makes a low-speed rear-end contact. After the event, the hard question is not only, "Did the car see the hazard?" It is, "Which channel failed?"

中文：

想象一个暴雨夜晚，地点在学校附近的临时施工区。一辆 L4 robotaxi 接近十字路口，前车因为临时交通信号停下，路面有锥桶、校车、积水反光，还有延迟的 V2X 信息。车辆并不是完全“没看见”：camera 和 VLM 低置信度地看到了手势，雷达看到了前车和锥桶，地图仍然显示车道开放，远程协助 4 秒后才接入。最后 robotaxi 制动太晚，发生低速追尾。事故之后，难点不只是“车有没有看到危险”，而是“到底哪个通道失败了？”

---

## Slide 4. System Boundary

Time: 40 seconds

English:

That scenario turns the problem from a driver-versus-vehicle question into a CPS boundary question. The human may provide authority, handle exceptions, or become a forensic witness. But real-time fallback channels sit on the machine side: ADS planning, HMI, DMS, remote operation, maps, V2X, OTA, and logging. These channels have different timing paths, owners, and evidence records. So before I can judge a handoff, I need to know which actor controlled which channel before the incident.

中文：

这个场景把问题从“driver versus vehicle”变成了一个 CPS 边界问题。人可以提供授权、处理例外，或者成为事后证据见证者；但实时 fallback 通道属于机器侧，包括 ADS planning、HMI、DMS、远程操作、地图、V2X、OTA 和 logging。这些通道有不同的时序路径、控制主体和证据记录。所以在判断 handoff 前，必须先知道事故前到底是谁控制了哪个通道。

---

## Slide 5. Validity Criteria

Time: 45 seconds

English:

The first technical test is whether the handoff is valid at all. I use three gates. TTT asks whether there is enough time before the point of no return. SAT asks whether the human actually understands the scene, instead of just hearing an alert. CF asks whether the human still has a useful control option compared with the system's safest fallback action. These gates cannot compensate for each other. A loud warning cannot compensate for no time. Good logs cannot create a useful control option after the situation is already lost. If any gate fails, the handoff should not be treated as a completed responsibility transfer.

中文：

第一个技术判断是：这次 handoff 本身是否有效。我用三个 gate。TTT 判断在不可逆点之前是否还有足够时间；SAT 判断人是否真正理解了场景，而不只是听到了警报；CF 判断人是否还有一个有用的控制选择，能不能比系统自己的安全 fallback 动作更好。这些 gate 不能互相补偿。再响的警报不能补偿没有时间，完整日志也不能在局面已经不可恢复时凭空创造一个可行动作。只要任意一个 gate 失败，这次 handoff 就不应该被视为完成了责任转移。

---

## Slide 6. CPS Timing Grounding

Time: 45 seconds

English:

The timing gate is where this becomes a CPS problem. The timing margin is \(M_T=\Delta t-(L_q+\delta_M)\). \(\Delta t\) is the available horizon, \(L_q\) is human recovery time, and \(\delta_M\) is platform timing slack. That slack is not abstract. In a distributed vehicle stack, time is consumed by network latency, RTOS scheduling jitter, clock drift, stale maps, delayed V2X updates, and log commit delay. A takeover request can look early at the HMI layer but already be late at the control layer.

中文：

timing gate 是这个问题真正变成 CPS 问题的地方。时间裕度写成 \(M_T=\Delta t-(L_q+\delta_M)\)，其中 \(\Delta t\) 是可用 horizon，\(L_q\) 是人的恢复时间，\(\delta_M\) 是平台 timing slack。这个 slack 不是抽象概念。在分布式车端栈里，时间会被网络延迟、RTOS 调度抖动、时钟漂移、过期地图、延迟 V2X 更新和日志提交延迟消耗掉。一个在 HMI 层看起来很早的接管请求，在控制层可能已经晚了。

---

## Slide 7. Long-Tail Regime

Time: 40 seconds

English:

The long-tail point explains why this problem may get sharper as automation improves. Automation removes the easy cases first, so the number of handoffs may go down, but the remaining handoffs become harder. They are more likely to involve bad weather, temporary construction, stale maps, unusual objects, or tight geometry. At the same time, the human gets less practice because the system usually works. The average case improves, but the tail cases become harder to recover from and harder to assign responsibility for.

中文：

long-tail 这个点解释了为什么随着自动化进步，这个问题反而可能更尖锐。自动化会先解决容易场景，所以 handoff 的总数量可能下降，但剩下的 handoff 会更难。它们更可能出现在恶劣天气、临时施工、地图过期、异常物体或几何空间很紧的场景里。同时，因为系统大多数时候都能工作，人类接管练习反而更少。平均情况变好了，但 tail cases 更难恢复，也更难分配责任。

---

## Slide 8. RMMA Definition

Time: 65 seconds

English:

RMMA is the audit layer built on top of the validity gate. RMMA stands for robust minimum-margin attribution. Instead of asking only "valid or invalid," RMMA asks how much margin each required capability had. \(M_T\) is timing: was there enough horizon after human recovery and platform slack? \(M_S\) is awareness: did scene understanding arrive before the useful decision window closed? \(M_C\) is the control-option margin: positive means a better human action existed; negative means the useful action set was already gone. \(M_E\) is evidence: can the event be reconstructed from DSSAD, planner, HMI, DMS, map, OTA, or remote-operation records? RMMA does not average these margins. If the smallest margin is negative, the transfer is invalid.

中文：

RMMA 可以理解为建立在 validity gate 上的 audit layer。RMMA 是 robust minimum-margin attribution。它不只是问“valid 还是 invalid”，而是问每一种必要能力到底还剩多少 margin。\(M_T\) 是 timing，问扣掉人的恢复时间和平台 slack 后 horizon 是否还够；\(M_S\) 是 awareness，问场景理解是否在有效决策窗口关闭前完成；\(M_C\) 可以口头理解为 control-option margin，正值表示人还有更好的动作，负值表示有用动作集合已经消失；\(M_E\) 是 evidence，问事件是否能从 DSSAD、planner、HMI、DMS、地图、OTA 或远程操作记录中重构。RMMA 不做平均，只要最小 margin 为负，transfer 就 invalid。

---

## Slide 9. Margin Calculation

Time: 55 seconds

English:

This worked example shows where the RMMA numbers come from. The hazard and ODD replay give \(t_0\), \(t^\ast\), and \(\Delta t\). The human-factors and platform timing model gives \(L_q\) and \(\delta_M\). HMI and DMS reconstruction gives \(\tau_{\mathrm{SAT}}\). Planner and MRM replay give the fallback and human-action costs, and the log stack gives the evidence score. After substitution, timing is negative: \(M_T=3.0-(8.0+1.3)=-6.3\) seconds. Awareness is positive: \(M_S=(2.0+8.0)-8.0=+2.0\) seconds. Control is negative because lower cost is better, and \(M_C=4.0-4.8-0.3=-1.1\). Evidence is positive: \(M_E=0.95-0.90=+0.05\). So the margin vector contains two failed channels, timing and control. Since the minimum margin is below zero, \(V(t_0)=0\): there is no valid human takeover duty at this trigger.

中文：

这个 worked example 主要说明 RMMA 的数值不是凭空给的。hazard 和 ODD trace replay 给出 \(t_0\)、\(t^\ast\) 和 \(\Delta t\)；human-factors 和 platform timing model 给出 \(L_q\) 和 \(\delta_M\)；HMI/DMS reconstruction 给出 \(\tau_{\mathrm{SAT}}\)；planner 和 MRM replay 给出 fallback cost 和 human-action cost；日志系统给出 evidence score。代入之后，timing 是负的：\(M_T=3.0-(8.0+1.3)=-6.3\) 秒。awareness 是正的：\(M_S=(2.0+8.0)-8.0=+2.0\) 秒。control 是负的，因为 cost 越低越好，所以 \(M_C=4.0-4.8-0.3=-1.1\)。evidence 是正的：\(M_E=0.95-0.90=+0.05\)。因此这个 margin vector 里有两个失败通道，timing 和 control。最小 margin 小于零，所以 \(V(t_0)=0\)：在这个 trigger 上，人类接管义务不成立。

---

## Slide 10. Allocation Layer

Time: 65 seconds

English:

After validity comes allocation. If RMMA rejects a transfer, the model first builds a first-pass responsibility map. Negative margins become a failure vector, \(\Phi\), which says which channels failed: time, awareness, control, evidence, or a mixture. Then RMMA uses a predeclared actor-channel map, \(W\). For L4, this is the critical step. If the passenger is not the emergency driver, the system side still has to be decomposed. Timing may point to planning latency, ODD policy, remote assistance, map freshness, or V2X delay. Awareness may point to HMI or DMS. Control may point to fallback planning. Evidence may point to DSSAD, planner logs, or remote-operation storage. \(W\) should be part of the safety case before deployment. \(A\) is not a court judgment; it is a technical audit score.

中文：

validity 之后就是 allocation。如果 RMMA 判定 transfer invalid，模型会先构建一个 first-pass responsibility map。负 margin 会转成 failure vector \(\Phi\)，说明失败通道是 time、awareness、control、evidence，还是多个通道混合失败。然后 RMMA 使用预先声明的 actor-channel map \(W\)。对 L4 来说，这一步非常关键：如果乘客不是 emergency driver，那么系统侧仍然需要被拆解。timing 可能指向 planning latency、ODD policy、远程协助、地图新鲜度或 V2X 延迟；awareness 可能指向 HMI 或 DMS；control 可能指向 fallback planning；evidence 可能指向 DSSAD、planner logs 或远程操作存储。\(W\) 应该在部署前写入 safety case。\(A\) 不是法院判决，而是技术审计分数。

---

## Slide 11. Functional Validation

Time: 50 seconds

English:

The first validation step is synthetic replay, used as a controlled unit test for the model logic. The setup creates one thousand noisy replay events: valid transfers, single-channel failures, and mixed failures. Because the ground truth is known, I can ask whether RMMA rejects invalid transfers and recovers the failed channels. The ablations test the model design. If I replace the minimum gate with average fusion, positive margins can hide one negative safety condition. If I remove the evidence margin, the model may accept a transfer that cannot actually be audited. If I choose \(W\) after the event, allocation becomes unstable. This is not a crash-rate experiment; it is a model-logic stress test under noise.

中文：

第一步验证是 synthetic replay，可以理解为模型逻辑的 controlled unit test。实验构造了 1000 个带噪声的 replay events，包括 valid transfer、单通道失败和 mixed failure。因为 ground truth 已知，所以可以直接问：RMMA 是否能拒绝 invalid transfer，并恢复出失败通道？消融实验测试模型设计是否必要。如果把 minimum gate 换成 average fusion，正 margin 可能掩盖一个负的安全条件；如果去掉 evidence margin，模型可能接受一个无法审计的 transfer；如果事故后再选择 \(W\)，allocation 会变得不稳定。这不是 crash-rate experiment，而是在噪声下测试模型逻辑。

---

## Slide 12. CARLA Trace Setup

Time: 55 seconds

English:

The second validation step moves closer to deployment. The practical question is whether RMMA quantities can be extracted from simulator traces, or whether they remain paper variables. The setup uses CARLA 0.9.16 on Town10HD_Opt, running on a Lenovo Legion R7000P-class laptop with an RTX 4070 Laptop GPU. There are eight scenario families, ten seeds per family, eighty raw logs, and 25,680 trace rows. On a laptop-class GPU, I could not honestly claim a sensor-heavy ADS benchmark. So I used waypoint-based kinematic replay and focused on what RMMA needs: obstacle horizon, ODD-exit horizon, TOR timing, HMI state, control proxy, and log completeness. Here, \(\Delta t\) is trace-derived, not a hand-filled label.

中文：

第二步验证更接近部署问题。实际问题是：RMMA 的这些变量能不能从 simulator trace 中提取出来，还是只能停留在论文公式里？实验使用 CARLA 0.9.16 和 Town10HD_Opt，运行在 Lenovo Legion R7000P-class laptop 上，GPU 是 RTX 4070 Laptop GPU。数据包括 8 类 scenario families，每类 10 个 seeds，总共 80 个 raw logs 和 25,680 行 trace。由于是 laptop-class GPU，我不能把它包装成 sensor-heavy ADS benchmark，所以采用 waypoint-based kinematic replay，专注于 RMMA 需要的量：obstacle horizon、ODD-exit horizon、TOR timing、HMI state、control proxy 和 log completeness。这里的 \(\Delta t\) 是 trace-derived 的，不是手工填的标签。

---

## Slide 13. CARLA Trace Result

Time: 50 seconds

English:

The clearest CARLA result compares two cases through the same pipeline. On the left, the handoff is valid: the trigger arrives early enough, the margins stay nonnegative, and the transfer passes the gate. On the right, the obstacle-driven takeover request is late: the vehicle is already too close to the hazard, the timing margin turns negative, and RMMA rejects the transfer. The point is not that one case was manually labeled valid and the other invalid. Both go through the same path: trace, horizon reconstruction, RMMA margins, and then the minimum gate. That is trace-to-margin replay.

中文：

最直观的 CARLA 结果，是用同一个 pipeline 对比两个 case。左边是 valid handoff，trigger 足够早，margin 保持非负，因此 transfer 通过 gate。右边是 obstacle-driven late TOR，车辆已经离 hazard 太近，timing margin 变成负值，RMMA 拒绝 transfer。重点不是我手工把一个 case 标成 valid、另一个标成 invalid，而是两个 case 都走同一路径：trace、horizon reconstruction、RMMA margins，然后进入 minimum gate。这可以理解为 trace-to-margin replay。

---

## Slide 14. Experiment Summary

Time: 45 seconds

English:

The model gives a quantitative answer to when a human takeover duty is technically active. It is active only when \(V(t_0)=1\), meaning all four margins are nonnegative: enough time, enough scene understanding, a useful control option, and enough evidence to reconstruct the event. If any margin is negative, the model does not treat emergency fallback as a human duty. In the CARLA traces, this condition holds for only 10 of 80 cases, all from the valid-handoff family. The other 70 cases fail at least one margin, so the model keeps fallback responsibility system-side and then reports a first-pass responsibility map: about 36% ADS developer, 23% fleet operator, 19% infrastructure/logging, 16% OTA/map, and 6% HMI/DMS over the invalid cases.

中文：

模型本身给出了一个量化答案：什么时候人类接管义务在技术上成立？只有当 \(V(t_0)=1\) 时才成立，也就是四个 margin 全部非负：时间足够、场景理解足够、仍然存在有用控制选择，并且证据足够重构事件。只要任意一个 margin 为负，模型就不把 emergency fallback 当作人类义务。在 CARLA traces 中，这个条件只有 10/80 成立，且全部来自 valid-handoff family。其余 70 条至少有一个 margin 失败，因此 fallback responsibility 保留在 system-side，然后模型给出 first-pass responsibility map：在 invalid cases 中平均约为 ADS developer 36%、fleet operator 23%、infrastructure/logging 19%、OTA/map 16%、HMI/DMS 6%。

---

## Slide 15. Takeaways

Time: 40 seconds

English:

There are three main takeaways. First, handoff validity is non-compensatory: time, awareness, useful control options, and evidence completeness cannot be averaged into responsibility. Second, a human takeover duty is technically defensible only after the gate passes. If the gate fails, fallback responsibility should remain system-side. Third, RMMA gives a technical way to diagnose the failed channel through a predeclared safety-case structure.

中文：

这里有三个主要 takeaway。第一，handoff validity 是 non-compensatory 的，时间、awareness、有用控制选择和 evidence completeness 不能被平均成责任。第二，人类接管义务只有在 gate 通过之后才有技术基础；如果 gate 失败，fallback responsibility 应该留在 system-side。第三，RMMA 提供了一种技术方式，通过预先声明的 safety-case structure 来诊断失败通道。

---

## Slide 16. Limitations and Future Works

Time: 65 seconds

English:

The current experiments validate the replay-to-margin-to-allocation pipeline. They do not prove real-world crash rates or replace closed-loop ADS safety validation. There is also a hardware and vehicle-integration bottleneck. In real deployment, RMMA depends on synchronized timestamps, sensor and ECU bus latency, HMI and DMS timing, compute load, DSSAD bandwidth, storage commit delay, and fail-safe logging under faults. So the next step is not only a better simulator. It is hardware-in-the-loop and eventually vehicle-log replay with real timing interfaces. For L4 systems, RMMA could support ASDE safety cases, ODD-exit playbooks, MRM design, remote-assistance procedures, OTA/map/V2X responsibility channels, fail-safe logging, and evidence-access policy. The value is to make the system-side responsibility boundary computable before deployment.

中文：

当前实验验证的是 replay-to-margin-to-allocation pipeline。它不证明真实世界 crash rate，也不能替代 closed-loop ADS safety validation。另外，这个模型还存在硬件和车端集成瓶颈。真实部署中，RMMA 依赖同步时间戳、sensor 和 ECU bus latency、HMI/DMS timing、compute load、DSSAD bandwidth、storage commit delay，以及故障情况下的 fail-safe logging。因此下一步不只是做更好的 simulator，而是 hardware-in-the-loop，最终走向带真实 timing interfaces 的 vehicle-log replay。对于 L4 系统，RMMA 可以支持 ASDE safety cases、ODD-exit playbooks、MRM design、remote-assistance procedures、OTA/map/V2X responsibility channels、fail-safe logging 和 evidence-access policy。它的价值是在部署前让系统侧责任边界变得可计算。

---

## Slide 17. Thank You

Time: 20 seconds

English:

Thank you. The final message is this: the future human role is not to be a last-second emergency actuator. The machine should own the real-time fallback channels it controls, and CPS design should make that boundary visible before an incident, not after it.

中文：

谢谢。最后我想留下的一句话是：未来人的角色不应该是最后一秒的 emergency actuator。机器应该承担它实际控制的实时 fallback 通道，而 CPS design 应该在事故发生前就把这个边界显示出来，而不是事故发生后再解释。
