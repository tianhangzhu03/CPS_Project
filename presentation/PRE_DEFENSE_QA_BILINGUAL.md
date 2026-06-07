# CPS Project Defense Q&A 中英对照

Topic: Capability-Bounded Responsibility Transfer in L3/L4 Passenger Automated Vehicles

Use: 8-10 minute presentation Q&A preparation. These are oral answers, so the first goal is to sound clear in the room, not to sound like paper prose.

---

## Model Basics 基础概念追问

### Q: 你说的 ADS、HMI、DMS、remote operation、maps、V2X、OTA、logging 都是什么意思？

中文：我这里说的是自动驾驶接管背后的分布式 CPS chain。它不是一个单一模块，而是一串会影响 timing、awareness、control 和 evidence 的系统。

ADS planning 是车端自动驾驶规划模块，决定车辆策略、TOR timing 和 fallback。HMI 是人机界面，比如声音、屏幕、震动和接管提示。DMS 是驾驶员监控系统，判断人有没有看路、清醒、手是否可用。Remote operation 或 remote assistance 是远程协助，更多是异常场景建议，不一定是实时遥控开车。

Maps 是 HD map、定位和 ODD 边界信息。V2X 是车辆和外部世界通信，比如交通灯、道路施工、应急车辆、路侧单元。OTA 是远程软件、地图或模型更新。Logging record 是 EDR、DSSAD、planner log、HMI log 这些事故后复盘证据。

所以我的意思不是“这些都是 delay”。更准确地说，它们都是责任转移背后的系统通道。任何一个通道出问题，都可能消耗接管时间、误导驾驶员、破坏 fallback，或者让事故无法复盘。

English: I use these terms to describe the distributed CPS chain behind a takeover. It is not one single module. It is a set of modules that affect timing, awareness, control, and evidence.

ADS planning is the on-vehicle planning module. It decides driving strategy, TOR timing, and fallback behavior. HMI is the human-machine interface: warning sound, screen message, vibration, or takeover prompt. DMS is the driver monitoring system: whether the driver is looking, awake, and physically ready. Remote operation or remote assistance means off-board support for unusual situations, not necessarily real-time remote driving.

Maps include HD maps, localization, and ODD boundary information. V2X means vehicle-to-everything communication, such as traffic lights, road work, emergency vehicles, or roadside units. OTA means over-the-air software, map, or model updates. Logging record means EDR, DSSAD, planner logs, and HMI logs used after the event.

So I am not saying all of them are delays. I am saying they are system channels behind responsibility transfer. If one channel fails, it can consume time, mislead the human, damage fallback, or make the incident hard to replay.

---

### Q: MRM 是什么？为什么它在你的模型里重要？

中文：MRM 是 Minimum Risk Maneuver，最小风险机动。

简单说，就是系统发现自己不能继续正常自动驾驶时，应该执行的 fallback 动作。比如减速、靠边、停在车道内、打开双闪，或者进入一个 minimal risk condition。

MRM 不是“完美避险”，也不是“保证不出事故”。它只是当前条件下系统还能做的最安全动作。

它在我的模型里重要，是因为接管不是只问“人能不能开”。还要问：人在这个时刻接管以后，是否真的能比系统自己的 MRM 做得更好？如果人已经没有更好的动作空间，那把责任转给人就不合理。

English: MRM means Minimum Risk Maneuver.

In simple terms, it is the fallback action the system should take when it cannot continue normal automated driving. It may slow down, stop in lane, pull over, turn on hazard lights, or move toward a minimal-risk condition.

MRM is not a perfect rescue, and it does not guarantee no crash. It is the safest action the system can still take under the current conditions.

It matters in my model because takeover is not only about whether the human can touch the wheel. The question is whether the human still has a better action than the system's MRM. If no better human action remains, transferring responsibility to the human is not fair or useful.

---

### Q: 为什么你的模型一开始要从四个 margin \(M_T, M_S, M_C, M_E\) 开始？

中文：这四个 \(M\) 不是随便选的。它们对应一次责任转移成立的四个必要条件。

\(M_T\) 是 time margin，问的是：还剩的时间够不够人恢复并行动？\(M_S\) 是 awareness margin，问的是：人有没有真正理解场景，而不是只听到警报？\(M_C\) 是 control margin，问的是：人接过来以后，还有没有比系统 MRM 更好的可行动作？\(M_E\) 是 evidence margin，问的是：事故后能不能从日志和 trace 里复盘这次接管？

前三个来自 Section II 的 TTT、SAT、CF。第四个 \(M_E\) 是我加到 RMMA 里的 audit layer，因为责任转移如果不能被复盘，就很难说它真的成立过。

所以四个 margin 的理由很简单：时间、理解、控制、证据。少一个，这次 handoff 就很难被当成有效的人类责任转移。

English: The four margins are not arbitrary. They correspond to four conditions that must hold for responsibility transfer.

\(M_T\) is the time margin: was there enough time left for the human to recover and act? \(M_S\) is the awareness margin: did the human actually understand the scene, not just hear an alarm? \(M_C\) is the control margin: after takeover, was there still a useful human action better than the system's MRM? \(M_E\) is the evidence margin: can we replay the handoff from logs and traces after the event?

The first three come from the Section II gate: TTT, SAT, and CF. The fourth one, \(M_E\), is the audit layer I add in RMMA. If a transfer cannot be reconstructed, it is hard to defend that it really happened in a meaningful way.

So the reason for four margins is simple: time, understanding, control, and evidence. If one of them is missing, the handoff is hard to treat as a valid human responsibility transfer.

---

### Q: 四个 margin 和前面的 TTT/SAT/CF 是不是重复？

中文：不是重复，是两层用法。

Section II 的 TTT/SAT/CF 是 validity gate。它先定义什么叫一个接管请求“有资格”把责任转给人。Section VI 的 RMMA 把同一组概念改写成 signed margins，用来事故后复盘和分配失败通道。

换句话说，Section II 是规则，Section VI 是把规则变成可以从 trace 和 logs 里计算的状态。

English: They are not duplicates. They are two layers of the same idea.

Section II uses TTT, SAT, and CF as a validity gate. It defines when a takeover request is even eligible to transfer responsibility to the human. Section VI turns the same ideas into signed margins, so that after an incident we can replay the event and identify the failed channel.

In short, Section II states the rule. Section VI turns the rule into quantities we can compute from traces and logs.

---

## 1. 你的两个实验到底验证了什么？它们有没有验证模型的合理性和准确性？

### 中文答法

可以验证，但要说清楚验证的层级。它不是在证明真实事故里法院一定会怎么判，而是在证明这套模型的工程逻辑能不能跑通。

第一个实验是 synthetic replay。它更像压力测试：我故意让 timing、awareness、control、evidence 里面某些通道失败，然后看 RMMA 能不能把这些失败抓出来。结果是 baseline 表现稳定，而 average fusion、去掉 evidence、事故后再调 \(W\) 都会明显变差。所以它说明这些设计不是随便加的。

第二个实验是 CARLA。它回答另一个问题：这些 margin 能不能从仿真轨迹和日志里算出来，而不是我手填出来。比如障碍物距离、ODD 边界、TOR 时间、HMI 状态、控制余量和日志完整性，都可以从 trace 里重建。

所以我的回答是：实验支持模型的合理性和工程可用性，但还没有证明真实世界法律判责的准确率。

### English answer

Yes, but only at the right level.

They do not prove legal liability in real crashes. What they show is that the model logic works and that the inputs are not just hand-written labels.

The synthetic replay is a stress test. I inject failures into timing, awareness, control, and evidence, and then I check whether RMMA catches them. The baseline works well, while average fusion, removing evidence, or changing \(W\) after the event makes the result much worse. That tells me the model choices matter.

CARLA answers a more practical question: can I get the margins from traces? In V3, obstacle distance, ODD boundary, TOR time, HMI state, control margin, and log completeness are reconstructed from the simulator run. So the experiments support the model in an engineering sense, but they are not yet a real-world legal accuracy test.

### 答辩要点

- 口头说法：It validates the logic, not the whole real world.
- 不要一直解释“这不是碰撞率证明”，说一次边界就够。
- 最强表述：The experiments show the model can catch known failure channels and compute margins from CARLA traces.

---

## 2. 为什么 synthetic replay 有意义？是不是你自己构造 ground truth，所以结果一定会对？

### 中文答法

这个质疑是合理的。Synthetic replay 的确不能代表真实交通事故频率，但它很适合回答一个基础问题：模型有没有把基本逻辑做对。

因为我知道哪个通道被我设成失败，所以可以做消融。如果 RMMA 只是“反推标签”，那几个 variant 应该差不多。但结果不是。平均融合会把负 margin 藏起来；去掉 evidence 会让无法审计的接管通过；事故后再调 \(W\) 会让责任分配失真。这说明实验不是为了刷一个漂亮数字，而是在检查模型结构。

### English answer

That is a fair concern.

Synthetic replay does not represent real traffic frequency. Its job is simpler: check whether the model behaves correctly when I know the answer.

Because I control the failed channels, I can do ablations. If RMMA were only repeating my labels, all variants would look similar. But they do not. Average fusion hides a negative margin. Removing evidence lets unverifiable handoffs pass. Changing \(W\) after the event damages the allocation. So this experiment is not about a fancy number; it is about whether the structure is necessary.

### 答辩要点

- Synthetic replay = controlled stress test.
- Ablation 是关键，不只是 baseline 数字。

---

## 3. CARLA 实验没有物理碰撞，为什么还有价值？

### 中文答法

因为我不是在用 CARLA 做碰撞损伤仿真。我的问题发生得更早：系统发出接管请求时，接管还来不来得及？

CARLA V3 的价值是提供一条可复盘的轨迹。车离障碍物多远，离 ODD 边界多远，TOR 什么时候发出，HMI 和日志有没有记录，这些都能从仿真里取出来。RMMA 需要的正是这些量。

所以没有碰撞不等于实验没价值。它说明的是：在碰撞之前，系统是否已经把一个无法完成的接管任务交给了人。

### English answer

Because I am not using CARLA to model vehicle damage.

My question happens earlier: when the takeover request is issued, is there still enough time and room for a human to act?

CARLA V3 gives me a replayable trace. I can read obstacle distance, ODD boundary distance, TOR time, HMI state, and log completeness from the run. Those are exactly the quantities RMMA needs. So zero collision is not the point. The point is whether the system handed the human a task that was already too late.

### 答辩要点

- 不要说 “CARLA proves safety”。
- 口头说法：CARLA gives me the trace before the crash.

---

## 4. Tesla 或 Waymo 现在没有类似模型吗？

### 中文答法

公开资料里，我没有看到它们使用和 RMMA 等价的模型。当然，这不代表它们内部没有事故复盘系统。

Tesla 的公开材料更像 Level 2 监督驾驶：驾驶员要看路、手要在方向盘附近，并准备随时接管。这个逻辑是“驾驶员持续监督”。RMMA 问的是更细的一步：这一次接管请求发出时，人是不是真的还有时间、理解和控制能力去接？

Waymo 是另一类。它更接近 L4，重点是系统侧安全案例、远程协助和运营安全。它可能有很成熟的内部 review，但公开资料没有展示一个像 RMMA 这样的四个 margin gate，再把失败通道映射到 actor 的方法。

所以我的 claim 很有限：不是说 Tesla 或 Waymo 不分析事故，而是说公开材料里没有把“接管是否有效”和“系统侧哪个通道失败”用这种显式模型表达出来。

### English answer

From public materials, I do not see them disclosing a model equivalent to RMMA. That does not mean they have no internal incident review.

Tesla’s public framing is closer to Level 2 supervision: the driver watches the road and stays ready to take over. RMMA asks a more specific question: at this takeover request, did the human actually still have time, awareness, and control?

Waymo is different. It is closer to the L4 case, where the system owns the driving task inside its ODD. Waymo talks publicly about safety cases, remote assistance, and fleet safety data. But I have not seen a public four-margin gate that then maps the failed channel back to system actors.

So my point is narrower: these companies do analyze safety, but public materials do not show this specific way of asking whether a handoff was valid and which channel failed.

### 答辩要点

- 不要武断说 “Tesla/Waymo 没有”。
- 说 “not publicly disclosed as an RMMA-equivalent model”。
- 公开资料支撑：Tesla 是 hands-on attentive driver framing；Waymo 是 safety framework / safety case framing。

---

## 5. NHTSA 的 crash reporting 不就是事故责任判定吗？

### 中文答法

不是。NHTSA crash reporting 更像是“先把事故报上来”，让监管机构知道发生了什么、是否需要进一步调查。

但 reporting 本身不会回答 RMMA 的问题：这次接管请求到底是否有效？如果无效，是时间不够、驾驶员没有形成场景理解、控制已经不可行，还是日志证据缺失？

所以 RMMA 可以放在 reporting 或 safety case 后面，作为更细的技术复盘工具。

### English answer

No. NHTSA reporting is mainly about getting crash information into the regulatory system.

It does not by itself answer my question: was this takeover request valid? If not, was the problem timing, awareness, control, or missing evidence?

So I see RMMA as a more detailed technical replay layer that could sit after reporting or inside a safety-case process.

### 答辩要点

- NHTSA SGO = reporting / oversight.
- RMMA = 判断这次接管是否有效，并解释哪个通道失败。

---

## 6. 为什么不用 average 或 weighted score？为什么一定要 minimum gate？

### 中文答法

因为有效接管不是平均分。

如果时间已经不够，其他指标再好也救不回来。如果车辆已经没有可行的避险动作，日志再完整也不能让人完成接管。所以我用 minimum gate：四个必要条件里面只要一个是负的，这次 transfer 就不能算有效。

average fusion 的消融正好说明这个风险。它会让几个正 margin 掩盖一个关键的负 margin。

### English answer

Because a valid handoff is not an average score.

If time is already gone, the other numbers cannot give it back. If there is no useful action left, good logging does not make the takeover possible. So RMMA uses the minimum gate: if any required margin is negative, the transfer is not valid.

The average-fusion ablation shows exactly this problem. It lets several good margins hide one critical bad margin.

### 答辩要点

- 核心句：A valid handoff is not an average score.
- 举例：logs cannot compensate for no time.

---

## 7. 你的模型会不会过于法律化？这是不是法院判责公式？

### 中文答法

不是。RMMA 不能替法院判责，也不是赔偿公式。

我想做的是先把技术事实讲清楚：事故前哪个通道失败了？接管请求是不是已经太晚？日志够不够复盘？这些问题讲清楚以后，法律讨论才有更好的技术基础。

所以 RMMA 更像一份技术底稿。它能支持事故复盘、监管报告和系统改进，但最后的法律责任还要看法规、合同、因果关系和法院标准。

### English answer

No. RMMA is not a court decision and not a damages formula.

What it does is organize the technical facts: which channel failed before the incident, whether the takeover request came too late, and whether the logs are good enough to replay the event.

I would call it a technical starting point. It can support incident review, reporting, and system improvement, but legal liability still depends on law, causation, contracts, and court standards.

### 答辩要点

- 可以说 “technical starting point”，不要说成法院判决。
- 不要说 “RMMA decides legal fault”。

---

## 8. \(W\) 这个 actor-channel map 会不会很主观？

### 中文答法

会有工程判断，所以我不把 \(W\) 说成绝对真理。关键是：它不能在事故后再改。

\(W\) 应该在部署前写进 safety case，说明谁负责 timing trigger，谁负责 HMI/DMS，谁负责 fallback planner，谁负责 logging。不同公司架构不同，\(W\) 可以不同，但必须提前固定。

我的 post-hoc weights 消融就是在防这个问题：如果事故后再调 \(W\)，结果就不可信。

### English answer

It does contain engineering judgment, so I would not call \(W\) an absolute truth.

The important point is that \(W\) cannot be chosen after the crash. It should be declared before deployment: who owns the timing trigger, who owns HMI and DMS, who owns fallback planning, and who owns logging.

Different companies can have different \(W\), but it must be fixed in advance. The post-hoc weights ablation shows why: if we tune \(W\) after the event, the allocation is no longer trustworthy.

### 答辩要点

- \(W\) 不是事故后调参。
- \(W\) 要部署前固定，不能事故后再调。

---

## 9. RMMA 对 L4 有什么意义？L4 不是不需要人接管吗？

### 中文答法

对，L4 在 ODD 内不应该默认让乘客当 emergency driver。

但“车端负责”这句话还是太粗。车端里面也有很多部分：ODD 判断、远程协助、地图更新、OTA、fallback planner、日志系统。RMMA 在 L4 里的价值，就是把这句话拆细：不是问乘客为什么没接，而是问系统侧哪个通道没有守住。

### English answer

Right. In L4, the passenger should not be the default emergency driver inside the ODD.

But “the vehicle is responsible” is still too broad. The vehicle side includes ODD detection, remote assistance, map freshness, OTA, fallback planning, and logging. RMMA helps split that into a clearer question: not why the passenger failed, but which system-side channel failed.

### 答辩要点

- L3: can responsibility transfer to human?
- L4: why should it stay system-side, and which system-side actor/channel failed?

---

## 10. 如果老师问“你的模型最大的限制是什么？”

### 中文答法

我会说三个。

第一，现在的实验还不是大规模真实道路验证。它证明模型逻辑能跑，但还不能给出真实事故中的统计准确率。

第二，人的反应时间和场景理解时间还需要更好的校准。现在我用了文献和合理参数，未来最好接 human-subject study 或 naturalistic driving data。

第三，真实部署会卡在日志和时间同步上。ECU、DMS、HMI、planner、DSSAD 如果时间戳对不齐，或者关键记录丢了，RMMA 就很难复盘。

所以后续最重要的是 hardware-in-the-loop、真实车辆日志回放、更多人因实验，以及把 \(W\) 放进真正的 deployment safety case。

### English answer

I would name three.

First, the experiments are not large-scale road validation. They show that the model runs and behaves as expected, but they do not give real-crash statistical accuracy.

Second, the human parameters still need better calibration. I used literature and reasonable settings, but the next step should be human-subject studies or naturalistic driving data.

Third, real deployment depends on logs and time sync. If the ECU, DMS, HMI, planner, and DSSAD timestamps do not line up, or if key records are missing, RMMA becomes much harder to use.

So the next steps are hardware-in-the-loop testing, real vehicle-log replay, better human calibration, and putting \(W\) into an actual deployment safety case.

### 答辩要点

- 不回避 limitation。
- 把 limitation 接到 future work。

---

## 11. 如果有人质疑“这不是常识吗？接管太晚就不该怪人。”

### 中文答法

直觉上确实是常识：太晚的接管不能简单怪人。

但论文不能只停在这句话。RMMA 做的是把“太晚”算出来：还剩多少时间，人需要多少反应和恢复时间，系统自己最小风险动作还够不够，日志能不能复盘。

这样事故后就不是只靠一句“我觉得太晚了”，而是可以从 trace 和日志里重新算一遍。

### English answer

The intuition is simple: a very late takeover should not simply be blamed on the human.

But the paper cannot stop at that sentence. RMMA tries to measure what “too late” means: how much time was left, how much time the human needed, whether the system still had a fallback action, and whether the logs are enough to replay the event.

So after an incident, the discussion is not only “I think it was late.” We can recompute the margins from traces and logs.

### 答辩要点

- Common intuition -> numbers from traces and logs.
- 不要说长串抽象词，直接说 “we can recompute it from traces and logs”。

---

## 12. 一句话总结你的贡献？

### 中文答法

一句话说，我不是默认问“人为什么没接管”，而是先问“这次接管任务本来还可不可能完成”。如果不可完成，RMMA 再把失败映射回具体的 CPS 通道和系统侧 actor。

### English answer

My contribution is to change the first question. Instead of asking, “Why did the human not take over?”, I first ask, “Was this takeover still possible?” If it was not possible, RMMA maps the failure back to the CPS channel and the system-side actor.

### 答辩要点

- 这是最好背的一句话。

---

## Experiment Data Follow-Up 实验数据追问

### Q: 你这两个实验的数据到底是什么？

中文：我有两类数据。第一类是 synthetic replay，一共 1000 个事件，10 个 seeds，每个 seed 100 个事件。它里面有 valid handoff、单通道失败和 mixed failure。这个数据的目的不是模拟真实事故频率，而是测试 RMMA 能不能抓住已知失败通道。

第二类是 CARLA V3。它有 8 类场景，每类 10 个 seeds，一共 80 个 raw logs。每个 log 有 321 行，总共 25,680 行时间序列数据。CARLA 的作用是提供轨迹和日志，让我从里面重建 \(\Delta t\)、\(\tau_{\mathrm{SAT}}\)、\(M_C\) 和 \(E\)。

English: I use two types of data.

The first one is synthetic replay: 1,000 events, 10 seeds, and 100 events per seed. It includes valid handoffs, single-channel failures, and mixed failures. Its purpose is not to match real crash frequency. Its purpose is to test whether RMMA catches known failure channels.

The second one is CARLA V3: 8 scenario families, 10 seeds each, so 80 raw logs. Each log has 321 rows, giving 25,680 time-series rows. CARLA gives me traces and logs, and from those I reconstruct \(\Delta t\), \(\tau_{\mathrm{SAT}}\), \(M_C\), and \(E\).

---

### Q: 这些数据是不是太人工了？

中文：是，它们是受控数据，不是 naturalistic driving dataset。但这是有意设计的。

我现在要验证的是模型结构，不是估计真实世界事故概率。受控数据的好处是 ground truth 清楚，我知道哪个通道应该失败，所以可以做消融。比如 average fusion 失败、no evidence 失败、post-hoc \(W\) 失败，这些结论只有在 ground truth 清楚时才比较干净。

English: Yes, the data is controlled. It is not a naturalistic driving dataset. But that is intentional.

At this stage, I am testing the model structure, not estimating real-world crash probability. Controlled data gives clear ground truth. I know which channel is supposed to fail, so I can run ablations cleanly. That is why I can see average fusion, no evidence, and post-hoc \(W\) break different parts of the model.

---

### Q: 为什么 synthetic replay 要做 10 seeds，每个 100 events？

中文：主要是为了避免结果只来自一次随机构造。每个 seed 都有相同的结构：20 个 valid handoff、40 个单通道失败、40 个 mixed failure。然后我对 \(\Delta t\)、\(\tau_{\mathrm{SAT}}\)、\(M_C\) 和 \(E\) 加小扰动，模拟时间戳误差、DMS 识别误差、planner reconstruction error 和日志质量波动。

所以 10 seeds 不是为了声称真实世界统计显著性，而是为了说明结果在小噪声和不同随机样本下不会马上崩掉。

English: The 10 seeds are there to avoid relying on one random construction.

Each seed has the same structure: 20 valid handoffs, 40 single-channel failures, and 40 mixed failures. I also add small noise to \(\Delta t\), \(\tau_{\mathrm{SAT}}\), \(M_C\), and \(E\), which mimics timestamp error, DMS uncertainty, planner reconstruction error, and log-quality variation.

So the 10 seeds do not prove real-world statistical significance. They show that the result is not fragile under small noise and different random samples.

---

### Q: Table III 这几列分别是什么意思？

中文：Table III 不是普通 accuracy table，它对应 RMMA 的三个任务。

第一列 false-valid invalid transfers，问的是：本来应该 invalid 的接管，有多少被模型错放过去了。这个数字越低越好。

第二列 failed-channel recall，问的是：如果失败发生在 time、awareness、control 或 evidence，模型有没有抓到正确通道。

第三列 top-actor accuracy，问的是：通过 \(W\) 做 actor allocation 之后，排第一的 actor 是否和预设 ground truth 一致。

第四列 mixed shared allocation，专门看 mixed failure。因为真实事故往往不是单点失败，所以它问的是模型能不能给出 shared responsibility，而不是硬塞给一个 actor。

English: Table III is not a normal accuracy table. It maps to the three jobs of RMMA.

The first column, false-valid invalid transfers, asks: among handoffs that should be invalid, how many did the model wrongly accept? Lower is better.

The second column, failed-channel recall, asks whether the model catches the right failed channel: timing, awareness, control, or evidence.

The third column, top-actor accuracy, checks whether the highest-ranked actor after applying \(W\) matches the designed ground truth.

The fourth column, mixed shared allocation, focuses on mixed failures. Real incidents are often not one clean failure, so this column checks whether the model can represent shared responsibility instead of forcing everything onto one actor.

---

### Q: Table III 的 baseline 结果怎么解释？

中文：baseline RMMA 的核心结果是四个数字。

False-valid rate 是 \(0.8 \pm 0.9\%\)，说明它很少把 invalid handoff 错判成 valid。Failed-channel recall 是 \(99.2 \pm 0.9\%\)，说明它基本能抓到失败通道。Top-actor accuracy 是 \(98.6 \pm 1.5\%\)，说明通过固定 \(W\) 做 actor allocation 时，排第一的 actor 大多数是对的。Mixed shared allocation 是 \(82.0 \pm 7.3\%\)，说明它不是只能处理单一失败，也能处理 mixed failure。

所以 Table III 的 baseline 不是在说“这个模型预测真实事故有 99% 准”。更准确地说，它说明：在已知 ground truth 的 replay test 里，RMMA 能稳定完成 validity、failed-channel diagnosis 和 actor allocation 这三件事。

English: The baseline RMMA result has four key numbers.

The false-valid rate is \(0.8 \pm 0.9\%\), so it rarely accepts an invalid handoff. Failed-channel recall is \(99.2 \pm 0.9\%\), so it usually catches the failed channel. Top-actor accuracy is \(98.6 \pm 1.5\%\), so the actor ranked first by the fixed \(W\) is usually the designed one. Mixed shared allocation is \(82.0 \pm 7.3\%\), so the model can handle mixed failures instead of only single-channel cases.

So I would not say Table III proves 99% real-world accident accuracy. I would say it shows RMMA can reliably perform three tasks in replay: validity checking, failed-channel diagnosis, and actor allocation.

---

### Q: Table III 里最重要的 ablation 是什么？

中文：最重要的是 average-fusion gate，因为它直接挑战 RMMA 的 minimum gate。

Baseline 的 false-valid rate 是 \(0.8\%\)，但 average fusion 变成 \(83.1\%\)。这说明如果把四个 margin 做平均，一个很危险的负 margin 可能被其他正 margin 掩盖。它会把很多本来 invalid 的 transfer 放过去。

No evidence margin 也很重要。去掉 \(M_E\) 后，false-valid rate 从 \(0.8\%\) 到 \(13.2\%\)，说明证据不是 paperwork。没有足够日志时，handoff 很难可靠复盘。

Post-hoc actor weights 是另一个关键。它的 false-valid rate 还是 \(0.8\%\)，failed-channel recall 还是 \(99.2\%\)，但 top-actor accuracy 掉到 \(27.6\%\)。这说明 validity gate 可以对，但如果 \(W\) 事故后再调，责任分配会崩掉。

English: The most important ablation is average fusion, because it directly tests the minimum gate.

The baseline false-valid rate is \(0.8\%\), but average fusion raises it to \(83.1\%\). That means averaging the margins can let a dangerous negative margin be hidden by positive margins from other channels.

No evidence margin is also important. Removing \(M_E\) raises the false-valid rate from \(0.8\%\) to \(13.2\%\). That shows evidence is not just paperwork. If the logs are not good enough, the handoff cannot be reliably replayed.

Post-hoc actor weights show a different failure. The false-valid rate stays at \(0.8\%\), and failed-channel recall stays at \(99.2\%\), but top-actor accuracy drops to \(27.6\%\). So the gate can still be right, but allocation becomes unreliable if \(W\) is chosen after the event.

---

### Q: Median-latency gate 和 no timing-interface slack 说明什么？

中文：这两行是为了把模型和 CPS 课程里的 timing grounding 接起来。

Median-latency gate 把 \(L_{0.95}\) 换成 median latency，false-valid rate 从 \(0.8\%\) 到 \(12.4\%\)。含义是：只看平均或中位反应时间，会低估 long-tail takeover time。接管问题最危险的恰恰是尾部，不是典型值。

No timing-interface slack 去掉了网络延迟、调度抖动、时钟漂移、执行缓冲这些工程 slack，false-valid rate 到 \(7.6\%\)。这说明 \(\delta_M\) 不是随便加的保守项，它把 RTOS、车内网络、日志提交延迟这些 CPS timing effects 接进了模型。

English: These two rows connect the model back to CPS timing.

The median-latency gate replaces \(L_{0.95}\) with median latency. The false-valid rate rises from \(0.8\%\) to \(12.4\%\). The meaning is simple: if we only use a typical human response time, we underestimate the long tail. Takeover risk lives in the tail, not in the average case.

No timing-interface slack removes the extra buffer for network delay, scheduling jitter, clock drift, actuation delay, and log commit delay. The false-valid rate rises to \(7.6\%\). So \(\delta_M\) is not just a random conservative term. It is how the CPS timing interface enters the handoff model.

---

### Q: Table III 里的 mean ± std 怎么读？

中文：这里的 mean ± std 是跨 10 个 seeds 的结果，不是一个单次实验。比如 baseline false-valid 是 \(0.8 \pm 0.9\%\)，意思是不同 seeds 下平均约 \(0.8\%\)，波动约 \(0.9\%\)。

我不会把它说成真实道路统计置信区间。它更像 robustness check：换 seed、加小噪声之后，baseline 仍然稳定，而几个 ablation 仍然明显更差。

English: The mean and standard deviation are computed across 10 seeds.

For example, baseline false-valid is \(0.8 \pm 0.9\%\). That means the average across seeds is about \(0.8\%\), with about \(0.9\%\) variation.

I would not present this as a real-road confidence interval. It is more like a robustness check: after changing seeds and adding small noise, the baseline remains stable, and the ablations remain clearly worse.

---

### Q: CARLA V3 里每个 scenario family 是什么？

中文：一共有 8 类。一个是 valid handoff，作为正样本。三个是单通道失败：late trigger 是 time failure，cf failure 是 control failure，evidence failure 是 evidence failure。还有 obstacle late trigger，它也是 time failure，但时间压力来自障碍物，而不是 ODD exit。

剩下的是 mixed failures，比如 time + control、control + evidence、time + awareness + evidence。它们用来测试 RMMA 是否只能抓单一失败，还是能处理 shared failure。

English: There are 8 families.

One is valid handoff. Then there are single-channel failures: late trigger for timing, cf failure for control, and evidence failure for logging. There is also obstacle late trigger, which is also timing failure, but the pressure comes from an obstacle horizon instead of only ODD exit.

The remaining ones are mixed failures, such as time plus control, control plus evidence, and time plus awareness plus evidence. These test whether RMMA can handle shared failures, not only one clean failure at a time.

---

### Q: CARLA 数据里具体记录了什么特征？

中文：最重要的不是 RGB 图像，而是 trace 和日志字段。

\(\Delta t\) 来自 hazard horizon，比如障碍物距离、ODD exit 距离以及 TOR 时刻。 \(\tau_{\mathrm{SAT}}\) 来自 HMI/DMS 状态机，也就是 TOR 之后人什么时候第一次达到 manual-control-ready。 \(M_C\) 来自简化 rollout，用轨迹状态和控制记录估计还有没有可行避险动作。 \(E\) 来自 log write rate 和 timestamp continuity，也就是记录是否完整、是否能复盘。

English: The most important part is not the RGB image. It is the trace and log fields.

\(\Delta t\) comes from the hazard horizon, such as obstacle distance, ODD-exit distance, and the TOR time. \(\tau_{\mathrm{SAT}}\) comes from the HMI/DMS state machine, meaning when the human first becomes manual-control-ready after the TOR. \(M_C\) comes from a simplified rollout using trace state and logged control artifacts. \(E\) comes from log write rates and timestamp continuity, meaning whether the event can be replayed.

---

### Q: CARLA V3 的数据质量有没有异常？

中文：我会说没有明显异常，但要讲清楚“没有异常”的意思。

80 个 raw logs 都生成成功，obstacle spawn 是 80/80，障碍物距离字段 25,680/25,680 行都非空，ODD 距离和 obstacle 距离在 80/80 个文件里都是单调接近 hazard 的。所有 80 个 event rows 都从 trace/runtime artifacts 重建，没有用 metadata fallback。

同时，physical collision flag 是 0。这个不是异常，而是实验定义：V3 是 kinematic replay 和 horizon reconstruction，不是碰撞动力学实验。

English: I would say there is no obvious data-quality issue, but I would define what that means.

All 80 raw logs were generated. Obstacle spawn succeeded in 80 out of 80 runs. Obstacle distance is non-empty in all 25,680 rows. ODD distance and obstacle distance are monotone toward the hazard in all 80 files. All 80 event rows reconstruct the RMMA inputs from trace/runtime artifacts, without metadata fallback.

The physical collision flag is 0. That is not an anomaly. It is part of the experiment design: V3 is kinematic replay and horizon reconstruction, not a collision-dynamics experiment.

---

### Q: 为什么 CARLA 的 valid handoff validity rate 是 1.00，其他 invalid family 是 0.00？会不会太完美？

中文：这个问题很关键。它看起来“太完美”，是因为 CARLA V3 不是自然道路采样，而是 scenario-cell validation。每个 scenario family 本来就是为了测试一个明确的通道：valid handoff 应该通过，late trigger 应该失败，evidence failure 应该失败，mixed failure 应该失败。

所以这里不要把 1.00 和 0.00 讲成真实世界准确率。它说明的是：当场景按预期制造出某类失败时，从 CARLA trace 重建出的 margins 确实落在对应方向。

English: This is an important point.

It looks perfect because CARLA V3 is scenario-cell validation, not natural-road sampling. Each family is built to test a clear channel: valid handoff should pass, late trigger should fail, evidence failure should fail, and mixed failure should fail.

So I would not present 1.00 and 0.00 as real-world accuracy. I would present them as a sanity check: when the scenario creates a known failure, the reconstructed margins move in the expected direction.

---

### Q: hazard source distribution 说明什么？

中文：CARLA V3 里 converted events 的 hazard source 有 52 个 obstacle，28 个 ODD exit。这说明 timing pressure 不只是来自 ODD 边界，也来自具体障碍物逼近。

这对我的模型有帮助，因为 RMMA 的 \(\Delta t\) 不应该只绑定一个固定定义。它可以来自 ODD exit，也可以来自 obstacle horizon。只要它表达的是“接管前还剩多少时间”，就能进入同一个 margin calculation。

English: In the converted CARLA events, 52 hazards come from obstacle horizon and 28 from ODD exit. This matters because the timing pressure is not only an ODD-boundary issue. It can also come from an approaching obstacle.

That supports the model because \(\Delta t\) should not depend on only one type of hazard. It can come from ODD exit or obstacle horizon. As long as it measures how much time remains before the situation becomes unrecoverable, it can enter the same margin calculation.

---

### Q: 你没有在 presentation 里讲完整数据特征，会不会削弱实验说服力？

中文：不会，只要我在答辩里能补上。presentation 时间有限，我选择讲实验设计、核心图和主结果。数据特征比如 1000 synthetic events、80 CARLA logs、25,680 raw rows、8 scenario families、10 seeds、noise 和 seed variation，可以放在 Q&A 或 backup slide。

如果老师追问，我会强调：这些数据不是大规模真实道路数据，但它们覆盖了模型需要防守的关键情况：valid、single-channel failure、mixed failure、noise、seed variation、obstacle horizon 和 ODD horizon。

English: I do not think so, as long as I can explain it in Q&A.

In the presentation, I focus on the experiment design, the key figure, and the main result. Details such as 1,000 synthetic events, 80 CARLA logs, 25,680 raw rows, 8 scenario families, 10 seeds, noise, and seed variation can be handled in Q&A or backup slides.

If asked, I would say the data is not large-scale road data, but it does cover the cases the model needs to defend: valid handoff, single-channel failure, mixed failure, noise, seed variation, obstacle horizon, and ODD horizon.

---

## Quick Answer Bank

### Q: Did the experiments prove RMMA is legally correct?

中文：没有。它证明的是模型逻辑能在受控数据和仿真 trace 上跑通。法律正确性要靠独立的法律标准。

English: No. They show that the model logic runs on controlled data and simulator traces. Legal correctness needs separate legal standards.

### Q: Why is evidence margin part of safety, not just paperwork?

中文：因为复盘不了，就很难判断责任是否真的转移过。证据缺失会让接管变成口说无凭，所以 \(M_E\) 不只是 paperwork。

English: Because if we cannot replay the handoff, we cannot really judge it. Missing evidence turns the event into a story, so \(M_E\) is not just paperwork.

### Q: What does CARLA add beyond synthetic replay?

中文：Synthetic replay 测“模型抓不抓得住已知失败”；CARLA 测“这些量能不能从仿真记录里取出来”。

English: Synthetic replay asks whether the model catches known failures. CARLA asks whether the needed numbers can be extracted from simulator traces.

### Q: Why discuss Tesla and Waymo together?

中文：Tesla 更像驾驶员持续监督；Waymo 更像 L4 系统侧负责。RMMA 连接这两个问题：L3 看能不能转给人，L4 看系统侧哪个通道失败。

English: Tesla is closer to driver supervision. Waymo is closer to L4 system-side responsibility. RMMA connects both: in L3, can the task be transferred to a human? In L4, which system-side channel failed?

---

## Public Sources For Defense

- Tesla Model 3 Owner's Manual, Autosteer: hands-on assistance, driver attentiveness, take-over warnings. https://www.tesla.com/ownersmanual/model3/en_us/GUID-20F2262F-CDF6-408E-A752-2AD9B0CC2FD6.html
- Waymo, "Sharing our safety framework for fully autonomous operations": safety framework, fully autonomous operations, public-road performance data. https://waymo.com/blog/2020/10/sharing-our-safety-framework/
- Waymo Safety Impact page: safety case, remote assistance, crash-rate safety research. https://waymo.com/safety/impact/
- NHTSA Standing General Order on Crash Reporting: ADS and Level 2 ADAS crash reporting, reporting requirements and limitations. https://www.nhtsa.gov/laws-regulations/standing-general-order-crash-reporting
- SAE J3016 visual chart / levels of driving automation. https://www.sae.org/binaries/content/assets/cm/content/blog/sae-j3016-visual-chart_5.3.21.pdf
