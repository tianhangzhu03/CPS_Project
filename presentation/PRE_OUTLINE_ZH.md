# CPS Course Project Presentation Outline 中文版

主题：Capability-Bounded Responsibility Transfer in L3/L4 Passenger Automated Vehicles

当前 PPT 对齐说明：

- 计划在 `presentation/CPS_pre.pptx` 的 Slide 1 后新增一页 regulatory baseline，并在 RMMA Definition 后新增一页 worked calculation，因此正式讲稿现在按 17 页准备；中英对照正式讲稿以 `presentation/PRE_SCRIPT_EN.md` 为准。
- 计划页序：
  1. Title
  2. Regulatory Baseline
  3. Motivating Scenario
  4. System Boundary
  5. Validity Criteria
  6. CPS Timing Grounding
  7. Long-Tail Regime
  8. RMMA Definition
  9. Margin Calculation
  10. Allocation Layer
  11. Functional Validation
  12. CARLA Trace Setup
  13. CARLA Trace Result
  14. Experiment Summary
  15. Takeaways
  16. Limitations and Future Works
  17. Thank You
- 旧的 13 页备稿仍可作为内容参考，但做 PPT 和练口播时不要再按旧页号引用。
- 建议把 Slide 11 的 "Functional test, not crash rate" 改成 "Model-logic stress test under noise"，把 Slide 12 的 "Not closed-loop ADS proof" 改成 "Trace-derived RMMA margins"，这样视觉上不会反复削弱实验价值。

建议时长：正式版约 10.5 分钟。若老师允许，可以自然扩展到 11 分钟；若必须压到 8 分钟，删去 Slide 6，并把 Slide 9 的计算例子合并进 Slide 8 口播。

规范依据和讲法：

- SAE / NHTSA 的等级逻辑可以这样讲：L3 engaged 时系统执行驾驶任务，但人需要在系统请求时恢复接管；L4 engaged 时系统在限定 ODD 内负责驾驶，乘员不需要持续参与驾驶。
- UNECE R157 这类 L3 ALKS 规则说明 transition demand 和 minimum-risk manoeuvre 是真实监管问题，不是 paper 自己想出来的 takeover 场景。
- 英国 Automated Vehicles Act 2024 已经把 ASDE、user-in-charge、no-user-in-charge operator 这类角色写入监管框架，说明 L4/更高等级的核心问题不是“乘客还要不要紧急开车”，而是系统侧谁对 self-driving behavior、运营、证据和合规负责。
- Law Commission 对 remote driving 的建议说明远程协助/远程驾驶也不是万能 fallback，需要独立的授权、通信和责任边界。
- 因此 presentation 里要避免说“L4 也需要乘客接管”。更准确的说法是：L4 不应把 DDT fallback 默认交给乘客；RMMA 在 L4 场景中的价值是证明这种转移何时无效，并帮助车企、ASDE、fleet operator、OTA/map provider、remote assistance 和 logging system 做系统侧责任诊断。

核心主线：

> 我的论文不是在问“人类要不要留在自动驾驶系统里”，而是在问：当 L3/L4 自动驾驶把一个紧急场景交给人时，这个交接在技术上是否真的有效？如果无效，责任不应默认落到车内人身上，而应根据时间、态势理解、控制可行性和证据完整性，把失败通道映射回控制这些通道的系统侧 actor。

演讲口径：

- 开头要先说明为什么同时讨论 L3 和 L4：
  - L3 的核心问题是人类 fallback-ready user 是否真的有能力接管。
  - L4 的核心不是让乘客继续做 emergency driver；按 SAE J3016 的逻辑，L4 engaged feature 不应要求人类接管 DDT fallback。
  - 但 L4 仍然有 ODD 边界、degraded-ODD exit、remote assistance、user-in-charge / no-user-in-charge、post-MRM override、日志缺失和 OTA/地图/远程运营责任分配问题。
  - 因此本文的模型在 L3 中判断“能不能把责任转给人”，在 L4 中更多用于证明“为什么不能把责任转给乘客”，并为 ASDE/车企/车队/OTA/地图/远程运营/日志系统之间的内部责任分配提供技术基础。
- CARLA V3 的正面价值是 trace-derived instantiation：证明 RMMA 的关键输入可以从仿真 trace 中得到，而不是只靠手工设定。
- 实验主要验证 decision gate、margin reconstruction 和 allocation logic。限制只在 conclusion / Q&A 中集中说明一次，主线里优先讲清楚实验正面价值。
- 最重要的展示动图：Option B。Option A 用来解释 delta_t 是 trace-derived。

---

# 最终可粘贴版：英文 Slide 文字 + 中文口播稿

图片使用原则：论文原图是主证据，`figures/presentation/` 保存 presentation 优化图。不要只用 presentation 图，否则会丢掉 paper 的技术连续性。

论文原图对应关系：

- Paper Fig. 1 handoff gate: `figures/paper/fig03.png`
- Paper Fig. 2 long-tail regime: `figures/paper/fig01.png`
- Paper Fig. 3 distributed CPS stack: `figures/paper/fig02.png`
- RMMA model asset: `figures/paper/fig04.png`
- Experimental validation summary: `figures/paper/fig05_validation.png`
- CARLA simulator screenshots: `figures/paper/fig06_carla_snapshots.png`

Presentation extra 图对应关系（前面的文件名可以保留，不需要为了页号改名）：

- Official Slide 3 story image: `figures/presentation/slide02_l4_rainy_rear_end_story.png`
- Official Slide 5 gate image: `figures/presentation/slide04_ttt_sat_cf_gate.png`
- Official Slide 8 margin image: `figures/presentation/slide07_rmma_margin_state.png`
- Official Slide 9 worked calculation: `figures/presentation/slide09_rmma_margin_worked_solution.png` 或 `figures/presentation/slide09_rmma_margin_worked_solution.pdf`
- Official Slide 10 allocation image: `figures/presentation/slide08_actor_channel_allocation.png`

PPT 制作口径：

- 正式 slide 标题以本节短标题为准；后面的详细备稿标题保留论文式表达，只用于理解和 Q&A。
- 每页上屏 bullet 建议控制在 3-5 条；这里给出的 bullet 可以直接复制，不需要整句化。
- Slide 8-10 是模型核心，可以稍微高密度；其他页尽量让图承担叙事，文字只做锚点。
- 论文原图至少应复用 Paper Fig. 1、Fig. 2、Fig. 3、validation summary 和 CARLA screenshots；extra 图只作为更适合演示的重绘或分解。
- Slide 3 和 Slide 5 不应重复使用完整 CPS stack：Slide 3 讲 actor/system boundary，Slide 5 讲 timing-budget erosion。
- CARLA 部分：Slide 12 讲 setup，Slide 13 讲 Option B 对照，Slide 14 用 paper figure 总结实验结果。
- 标题采用结构化命名，负责标识论证步骤；具体观点放在 bullet 和口播里。

## Slide 1

English title:

> Project Framing

On-slide text:

- Handoff = conditional responsibility transfer
- L3: test human fallback capability
- L4: audit system-side fallback
- Human-agent CPS boundary

Recommended visual:

- Minimal title slide; no figure, or small thesis strip using `figures/paper/fig03.png` as a subtle preview.

中文口播稿：

> 我的主题是 L3/L4 自动驾驶中的 capability-bounded responsibility transfer。核心观点是：紧急接管不能被当成默认安全机制，而应该被看成一次有条件的责任转移。L3 里我要问的是，人类 fallback-ready user 是否真的有时间、有理解、有控制能力。L4 里我不是说乘客还要做 emergency driver，而是说当 ODD exit、remote assistance、地图、V2X、日志或 planner 出问题时，我们需要一个技术框架把失败通道分配回系统侧 actor。

## Slide 2

English title:

> Motivating Scenario

On-slide text:

- Rainy school-zone robotaxi
- Conflicting VLM / radar / map / V2X
- Remote assistance queued: 00:04
- Low-speed rear-end contact
- Which channel failed?

Recommended visual:

- Main: `figures/presentation/slide02_l4_rainy_rear_end_story.png`
- Do not add the CPS stack inset here; Slide 3 will introduce the stack cleanly.

中文口播稿：

> 想象一个更贴近未来真实部署的场景：暴雨夜间，一辆 L4 robotaxi 经过学校附近的临时施工路口。前车因为交通指挥员手势突然急停，路边有锥桶、校车和应急车辆优先信号。车端 camera/VLM 看到手势但置信度下降，雷达看到前车和锥桶，HD map 还显示原车道开放，V2X 有延迟，remote assistance 4 秒后才接入。最后车辆低速追尾。这个问题不是“系统完全没看见”，而是系统看到了很多互相冲突的信号。事故后真正难的问题是：到底是感知解释错了、地图 stale、V2X 延迟、remote assistance 太慢、planner policy 错了，还是日志没有保住证据？

## Slide 3

English title:

> System Boundary

On-slide text:

- SAE labels name roles
- Failure channels cross actors
- Humans: authority / exceptions / witness
- System actors: ADS / HMI / remote / map / logs

Recommended visual:

- Main: `figures/paper/fig02.png`
- Use this paper figure directly; this slide answers "who is inside the CPS boundary?"
- Do not add timing-callout overlays here; reserve timing erosion for Slide 5.

中文口播稿：

> 这一页只回答 system boundary，不讨论时间裕度。SAE 等级能告诉我们 L3 和 L4 的基本角色差异，但它不能直接回答 failure moment 里谁真的控制了哪条通道。真实系统不是单一 controller，而是 ADS、HMI、DMS、remote operation、OTA、map、V2X 和 logging stack 的分布式 CPS。所以我的问题不是 driver versus vehicle，而是每个失败通道落在哪个 actor 的控制边界内。

## Slide 4

English title:

> Validity Criteria

On-slide text:

- TTT: enough time
- SAT: enough scene understanding
- CF: feasible better action
- Any failed gate blocks transfer

Recommended visual:

- Preferred: `figures/paper/fig03.png`
- Alternative if the slide feels crowded: `figures/presentation/slide04_ttt_sat_cf_gate.png`
- Do not use both full-size on the same slide.

中文口播稿：

> 论文前半部分先定义 valid handoff gate。TTT 问时间够不够，SAT 问人是否真正理解了危险，而不只是听到了警报，CF 问人在这个时刻是否还有一个动作能比系统自己的 minimum-risk maneuver 更好。三者必须同时成立。只要有一个 gate 失败，这次 transfer 就不能被当成完整的人类责任转移。

## Slide 5

English title:

> CPS Timing Grounding

On-slide text:

- \(M_T=\Delta t-(L_q+\delta_M)\)
- \(\delta_M\): platform timing slack
- latency / jitter / clock drift
- stale map / V2X
- log commit delay

Recommended visual:

- Main: create a simple timing-budget strip in PPT.
- Suggested layout: \(\Delta t\) bar on top; \(L_q+\delta_M\) bar below; red remainder if margin is negative.
- Optional small paper anchor: crop only the timeline portion of `figures/paper/fig03.png`.
- Do not reuse the full `figures/paper/fig02.png` stack on this slide.

中文口播稿：

> 现在从“谁在系统边界内”转到“时间裕度怎么被平台实现吃掉”。这里不再重复 stack 图，而是看 \(M_T=\Delta t-(L_q+\delta_M)\)。\(\Delta t\) 是名义可用时间，\(L_q\) 是人类恢复时间，\(\delta_M\) 是平台 timing slack。网络延迟、RTOS jitter、clock drift、地图或 V2X 过期、日志提交延迟都会进入 \(\delta_M\)，所以一个看似提前发出的 TOR，在真实 timing interface 下可能已经没有足够有效裕度。

## Slide 6

English title:

> Long-Tail Regime

On-slide text:

- Fewer routine handoffs
- Harder residual cases
- Lower conditional reliability
- Wider responsibility gap

Recommended visual:

- Main: `figures/paper/fig01.png`
- This is a paper figure and should not be dropped; it explains the trend argument visually.

中文口播稿：

> 自动驾驶能力越强，handoff request 会越少，但剩下的 handoff 往往更难。系统能处理常规场景以后，留给人的多半是低频、高复杂、时间紧、几何上不可恢复的边界情况。所以未来不是简单地“系统更强，人更安全”，而是 residual handoff 的责任 gap 会变得更尖锐。

## Slide 7

English title:

> RMMA Definition

On-slide text:

- Logs and traces -> signed margins
- \(M_T\): time
- \(M_S\): awareness
- \(M_C\): normalized control
- \(M_E\): evidence
- \(\min M < 0\): invalid transfer

Recommended visual:

- Main for presentation: `figures/presentation/slide07_rmma_margin_state.png`
- Backup / paper continuity: `figures/paper/fig04.png`
- Use Slide 7 for margin-state half of the RMMA model.

中文口播稿：

> RMMA 的第一步，是把前面的 TTT/SAT/CF 变成可以从 replay evidence 里计算的 signed margins。\(M_T\) 看 timing，\(M_S\) 看 awareness，\(M_C\) 看归一化后的 control feasibility，\(M_E\) 看 evidence completeness。这里最重要的是 minimum gate：validity 不能做平均。一个正的 evidence margin 不能补偿负的 control margin，一个看起来很长的 lead time 也不能补偿 awareness 没有完成。只要最小 margin 小于零，transfer 就 invalid。

## Slide 8

English title:

> Allocation Layer

On-slide text:

- \(\Phi\): failed channels
- \(W\): predeclared actor-channel map
- Columns normalized before deployment
- \(A\): technical allocation prior
- Not a court judgment

Recommended visual:

- Main for presentation: `figures/presentation/slide08_actor_channel_allocation.png`
- Backup / paper continuity: `figures/paper/fig04.png`
- Use Slide 8 for allocation half of the RMMA model.

中文口播稿：

> 当 minimum gate 判定 invalid 后，RMMA 不直接输出“谁违法”或者“谁赔偿”。它先把负 margin 转成 failure vector \(\Phi\)，再用部署前声明的 actor-channel map \(W\)，把 time、awareness、control、evidence 这些失败通道映射到控制它们的 actor。这里 \(W\) 的每一列都要归一化，表示某一个失败通道内部的控制权如何分配。最后得到的 \(A\) 是 technical allocation prior：它支持 safety case 和事故审计，但不替代法院判决。正式版现在把 worked case 单独放在 RMMA Definition 后面，用一页计算流程图讲清 margin 是怎么算出来的；allocation 页只负责解释 \(\Phi\)、\(W\) 和 \(A\)。

## Slide 9

English title:

> Functional Validation

On-slide text:

- 1,000 noisy replay events
- Known valid / invalid ground truth
- Mixed channel failures
- Ablations: gate, evidence, \(W\)
- Model-logic test under noise

Recommended visual:

- Main: compact ablation table from paper Table III.
- Optional static support: `figures/paper/fig05_validation.png` only if you want to preview the experimental section.

中文口播稿：

> Synthetic replay 可以理解成 RMMA 的 controlled unit test。我们构造一批已知 ground truth 的 replay events：有些 valid，有些故意让 time、awareness、control、evidence 失败，还有 mixed failure。然后加入 measurement noise，模拟时间戳误差、DMS/HMI 识别误差、planner reconstruction error 和日志不完整。消融实验的作用是检查模型设计是否必要：比如 average fusion 会让正 margin 掩盖负 margin，no evidence margin 会放过不可审计的 transfer，post-hoc \(W\) 会造成事故后调参。

## Slide 10

English title:

> CARLA Trace Setup

On-slide text:

- CARLA 0.9.16, Town10HD_Opt
- Lenovo Legion R7000P-class laptop
- NVIDIA RTX 4070 Laptop GPU
- 8 scenario families x 10 seeds
- 80 logs, 25,680 trace rows
- Fixed step: 0.05 s
- Trace extraction pipeline

Recommended visual:

- Main: `figures/carla_v3/animations/gif_v3_option_a_obstacle_horizon.gif`
- Paper continuity inset: `figures/paper/fig06_carla_snapshots.png`
- If GIF playback is risky, use `figures/paper/fig06_carla_snapshots.png`.

中文口播稿：

> CARLA V3 的作用是把 RMMA 的输入从“论文变量”落到可观测 trace 上。实验平台是 CARLA 0.9.16，地图使用 Town10HD_Opt，运行在 Lenovo Legion R7000P-class laptop 上，GPU 是 NVIDIA RTX 4070 Laptop GPU。数据规模是 8 个 scenario families，每类 10 个 seeds，总共 80 个 raw logs 和 25,680 行 trace，固定步长是 0.05 秒。这里的定位是 hardware-constrained trace-extraction pilot：它适合验证 horizon、TOR timing、HMI state、control proxy 和 log completeness 能否进入 RMMA pipeline，并展示 \(\Delta t\) 和 gate result 如何从仿真运行轨迹中产生。

## Slide 11

English title:

> CARLA Trace Results

On-slide text:

- Valid case: margins stay nonnegative
- Late TOR: timing margin turns negative
- Same pipeline, different trace
- Gate result follows data
- Best main experiment visual

Recommended visual:

- Main: `figures/carla_v3/animations/gif_v3_option_b_valid_vs_invalid.gif`
- Static evidence: `figures/paper/fig05_validation.png`
- Platform context: `figures/paper/fig06_carla_snapshots.png`

中文口播稿：

> Option B 是最适合放在 presentation 主体里的实验图。左边是 valid handoff，触发足够早，margin 非负；右边是 obstacle-driven late TOR，障碍物已经很近，时间 margin 变负，所以 RMMA 判定 invalid。重点是两个 case 走的是同一个 pipeline：CARLA trace 到 horizon，到 TOR timing，到 margins，再到 validity。不同结果来自不同 trace，而不是硬编码标签。

## Slide 12

English title:

> Validation Summary

On-slide text:

- 80 CARLA traces across 8 families
- Valid family accepted: 1.00
- Invalid families rejected: 0.00
- 52 obstacle hazards / 28 ODD-exit hazards
- Mixed failures -> shared allocation
- Same equations across synthetic and CARLA traces

Recommended visual:

- Main: `figures/paper/fig05_validation.png`
- Optional small inset if space allows: `figures/paper/fig06_carla_snapshots.png`
- Use this slide as the static result summary after the Option B animation.

中文口播稿：

> 这一页把实验结果收束起来。前两页展示 CARLA setup 和 Option B 的动态过程，这一页回到 paper figure。`fig05_validation.png` 的 Panel A 展示不同 scenario family 下的 signed RMMA margins，Panel B 展示 80 条 trace 的 hazard source 和 gate coverage。结果上，valid handoff family 被接受，invalid families 都被拒绝；52 条 trace 来自 obstacle horizon，28 条来自 ODD-exit horizon。mixed-failure cases 也不是被压成单一原因，而是进入 shared allocation。这个结果有意义的地方在于：RMMA 不是只对手工标签工作，而是可以从 simulator trace 中重建 margin，并且对不同失败通道给出不同 gate 结果和 allocation prior。

## Slide 13

English title:

> Takeaways

On-slide text:

- Validity is non-compensatory
- Invalid transfer stays system-side
- RMMA maps failed channels to actors
- L4: ASDE / fleet / remote / OTA-map / logging
- Next: closed-loop stack + field-log replay
- Governance: predeclared \(W\), fail-safe logs

Recommended visual:

- No new figure required.
- Small footer strip can reuse `figures/paper/fig04.png` or the Slide 7/8 extra figures if the final slide feels too empty.

中文口播稿：

> 最后总结三点。第一，handoff validity 是 non-compensatory 的，时间、态势理解、控制可行性和证据完整性不能互相平均抵消。第二，如果 transfer invalid，责任不应默认落到车内人身上，而应保留在 system-side。第三，RMMA 把 failed channels 映射到 accountable actors，是一个 safety-case evidence structure 和 post-incident audit prior。当前实验已经验证 replay-to-margin-to-allocation pipeline；更高一级的验证应接入闭环 planner 和 perception stack，加入真实 HMI/DMS latency，做 field-log replay，把 \(W\) 写进 ASDE safety case，并设计 fail-safe logging 和 evidence-access policy。对未来 L4 来说，RMMA 可以帮助 ASDE、fleet、remote operation、OTA/map provider 和 logging system 在部署前定义责任边界，而不是事故后再临时解释。

---

## Slide 1. Project Framing

时间：40 秒

画面建议：

- 标题：Capability-Bounded Responsibility Transfer in L3/L4 Passenger Automated Vehicles
- 中间一句 thesis：
  - "Emergency handoff is not a default safety mechanism."
- 底部两列：
  - L3: test whether human fallback is dischargeable
  - L4: audit failed fallback and allocate system-side channels

讲稿：

> 我的 project 主题是 L3/L4 passenger automated vehicles 中的 capability-bounded responsibility transfer。核心 thesis 很简单：emergency handoff 不能被当作默认安全机制，而应该被看成一次有条件的责任转移。只有当人真的有时间理解场景、有能力采取有效动作，并且事后证据能够重构时，责任才有技术基础转移给人。
>
> 这里我先澄清 L3 和 L4 的区别。L3 的问题是 fallback-ready user 是否真的有能力接管。L4 不是说乘客还要做 emergency driver；L4 engaged feature 本应由系统完成 DDT fallback。本文把 L4 放进来，是因为 L4 仍然有 ODD exit、remote assistance、UiC/NUiC boundary、post-MRM dispute 和日志责任问题。我的模型在 L4 中主要用于证明 passenger fallback 不应被默认假设，并帮助把失败通道分配回 ASDE、车队、OTA/map、remote operation 或 logging system。

这一页的目的：

- 先给主题和 thesis，不让听众一开始陷入案例细节。
- 提前化解 “L4 为什么还讨论 handoff” 这个潜在质疑。

评分亮点：

- 明确问题来自 CPS timing + human-in-the-loop，不只是法律讨论。
- 说明模型对未来 L4 的价值：不是要求乘客接管，而是支持系统侧责任诊断和内部 accountability allocation。

---

## Slide 2. Motivating Scenario

时间：50 秒

画面建议：

- 左侧：暴雨夜间的 L4 robotaxi 场景，十字路口临时施工、前车急停、校车/应急车辆、临时交通指挥员、锥桶改道，最终发生低速追尾。
- 右侧：责任链条：
  - VLM scene interpretation
  - HD map / V2X freshness
  - remote assistance latency
  - OTA policy / fleet rule
  - DSSAD / planner / HMI logs
- 中间问题：
  - "The vehicle saw many signals. Which actor owned the wrong one?"
- 底部三行 research questions：
  - When is emergency handoff technically valid?
  - When should responsibility remain system-side?
  - How can logs support allocation after failure?

建议使用的 paper 依据：

- §IV Fig. 3：distributed L3/L4 passenger-AV stack，用来说明为什么不是单一 controller。
- §II Fig. 1 / Eq. (1)：handoff validity gate，只作为后续铺垫，不在这一页展开。

讲稿：

> 精简讲法：暴雨夜间，一辆 L4 robotaxi 接近学校附近的施工十字路口。前方车辆因为临时交通指挥员手势突然急停，路口还有锥桶、校车和一条 V2X 应急车辆优先信息。摄像头看到了手势但置信度下降，雷达看到了前车和锥桶，HD map 还显示原车道开放，V2X 消息又有延迟。系统不是完全看不见，而是看到了太多冲突信息。planner 选择继续低速跟车，remote assistance 4 秒后才接入，最后 robotaxi 制动太晚，发生低速追尾。
>
> 事后监管方要问：这是 VLM 误读手势，地图过期，V2X stale，remote assistance 太慢，还是 planner fallback policy 错了？乘客并不承担实时 DDT fallback；如果关键日志还缺一段，责任就更难界定。
>
> 这就是我的 motivating question：未来更强的传感器不会自动消除责任问题，它会把问题从“有没有看见”变成“谁解释、谁更新、谁控制、谁留证”。所以我需要一个模型判断 handoff/fallback 边界是否 valid，并在无效时把失败通道留在 system-side。

完整备稿：

> 我想用一个更像真实事故复盘的故事说明问题。暴雨夜间，一辆 L4 robotaxi 在学校附近接单，接近一个临时施工十字路口。原来的右转车道被锥桶封掉，前方车辆因为交通指挥员手势突然急停，旁边还有校车和应急车辆。车上摄像头看到了手势但置信度下降，雷达看到了前车、锥桶和行人，V2X 收到一条应急车辆优先信息，HD map 却仍然显示原来的车道开放。系统不是“什么都没看见”，相反，它看见了太多彼此冲突的信号。
>
> 这时 planner 选择继续低速跟车，remote-assistance 队列里有人 4 秒后才接入，OTA policy 对“暴雨 + 校车 + 施工指挥员 + V2X stale update”这个组合没有明确规则。几秒后前车急停，robotaxi 制动太晚，发生低速追尾。事故不一定严重，但责任很难界定：到底是 VLM 误读了手势，地图过期，V2X 消息 stale，remote assistance 太慢，还是 planner fallback policy 错了？乘客并不承担实时 DDT fallback；如果关键 planner 或 DSSAD 日志又缺一段，责任就更难界定。
>
> 这个故事的关键是：未来更强的视觉和传感器不会自动消除责任问题，它会把问题从“有没有看见”变成“谁解释了场景、谁更新了地图、谁控制 remote assistance、谁保存了证据”。这就引出三个 research questions：第一，什么样的 handoff 或 fallback 边界在技术上才算 valid？第二，如果乘客不是 DDT fallback actor，责任如何留在 system-side？第三，事故后我们能不能用 logs 和 trace 判断到底是 timing、awareness、control 还是 evidence channel 失败了？

这一页的目的：

- 用更前瞻的 L4 场景引出问题，而不是重复 thesis。
- 说明更强感知不等于责任问题消失，反而会带来多源解释和多主体责任边界。

评分亮点：

- 把 abstract thesis 落到可想象的 CPS failure scene。
- 自然引出后续 TTT/SAT/CF 和 RMMA。
- 体现前瞻性：future AV stack 的难点是 perception + map + V2X + remote + logs 的责任耦合。

---

## Slide 3. System Boundary

时间：35 秒

画面建议：

- 使用论文 Fig. 3 distributed CPS stack，即 `figures/paper/fig02.png`。
- 这一页只讲 actor/system boundary，不叠加 timing callouts。
- 可在图旁边用小标签标出：
  - in-vehicle user
  - ADS stack
  - fleet operator
  - remote supervisor
  - OTA / map / data service

讲稿：

> SAE J3016 给了我们 L3 fallback-ready user 和 L4 system fallback 的定义，但这些标签并没有告诉我们 failure moment 里谁控制了哪条失败通道。一个真实的 L3/L4 系统不是单一控制器，而是由车端 ADS、HMI、DMS、远程协助、OTA、地图和日志系统组成的分布式 CPS。所以这一页只建立 system boundary：责任问题不能只问 driver or system，而要问每个失败通道由谁控制。

这一页的目的：

- 建立“二分法不够”的动机。
- 为后面的 actor-channel map \(W\) 铺垫。

评分亮点：

- 把 legal label 转成 CPS architecture problem。

---

## Slide 4. Validity Criteria

时间：50 秒

画面建议：

- 使用论文 Fig. 1 或简化版 gate。
- 三个大块：
  - TTT: enough time
  - SAT: enough understanding
  - CF: meaningful control

建议使用的 paper 依据：

- §II Fig. 1：handoff gate。
- §II Eq. (1)：\(\mathrm{Legit}(t_0)=\mathrm{TTT}\land\mathrm{SAT}\land\mathrm{CF}\)。这一页只放 Eq. (1)，不要把 Eq. (2)-(6) 全放上去。

讲稿：

> 我首先定义一个 handoff validity gate。第一是 TTT，也就是 time-to-takeover：从系统发出触发时刻 \(t_0\) 到 point of no return 之间，是否还有足够时间让人恢复并行动。第二是 SAT，也就是 situational-awareness transfer：人是否真正理解了场景，而不是只听到了一个声音警报。第三是 CF，也就是 control feasibility：人在这个时刻是否还有一个动作能比系统自己的 MRM 更好。三者必须同时成立。任何一个失败，都说明这个 handoff 不能被当作完整的人类责任转移。

这一页的目的：

- 交代论文前半部分最重要的 criteria。
- 不展开所有公式，只讲直觉。

评分亮点：

- 用 operational predicates 连接 human factors、MRM、timing constraints。

---

## Slide 5. CPS Timing Grounding

时间：40 秒

画面建议：

- 不再重复使用完整 distributed CPS stack。
- 主图建议做成 timing-budget strip：
  - 上方：available horizon \(\Delta t\)
  - 下方：human recovery \(L_q\) + platform slack \(\delta_M\)
  - 右侧：remaining margin \(M_T\)
- 只在角落放一行公式：
  - \(M_T=\Delta t-(L_q+\delta_M)\)

建议使用的 paper 依据：

- §II.A 的 \(M_T\) 和 \(\delta_M\) timing-interface slack。
- 可选：只裁剪论文 Fig. 1 的 timeline 部分作为小 inset，不要重复完整 Fig. 3 stack。

讲稿：

> Slide 3 回答的是谁在系统边界内；这一页回答的是时间裕度如何被平台实现消耗。这个 gate 不是抽象伦理原则，它和 CPS 课程里的 timing interface 直接相关。CAN/Ethernet 延迟、RTOS 调度 jitter、clock drift、地图或 V2X 信息过期、日志提交延迟，都会进入 \(\delta_M\)，从而侵蚀 \(M_T\)。所以一个看似“提前 10 秒”的接管请求，在真实平台 timing constraints 下可能已经没有 10 秒的有效裕度。

这一页的目的：

- 强化课程硬链接。
- 说明 \(M_T\) 和 \(\delta_M\) 的工程意义。

评分亮点：

- 明确使用 Platform-Based Design / timing constraints / distributed CPS language。

---

## Slide 6. Long-Tail Regime

时间：30 秒

画面建议：

- 使用论文 Fig. 2 long-tail paradox。
- 标注一句：
  - "Automation improves routine cases, but leaves harder residual cases."

建议使用的 paper 依据：

- §III.C Fig. 2：long-tail handoff regime。

讲稿：

> 随着自动驾驶能力提升，handoff request 会越来越少，但剩下的 handoff 往往更难。这就是 long-tail problem：系统能处理的常规场景越多，留给人的场景越可能是低频、高复杂、时间紧、几何上不可恢复的边界情况。所以把人当作默认 safety net 反而越来越脆弱。

这一页的目的：

- 解释为什么本文不是只针对现在的 L3，而是针对未来 L3/L4。
- 如果时间紧，这页可以合并进 Slide 5。

评分亮点：

- 有系统趋势判断，不只是单个事故 case。

---

## Slide 7. RMMA Definition

时间：60 秒

画面建议：

- 采用“左输入、中模型、右输出”的三栏结构，比论文 Fig. 4 更适合 presentation。
- 左栏：Replay evidence
  - TOR / TTC / ODD horizon
  - HMI / DMS / gaze / ack.
  - MRM trace / candidate maneuvers
  - DSSAD / planner / OTA / remote-op logs
- 中栏：Capability-margin state，放 4 个 margin 和简化定义：
  - \(M_T=\Delta t-(L_q+\delta_M)\)
  - \(M_S=t_0+L_q-\tau_{\mathrm{SAT}}\)
  - \(M_C=\max[J(u_M)-J(u)]-\epsilon\)
  - \(M_E=E-E_{\min}\)
- 右栏：Minimum gate，突出：
  - \(V(t_0)=1[\min(\tilde M_T,\tilde M_S,\tilde M_C,M_E)\ge0]\)
- 颜色建议：
  - green/teal = nonnegative margin
  - red/crimson = failed margin
  - blue/gray = evidence/log channel

建议使用的 paper 依据：

- §V Eq. (7)：四个 margin 的定义，建议放简化版。
- §V Eq. (8)：minimum gate，建议正式放上 slide。
- §V Table II：作为备选，不建议整表放入 presentation；可以抽取四行 margin + evidence channel。

讲稿：

> RMMA 的第一步是把前面的 TTT/SAT/CF gate 变成可以从 logs 和 trace 里计算的 margin state。左边这些输入来自 replay evidence：TOR timing、ODD horizon、HMI/DMS 记录、MRM trace、planner 和 DSSAD logs。中间四个 margin 分别回答四个问题：时间还够不够，态势理解是否完成，人类动作是否比 MRM 更好，证据是否足够重构。
>
> 关键是右边的 minimum gate。RMMA 不用 weighted average，因为 handoff validity 是 non-compensatory 的。一个正的 evidence margin 不能弥补负的 control margin，一个长的 nominal lead time 也不能弥补 awareness 没有完成。所以只要 \(\min(\tilde M_T,\tilde M_S,\tilde M_C,M_E)<0\)，transfer 就 invalid，fallback responsibility 继续留在 system-side。

这一页的目的：

- 讲清楚 RMMA 的 novelty。
- 不让模型看起来只是责任表格。
- 用一个公式减少文字解释：Eq. (8) 就是 “any failed margin blocks transfer”。

评分亮点：

- Signed margins + minimum gate + evidence margin + actor-channel weights 的组合是贡献点。
- 体现 CPS trace -> margin -> gate 的工程 pipeline。

---

## Slide 8. Allocation Layer

时间：55 秒

画面建议：

- 采用“failure vector × actor-channel map → allocation prior”的矩阵感结构。
- 左侧：failed margin vector
  - \(\Phi=([-\tilde M_T]_+,[-\tilde M_S]_+,[-\tilde M_C]_+,[-M_E]_+)\)
- 中间：actor-channel map \(W\)，只画小型热力图，不要完整大矩阵。
  - rows: ASDE / fleet / remote-op / OTA-map / logging
  - columns: time / awareness / control / evidence
  - 每一列按 actor 归一化，满足 \(\sum_a W_{a,j}=1\)
- 右侧：allocation prior \(A\)
  - \(A_a=\frac{\sum_j W_{a,j}\Phi_j}{\sum_b\sum_j W_{b,j}\Phi_j}\)
- 底部一句主张：
  - "Allocation follows control authority, not proximity to the crash."

建议使用的 paper 依据：

- §V Eq. (9)：failure vector \(\Phi\)，建议只放符号。
- §V Eq. (10)：actor allocation score \(A_a\)，可以放在 slide 右下角。
- §V Table II：只抽取 Primary locus 一列作为 actor-channel examples。

讲稿：

> 第二步是 allocation。当前面 minimum gate 判定 \(V(t_0)=0\) 时，RMMA 不是直接输出“driver at fault”。它先把所有负 margin 变成 failure vector \(\Phi\)。哪个 margin 越负，说明哪个 channel 的失败越严重。然后用预先声明的 actor-channel map \(W\)，把 time、awareness、control、evidence 这些失败通道映射到控制它们的系统侧 actor。这里 \(W\) 是按 channel 归一化的：每一列表示一个失败通道由不同 actor 分担的控制权，总和为 1。
>
> 举例说，timing failure 可能对应 perception/planning trigger 或 ODD-exit policy；awareness failure 可能对应 HMI/DMS 或 explanation layer；control failure 可能对应 fallback planner；evidence failure 可能对应 DSSAD、planner log、OTA 或 remote-op storage。这个 \(W\) 必须在 safety case 里部署前固定。否则事故后再调 \(W\)，模型就会变成 post-hoc blame shifting。

这一页的目的：

- 解释 RMMA 怎样从 validity 走向 allocation。
- 保留法律责任设计意义，但不夸大成法院判决。
- 强调 \(W\) 是 predeclared safety-case object，不是事故后自由调参。

评分亮点：

- 体现 accountability design 和 fail-safe logging。
- 对未来 L4 内部责任分配有直接价值：ASDE、fleet、remote-op、OTA/map、logging stack 可以成为 actor rows。
- 正式版新增一页 worked case calculation，放在 RMMA Definition 和 Allocation Layer 之间；这一页只讲 \(\Phi\)、\(W\) 和 \(A\)。

---

## Slide 9. Functional Validation

时间：55 秒

画面建议：

- 使用论文 Table III 的极简版，最多 4 行。
- 只保留：
  - RMMA baseline
  - average-fusion gate
  - no evidence margin
  - post-hoc \(W\)
- 加一句：
  - "Synthetic replay = controlled stress test, not real crash statistics."

建议使用的 paper 依据：

- §VI.A Table III：synthetic replay ablation。
- 不放完整表格；只放 baseline 和 2-3 个 ablation 对照，避免和正文重复。

讲稿：

> 这一页我用更直白的方式解释 synthetic replay。它是给 RMMA 做一个 controlled unit test。我们先人为构造 1000 个 replay events：有些是 valid handoff，有些故意让 time 失败，有些让 awareness 失败，有些让 evidence 缺失，还有一些是 mixed failure。因为 ground truth 是已知的，所以可以检查 RMMA 有没有把 invalid transfer 错放过去、有没有找到失败通道、有没有表达 shared responsibility。
>
> 然后我们加 measurement noise，模拟真实日志里的时间戳误差、DMS/HMI 识别误差、planner reconstruction error 和 log completeness uncertainty。最后做 ablation：如果用 average-fusion gate，正 margin 会掩盖负 margin；如果拿掉 evidence margin，无法审计的 transfer 会被误判有效；如果 \(W\) 事故后再定，allocation accuracy 会崩。这个实验的价值是证明模型结构是必要的，不是证明真实世界 crash rate。

这一页的目的：

- 用大白话说明 synthetic replay 是 known-ground-truth model test。
- 证明不是只提出模型，还做了消融。
- 强调客观和严谨。

评分亮点：

- 有 ablation，有 measurement noise，有 mixed-failure cases。
- 能解释每个 ablation 为什么对应一个工程风险。

---

## Slide 10. CARLA Trace Setup

时间：55 秒

上屏 setup bullet：

- CARLA 0.9.16, Town10HD_Opt
- Lenovo Legion R7000P-class laptop
- NVIDIA RTX 4070 Laptop GPU
- 8 scenario families x 10 seeds
- 80 raw logs / 25,680 trace rows
- fixed step 0.05 s
- waypoint-based kinematic replay

硬件口径：

- RTX 4070 Laptop GPU 已满足小规模 CARLA pilot 的 GPU 档位。
- 但它仍是 laptop-class thermal/VRAM envelope，不是 workstation-grade simulator cluster。
- 当前实验定位为 trace-to-margin instantiation；硬件和栈规模适合 pilot，不把它包装成高性能 ADS benchmark。

推荐素材：

- Trace animation:
  - `../figures/carla_v3/animations/gif_v3_option_a_obstacle_horizon.gif`
- CARLA camera companion，slide 里建议用 small 版本：
  - `../figures/carla_v3/carla_animations/gif_v3_carla_option_a_obstacle_horizon_chase_small.gif`

建议使用的 paper 依据：

- §VI.B CARLA V3 Trace Instantiation。
- §VI Fig. 4 Panel B 或 Option A GIF 二选一：如果现场能播放 GIF，用 GIF；如果不能播放，用 Fig. 4B 或 preview PNG。
- 关联 §V Eq. (7) 中的 \(M_T\) 和 \(\Delta t\)，但不要重复完整公式。

Markdown 预览：

![Option A trace animation](../figures/carla_v3/animations/gif_v3_option_a_obstacle_horizon_preview.png)

![Option A CARLA camera](../figures/carla_v3/carla_animations/gif_v3_carla_option_a_obstacle_horizon_chase_small_preview.png)

讲稿：

> 第二层实验是 CARLA V3。平台上，我们使用 CARLA 0.9.16 和 Town10HD_Opt，运行机器是 Lenovo Legion R7000P-class laptop，GPU 是 NVIDIA RTX 4070 Laptop GPU。数据规模是 8 个 scenario families，每类 10 个 seeds，总共 80 个 raw logs、25,680 行 trace，fixed step 是 0.05 秒。RTX 4070 Laptop GPU 足够支持小规模 CARLA pilot，但它仍然受 laptop-class thermal/VRAM envelope 限制，所以这里采用 waypoint-based kinematic replay。实验重点不是追求 sensor-heavy real-time ADS，而是提取 obstacle horizon、ODD-exit horizon 和 TOR timing。RMMA 的 \(\Delta t\) 不是手工写在配置里的，而是由 trace 中的 horizon 下降过程推出来的。

这一页的目的：

- 回答“CARLA 实验到底有什么用”。
- 证明 \(\Delta t\) 是 trace-derived，不是公式反算。

评分亮点：

- 工程部署意识强：从 simulator trace 到 RMMA event row。

注意口径：

- 可以说：trace reconstruction, waypoint kinematic replay, hazard horizon.
- 避免 overclaim：不要把它说成部署级 ADS 安全验证或真实事故率估计。

---

## Slide 11. CARLA Trace Results

时间：60 秒

推荐素材：

- Trace animation:
  - `../figures/carla_v3/animations/gif_v3_option_b_valid_vs_invalid.gif`
- CARLA camera companion，slide 里建议用 small 版本：
  - `../figures/carla_v3/carla_animations/gif_v3_carla_option_b_valid_vs_invalid_chase_small.gif`

建议使用的 paper 依据：

- §VI.B CARLA V3 Trace Instantiation。
- §VI Fig. 4 Panel A：signed RMMA margins by scenario family，适合作为静态备份图。
- §VI Fig. 4 Panel B：hazard and gate coverage，可作为 valid vs obstacle late TOR 的静态支撑。

Markdown 预览：

![Option B trace animation](../figures/carla_v3/animations/gif_v3_option_b_valid_vs_invalid_preview.png)

![Option B CARLA camera](../figures/carla_v3/carla_animations/gif_v3_carla_option_b_valid_vs_invalid_chase_small_preview.png)

讲稿：

> Option B 是我最建议放在 presentation 主体里的动画。左边是 valid handoff，系统触发得比较早，hazard horizon 还足够，RMMA 得到非负 margin，所以 transfer valid。右边是 obstacle-driven late TOR，障碍物已经很近，接管请求太晚，时间 margin 变成负值，所以 RMMA 判定 invalid。关键点是：这两个 case 走的是同一个 pipeline，同样从 CARLA trace 提取 horizon、TOR timing、HMI state、control feasibility 和 logging completeness。不同的 trace 会产生不同 margin 和不同 validity，这说明 V3 不是硬编码 scenario label，而是在测试 RMMA 是否能从运行数据里区分正常接管和 late-trigger failure。

这一页的目的：

- 展示最直观的实验结果。
- 让老师看到 RMMA 的部署形态：log/trace -> margin -> gate -> allocation prior。

评分亮点：

- 有对照实验。
- 有 pipeline 一致性。
- 能说明模型在实际 trace 上如何工作。

---

## Slide 12. Validation Summary

时间：45 秒

推荐素材：

- 主图：
  - `figures/paper/fig05_validation.png`
- 可选小图：
  - `figures/paper/fig06_carla_snapshots.png`

建议使用的 paper 依据：

- §VI.B CARLA V3 Trace Instantiation。
- Paper Fig. 4 / `fig05_validation.png`：Panel A 显示 signed RMMA margins by scenario family，Panel B 显示 hazard and gate coverage across 80 traces。
- CARLA V3 summary 数据只作为口播支撑，不再放 scenario-level 表格。

讲稿：

> 这一页把实验结果收束起来。前两页展示 CARLA setup 和 Option B 的动态过程，这一页回到 paper figure。Panel A 展示不同 scenario family 下的 signed RMMA margins，可以看到 valid family 保持非负，late-trigger、control、evidence 和 mixed-failure families 都在对应通道出现负 margin。Panel B 展示 80 条 trace 的 hazard source 和 gate coverage，其中 52 条来自 obstacle horizon，28 条来自 ODD-exit horizon。结果上，valid handoff family 被接受，invalid families 都被拒绝；mixed-failure cases 也进入 shared allocation，而不是被压成单一原因。这个实验的意义是：同一套 RMMA equations 可以从 simulator trace 中重建 margins，并且对 timing、control、evidence、mixed failure 给出不同的 gate result 和 allocation prior。

这一页的目的：

- 给 CARLA 实验一个结果收束页。
- 避免 presentation 只展示动画过程，却没有静态实验结论。
- 用 paper figure 保持 pre 和 paper 的图表连续性。

评分亮点：

- 有数据规模、有 gate 结果、有 hazard coverage。
- 明确实验边界，避免过度 claim。

---

## Slide 13. Takeaways

时间：45 秒

画面建议：

- 三栏布局：
  - Takeaway
  - Current scope
  - Future L4 upgrade
- Takeaway 栏：
  - Handoff validity is non-compensatory.
  - Failed transfer should remain system-side.
  - RMMA maps failed channels to accountable actors.
- Current scope 栏：
  - Synthetic replay tests model logic.
  - CARLA V3 instantiates trace-derived margins.
  - \(W\) requires predeployment safety-case governance.
- Future L4 栏：
  - ASDE safety-case integration
  - ODD-exit and MRM playbooks
  - remote-assistance latency contracts
  - OTA/map/V2X responsibility channels
  - fail-safe logging and evidence-access policy
  - field-log replay and closed-loop planner integration

建议使用的 paper 依据：

- §VII Human Roles：authority granter / exception adjudicator / forensic witness。
- §VIII.B Open Questions：\(W\), field-log replay, fail-safe logging interface。
- §VIII.C Closing Remarks：responsibility design belongs in timing interfaces, authority boundaries, actor-channel maps, and evidence channels.
- 不建议放新图；这一页用文字结论即可。

讲稿：

> 最后总结三点。第一，handoff validity 是 non-compensatory 的：时间、态势理解、控制可行性和证据完整性不能互相平均抵消。第二，如果 transfer invalid，责任不应该默认落到人身上，而应该保留在 system-side，并通过 failed channel 去诊断。第三，RMMA 的作用不是替法院判案，而是给 safety case 和 post-incident audit 提供一个技术 prior。
>
> 目前的 scope 也要诚实说明，但不用反复弱化实验价值：当前实验已经验证 replay-to-margin-to-allocation pipeline，下一步才是部署级闭环 ADS 安全验证。未来在 L4 中，我认为 RMMA 可以升级成车企和 ASDE 的责任设计基础：接入 ODD-exit 和 MRM playbook、remote-assistance latency contract、OTA/map/V2X 责任通道、planner/DSSAD fail-safe logging、证据访问政策，以及 field-log replay 和闭环 planner integration。也就是说，未来 L4 的问题不是让乘客重新接管，而是让系统侧每个 part 的责任边界在部署前就可计算、可审计。

这一页的目的：

- 单独收束，不把 conclusion 挤在 CARLA 动图页最后。
- 展示不足和未来工作，避免过度 claim。
- 明确说明 RMMA 对 L4 更复杂车端责任分配的基础价值。

评分亮点：

- 有边界、有未来工作、有课程项目的 engineering accountability 价值。

---

# 8-10 分钟删减策略

如果只有 8 分钟：

- Slide 6 可以删掉，long-tail 只在 Slide 5 用一句话带过。
- Slide 9 的计算例子可以压缩进 Slide 8 的后半段，只保留 \(M_T\) 和 minimum gate 两步。
- Slide 13 保留，但压到 35 秒，因为老师需要听到 limitations/future。

如果可以讲 10 分钟：

- 保留正式 17 页结构，但 Slide 3、Slide 6、Slide 11 和 Slide 14 要快讲。
- CARLA Option A/B 一定要留足时间，尤其是 Option B。

---

# 推荐 Slide 顺序压缩版

如果你想最终做成 10 页：

1. Topic and thesis
2. Future L4 motivating example
3. SAE labels are not enough
4. TTT/SAT/CF validity gate
5. CPS timing stack
6. RMMA model + allocation
7. Synthetic replay
8. CARLA Option A
9. CARLA Option B
10. Validation summary + takeaway

---

# 图表和公式使用建议

原则：每页最多一个核心图或一个核心公式。公式只在能减少文字、帮助听众抓住机制时使用；不要把正文表格完整搬进 slide。

| Slide | 建议使用 | Paper 出处 | 使用理由 |
|---|---|---|---|
| 2 | 简化 L4 分布式场景图，或直接引用 Fig. 3 的结构元素 | §IV Fig. 3 | 展示问题来自多主体 CPS stack，不是单一传感器失效 |
| 4 | Fig. 1 + Eq. (1) | §II Fig. 1, §II Eq. (1) | 用 gate 图和一个 conjunction 公式说明 valid transfer |
| 5 | Fig. 3 + \(\delta_M\) 简写 | §IV Fig. 3, §II.A | 连接 CPS timing interface，避免纯法律化 |
| 6 | Fig. 2 | §III.C Fig. 2 | 解释为什么越未来 handoff 越 rare but harder |
| 7 | Eq. (7)-(8) 的简化版 | §V Eq. (7), Eq. (8) | RMMA 核心：margin state + minimum gate |
| 8 | Eq. (9)-(10) 简化版 | §V Eq. (9), Eq. (10) | 从 failed margin 到 actor allocation |
| 9 | Table III 极简版 | §VI.A Table III | 只展示 baseline vs ablation，证明模型设计选择必要 |
| 10 | Option A GIF 或 Fig. 4B | §VI.B, §VI Fig. 4B | 展示 \(\Delta t\) / hazard horizon 是 trace-derived |
| 11 | Option B GIF + Fig. 4A 备份 | §VI.B, §VI Fig. 4A/B | 展示同一 pipeline 下 valid vs invalid |
| 12 | `fig05_validation.png` | §VI.B, Paper validation figure | 汇总 80 traces 的 margins、hazard source 和 gate coverage |
| 13 | 无新图，三栏 takeaway | §VII, §VIII | 收束贡献、限制和未来 L4 升级 |

不建议使用：

- 不建议完整展示 Table II，信息密度太高，可在 Slide 7/8 只抽取 margin/channel/actor 三列。
- 不建议再使用 scenario-level CARLA 表格，和 Fig. 4 / Option B 重复。valid handoff 与 obstacle late TOR 直接用动画和 Fig. 4 讲。
- 不建议在 Slide 4 同时展示 Eq. (1)-(6)，听众会被公式淹没。Eq. (1) 足够。

---

# Q&A 预设回答

## Q1. Why are there zero collision flags in CARLA?

回答：

> Because the experiment is not designed as a crash-dynamics benchmark. RMMA evaluates whether responsibility transfer is valid at the point of no return, before the later physical collision impulse. CARLA V3 reconstructs horizon constraints, TOR timing, HMI state, control feasibility, and log completeness. Vehicle damage dynamics would answer a different question.

## Q2. Is RMMA a legal liability formula?

回答：

> No. RMMA is a technical allocation prior and safety-case evidence structure. It can support legal reasoning, but it does not replace jurisdiction-specific legal analysis, damages rules, or court fact-finding.

## Q3. Why use a minimum gate instead of weighted average?

回答：

> Because handoff validity is non-compensatory. Complete logs cannot compensate for no situational awareness, and long lead time cannot compensate for no feasible control action. The ablation shows average fusion admits invalid transfers.

## Q4. What does CARLA add beyond synthetic replay?

回答：

> Synthetic replay tests model logic under controlled noise and ablations. CARLA V3 tests whether the same quantities can be instantiated from simulator traces: obstacle horizon, ODD-exit horizon, TOR timing, HMI state, trace rollout, and log-channel statistics.

## Q5. What is the most important limitation?

回答：

> The current experiments validate the replay-to-margin-to-allocation pipeline. The next step is to connect RMMA to closed-loop planner/perception stacks and field-log replay with real timing interfaces, HMI/DMS latency, and logging pipelines.

---

# 最适合放进 slides 的素材清单

优先级 0：已重命名的 presentation 专用图

- `figures/presentation/slide02_l4_rainy_rear_end_story.png`
- `figures/presentation/slide04_ttt_sat_cf_gate.png`
- `figures/presentation/slide07_rmma_margin_state.png`
- `figures/presentation/slide08_actor_channel_allocation.png`

优先级 1：

- `figures/carla_v3/animations/gif_v3_option_b_valid_vs_invalid.gif`
- `figures/carla_v3/carla_animations/gif_v3_carla_option_b_valid_vs_invalid_chase_small.gif`

优先级 2：

- `figures/carla_v3/animations/gif_v3_option_a_obstacle_horizon.gif`
- `figures/carla_v3/carla_animations/gif_v3_carla_option_a_obstacle_horizon_chase_small.gif`

---

# Presentation 图表复用与重绘建议

总体判断：

- 论文里的图适合 paper，因为信息完整、可审稿；presentation 里要更像“讲故事的视觉锚点”，所以部分结构图建议重绘。
- 不要把 paper 的大表直接贴进 slide。slide 里最好是 “1 个机制图 + 1 个公式/数字结论”。
- CARLA 动图和 screenshot 最适合直接复用，因为它们提供真实平台感和实验部署感。

## 建议直接复用

1. CARLA Option B GIF
   - 文件：`figures/carla_v3/animations/gif_v3_option_b_valid_vs_invalid.gif`
   - 用途：Slide 11 主体。
   - 理由：valid vs invalid 对照非常直观，是 presentation 最有说服力的实验图。

2. CARLA Option A GIF
   - 文件：`figures/carla_v3/animations/gif_v3_option_a_obstacle_horizon.gif`
   - 用途：Slide 10。
   - 理由：解释 \(\Delta t\) / hazard horizon 是 trace-derived。

3. CARLA camera small GIF
   - 文件：
     - `figures/carla_v3/carla_animations/gif_v3_carla_option_a_obstacle_horizon_chase_small.gif`
     - `figures/carla_v3/carla_animations/gif_v3_carla_option_b_valid_vs_invalid_chase_small.gif`
   - 用途：Slide 10/11 的右下角或备选画面。
   - 理由：增强“真实仿真平台”感觉。

## 建议轻度重绘

1. Fig. 1 Handoff Gate
   - 当前问题：paper 版适合正文，但 slide 上文字偏多，gate 流程可以更简洁。
   - 建议：重绘成一条横向 timeline + 三个大 gate blocks：TTT -> SAT -> CF。
   - 保留公式：只放 Eq. (1)。

AI prompt：

```text
Create a clean academic presentation diagram for an autonomous-vehicle responsibility-transfer gate. Use a wide 16:9 slide layout. Show a horizontal timeline from trigger time t0 to point of no return t*. Above the line, mark available lead time Delta t and HMI awareness window. Below the line, show three sequential gate blocks labeled TTT, SAT, CF. If any gate fails, a red path goes to "system-side fallback retained"; if all pass, a teal path goes to "valid transfer". Include one compact formula: Legit(t0)=TTT and SAT and CF. Use a restrained palette: teal for valid, crimson for failed, slate gray for neutral. Avoid dense text, legal wording, decorative gradients, and prompt-like labels.
```

2. Fig. 2 Long-tail
   - 当前问题：paper 版可以用，但 presentation 里可以更有冲击力。
   - 建议：重绘成两条更粗的曲线，左轴 handoff request rate 下降，右轴 conditional human reliability 下降更快，中间突出 “responsibility gap”。

AI prompt：

```text
Create a minimalist 16:9 academic slide chart showing the long-tail handoff problem in automated driving. X-axis: ADS capability increases. Left curve: handoff request rate decreases. Right curve: conditional human takeover reliability on residual cases decreases faster. Add a shaded region labeled "responsibility gap" where rare handoffs become hard and human reliability is low. Use dark slate axes, teal for request rate, crimson for reliability, and a light amber shaded gap. Keep text sparse and readable. No decorative background.
```

## 建议重点重绘

1. Slide 2 L4 故事场景图
   - 当前没有合适 paper 图。
   - 需要一个“真实世界故事图”，帮助老师马上进入场景。
   - 不要做成科幻海报，要像工程事故复盘示意图。

AI prompt：

```text
Create a 16:9 academic presentation illustration of a rainy night L4 robotaxi incident at a school-area construction intersection. Show a driverless robotaxi approaching a stopped lead vehicle at low speed, construction cones blocking a lane, a temporary traffic director giving a hand signal, a school bus nearby, wet reflective pavement, and heavy rain. Show a low-speed rear-end contact or near-contact, with no gore and no severe damage. Add small technical callouts around the scene: "camera/VLM interpretation", "radar objects", "HD map stale", "V2X delayed", "remote assistance 00:04 queued", "planner log". The mood should be realistic and engineering-focused, not cinematic. Use clear readable labels, restrained colors, and no decorative effects.
```

2. Slide 7 RMMA Margin State
   - 当前 Fig. 4 已经不错，但 presentation 可以更模型化，减少“流程图选择感”。
   - 建议：重绘成三栏：Replay Evidence -> Margin State -> Minimum Gate。
   - 这页信息密度可以稍高，是核心模型页。

AI prompt：

```text
Create a 16:9 academic presentation diagram for the RMMA model in autonomous-vehicle responsibility allocation. Use three vertical sections from left to right: "Replay evidence", "Capability-margin state", and "Minimum gate". In the left section, show compact log-source cards: TOR/ODD horizon, HMI/DMS, MRM trace, DSSAD/planner/OTA/remote logs. In the center section, show four signed margin bars on a -1 to +1 scale: M_T timing, M_S awareness, M_C control, M_E evidence. Place clear example markers on the bars: M_T = -0.35 below zero in crimson, M_S = +0.20 above zero in teal, M_C = -0.55 below zero in crimson, M_E = +0.15 above zero in teal. In the right section, show the formula V(t0)=1[min(M)>=0] and route this example to "invalid transfer" because at least one margin is negative. Keep it technical, clean, and readable. Avoid legal language, long sentences, decorative gradients, and excessive parameters.
```

3. Slide 8 Actor-Channel Allocation
   - 当前没有一张专门 presentation 图。
   - 需要展示 RMMA 的 novelty：不是只判 invalid，而是把 failed channel 映射到 actor。
   - 这页应该比论文表格更像模型。

AI prompt：

```text
Create a 16:9 academic presentation diagram for failed-channel responsibility allocation in autonomous driving. Layout: left side shows a failure vector Phi with four components: time, awareness, control, evidence. Use the example Phi = [0.70, 0.20, 0.50, 0.80]. The middle shows a small actor-channel heatmap W with rows ASDE, fleet operator, remote assistance, OTA/map provider, logging system, and columns time, awareness, control, evidence. IMPORTANT: W must be column-normalized, so each column sums to 1.00 across actors. If showing numbers, use exactly this W matrix by rows: ASDE [0.45, 0.20, 0.50, 0.10], fleet operator [0.20, 0.10, 0.20, 0.10], remote assistance [0.10, 0.30, 0.05, 0.05], OTA/map provider [0.20, 0.20, 0.10, 0.25], logging system [0.05, 0.20, 0.15, 0.50]. Add a small note under the heatmap: "columns sum to 1". The right side shows a normalized allocation prior A as horizontal bars that sum to 1.00: ASDE 0.31, fleet operator 0.15, remote assistance 0.09, OTA/map provider 0.20, logging system 0.25. Add the compact formula A_a = sum_j W_a,j Phi_j / sum_b sum_j W_b,j Phi_j. Use teal and crimson accents with slate gray grid lines. Keep labels short and readable. Do not make it look like a legal blame chart; frame it as technical allocation prior.
```

4. Slide 13 Takeaway / Future L4
   - 不需要复杂图，但可以重绘成三栏 summary card。
   - 可以让 AI 做一个干净的 final slide background/diagram。

AI prompt：

```text
Create a clean 16:9 academic final slide with three columns titled "Takeaway", "Current scope", and "L4 future work". Takeaway column: non-compensatory validity gate, system-side fallback when invalid, failed-channel allocation. Current scope column: synthetic replay tests model logic, CARLA traces instantiate RMMA margins, W requires predeployment governance. L4 future work column: ASDE safety case, ODD-exit playbooks, remote-assistance SOPs, OTA/map/V2X responsibility channels, fail-safe logging and evidence access. Use subtle icons, restrained teal/crimson/slate palette, high readability, and no decorative gradients.
```

## 不建议重绘或不建议主线使用

- Table II：不要完整放 slide。信息太密，会像论文截图。Slide 7/8 抽取字段即可。
- Scenario-level CARLA 表格：不要放 slide。和 Option B / Fig. 4 重复，valid handoff 和 obstacle late TOR 直接用动画讲。
- Fig. 5 CARLA screenshot panel：可作为备选，但主线更建议用 GIF。静态截图不如动画能解释 trace-derived horizon。
- Option C / D GIF：只在 Q&A 或 backup slide 使用。主线 10 分钟内会分散重点。
