# 超越紧急接管

## 执行摘要

本文是题为“Beyond Emergency Takeover: Legal and Ethical Accountability in Future L3/L4 Autonomous Driving Handoffs”的中文项目准备与概念文件，供后续整理为 IEEE 风格课程报告之用。核心判断是：在未来 L3/L4 自动驾驶乘用车中，**“人类紧急接管”不应再被视为默认安全机制，而应被重构为一种只有在满足明确技术与法律条件时才成立的责任转移机制**。现有标准与监管已经隐含了这一趋势：L3 与 L4 的根本差别不只在“自动化程度”，更在于**谁负责 DDT fallback 与最小风险条件（MRC）**；同时，官方监管文本也越来越强调 ODD、fallback、MRM、operational control 和授权责任，而不是抽象地要求“司机随时接管”。citeturn10view2turn10view5turn30view0turn10view12

从人因证据看，接管问题的核心不只是“手放回方向盘要几秒”，而是**情境感知重建、决策、稳定操控恢复**是否真正完成。经典与近年的研究都表明：较短接管时间虽然可能让反应更快，却往往伴随更差的接管质量；若留给驾驶员的时间不足，驾驶员无法形成足够的情境感知；甚至在可预测场景中，驾驶横向控制的真正稳定恢复也可能远超 10 秒。换言之，**“3 秒接管”在法律上可以书写，在工程上却未必可兑现。**citeturn18view5turn18view6turn18view4turn21view0

因此，本文建议将项目主线收束为：**未来 L3/L4 handoff 的正当性，不取决于系统能否“提醒过人类”，而取决于系统是否在 handoff 之前已经维持了可控态、完成了足够的情境转移、并在无人有效接管时能够执行与场景匹配的 Minimum-Risk Maneuver。**在此基础上，本文将港口/园区 AGV 的“异常塔式架构”作为支持性对照：AGV 的经验并不是说“乘用车可以直接照搬远程驾驶”，而是说明**“安全降级 + 异常上送 + 远程/上层判断”在技术组织上是可设计的**；但公路开放环境下，远程介入还会遇到连接、态势感知、网络安全与法律灰区等额外挑战，因此它只能构成 L3/L4 问责重构的参考，而不是免责捷径。citeturn23view0turn23view1turn24view0turn33view0

建议最终排版采用 **A4、单栏、约 6–8 页**，主文控制在一篇紧凑的分析型报告长度，包含 3–5 幅图、2–3 个主表格，并将案例、关键词与扩展参考文献放入附录。

## 项目目标、边界与交付物

本项目的目标，是为一篇聚焦**未来 L3/L4 自动驾驶乘用车**的 CPS 法律伦理报告建立一条技术与规范紧密耦合的主线。讨论对象只限于：具有明确 ODD、会发生 ODD 退出或性能退化、并且存在“系统—人类”控制权转移问题的 L3/L4 **乘用车**。不讨论 L2 监督式 ADAS，也不把没有 human handoff 的纯 L5 作为主体；L4 robotaxi/NUiC 只作为边界参照，用来说明 handoff 问题在更高等级下如何被“系统化消解”。这一定义边界与 entity["organization","SAE International","standards organization"] 的等级划分逻辑一致：L3 的关键是系统完成 DDT 但不永久承担 fallback，L4 的关键是系统在其 ODD 内承担 DDT 与 fallback。citeturn15view0turn30view0turn10view2

本文显式采用以下前提假设。其一，**法域不预设**：除特别说明外，默认在一般普通法与现代交通监管框架下讨论，并用英国近年的自动驾驶立法作为最清晰的正法例子，用美国官方技术监管文本作为补充参照。其二，**未来导向**：不把重点放在“某一家车企当下能否靠更好感知临时解决某个 bug”，而是放在即便技术继续进步，仍将持续存在的结构性问题：ODD 退出、边缘场景不可预告、接管窗口极短、人因失配、以及责任如何分配。其三，**课程交付逻辑**偏分析型而非造车型：主要成果是一个严密的概念框架、场景化分类、问责矩阵和研究计划，而不是开发一套完整 AV 控制器。citeturn31view0turn12view1turn10view12

建议本项目回答四个研究问题。第一，**在什么时间尺度上，人类接管才具有技术可行性与法律正当性？**第二，**MRM 应如何分层，何时必须由系统独立完成，何时才允许转向人类？**第三，**AGV/工业自动化中的异常处理模式能为公路 L3/L4 提供哪些设计原语，又在哪里失效？**第四，**责任转移应基于哪些可验证条件，而不是基于“提醒过了所以免责”这种弱标准？**这些问题与官方文本对 fallback、ODD、MRC、operational control、user-in-charge 与 remote operation 的关注高度一致。citeturn10view2turn10view12turn12view1turn33view0

建议最终交付物包括：一篇主报告；一个“时间尺度分类 + MRM 分类 + 责任矩阵”的主表；两幅 mermaid 图；一个文献矩阵；以及附录中的检索关键词与扩展参考目录。若篇幅允许，还可额外附一页“高分亮点说明”，突出本文把**法律责任分配**而非“某个硬件缺陷”作为主亮点的理由。

## 统一主线与优化后的大纲

最适合本题的主线不是笼统批评“自动化不安全”，而是更具体地指出：**未来 L3/L4 的根本规范难题，在于把人类当作 AI 能力边界之外的即时兜底器，却又没有证明这种兜底在认知、控制和法律上真实可行。**官方与标准文件实际上已经给出重心：系统必须定义 ODD，必须设计 fallback，必须在无法继续安全运行时把车辆带入 MRC；若存在 user-in-charge，还必须证明 transition demand 本身是安全的，并在 transition period 结束时明确法律效果。citeturn10view2turn10view5turn12view1turn11search15

因此，报告结构不宜把“接管时间”“MRM”“责任框架”拆成彼此独立的三章，而应将它们合并成一条连续论证链：**先以时间尺度说明什么样的接管在事实上不成立；再以 MRM 说明系统在不同时间窗内究竟应做什么；最后再把责任分配绑定到这些技术前提是否成立。**这样才能避免“技术部分说一套、法律部分另起炉灶”的割裂。与此同时，AGV 章节应放在问责框架之前，因为它承担的是“概念桥梁”作用：先证明“异常不上推给现场人类、而是通过安全降级和上层处理来解决”在别的 CPS 中已经存在，再据此批评公路 L3 的旧式 handoff 逻辑。citeturn23view0turn23view1turn24view0turn33view0

优化后的整篇报告可按如下逻辑展开。引言先限定问题到**未来 L3/L4 自动驾驶乘用车**，并提出 thesis：未来 handoff 的正当性必须建立在“系统能力边界 + 最小风险机动 + 可验证责任转移条件”之上，而不能建立在“驾驶员总会在最后几秒恢复为完美司机”的想象上。随后进入一个合并后的中段：先给出 handoff 的**时间尺度分类**，再给出 **MRM-1/2/3** 分类，并解释不同道路场景下为什么某些 MRM 可行、某些不可行。然后插入 AGV 对照案例，作为“异常塔式架构”的技术支持。最后，在问责框架部分把 time-to-takeover、situational-awareness transfer、control feasibility 做成正式判准，提出责任矩阵与法律原则。这样的大纲更适合写成一篇逻辑咬合紧密的 IEEE 风格论文。citeturn18view1turn21view0turn10view5turn12view1

## 时间尺度分类与最小风险机动

接管问题最容易被误写成“驾驶员几秒内能碰到方向盘”。但文献表明，真正 relevant 的不是单一 reaction time，而是**从警报发出到人类重建情境感知、理解风险、决定策略、恢复稳定控制**的整段过程。短时间窗口可能压低 ToT，却提升急打方向、急刹、偏航和碰撞风险；更长时间预算并不自动意味着更安全，但至少为认知与器官动作留下空间。尤其值得注意的是，研究显示人类在自动化脱环后，横向控制稳定恢复可明显晚于“接管开始”的时间点。citeturn18view5turn18view6turn18view4turn21view0

基于上述证据，并结合 entity["organization","UNECE","United Nations Economic Commission for Europe"] ALKS 10 秒 transition 规则与英国 AV Act 对 transition period 的立法思路，本文建议将未来 L3/L4 handoff 按时间尺度划分为 **0–2 秒、2–10 秒、10 秒以上**三类。这个分类不是生理学精确阈值，而是面向 CPS 法律伦理分析的工程—规范分层：它回答的不是“人能不能动”，而是“这个 handoff 是否足以产生道义与法律责任”。citeturn17search4turn17search6turn12view1

```mermaid
timeline
    title L3/L4 handoff 时间窗口
    0s : 故障/ODD退出触发
    0s-2s : 系统必须保持闭环控制
           : 人类仅可能进行本能反应
    2s-10s : 系统维持可控态并发出多模态 transition demand
            : 人类开始重建情境感知
    10s+ : 才可能进入“有条件的法律上有效接管”
         : 若人类无响应，系统执行 MRM 并进入 MRC
```

下表是本文建议采用的“时间尺度分类—系统动作—人类角色—法律含义”主表。它是对现有标准、人因研究与监管逻辑的综合归纳，而不是某一份标准文本的逐字复述。citeturn18view1turn18view4turn21view0turn12view1

| 时间窗 | 典型未来场景 | 系统必须做什么 | 人类角色 | 法律/伦理含义 |
|---|---|---|---|---|
| 0–2 秒 | 高速下前车突然坠物；轮胎爆裂并诱发横摆；隧道入口处感知瞬时失真；施工区数字地图与物理锥桶严重错位 | 保持纵横向闭环控制；优先稳定车身、限幅转向/制动、保持车道或最短安全轨迹；立即进入 MRM 准备态 | 几乎不可能形成充分接管；最多执行本能确认或辅助刹车 | **原则上不得把主要责任转给人类**。若此窗内要求人类接管，属于不合理义务设定 |
| 2–10 秒 | ODD 即将结束；主传感器退化但冗余仍可维持；高速出口关闭需改道；低温雨雪导致可运行能力下降 | 继续维持可控态；发出多模态 transition demand；展示关键风险对象、系统健康状态、建议动作；若人类未响应则转入 MRM-1/2 | 人类可以开始恢复 SA 并准备接管，但不应被假定已具备完整操控能力 | **责任只能部分、附条件地转移**。系统仍负主要安全责任，尤其对应急轨迹与 MRM 选择 |
| 10 秒以上 | 规划性退出 ODD；长距离施工改道；车道封闭提前广播；需驶离高速进入人工区；请求远程协助 | 维持稳定自动驾驶；完成 SA transfer；明确 transition period 与期满提醒；必要时等待 remote advice 或执行 MRM-3 | 人类才可能成为“法律上有意义的 fallback actor” | **可以讨论责任转移**，但前提是接管时间、SA transfer、控制可行性都满足阈值 |

在 MRM 分类上，本文建议直接借用并扩展 entity["organization","ISO","International Organization for Standardization"] 23793 的语言。ISO 23793-1 已明确把 **type 1 straight stop** 与 **type 2 in-lane stop** 纳入最小风险机动框架；在研的 ISO 23793-2 则把 **type 3 road shoulder stop** 作为单独部分处理。由此可以把项目中的 MRM taxonomy 规范化为：**MRM-1 直线减速停止、MRM-2 车道内停止、MRM-3 路肩/安全港停靠**。citeturn10view5turn29view0

从技术可行性看，这三类 MRM 不是“越高级越好”，而是**与时间窗、道路几何、感知剩余能力和基础设施条件耦合**。在有路肩、几何简单、周边车流可预测的高速环境，MRM-3 通常是最优目标；但若没有路肩、处于隧道、施工区、匝道编织段，或横向感知已明显退化，则 MRM-3 可能反而引入更高风险，此时 MRM-2 更现实，但会带来被后车追尾的系统性风险，需要更强的灯光、警报、联网提示和交通管理配合。官方文本也已承认 minimal risk condition 具有环境依赖性，而不是一种单一动作模板。citeturn10view2turn10view12turn26search3turn26search1turn17search6

城市环境中，问题更复杂。低速城市路口、公交停靠区、无保护左转、学校门前、地下车库出口等场景，**“立即停住”不一定是最低风险**；更合理的 MRM 可能是以受限速度继续短距行驶到可停靠点，或者在保持车道的同时等待更高级别授权。这与 NHTSA 对 fail-safe / fail-operational 层级化策略的描述一致：是否继续运行、降级运行还是立即停止，取决于 failure nature 与 initial conditions，而非一刀切。citeturn30view1turn10view2turn28view2

下面这幅图可作为主文中的第二幅核心示意图，用来说明 MRM 决策逻辑。它不是替代控制算法，而是把法律和架构层面的判断条件可视化。citeturn10view5turn10view12turn25view4

```mermaid
flowchart TD
    A[检测到 ODD 退出 / 系统退化 / 关键故障] --> B{剩余感知与控制能力足够?}
    B -- 否 --> C[立即执行 MRM-1 或 MRM-2]
    B -- 是 --> D{可在当前道路几何下到达安全港?}
    D -- 是 --> E[执行 MRM-3]
    D -- 否 --> F{是否有足够时间完成有效 handoff?}
    F -- 否 --> C
    F -- 是 --> G[发出 transition demand + SA transfer]
    G --> H{人类确认且控制可行?}
    H -- 是 --> I[受控接管]
    H -- 否 --> J[系统继续控制并执行匹配场景的 MRM]
    C --> K[MRC]
    E --> K
    I --> L[责任按规则转移]
    J --> K
```

## AGV 异常塔对照案例

把 AGV 放进这篇报告，并不是为了说“港口 AGV 比自动驾驶更高级”，而是为了提供一个**更成熟的异常处理组织模式**。在自动化集装箱码头和受控物流场景中，远程操作员往往不是持续驾驶员，而是**异常处理员**：正常流程由调度系统、交通控制系统与自动化设备闭环运行；只有在例外情形下，远程控制台才介入。PEMA 的行业资料明确指出，某些 fully automated 作业环节里，remote operator “only needed for exception handling”，而异常管理之所以关键，在于必须快速检测、理解并干预；Kalmar 的对比白皮书则强调，港区自动化之所以更早落地，一个根本原因是它工作在**closed/controlled environment**。citeturn23view0turn23view1turn24view0turn24view4

这意味着，AGV 能提供三条非常有价值的设计原语。第一，**安全降级优先于人类即刻物理接管**：先把系统带入可控低风险态，再上送异常。第二，**把人的角色从“瞬时救火员”向“上层裁决者/例外处理者”提升**：人类更适合处理低频高复杂的语义判断，而不是在毫无上下文的 2–3 秒里重新接管方向盘。第三，**把责任锚定在组织与系统级控制上**：谁定义 ODD、谁设异常阈值、谁维持远程运行能力、谁监控运营安全，谁就不应把全部责任在最后几秒甩给一名坐在车里的普通用户。citeturn23view0turn10view12turn12view1

但 AGV 只能作为**支持性对照**，不能简单移植到开放道路。原因也很清楚：公路不是封闭园区，混行主体更多、交通法约束更复杂、道路几何更不稳定、连接与网络安全要求更高。英国 entity["organization","Law Commission of England and Wales","UK law reform body"] 关于 remote driving 的官方建议明确指出，超视距远程驾驶在公共道路上仍面临连接可靠性、态势感知、人因负担与网络安全等显著挑战，而且目前仍处于法律灰区；安全责任也不应主要压在远程个体身上，而应由组织承担。换言之，**AGV 说明“异常上送”可行，但不说明“远程车手可以替代本地 fail-operational 设计”。**citeturn33view0turn33view1

因此，在乘用车 L3/L4 语境下，最合理的 AGV 启示不是“远程替你开”，而是：**在足够长的时间窗内，远程协助可以作为 planning/supervision layer；在极短时间窗内，必须由车端系统自身承担安全闭环。** 这一点恰好支持本文的核心法律立场：如果车端在 0–2 秒或 2–10 秒窗口内没有足够能力维持可控态，却仍设计成把事故风险瞬间甩给人类，那么问题首先是架构责任，而不是驾驶员义务。citeturn33view0turn10view2turn25view4

## 问责框架

本文建议把 handoff 问责从“有没有提示过司机”重写为三个形式化判准：**time-to-takeover、situational-awareness transfer、control feasibility**。这三个判准分别回答三个不同问题：是否给了足够时间；是否完成了足够的语境转移；以及即便人类立即响应，是否真的具备物理和动态上的可控性。人机协作领域关于 meaningful human control 的 tracking / tracing 讨论，恰好为这一框架提供了伦理语言：只有当系统行为能追溯到可理解、可监督、可承担责任的人类与组织，并且系统在具体情境中能响应这些人的理由与约束时，“人类控制”才有意义。citeturn34view0turn34view1turn18view1

具体而言，可将三项标准定义如下。**TTT（Time-to-Takeover）**：从 transition demand 发出到“若由人类接管仍可避免不可接受风险”的最后时点之间的剩余时间。它不是简单警报持续时间，而是带场景约束的安全时间预算。**SAT（Situational-Awareness Transfer）**：系统是否把接管所需的最少关键信息有效转移给人类，包括车辆状态、主要风险对象、推荐动作、系统健康状态、剩余 ODD、期满时刻与 MRM 计划。**CF（Control Feasibility）**：在当前车速、附着、道路几何、交通密度、可用执行器和人类姿态/状态下，人类是否还有现实可行的控制余地。只要这三者之一不成立，就不应认定 handoff 已完成，更不能据此把主要责任自动转给人类。citeturn18view4turn18view6turn21view0turn10view12

基于这三个判准，本文提出四条决策规则。第一，**若 CF 不成立，系统不得把责任转移给人类**；例如高速爆胎后的横摆恢复、隧道内横向感知残缺、极短 TTC 的前向突发事件，都属于这一类。第二，**若 SAT 不成立，即使 TTT 表面上足够，责任也不能完整转移**；一个只会闪红灯但不提供关键风险对象与推荐动作的 HMI，不构成有效 handoff。第三，**若 TTT 处于 2–10 秒的中间窗，应 presumptively 认定为“系统主责、人类辅助”**，除非有额外证据证明用户已恢复必要情境感知并具备可行控制。第四，**只有当 TTT 充分、SAT 充分、CF 成立且 transition demand 本身符合授权要求时，transition period 结束后，人类责任才可能开始上升。**这与英国 AV Act 的结构高度一致：UiC 在车辆 self-driving 时对驾驶方式享有免责任，但在有效 transition period 届满后，若 properly requested 仍未接管，责任才可能回到 UiC；同时，如果车辆未按授权要求处理“未接管”情形，系统方仍需负责。citeturn12view1turn11search15turn11search4turn11search9

下表是建议直接放入主文的“责任分配矩阵”。它是本文的规范性提案，目的不是提供现行法答案，而是给出一套**可论证、可操作、可扩展**的 future-oriented 框架。

| 场景条件 | 系统状态 | 人类状态 | 默认责任分配 | 说明 |
|---|---|---|---|---|
| 0–2 秒突发高风险事件 | 系统仍有部分/全部执行能力 | 无法完成有效接管 | 制造商/ASDE/运营主体主责 | 人类不应被赋予不可能义务 |
| 2–10 秒窗口，已报警但 SA transfer 不充分 | 可控但退化 | 已响应但无充分态势感知 | 系统主责，人类次责或免责 | “有提示”不等于“有意义接管” |
| 10 秒以上，系统完成合格 transition demand，用户保持适格 | 可控且信息完整 | 已确认、可接管 | 责任可随 transition period 结束而部分转移 | 需记录证据链 |
| 用户故意篡改、越权启用、明知 ODD 不符仍使用 | 系统被人为干预 | 用户存在可归责行为 | 用户责任显著上升 | 不能把恶意/重大过失交给系统承担 |
| 系统在“无人接管”情形下未按授权要求执行 MRM | 系统不符合授权/设计承诺 | 用户可能未响应 | 系统/ASDE 仍主责 | 法律应惩罚不合格系统，而非惩罚其受害用户 |

在法律原则层面，本文建议提出五条可写进结论或政策建议的原则。**能力边界原则**：不能基于人类反射神经为系统能力缺口免责。**可转移性原则**：只有当 handoff 在时间、信息和控制上都可转移，责任才可转移。**保留控制原则**：在不可行窗口，系统必须保留控制并执行 MRM。**组织责任原则**：对 L4/remote assistance/operational control，责任主体应包括 ASDE、fleet operator、licensed operator 等组织层角色，而不只是一名“坐在座位上的人”。**证据对称原则**：谁主张责任已转移，谁就应证明 TTT、SAT、CF 和 HMI/日志证据满足要求。citeturn10view12turn12view1turn33view0

## 研究方法、文献与实施计划

最适合本项目的方法，不是泛泛讨论“自动驾驶伦理”，而是采用**场景化规范分析**。具体做法是：先用标准与人因文献建立 taxonomy；再用法规与官方事故调查建立“责任边界”；最后把两者合成一个**技术—法律 co-design** 框架。这个方法与 ISO 34502 的 scenario-based safety evaluation 思路，以及 NHTSA 对 ODD、failure modes、fail-safe/fail-operational 机制的强调是一致的。citeturn10view6turn30view1

文献优先级建议如下。**第一层是标准与官方监管文本**：SAE J3016、ISO 26262、ISO 21448、ISO 34502、ISO 23793-1/2、UNECE R157、NHTSA ADS 2.0、NHTSA AV STEP NPRM、UL 4600。这一层用于定义 ODD、fallback、MRC/MRM、operational control 和 safety case 语言。citeturn10view2turn10view4turn10view5turn10view6turn10view7turn29view0turn10view12turn17search4

**第二层是人因与 handoff 文献**：Gold 2013 用于说明“更短接管时间并不自动更安全”；Merat 2014 与 Vogelpohl 2018 用于证明脱环后的稳定控制恢复需要额外时间；Tan 2024 和 Jia 2024 用于说明 SA transfer 的复杂性，尤其是侧后方交通的忽略问题；Sekadakis 2025 和既有 takeover meta-analysis 用于量化时间预算、HMI、路型和交通流对 ToT 的影响。citeturn18view5turn18view4turn18view6turn18view1turn18view2turn21view0turn20search4

**第三层是法律与调查材料**：英国 Automated Vehicles Act 2024 及其 explanatory notes、Law Commission 2022 automated vehicles report 与 2023 remote driving advice、Sever 2024 的国际法规综述、NTSB 对 Uber Tempe 事故与 automation complacency 的调查材料。这一层非常关键，因为它们提供了“谁应承担何种责任”的现成制度语言，也能支撑你把“司机不是责任海绵”写成可论证命题，而不只是道德直觉。citeturn12view1turn10view10turn33view0turn31view0turn22view0turn10view3

**第四层是 AGV/工业界支持性材料**：PEMA 的 container terminal automation 与 yard automation 文件、Kalmar 关于 terminal automation 与 self-driving cars 的白皮书，以及现实终端经验综述。它们用于支持“异常塔式架构”的存在与边界，而不是替代公路法规范分析。citeturn23view0turn23view1turn24view0turn23view3

研究实施上，最稳妥的方案是四周到六周。第一周完成 20–30 篇核心文献筛选，建立 literature matrix，字段至少包括：automation level、ODD、触发条件、ToT/transition period、MRM 形式、human role、liability implication。第二周完成时间尺度 taxonomy 和 MRM taxonomy。第三周完成 AGV 对照与责任矩阵。第四周写成首稿并校准术语。若有第五星期，补充一个“案例验证附录”：用 4–6 个未来场景测试你的框架是否得出一致结论。若有第六周，再进行 IEEE 排版、图表统一与摘要压缩。这个进度足以支撑一份课程高分报告，而不要求开发复杂实验平台。

建议主文输出以下三类图表。第一，**时间尺度时间线图**，用于把 0–2s、2–10s、10s+ 与责任边界放在一张图上。第二，**handoff 类型比较表**，比较 emergency takeover、supervised takeover、managed fallback、remote-assisted fallback 的差异。第三，**MRM 决策流程图**，展示从故障检测到 MRC 的逻辑。另建议配三张主表模板如下。

**表一：时间尺度 taxonomy 模板**

| 时间窗 | 触发类型 | 示例场景 | 系统最低义务 | 人类最低义务 | 默认问责 |
|---|---|---|---|---|---|

**表二：handoff 类型比较模板**

| 类型 | 典型时间预算 | SA transfer 要求 | 人类控制要求 | 系统是否必须维持闭环 | 法律性质 |
|---|---|---|---|---|---|

**表三：责任矩阵模板**

| 条件组合 | OEM/ASDE | Fleet/Operator | User-in-Charge | Remote Assistant | 备注 |
|---|---|---|---|---|---|

## 风险、局限与附录

本研究最大的优势，是亮点明确：**与其争论“未来感知会不会更强”，不如追问“即使感知更强，责任究竟何时才能合法地转给人类”。** 但它也有几项需要提前承认的局限。首先，不同法域在刑事责任、行政责任、民事赔偿和保险机制上并不一致；本文只能提出一个可比较的通用框架，而不是替代具体法域分析。其次，公开的 L3/L4 真实道路 handoff 数据仍有限，很多证据来自模拟器研究、试验项目或法规文本。再次，10 秒并不是普适真理：它在 UNECE ALKS 中具有监管意义，却不能自动替代所有场景中的“有效接管阈值”。最后，remote assistance 在公路场景仍是快速发展领域，很多未来制度仍处于形成期。citeturn17search4turn33view0turn31view0

这恰好引出三个开放问题。第一，**未来 L4 passenger AV 是否会逐步消解 handoff，而让本文问题最终主要收缩到 L3？** 第二，**当 remote assistance 不是直接驾驶而是高层规划授权时，它应被视为 operator control、fleet control，还是新的混合责任主体？** 第三，**若系统在 2–10 秒内采取“先 MRM、后允许人类 override”的策略，这在法律上究竟应算 handoff、shared control，还是 system-retained control？** 这些问题完全可以在结尾作为 future work，反而会提升报告深度。

附录中建议优先检索以下关键词，以便继续扩展文献库：  
L3 conditional automation; L4 fallback; transition demand; takeover request; takeover quality; out-of-the-loop; situation awareness transfer; minimal risk manoeuvre; minimal risk condition; road shoulder stop; in-lane stop; fail-operational; fail-safe; operational control; user-in-charge; no-user-in-charge; remote driving; technical supervisor; automation complacency; exception handling; automated container terminal; AGV remote supervision; scenario-based safety evaluation; ODD exit; liability allocation; meaningful human control.

附录中的建议参考源可按下面顺序扩展查找：  
标准与官方文本：SAE J3016、ISO 26262、ISO 21448、ISO 34502、ISO 23793-1/2、UNECE R157、NHTSA ADS 2.0、NHTSA AV STEP NPRM、UL 4600。citeturn10view2turn10view4turn10view5turn10view6turn10view7turn29view0turn10view12  
人因核心文献：Gold 2013、Merat 2014、Vogelpohl 2018、Tan 2024、Jia 2024、Sekadakis 2025。citeturn18view5turn18view4turn18view6turn18view1turn18view2turn21view0  
法律与调查：Automated Vehicles Act 2024、Law Commission automated vehicles / remote driving、Sever 2024、NTSB Tempe report。citeturn12view1turn10view10turn33view0turn31view0turn22view0  
AGV/工业对照：PEMA container terminal automation、PEMA yard automation、Kalmar terminal automation white paper。citeturn23view0turn23view1turn24view0

若将本文进一步压缩成一篇课程最终报告，最值得保留的一句话 thesis 可以写成：

**在未来 L3/L4 自动驾驶乘用车中，只有当系统证明了“可控态维持、最小风险机动、情境感知转移与控制可行性”同时成立时，human handoff 才具有法律上的责任转移效力；否则，人类不应继续充当 AI 失效时的责任海绵。**