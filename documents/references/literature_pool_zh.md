# CPS 课程项目 — 文献池（Literature Pool）

> 题目: *Capability-Bounded Accountability for L4 Autonomous Driving Handoffs*
> 最终论文: `documents/paper/paper.pdf`
> 合计条目: **54 条**，按 5 层组织；本地已落地 **41 条**，付费/会员墙的 12 条用户已决定放弃，1 条工业 supp（R02supp VectorCAST）作为补充。最新增补: **R52 NHTSA PE25012 Tesla FSD 调查 (2025-10)** + **R53 NHTSA Waymo 25E084 校车 OTA 召回 (2025-12)** + **R54 Benavides v. Tesla 首例 Autopilot 第三方 wrongful-death 判决 (2025-08)**。
> 本地 PDF 库: `documents/references/library/`（命名规范 R##_*.pdf）
> 下载状态详表: 见 `documents/references/DOWNLOAD_STATUS.md`
> 用法: 每条都配「关键洞见 + 论文用途（§锚点）」，可直接喂给写作阶段

---

## 索引说明

- **类型标签**: `[STD]` 标准 / `[REG]` 监管法规 / `[EMP]` 实证研究 / `[THE]` 理论或综述 / `[INV]` 事故调查 / `[LAW]` 法律—伦理 / `[SYS]` 系统/架构 / `[IND]` 工业实践
- **章节锚点**: §I 引言 / §II.A 认知-控制时间预算 / §II.B MRM-几何耦合 / §II.C Long-Tail Paradox / §III 分布式 CPS / §IV AGV 对照 / §V TTT-SAT-CF / §VI 责任矩阵 / §VII 人类角色
- 凡 ISO/UL/UNECE 等标准类条目，建议在最终引用前到对应官网核对最新修订号与年份

---

## L1 — 标准 与 官方监管文本（13 条 / R01–R13）

### R01 — [STD] SAE J3016 (2021)
- **Org / Title**: SAE International, On-Road Automated Driving (ORAD) Committee, *Taxonomy and Definitions for Terms Related to Driving Automation Systems for On-Road Motor Vehicles* (J3016_202104)
- **URL**: https://www.sae.org/standards/content/j3016_202104/
- **关键洞见**: 提供 L0–L5 六级自动驾驶分级；定义 DDT、DDT fallback、ODD、fallback-ready user；明确 L3 与 L4 的根本差别在「谁承担 fallback」而非「自动化程度」。
- **论文用途**: §I 限定研究对象（L4 passenger AV）；§II.A 时间窗的工程依据；§III 责任主体分类。

### R02 — [STD] ISO 26262 (2018)
- **Org / Title**: ISO, *ISO 26262 series: Road vehicles — Functional safety*, 2nd ed.
- **URL**: https://www.iso.org/standard/68383.html
- **关键洞见**: 给出汽车 E/E 系统功能安全的 ASIL 分级、安全生命周期、危害分析 (HARA) 框架，是功能安全语言的基线。
- **论文用途**: §V.C 把 TTT/SAT/CF 嵌入现有 safety case 体系；§III 论证「车端 fail-operational 是规范要求而非选项」。

### R03 — [STD] ISO 21448 (2022) SOTIF
- **Org / Title**: ISO, *ISO 21448:2022 — Road vehicles — Safety of the intended functionality* (SOTIF)
- **URL**: https://www.iso.org/standard/77490.html
- **关键洞见**: 把「非故障导致的不安全行为」（感知不足、规划误判、环境长尾）纳入安全考量；定义 triggering condition、reasonably foreseeable misuse 等概念。
- **论文用途**: §II.A handoff 触发条件的规范定义；§II.C Long-Tail Paradox 的标准锚；§V.C TTT/SAT/CF 与 SOTIF triggering condition 对接。

### R04 — [STD] ISO 23793 Series (2024–)
- **Org / Title**: ISO TC 22/SC 33/WG 9, *ISO 23793-1:2024 — Road vehicles — DDT fallback and minimum risk maneuvers (MRM) — Part 1: Straight stop & in-lane stop*; Part 2 (Road shoulder stop), in development.
- **URL**: https://www.iso.org/standard/77103.html
- **关键洞见**: 把 MRM 形式化为 type 1（straight stop）、type 2（in-lane stop）、type 3（road shoulder stop）三类，明确触发条件、目标减速度、与周边交通的协同要求。
- **论文用途**: §II.B MRM 分类与几何耦合的标准锚（直接引为 MRM-1/2/3 命名来源）。

### R05 — [STD] ISO 34502 (2022)
- **Org / Title**: ISO, *ISO 34502:2022 — Road vehicles — Test scenarios for automated driving systems — Scenario based safety evaluation framework*
- **URL**: https://www.iso.org/standard/78951.html
- **关键洞见**: 给出 scenario-based safety evaluation 的统一框架（functional / logical / concrete scenarios + 触发参数）；用于 ADS validation。
- **论文用途**: §V.C 把 TTT/SAT/CF 验证落地到 scenario library；§VIII 方法论说明本文是 scenario-based 规范分析。

### R06 — [STD] UL 4600 (2022)
- **Org / Title**: Underwriters Laboratories, *UL 4600 — Standard for Safety for the Evaluation of Autonomous Products*, 2nd ed.
- **URL**: https://ul.org/UL4600
- **关键洞见**: 首个面向「无人监督」自主产品的 safety case 标准，明确要求 claim/argument/evidence 三元结构与残余风险论证。
- **论文用途**: §V.C TTT/SAT/CF 的 safety case argumentation 模板；§VI 证据对称原则的标准依据。

### R07 — [REG] UNECE R157 (2023 amendments)
- **Org / Title**: UNECE WP.29, *Regulation No. 157 — Uniform provisions concerning the approval of vehicles with regard to Automated Lane Keeping Systems (ALKS)*, 01 series of amendments, ECE/TRANS/WP.29/2022/59/Rev.1, adopted March 2023.
- **URL**: https://unece.org/transport/documents/2022/04/working-documents/un-regulation-no-157-automated-lane-keeping-systems
- **关键洞见**: 把 ALKS 最高速度从 60 km/h 扩到 130 km/h，加入 lane change、MRM、emergency vehicle 响应、DSSAD 数据元素；transition demand 起算 10 秒；明确 transition period 失败必须执行 MRM。
- **论文用途**: §II.A「10 秒」的法定锚；§II.B MRM 的规范条款；§V.A TTT 的法定下限；§VI 用户失响下系统责任不可豁免。

### R08 — [REG] NHTSA ADS 2.0 (2017)
- **Org / Title**: U.S. NHTSA, *Automated Driving Systems 2.0: A Vision for Safety*, DOT HS 812 442, September 2017.
- **URL**: https://www.nhtsa.gov/sites/nhtsa.dot.gov/files/documents/13069a-ads2.0_090617_v9a_tag.pdf
- **关键洞见**: 12 项 voluntary safety design elements（含 HMI、cybersecurity、ODD、crashworthiness、post-crash ADS behavior）；非强制，无 enforcement。
- **论文用途**: §III 美国监管的基线参照；§VII HMI 与 SA transfer 的标准条款依据。

### R09 — [REG] NHTSA AV STEP NPRM (2025)
- **Org / Title**: U.S. NHTSA, *ADS-equipped Vehicle Safety, Transparency, and Evaluation Program (AV STEP)*, Notice of Proposed Rulemaking, RIN 2127-AM60, 90 FR 4623 (Jan 15, 2025); comments due March 17, 2025.
- **URL**: https://www.govinfo.gov/content/pkg/FR-2025-01-15/pdf/2024-30854.pdf
- **关键洞见**: 提出 ADS 自愿性评估 + 第三方独立 safety case 审查 + 周期/事件触发报告框架；定义 ADS Developer / fleet operator 等责任主体。
- **论文用途**: §III 美国分布式责任主体语言（与 UK AV Act 对照）；§VI 矩阵中 OEM/ASDE 与 Fleet Operator 的法律基础。

### R10 — [REG] NHTSA Standing General Order 2021-01
- **Org / Title**: U.S. NHTSA, *Standing General Order 2021-01 — Incident Reporting for Automated Driving Systems (ADS) and Level 2 Advanced Driver Assistance Systems (ADAS)*, issued June 29, 2021; amended 2023.
- **URL**: https://www.nhtsa.gov/laws-regulations/standing-general-order-crash-reporting
- **关键洞见**: 强制 ADS / L2 ADAS 厂商 1 天 / 10 天上报涉事故事件；建立行业级长尾事故数据库。
- **论文用途**: §II.C Long-Tail Paradox 实证基础（事故频次分布数据）；§V.C forensic reconstructibility 的法定要求。

### R11 — [REG] California DMV Article 3.7 & 3.8
- **Org / Title**: California Department of Motor Vehicles, *13 CCR §§ 227 (Article 3.7 — Testing of Autonomous Vehicles) & 228 (Article 3.8 — Deployment of Autonomous Vehicles)*; modified text 2025-04-15.
- **URL**: https://www.dmv.ca.gov/portal/vehicle-industry-services/autonomous-vehicles/
- **关键洞见**: 定义 "remote operator"（持牌、不在车内、可执行 DDT 或 MRC）；规定 driverless testing/deployment 的 OL 318/OL 321 申请流程、双向通讯、远程协助、MRC 等条款。
- **论文用途**: §III.B 美国侧 remote assistance 的法定形式；§IV.B AGV→公路的反例边界；§VII.A 授权者角色的工程依据。

### R12 — [REG] UK Automated Vehicles Act 2024
- **Org / Title**: Parliament of the United Kingdom, *Automated Vehicles Act 2024* (c. 10), Royal Assent 20 May 2024.
- **URL**: https://www.legislation.gov.uk/ukpga/2024/10
- **关键洞见**: 立法明确 ASDE / NUiC operator / Licensed operator / UiC 四类主体；§7 transition demand 与 transition period 的法定要求；§47–48 UiC 在 self-driving 中享有 immunity，但 transition period 届满后责任回到 UiC（除非系统违反授权要求）。
- **论文用途**: §III.B 英国侧的分布式责任主体语言；§V.B 决策规则 R4 的法定参照；§VI 责任矩阵的核心规范来源。

### R13 — [REG] UK Law Commission Remote Driving Advice (2023)
- **Org / Title**: Law Commission of England and Wales, *Remote Driving: Advice to Government*, 20 February 2023, 134 pp.
- **URL**: https://lawcom.gov.uk/project/remote-driving-2/
- **关键洞见**: 认定公路超视距远程驾驶为「legal grey area」；建议设立 ERDO/NUICO 双轨发牌制度；将安全责任从个人远程驾驶员转移到运营组织；禁止跨境远程驾驶直至国际协议建立。
- **论文用途**: §IV.B AGV→公路的核心反例文献（连接、SA、cybersecurity、法律灰区四大障碍）；§VI 组织责任原则的规范源头。

---

## L2 — 人因 与 Handoff 实证研究（12 条 / R14–R25）

### R14 — [THE] Endsley (1995) Situation Awareness Theory
- **Authors**: Mica R. Endsley
- **Title**: Toward a Theory of Situation Awareness in Dynamic Systems
- **Venue**: *Human Factors*, 37(1), 32–64, March 1995.
- **DOI**: 10.1518/001872095779049543
- **关键洞见**: 提出 SA 三层模型——Level 1 perception, Level 2 comprehension, Level 3 projection；强调 attention/working memory 是 SA 形成的瓶颈；自动化与系统复杂性会系统性损害 SA。
- **论文用途**: §V.A SAT 判据的理论基础（SA transfer 不是「看一眼仪表」，而是要恢复三层结构）。

### R15 — [THE] Sarter, Woods & Billings (1997) Automation Surprises
- **Authors**: Nadine B. Sarter, David D. Woods, Charles E. Billings
- **Title**: Automation Surprises
- **Venue**: In *Handbook of Human Factors and Ergonomics*, 2nd ed. (G. Salvendy, Ed.), Wiley, pp. 1926–1943.
- **关键洞见**: 自动化在「authority/complexity/coupling」三维度同时增长时，操作员的 mode awareness 会系统性恶化；automation surprises 是 mode confusion 的症状，根源是 silent-strong-but-opaque 的自动化设计。
- **论文用途**: §II.C Long-Tail Paradox 的航空类比锚；§III.A foundation model hallucination 与 mode confusion 的类比。

### R16 — [THE] Bainbridge (1983) Ironies of Automation
- **Authors**: Lisanne Bainbridge
- **Title**: Ironies of Automation
- **Venue**: *Automatica*, 19(6), 775–779, Nov 1983.
- **DOI**: 10.1016/0005-1098(83)90046-8
- **关键洞见**: 自动化越是接管常规任务，留给人类的就越是「自动化无法处理的最难任务」；自动化提升越多，对人类操作员的认知要求反而越高（核心 paradox）。
- **论文用途**: §II.C Long-Tail Paradox 的*开山引用*——这是论文 thesis 的智识源头之一。

### R17 — [EMP] Feldhütter, Gold, Schneider, Bengler (2017) Duration vs. Take-over Performance
- **Authors**: Anna Feldhütter, Christian Gold, Sonja Schneider, Klaus Bengler
- **Title**: How the Duration of Automated Driving Influences Take-Over Performance and Gaze Behavior
- **Venue**: In *Advances in Ergonomic Design of Systems, Products and Processes* (GfA 2016), Springer, 2017, pp. 309–318.
- **DOI**: 10.1007/978-3-662-53305-5_22
- **关键洞见**: 同一 TUM/BMW 团队（Gold 2013 之延伸）：自动驾驶持续时间越长（5 min vs 20 min），接管反应时间显著延长、注视模式更分散——*time in automation* 本身就是 SA 退化的独立因子，与 NDRT 类别无关。
- **论文用途**: §II.A *Long-Tail Paradox* 的人因实证锚——参与日常自动驾驶越久，关键时刻 SA 恢复越难（直接支撑用户论文的核心命题）；§V.A SAT latency 的时长依赖性证据。

### R18 — [EMP] Merat, Jamson, Lai, Daly, Carsten (2014) Transition to Manual
- **Authors**: Natasha Merat, A. Hamish Jamson, Frank C. H. Lai, Michael Daly, Oliver M. J. Carsten
- **Title**: Transition to manual: Driver behaviour when resuming control from a highly automated vehicle
- **Venue**: *Transportation Research Part F*, 27 (Part B), 274–282, 2014.
- **DOI**: 10.1016/j.trf.2014.09.005
- **关键洞见**: 驾驶员从 L3 自动化恢复手动后，*横向控制（SDLP）稳定需 35–40 秒*，远超 ToT；可预测的 system-based 切换比基于驾驶员注视的切换效果更好。
- **论文用途**: §II.A「ToT ≠ stable control recovery」的最关键证据；§II.C Long-Tail Paradox 的支持。

### R19 — [EMP] Eriksson & Stanton (2017) Noncritical Takeover Range
- **Authors**: Alexander Eriksson, Neville A. Stanton
- **Title**: Takeover Time in Highly Automated Vehicles: Noncritical Transitions to and From Manual Control
- **Venue**: *Human Factors*, 59(4), 689–705, 2017.
- **DOI**: 10.1177/0018720816685832
- **关键洞见**: 26 名被试在 noncritical 场景下接管时间分布 *1.9–25.7 秒*；警告「设计参数不能用均值/中位数，必须照顾完整分布」。
- **论文用途**: §II.A 反驳「3 秒接管」的规范设计假设；§V.A TTT 必须是 scenario-conditioned 而非单值。

### R20 — [EMP] Vogelpohl, Kühn, Hummel, Vollrath (2019) Sleepiness
- **Authors**: Tobias Vogelpohl, Matthias Kühn, Thomas Hummel, Mark Vollrath
- **Title**: Asleep at the automated wheel — Sleepiness and fatigue during highly automated driving
- **Venue**: *Accident Analysis & Prevention*, 126, 70–84, 2019.
- **DOI**: 10.1016/j.aap.2018.03.013
- **关键洞见**: 自动化条件下驾驶员 *15–35 分钟* 就出现疲劳指征（手动条件下需 40 分钟）；sleep-deprived 驾驶员接管延迟 3.2s vs 2.4s，且车道变更决策受损。
- **论文用途**: §II.C Long-Tail Paradox（自动化导致 vigilance decline）；§V.A CF 判据中 occupant readiness 的实证基础。

### R21 — [EMP] Zhang, de Winter, Varotto, Happee, Martens (2019) Meta-Analysis
- **Authors**: Bo Zhang, Joost C. F. de Winter, Silvia Varotto, Riender Happee, Marieke Martens
- **Title**: Determinants of take-over time from automated driving: A meta-analysis of 129 studies
- **Venue**: *Transportation Research Part F*, 64, 285–307, 2019.
- **DOI**: 10.1016/j.trf.2019.04.020
- **关键洞见**: 跨 129 项研究的 meta-analysis；ToT 与情境紧迫性、NDRT 类型、TOR 模态（视觉 vs 多模态）、先验接管经验显著相关；*ToT 均值与方差强相关*——意味着均值能预测变异性。
- **论文用途**: §II.A 时间预算的元层证据；§V.A SAT 中 TOR 模态的工程要求。

### R22 — [EMP] Naujoks, Forster, Wiedemann, Neukum (2017) HMI Design for L3 Take-over
- **Authors**: Frederik Naujoks, Yannick Forster, Katharina Wiedemann, Alexandra Neukum
- **Title**: Improving Usefulness of Automated Driving by Lowering Primary Task Interference through HMI Design
- **Venue**: *Journal of Advanced Transportation*, 2017, Article ID 6105087（开放获取）.
- **DOI**: 10.1155/2017/6105087
- **关键洞见**: L3 阶段提供「时间预算 + 预测性 HMI」可显著降低 NDRT 切换代价，提升 takeover 质量；HMI 的 *information completeness* 与 *predictability* 是设计核心。
- **论文用途**: §V.A SAT 测量代理的工程依据（HMI information completeness score 的字段来源）；§II.B HMI 不足导致 mode confusion 的反向证据。

### R23 — [EMP] Pipkorn, Dozza, Tivesten (2022) On-Road TOR Visual Attention
- **Authors**: Linda Pipkorn, Marco Dozza, Emma Tivesten
- **Title**: Driver Visual Attention Before and After Take-Over Requests During Automated Driving on Public Roads
- **Venue**: *Human Factors*, 66(2), 336–347, 2024 (online 2022-06-16; PMID 35708240).
- **DOI**: 10.1177/00187208221093863
- **关键洞见**: 在真实道路（非模拟器）Wizard-of-Oz 实验中，TOR 后驾驶员视线先跑到仪表盘而不是前路；前路注视百分比要 ~15s 后才回到手动驾驶基线。验证「TOR 立即诱发 SA 恢复」是错觉。
- **论文用途**: §II.A 真实道路证据（驳「模拟器结果不可外推」的反驳）；§V.A SAT 中 eyes-on-target latency 的量化（15 s 阈值）。

### R24 — [EMP] Banks, Eriksson, O'Donoghue, Stanton (2018) Mode Confusion
- **Authors**: Victoria A. Banks, Alexander Eriksson, Jim O'Donoghue, Neville A. Stanton
- **Title**: Is partially automated driving a bad idea? Observations from an on-road study
- **Venue**: *Applied Ergonomics*, 68, 138–145, 2018.
- **DOI**: 10.1016/j.apergo.2017.11.010
- **关键洞见**: Tesla Autopilot 真实道路观察——驾驶员持续误判系统能力边界（mode confusion）；部分自动化与「自动化越多越好」的直觉相悖。
- **论文用途**: §II.C L2→L3 演化中的 vigilance 退化实证；§III.C「架构性责任错配」的现实案例。

### R25 — [EMP] Lu, Coster, de Winter (2017) SA Acquisition Time
> 原 R25 (Marberger 2017 *Driver Availability*) 因 Springer LNCS 付费墙无法获取，已替换为以下同主题、开放可获取的论文。
- **Authors**: Zhenji Lu, Xander Coster, Joost C. F. de Winter
- **Title**: How much time do drivers need to obtain situation awareness? A laboratory-based study of automated driving
- **Venue**: *Applied Ergonomics*, 60, 293–304, 2017（TU Delft / scispace 开放获取）.
- **DOI**: 10.1016/j.apergo.2016.12.003
- **关键洞见**: 实验设计 1–20 s 多种观察时长：交通*布局*类 SA（车辆位置、几何拓扑）在 7–12 s 时饱和；但*相对速度*判断到 20 s 仍未饱和。证明「SA 不是一个标量，而是分层的认知建构」——立即接管时几何 SA 可能已具备，但速度/意图 SA 仍然欠缺，决定了 takeover quality 上限。
- **论文用途**: §V.A SAT 度量的「分层 SA」工程依据（layout-SA vs. velocity-SA 区分）；§II.A 论证「TOR 给 10s 不够」时直接量化数据；§V.A CF 判据「occupant readiness」操作化（仅当 velocity-SA 也满足时方可视为 ready）。

---

## L3 — 法律 / 伦理 / 事故调查（15 条 / R26–R37, R52, R53, R54）

### R26 — [LAW] Santoni de Sio & van den Hoven (2018) MHC
- **Authors**: Filippo Santoni de Sio, Jeroen van den Hoven
- **Title**: Meaningful Human Control over Autonomous Systems: A Philosophical Account
- **Venue**: *Frontiers in Robotics and AI*, 5:15, Feb 2018.
- **DOI**: 10.3389/frobt.2018.00015
- **关键洞见**: 提出 MHC 的两个充要条件——*tracking*（系统响应相关道德理由与环境事实）+ *tracing*（结果可追溯到设计/部署链条上的至少一个人类）；明确适用于自动驾驶。
- **论文用途**: §V 三判据的伦理基础；§VI 五原则中「证据对称」「组织责任」的哲学源头。

### R27 — [LAW] Santoni de Sio & Mecacci (2021) Four Responsibility Gaps with AI
- **Authors**: Filippo Santoni de Sio, Giulio Mecacci
- **Title**: Four Responsibility Gaps with Artificial Intelligence: Why they Matter and How to Address them
- **Venue**: *Philosophy & Technology*, 34, 1057–1084, 2021（开放获取）.
- **DOI**: 10.1007/s13347-021-00450-x
- **关键洞见**: 把「责任缺口」拆解为四种独立的 gap——*culpability gap*、*moral accountability gap*、*public accountability gap*、*active responsibility gap*；每种 gap 对应不同的治理工具与技术补丁，避免把「责任缺口」当成一个模糊整体。
- **论文用途**: §III.C 责任错配的*四维*分类框架（取代单一「responsibility gap」叙事，使论文论证更精细）；§VI 法律/治理章节的核心理论锚；§VII 人类角色（reason-giver / accountability holder）的差异化论证。

### R28 — [LAW] Santoni de Sio, Mecacci, Calvert, Heikoop, Hagenzieker, van Arem (2023) Realising MHC over ADS
- **Authors**: Filippo Santoni de Sio, Giulio Mecacci, Simeon Calvert, Daniel Heikoop, Marjan Hagenzieker, Bart van Arem
- **Title**: Realising Meaningful Human Control Over Automated Driving Systems: A Multidisciplinary Approach
- **Venue**: *Minds and Machines*, 33, 587–611, 2023（PMCID: PMC9330947, 开放获取）.
- **DOI**: 10.1007/s11023-022-09608-8
- **关键洞见**: 把 MHC 的 *tracking*（proximal reasons scale）+ *tracing*（evaluation cascade table）两个抽象条件转译成 ADS 工程需求清单——可识别的近端/远端 agents、可解释决策链、可审计 telematics、对监管/教育的明确要求。是把 MHC 从哲学转到工程的关键节点（**TU Delft MHC 项目 2017-2021 的总结文献**）。
- **论文用途**: §V.C forensic reconstructibility 与 §VII.C 责任见证者角色的设计要求依据；§III.A 分布式 CPS Stack 与 MHC tracking-tracing 矩阵对齐的工程论证。

### R29 — [INV] NTSB (2019) Tempe Uber Pedestrian Crash
- **Org / Title**: National Transportation Safety Board, *Collision Between Vehicle Controlled by Developmental Automated Driving System and Pedestrian, Tempe, Arizona, March 18, 2018*, Highway Accident Report NTSB/HAR-19/03, NTSB ID: HWY18MH010.
- **URL**: https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf
- **关键洞见**: 安全驾驶员长时间手机分心；Uber ATG 缺乏 automation complacency 应对机制；ADS 软件未识别 jaywalking 行人；arizona DOT 监管不力。多层失效共同作用。
- **论文用途**: §II.C automation complacency 的实证锚；§III.C「架构性责任错配」的标志性案例；§VI 矩阵中「系统违反授权 / 用户失职 / 组织监管失能」三层叠加的真实模板。

### R30 — [INV] NTSB (2020) Mountain View Tesla Autopilot Crash
- **Org / Title**: National Transportation Safety Board, *Collision Between a Sport Utility Vehicle Operating With Partial Driving Automation and a Crash Attenuator, Mountain View, California, March 23, 2018*, NTSB/HAR-20/01, NTSB ID: HWY18FH011.
- **URL**: https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR2001.pdf
- **关键洞见**: Tesla Autopilot 系统限制 + 驾驶员手机游戏分心 + 监督机制不足；明确指认「ineffective monitoring of driver engagement」为贡献因素。
- **论文用途**: §II.A L2 监督机制失效的真实案例；§III.B OEM 责任的实证依据；§VII.A 「授权者」与「监督被试者」不同的实证对照。

### R31 — [INV] NTSB (2020) Delray Beach Tesla Truck Crash
- **Org / Title**: National Transportation Safety Board, *Collision Between Car Operating with Partial Driving Automation and Truck-Tractor Semitrailer, Delray Beach, Florida, March 1, 2019*, Highway Accident Brief NTSB/HAB-20/01, NTSB ID: HWY19FH008.
- **URL**: https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=pdf&FileName=HAB2001-Rel.pdf&ID=9288075
- **关键洞见**: 与 Williston Tesla 事故同型——Autopilot 在 ODD 外（交叉路口）启用，driver 长时间脱手，系统未阻止越权使用。
- **论文用途**: §VI 矩阵中「用户故意越权 / 篡改 ODD」一行的标志性案例；§VII.A scope-of-authority 的设计反例。

### R32 — [INV] NHTSA (2023) Tesla Autopilot Recall 23V-085
- **Org / Title**: U.S. NHTSA, *Tesla Recall 23V-085 — Autosteer Restrictions for Full Self-Driving (Beta)*, Feb 2023; following Engineering Analysis EA22-002.
- **URL**: https://www.nhtsa.gov/recalls; https://static.nhtsa.gov/odi/rcl/2023/RCLRPT-23V085-2358.PDF
- **关键洞见**: 数百万车 OTA recall——FSD Beta 在交叉口 / 直行车道转弯 / 限速理解 / 警示灯响应等场景下违反交规；首次「OTA 软件更新作为 federal safety recall」的标志事件。
- **论文用途**: §III.A OTA regression 的现实失效模式；§III.B 联邦层面 ADS 责任介入的实证锚。

### R33 — [LAW] Awad et al. (2018) Moral Machine
- **Authors**: Edmond Awad, Sohan Dsouza, Richard Kim, Jonathan Schulz, Joseph Henrich, Azim Shariff, Jean-François Bonnefon, Iyad Rahwan
- **Title**: The Moral Machine experiment
- **Venue**: *Nature*, 563, 59–64, 2018.
- **DOI**: 10.1038/s41586-018-0637-6
- **关键洞见**: 4000 万次跨文化道德直觉收集；显示跨文化偏好分歧显著；警告「全民投票」不能等于「正当伦理设计」。
- **论文用途**: §VII.B 异常裁决者角色的限制（避免简化为 trolley problem）；§VIII.B 开放问题「价值多元下的 AV 决策」。

### R34 — [LAW] Bonnefon, Shariff, Rahwan (2016) Social Dilemma
- **Authors**: Jean-François Bonnefon, Azim Shariff, Iyad Rahwan
- **Title**: The social dilemma of autonomous vehicles
- **Venue**: *Science*, 352(6293), 1573–1576, June 2016.
- **DOI**: 10.1126/science.aaf2654
- **关键洞见**: 人们要求 AV 选 utilitarian 救最多人，但*自己不愿买这样的车*——揭示了 ethics-by-design 的根本张力。
- **论文用途**: §VII.B 异常裁决的「不可外包给系统」论证；§VIII.B 开放问题。

### R35 — [LAW] Goodall (2014) AV Ethical Decision-Making
- **Authors**: Noah J. Goodall
- **Title**: Ethical Decision Making During Automated Vehicle Crashes
- **Venue**: *Transportation Research Record*, 2424(1), 58–65, 2014.
- **DOI**: 10.3141/2424-07
- **关键洞见**: 早期把伦理决策纳入 AV 设计的开创性工作；提出三步框架——rational decisions, machine learning ethics, simulation training。
- **论文用途**: §VII.B 异常裁决的早期文献锚；与 R26 MHC 对照（旧路径 vs MHC 路径）。

### R36 — [LAW] Nyholm & Smids (2016) Trolley Problem Critique
- **Authors**: Sven Nyholm, Jilles Smids
- **Title**: The Ethics of Accident-Algorithms for Self-Driving Cars: An Applied Trolley Problem?
- **Venue**: *Ethical Theory and Moral Practice*, 19, 1275–1289, 2016.
- **DOI**: 10.1007/s10677-016-9745-2
- **关键洞见**: 系统性反驳「AV 伦理 = trolley problem」的简化——真实场景具有概率、不确定性、未知信息、长期决策、多主体协调等 trolley 不具备的特征。
- **论文用途**: §VII 人类角色论证的*哲学防御*——把人类锚定在「价值多元、不确定性下的语义裁决」而非 reflex。

### R37 — [LAW] UK Law Commission (2022) Automated Vehicles Joint Report
- **Org / Title**: Law Commission of England and Wales & Scottish Law Commission, *Automated Vehicles: joint report*, HC 1145, Law Com No 404 / Scot Law Com No 258, January 2022.
- **URL**: https://lawcom.gov.uk/project/automated-vehicles/
- **关键洞见**: 提出 ASDE / NUiC operator / UiC 三主体架构；建议设立 in-use safety regulator；这是 UK AV Act 2024 的直接前身文件。
- **论文用途**: §III.B UK 责任主体语言的源头文献；§VI 责任矩阵的规范基础（与 AV Act 配套引用）。

### R52 — [INV/REG] NHTSA ODI (2025) Preliminary Evaluation PE25012 — Tesla FSD Traffic-Safety Violations
- **Org / Title**: U.S. NHTSA, Office of Defects Investigation, *PE25012 — Traffic safety violations while Full Self-Driving (FSD) is engaged*.
- **Date Opened**: 2025-10-07
- **URL**: https://static.nhtsa.gov/odi/inv/2025/INOA-PE25012-19171.pdf
- **关键洞见**: ODI 对 Tesla FSD (Supervised) / FSD (Beta) 启动初步评估，覆盖约 **2.88M 辆**车。失败报告摘要：**58 起 incidents、14 起 crashes、10 起 injury incidents、23 名伤者、0 死亡**。调查核心是 *"whether certain driving inputs within the control authority of FSD forestall the driver's supervision when they are unexpectedly performed"* —— 把"L2 监督式自动驾驶"的责任前提打开：Tesla 自称 L2 但调查的恰恰是 *系统主动行为* 跑得比人类监督快这一矛盾。具体违规类型包括：闯红灯、进入逆向车道、从 turn-only 车道直行。
- **论文用途**: §I 引言"实证矛盾"段——用 2025 在进行时数据钉死"L2/L3 责任假设错位"的论点；§II.C *long-tail paradox* 的当前进行时实例；§III.B US 监管侧的最新动作证据。

### R53 — [INV/REG] NHTSA (2025) Waymo Recall 25E084 — School Bus Stop-Arm Software Defect
- **Org / Title**: NHTSA, *Part 573 Safety Recall Report 25E084 — Waymo LLC, 5th Generation ADS*.
- **Submission Date**: 2025-12-10
- **URL**: https://static.nhtsa.gov/odi/rcl/2025/RCLRPT-25E084-7732.pdf
- **关键洞见**: Waymo 自愿召回 **3,067 辆** 5th-Gen ADS 车（涉及 2025-08-20 至 2025-11-05 间的 driverless software releases）。缺陷：车辆"会在校车闪烁红灯熄灭和/或 stop arm 收回之前再次前进"。工程根因：*"ADS reasoned that it should proceed in order to cease impeding the other vehicle"*——属于 *规则推理冲突* 类的失败（"不阻碍优先车辆"与"为校车让行"规则相互覆盖），不是 sensing/perception 失败。修复方式：单次 **OTA software push** 解决，无人类驾驶员参与决策或纠正。
- **论文用途**: §I 引言"manufacturer-level OTA 已是责任执行实质载体"的案例；§III.A 分布式 CPS Stack 中 *foundation-model-style reasoning conflict* 失败模式；§III.B 美国 fleet-level recall 与司机责任脱钩的最直接证据；§V.C forensic reconstructibility 的挑战实例（推理冲突需要新型 reasoning-trace 日志）。

### R55 — [INV] NTSB (2017) Williston Tesla Model S × Tractor-Semitrailer (first US AV fatality)
- **Org / Title**: U.S. National Transportation Safety Board, *Collision Between a Car Operating With Automated Vehicle Control Systems and a Tractor-Semitrailer Truck Near Williston, Florida, May 7, 2016*, NTSB/HAR-17/02 (HWY16FH018).
- **URL**: https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1702.pdf
- **关键洞见**: 2016-05-07，2015 Tesla Model S 70D 在 US-27A divided highway 上以 ~74 mph 撞穿一辆从对向车道左转的拖车底部，驾驶员 Joshua Brown 当场死亡——美国首例 ADS-相关致死事故。Autopilot 工作但 AEB 未触发、驾驶员未制动；NTSB 概率原因认定为「卡车未让行 + 驾驶员对自动化的过度依赖」，强调 *Autopilot 的 operational design 允许长时间脱离驾驶任务*。这条 case 后来成为 *Benavides v. Tesla* [R54] 的事实背景之一。
- **论文用途**: §II.B Tab. I「直道多车道公路」行的 documented anchor — 几何上 MRM-1/2/3 全部可行，但 perception 漏检 cross-traffic + 驾驶员脱离监督 → crash；说明 *MRM-feasibility 是 necessary but not sufficient*，与 §III 的「分布式失效」论点直接衔接。

### R56 — [INV/REG] NHTSA (2026) EA26002 — Tesla FSD Reduced-Visibility Detection Failures
- **Org / Title**: U.S. NHTSA, Office of Defects Investigation, *Engineering Analysis EA26002 — Tesla FSD-Supervised Reduced-Visibility Detection Failures*.
- **Date Opened**: 2026-03-18（从 PE24031, 2024-10 升级）
- **URL**: https://www.nhtsa.gov/recalls (Investigation EA26002)
- **关键洞见**: NHTSA ODI 把 PE24031（2024-10 开案）升级为 Engineering Analysis EA26002，覆盖约 **3.2M 辆** Tesla（2016–2026 Model S/X、2017–2026 Model 3、2020–2026 Model Y、2023–2026 Cybertruck），共 9 起 FSD-Supervised 在 *reduced-visibility conditions* (sun glare / fog / dust) 下未能识别或响应路况的 crashes，其中 1 起致行人死亡（2023-11-28）。NHTSA 指出 Tesla 内部 *data and labeling limitations* 可能导致 SGO 漏报；2024-06-28 Tesla 开始开发 degradation-detection update 但 NHTSA 仍不知道 deployment 范围。EA 升级是法定 recall 的最后一步。
- **论文用途**: §II.B Tab. I「Tunnel approach / reduced-visibility ODD exits」行的 documented anchor — tunnel mouth 的 optical transient 属于同一 perception-degradation 失效类；§II.C Long-Tail Paradox 的 2026 最新进行时实例（与 R52 / R53 共同构成 2025–2026 监管时间线）；§V.A SAT 判据中 ODD-violation HMI 字段的必要性 motivation。

### R54 — [LAW/INV] Benavides v. Tesla, Inc. (S.D. Fla. 2025) — 首例 Autopilot 第三方 wrongful-death 判决
- **Court / Caption**: U.S. District Court, Southern District of Florida, Miami Division — *Neima Benavides (as personal rep. of Estate of Naibel Benavides Leon) and Dillon Angulo v. Tesla, Inc.*, Case No. 21-cv-21940-BLOOM/Torres.
- **Underlying Crash**: 2019-04-25, Key Largo, FL (US-1 / Card Sound Rd. T-intersection); driver George McGee operated a 2019 Tesla Model S with Enhanced Autopilot engaged at ~62 mph, dropped a phone, looked away, ran the T-intersection, and struck a parked Chevrolet Tahoe — killing 22-year-old Naibel Benavides Leon (ejected ~75 ft) and severely injuring Dillon Angulo.
- **Trial / Verdict**: Jury verdict 2025-08-01; Final Judgment ECF [538] entered 2025-08-03. Surviving claims at trial: Strict Products Liability—Defective Design (Count I) + Failure to Warn (Count II) + punitive damages. Jury apportioned fault **33% Tesla / 67% driver**; awarded **$129M compensatory + $200M punitive = $329M total**; Tesla's pro-rata payable ≈ **$242.57M** ($42.57M compensatory + full $200M punitive). Tesla's renewed JMOL / new-trial motion **denied** (ECF [612]). Tesla has noticed appeal.
- **URL**: https://storage.courtlistener.com/recap/gov.uscourts.flsd.593426/gov.uscourts.flsd.593426.612.0.pdf (Court Order on Tesla's Renewed Motion for JMOL / New Trial)
- **关键洞见**: 美国首例 *Autopilot 涉第三方 wrongful death* 走完 trial 并由陪审团给出 *跨主体责任比例* 的案件——此前所有同类诉讼都被 dismissed 或庭外和解掉。**33% / 67% 的分配本身就是责任划分模糊性的最直接证据**：传统 binary 责任模型（"司机过错" XOR "产品缺陷"）双双失败，法庭被迫用百分比切分。Punitive $200M 的依据是 *conscious disregard*——陪审团采纳了 Tesla 营销陈述（"hands-free", "self-driving") 与系统真实 ODD/能力边界的偏离作为加重情节，把责任直接推到 *产品设计 + 厂商陈述* 层面。同时本案被告反复主张「驾驶员一个人就该承担全部责任」的抗辩被陪审团明确拒绝，从司法上确认了 *driver-as-default-fallback* 范式在 L2/L3 灰区已经失效。
- **论文用途**: §I 引言"个案 + 法律纠纷"对照例——与 R52（监管/fleet-level 量化）、R53（厂商/OTA 全员修复）共同构成「监管 / 工程 / 司法」三视角的责任分配证据三角；§III.B 美国判例侧最新 datapoint（与 UK AV Act 的 ASDE/UiC 制度切割形成对比）；§III.C 架构性责任错配的法庭实证（marketing-engineering 缺口被陪审团量化为 punitive multiplier）；§VI 责任矩阵的"百分比/比例分配"机制基础。

---

## L4 — 系统架构 / Foundation Models / Cybersecurity（9 条 / R38–R45, R50）

### R38 — [SYS] Shalev-Shwartz, Shammah, Shashua (2017) RSS
- **Authors**: Shai Shalev-Shwartz, Shaked Shammah, Amnon Shashua (Mobileye / Intel)
- **Title**: On a Formal Model of Safe and Scalable Self-driving Cars
- **Venue**: arXiv:1708.06374; 后续作为 IEEE 2846-2022 *Standard for Assumptions in Safety-Related Models for Automated Driving Systems* 的概念基础。
- **URL**: https://arxiv.org/abs/1708.06374
- **关键洞见**: 把 tort law 的「Duty of Care」形式化为 RSS——明确「dangerous situation」+「proper response」；提出多智能体下「谁有责任避险」的可验证规则。
- **论文用途**: §V.A CF 判据的形式化语言锚；§VI「证据对称」原则的工程对应——RSS proper response 即可作为 forensic 基准。

### R39 — [SYS] Koopman (2022) How Safe Is Safe Enough?
- **Authors**: Philip Koopman
- **Title**: How Safe Is Safe Enough? Measuring and Predicting Autonomous Vehicle Safety
- **Venue**: Independently published, 2022; ISBN 979-8846250334.
- **URL**: https://users.ece.cmu.edu/~koopman/lectures/index.html (相关讲义)
- **关键洞见**: 系统性论证 AV safety case 必须超越 miles-driven 指标；强调 SOTIF / edge case / heavy-tail 风险；提出 acceptable risk 的多维框架。
- **论文用途**: §II.C Long-Tail Paradox 的工程理论支柱；§V.C UL 4600 safety case 的批判性补充；§VIII 局限性章节的方法论自省。

### R40 — [SYS] Tian et al. (2024) DriveVLM
- **Authors**: Xiaoyu Tian, Junru Gu, Bailin Li, Yicheng Liu, Yang Wang, Zhiyong Zhao, Kun Zhan, Peng Jia, Xianpeng Lang, Hang Zhao (Tsinghua IIIS & Li Auto)
- **Title**: DriveVLM: The Convergence of Autonomous Driving and Large Vision-Language Models
- **Venue**: *Conference on Robot Learning (CoRL)*, 2024; arXiv:2402.12289.
- **URL**: https://arxiv.org/abs/2402.12289
- **关键洞见**: 把 VLM 引入 AD 主干，处理长尾场景的语义推理；同时引入 DriveVLM-Dual 与传统 3D 感知/规划栈结合，已部署量产车。
- **论文用途**: §III.A 分布式 CPS Stack 中「foundation models in the loop」的代表案例；§III.A「foundation model hallucination」作为新失效模式的标志文献。

### R41 — [SYS] Sima et al. (2024) DriveLM
- **Authors**: Chonghao Sima, Katrin Renz, Kashyap Chitta, Li Chen, Hanxue Zhang, Chengen Xie, Ping Luo, Andreas Geiger, Hongyang Li
- **Title**: DriveLM: Driving with Graph Visual Question Answering
- **Venue**: *European Conference on Computer Vision (ECCV)*, 2024 (Oral); arXiv:2312.14150.
- **URL**: https://arxiv.org/abs/2312.14150
- **关键洞见**: 把驾驶决策拆为 perception–prediction–planning 的图 VQA 问题；首次在 nuScenes / CARLA 上系统性建立 driving-with-language 基准。
- **论文用途**: §III.A foundation models 在 AD 栈中的可解释性接口；§VII.B VLM-mediated semantic prompt 的技术依据。

### R42 — [STD] ISO/SAE 21434 (2021) Cybersecurity Engineering
- **Org / Title**: ISO & SAE International, *ISO/SAE 21434:2021 — Road vehicles — Cybersecurity engineering*.
- **URL**: https://www.iso.org/standard/70918.html
- **关键洞见**: 给出汽车 E/E 系统的 cybersecurity lifecycle、TARA（Threat Analysis and Risk Assessment）；与 UNECE R155 / R156 共同形成 OTA 与 V2X 网络安全合规框架。
- **论文用途**: §III.A 「V2X spoofing / OTA regression / 远程接口」失效模式的标准锚；§III.B 责任链中 cybersecurity owner 的法定要求。

### R43 — [SYS] Bogdoll, Hamdani, Rashid, Zöllner (2022) Teleoperation Taxonomy
- **Authors**: Daniel Bogdoll, Stefan Hamdani, Hammam Rashid, J. Marius Zöllner
- **Title**: One Ontology to Rule Them All: Corner Case Scenarios for Autonomous Driving
- **Venue**: arXiv:2209.00342（同作者一系列 teleoperation taxonomy 工作）；亦见 Bogdoll et al., *Taxonomy of Remote Operation for Automated Vehicles*, 2022.
- **URL**: https://arxiv.org/abs/2202.06481 (Taxonomy of Teleoperation Concepts for Automated Vehicles)
- **关键洞见**: 把远程操作分为 *direct control* / *indirect control* / *interactive guidance* / *high-level guidance* 多层级；指出不同层级的人因负担、网络延迟容忍度、责任分配显著不同。
- **论文用途**: §IV.A AGV 异常塔的概念语言；§IV.B 与公路 L4 反例边界划分的关键参考。

### R44 — [SYS] Kettwich, Schrank, Avsar, Oehl (2022) Remote Operator HMI Scenarios
- **Authors**: Carmen Kettwich, Andreas Schrank, Hüseyin Avsar, Michael Oehl
- **Title**: A Helping Human Hand: Relevant Scenarios for the Remote Operation of Highly Automated Vehicles in Public Transport
- **Venue**: *Applied Sciences*, 12(9), 4350, 2022（开放获取）.
- **DOI**: 10.3390/app12094350
- **关键洞见**: 通过对控制中心人员的访谈 + 自然驾驶视频分析 + 安全员访谈，整理出 74 个 L4 AV 远程操作典型场景；用「中心 actor 互动」层级化组织，强调「authority/assistance」而非「continuous driving」；为 remote operator HMI 提供需求底座。
- **论文用途**: §IV.A AGV → 公共交通 AV 的中间案例；§VII.B 异常裁决者角色的工程实现路径（74 类场景作为「人类介入点」的可枚举边界）。

### R45 — [STD] SAE J3216 (2021) Cooperative Driving Automation
- **Org / Title**: SAE International, *J3216_202107 — Taxonomy and Definitions for Terms Related to Cooperative Driving Automation for On-Road Motor Vehicles*.
- **URL**: https://www.sae.org/standards/content/j3216_202107/
- **关键洞见**: 把 CDA 分为 status sharing / intent sharing / agreement seeking / prescriptive cooperation 四级；建立 V2X-based 协同驾驶的统一术语。
- **论文用途**: §III.A 分布式 CPS Stack 中 V2X 层的标准依据；§III.B fleet-level coordination 的合规语言。

### R50 — [SYS] You, Jiao, et al. (2024) V2X-VLM
- **Authors**: Junwei You, Haotian Shi, Zhuoyu Jiang, Zilin Huang, Rui Gan, Keshu Wu, Xi Cheng, Xiaopeng Li, Bin Ran
- **Title**: V2X-VLM: End-to-End V2X Cooperative Autonomous Driving Through Large Vision-Language Models
- **Venue**: arXiv:2408.09251, 2024 (revised 2025).
- **DOI / URL**: https://doi.org/10.48550/arXiv.2408.09251 ; https://arxiv.org/abs/2408.09251
- **关键洞见**: 把 V2X 多视角图像（车端 + 路侧基础设施）与文本场景描述统一进 VLM；用对比学习对齐异构视觉—文本特征 + 知识蒸馏稳定训练；在 DAIR-V2X 真实数据集上 L2 误差与碰撞率均达 SOTA——首次系统性把「foundation model + V2X infrastructure」放进同一栈。
- **论文用途**: §III.A 分布式 CPS Stack 中「foundation model + V2X infrastructure」的代表案例；§III.A 论证「责任链分散」时把 infrastructure provider 也纳入责任主体的工程依据；§VII.B VLM-mediated semantic prompt 的进阶引文（与 R40/R41 对照）。

---

## L5 — AGV / 工业自动化 / 远程监督（5 条 / R46–R49, R51）

### R46 — [IND] PEMA IS003 Container Terminal Automation
- **Org / Title**: Port Equipment Manufacturers Association (PEMA), *Information Paper IS003: Container Terminal Automation*.
- **URL**: https://www.pema.org/publications/
- **关键洞见**: 系统综述全球自动化集装箱码头实践——quay crane / ASC / AGV / horizontal transport 分层；明确远程操作员定位为「exception handler」，正常运行无需持续介入。
- **论文用途**: §IV.A AGV 异常塔模式的*主引文献*（safe-degrade-first / supervisor-not-reflex / 组织级责任三原语的来源）。

### R47 — [IND] PEMA IS006 Yard Automation
- **Org / Title**: Port Equipment Manufacturers Association (PEMA), *Information Paper IS006: Yard Automation in Container Terminals*.
- **URL**: https://www.pema.org/publications/
- **关键洞见**: 专门聚焦堆场自动化的设备、流程、安全机制；强调封闭环境与混合作业模式（自动 + 人工）的可分隔性。
- **论文用途**: §IV.B「封闭/受控环境 vs 开放公路」对照的关键依据。

### R48 — [IND] Kalmar Terminal Automation White Paper
- **Org / Title**: Kalmar (Cargotec), *Terminal Automation: From Vision to Reality — A Practical Guide*, White Paper, 2020s（与 *Self-driving cars vs automated terminals* 对比白皮书系列）。
- **URL**: https://www.kalmarglobal.com/automation/
- **关键洞见**: 工业界视角对比港区自动化与公路自动驾驶——指出港区先行的根本原因是 *closed / controlled environment*；同时也承认 exception handling 始终需要人类裁决。
- **论文用途**: §IV.A 设计原语；§IV.B 「公路开放环境」的反例锚（直接呼应你强调的「乘用车有车内司机/乘客」论点）。

### R49 — [THE] Stahlbock & Voß (2008) Container Terminal Operations Review
- **Authors**: Robert Stahlbock, Stefan Voß
- **Title**: Operations research at container terminals: a literature update
- **Venue**: *OR Spectrum*, 30, 1–52, 2008.
- **DOI**: 10.1007/s00291-007-0100-9
- **关键洞见**: 经典综述——把港口运作建模为多层调度问题（berth / quay / yard / horizontal transport）；为「集装箱码头是高度结构化的 CPS」提供学术基础。
- **论文用途**: §IV.A 论证 AGV 异常塔是「成熟的 CPS 异常处理范式」的*学术性*支撑（与 R46/R47 工业白皮书互补）。

### R51 — [IND] Park, Choi, Suh & Kim (2025) Autonomous Mining Trucks Review
- **Authors**: H. Park, Y. Choi, J. Suh, S. Kim
- **Title**: A Review of Autonomous Mining Trucks by Leading Global Manufacturers
- **Venue**: *Journal of the Korean Society of Mineral and Energy Resources Engineers (JKSMER)*, 2025（开放获取）.
- **URL**: https://www.jksmer.or.kr/articles/xml/LVrg/
- **关键洞见**: 综述 8 大厂商（Caterpillar, Komatsu, Volvo, Sandvik, Zyfra, Scania, Hitachi, Liebherr）的 AHS 系统；明确把矿区自动化分为 *remote control → teleoperation → autonomous driving* 三层；指出商业化 AHS 已运行 17+ 年、累计运载 10+ 亿吨，是「封闭场域大尺度自动化最成熟」的现实案例。
- **论文用途**: §IV.A 与港口 AGV 并列作为 *closed-environment large-scale CPS automation* 的对照案例；§IV.B 论证「乘用车不能照搬」时给出第二条反例（矿区可全无人，公路有车内司机/乘客 → 拓扑根本不同）；§II.C Long-Tail Paradox 的封闭场域反例（场景受控时 handoff 可消解）。

---

## 文献—章节交叉索引矩阵

| 章节 | 主用文献编号 |
|---|---|
| §I 引言 / 范围界定 | R01, R07, R11, R12, R16, R27, R28, R43, R50, R52, R53, R54 |
| §II.A 时间预算 | R14, R15, R17, R18, R19, R21, R23, R25 |
| §II.B MRM-几何耦合 | R03, R04, R05, R07, R08 |
| §II.C Long-Tail Paradox | R02, R03, R10, R15, R16, R17, R20, R24, R29, R39, R52, R53 |
| §III.A 分布式 CPS Stack | R09, R28, R32, R40, R41, R42, R45, R50, R53 |
| §III.B 责任主体对照（US vs UK） | R09, R11, R12, R37, R52, R53, R54 |
| §III.C 架构性责任错配 | R26, R27, R28, R29, R39, R52, R54 |
| §IV.A AGV 设计原语 | R43, R44, R46, R47, R49, R51 |
| §IV.B 反例边界（封闭 vs 开放） | R13, R43, R47, R48, R51 |
| §V.A TTT / SAT / CF 判据 | R14, R17, R19, R20, R22, R23, R25, R38 |
| §V.B 四条决策规则 | R07, R12, R22, R26, R28 |
| §V.C Forensic Reconstructibility | R02, R03, R06, R10, R24, R28 |
| §VI 责任矩阵 + 五原则 | R11, R12, R13, R26, R27, R37, R54 |
| §VII.A 授权者 | R11, R12, R28 |
| §VII.B 异常裁决者 | R27, R33, R34, R35, R36, R41, R44, R50 |
| §VII.C 责任见证者 | R02, R06, R10, R24, R28 |
| §VIII Limitations / Open Questions | R30, R31, R32, R39 |

---

## 检索关键词清单（用于后续扩展）

L3 conditional automation; L4 fallback; transition demand; takeover request; takeover quality; out-of-the-loop; situation awareness transfer; minimal risk maneuver (MRM); minimal risk condition (MRC); road shoulder stop; in-lane stop; fail-operational; fail-safe; operational control; user-in-charge; no-user-in-charge; remote driving; technical supervisor; automation complacency; mode confusion; vigilance decrement; exception handling; automated container terminal; AGV remote supervision; scenario-based safety evaluation; ODD exit; liability allocation; meaningful human control; responsibility-sensitive safety (RSS); SOTIF triggering condition; safety case; UL 4600; DSSAD; EDR; foundation model in autonomous driving; vision-language model; V2X spoofing; OTA regression; cybersecurity engineering (21434); ASDE; NUiC operator; ERDO; AV STEP.

---

## 状态标记

- ✅ 已通过 2026-05 网络检索验证元数据 + 本地 PDF 入库: R07-R38（共 28 条，部分见下方调整记录）, R40, R41, R43, R44, R50, R51 — 合计 **38 条已落地**
- 🔁 替换记录:
  - **R17**: 由 *Gold 2013* 改为 *Feldhütter, Gold, Schneider, Bengler 2017*（同团队、与 Long-Tail Paradox 更对齐）
  - **R22**: 由 *Naujoks AHFE 2016 chapter* 改为 *Naujoks et al. 2017 J. Advanced Transp.*（开放获取，HMI 设计变量更具体）
  - **R25**: 由 *Marberger 2017 LNCS*（付费墙无法下载）改为 *Lu, Coster, de Winter 2017 Applied Ergonomics*（开放获取，分层 SA 量化更精确）
  - **R27**: 由 *Mecacci & Santoni de Sio 2020 EIT* 改为 *Santoni de Sio & Mecacci 2021 Philos. & Tech. "Four Responsibility Gaps"*（开放获取，四分类更精细）
  - **R28**: 由 *Calvert et al. 2020* 改为 *Santoni de Sio, Mecacci, Calvert et al. 2023 Minds & Machines*（PMC 开放获取，TU Delft MHC 项目总结文献）
- 🚫 用户决定放弃（付费 / 行业会员）: R01, R02, R03, R04, R05, R06, R39, R42, R45, R46, R47, R48（合计 **12 条 manual / 弃**）
- 标准类条目（ISO/UL/UNECE/SAE）在最终提交前再核对一次最新修订号
- 本地 PDF 收录情况见 `DOWNLOAD_STATUS.md`
