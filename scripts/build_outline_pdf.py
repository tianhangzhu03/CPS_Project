"""Generate Chinese outline PDF for the CPS course project."""
from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

OUT_PATH = Path("/Users/benjaminzth/Desktop/Courses/CPS_Project/output/outline_zh.pdf")


def register_fonts() -> tuple[str, str]:
    songti_path = "/System/Library/Fonts/Supplemental/Songti.ttc"
    heiti_path = "/System/Library/Fonts/STHeiti Medium.ttc"
    pdfmetrics.registerFont(TTFont("ZH-Body", songti_path, subfontIndex=0))
    pdfmetrics.registerFont(TTFont("ZH-Bold", songti_path, subfontIndex=1))
    pdfmetrics.registerFont(TTFont("ZH-Title", heiti_path, subfontIndex=0))
    return "ZH-Body", "ZH-Title"


def build_styles() -> dict[str, ParagraphStyle]:
    base, title = register_fonts()
    styles: dict[str, ParagraphStyle] = {}

    styles["title"] = ParagraphStyle(
        name="Title",
        fontName=title,
        fontSize=18,
        leading=24,
        alignment=TA_CENTER,
        spaceAfter=6,
        textColor=colors.HexColor("#0B1F3A"),
    )
    styles["subtitle"] = ParagraphStyle(
        name="Subtitle",
        fontName=base,
        fontSize=11,
        leading=16,
        alignment=TA_CENTER,
        spaceAfter=14,
        textColor=colors.HexColor("#445566"),
    )
    styles["meta"] = ParagraphStyle(
        name="Meta",
        fontName=base,
        fontSize=9.5,
        leading=14,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#666666"),
        spaceAfter=18,
    )
    styles["h1"] = ParagraphStyle(
        name="H1",
        fontName=title,
        fontSize=14,
        leading=20,
        spaceBefore=16,
        spaceAfter=6,
        textColor=colors.HexColor("#0B1F3A"),
        keepWithNext=True,
    )
    styles["h2"] = ParagraphStyle(
        name="H2",
        fontName=title,
        fontSize=11.5,
        leading=18,
        spaceBefore=10,
        spaceAfter=4,
        textColor=colors.HexColor("#1F3B66"),
        keepWithNext=True,
    )
    styles["h3"] = ParagraphStyle(
        name="H3",
        fontName=title,
        fontSize=10.5,
        leading=16,
        spaceBefore=6,
        spaceAfter=2,
        textColor=colors.HexColor("#2F4F7F"),
        keepWithNext=True,
    )
    styles["body"] = ParagraphStyle(
        name="Body",
        fontName=base,
        fontSize=10.2,
        leading=16,
        alignment=TA_JUSTIFY,
        firstLineIndent=0,
        spaceAfter=4,
    )
    styles["bullet"] = ParagraphStyle(
        name="Bullet",
        fontName=base,
        fontSize=10.2,
        leading=15.5,
        leftIndent=14,
        bulletIndent=2,
        spaceAfter=2,
    )
    styles["sub_bullet"] = ParagraphStyle(
        name="SubBullet",
        fontName=base,
        fontSize=9.8,
        leading=14.5,
        leftIndent=28,
        bulletIndent=16,
        spaceAfter=1,
        textColor=colors.HexColor("#333333"),
    )
    styles["callout"] = ParagraphStyle(
        name="Callout",
        fontName=base,
        fontSize=10,
        leading=15,
        leftIndent=10,
        rightIndent=10,
        backColor=colors.HexColor("#F2F5FB"),
        borderPadding=8,
        spaceBefore=4,
        spaceAfter=8,
        textColor=colors.HexColor("#0B1F3A"),
    )
    styles["note"] = ParagraphStyle(
        name="Note",
        fontName=base,
        fontSize=9.5,
        leading=14,
        leftIndent=12,
        textColor=colors.HexColor("#555555"),
        spaceAfter=4,
    )
    styles["footer"] = ParagraphStyle(
        name="Footer",
        fontName=base,
        fontSize=8.5,
        leading=11,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#888888"),
    )
    return styles


def make_page_decorations(styles: dict[str, ParagraphStyle]):
    def on_page(canv, doc):
        canv.saveState()
        canv.setFont("ZH-Body", 8.5)
        canv.setFillColor(colors.HexColor("#888888"))
        canv.drawString(2 * cm, 1.2 * cm, "CPS 课程项目 | 论文章节大纲")
        canv.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"第 {doc.page} 页")
        canv.setStrokeColor(colors.HexColor("#CCCCCC"))
        canv.setLineWidth(0.4)
        canv.line(2 * cm, 1.5 * cm, A4[0] - 2 * cm, 1.5 * cm)
        canv.restoreState()

    return on_page


def bullet(text: str, styles, level: int = 0) -> Paragraph:
    style = styles["bullet"] if level == 0 else styles["sub_bullet"]
    mark = "•" if level == 0 else "◦"
    return Paragraph(f"{mark}&nbsp;&nbsp;{text}", style)


def heading(text: str, styles, level: int = 1) -> Paragraph:
    return Paragraph(text, styles[f"h{level}"])


def para(text: str, styles, key: str = "body") -> Paragraph:
    return Paragraph(text, styles[key])


def make_table(rows, col_widths, styles, header: bool = True) -> Table:
    base = "ZH-Body"
    title = "ZH-Title"
    paragraph_rows = []
    body_style = ParagraphStyle(
        name="cell",
        fontName=base,
        fontSize=9,
        leading=12.5,
        alignment=TA_LEFT,
        textColor=colors.HexColor("#222222"),
    )
    head_style = ParagraphStyle(
        name="cell_head",
        fontName=title,
        fontSize=9,
        leading=12.5,
        alignment=TA_CENTER,
        textColor=colors.white,
    )
    for i, row in enumerate(rows):
        new_row = []
        for cell in row:
            if i == 0 and header:
                new_row.append(Paragraph(cell, head_style))
            else:
                new_row.append(Paragraph(cell, body_style))
        paragraph_rows.append(new_row)

    tbl = Table(paragraph_rows, colWidths=col_widths, repeatRows=1 if header else 0)
    style = TableStyle(
        [
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#9DA9BD")),
            ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#C5CDDD")),
        ]
    )
    if header:
        style.add("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3B66"))
        style.add("TEXTCOLOR", (0, 0), (-1, 0), colors.white)
        style.add("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F4F6FB")])
    tbl.setStyle(style)
    return tbl


def build_story(styles):
    s = []
    s.append(Paragraph("CPS 课程项目 论文章节大纲（中文版）", styles["title"]))
    s.append(
        Paragraph(
            "Capability-Bounded Accountability for "
            "L3/L4 Autonomous Driving Handoffs",
            styles["subtitle"],
        )
    )
    s.append(
        Paragraph(
            "课程：COMP_ENG 364/464 CPS Design and Application（Spring 2026）"
            "&nbsp;|&nbsp;形式：IEEE 双栏 8 页正文（不含参考）"
            "&nbsp;|&nbsp;团队：单人项目",
            styles["meta"],
        )
    )

    s.append(
        Paragraph(
            "<b>核心 thesis（融合三条灵感 note）：</b>"
            "在未来 L3/L4 自动驾驶乘用车中，所谓"
            "&ldquo;紧急接管&rdquo;不应再被默认视为安全机制；"
            "随着系统能力增强，剩余的 handoff 场景将变得稀有、极端、复杂、低频且高风险，"
            "人类反而越难真正接管（Long-Tail Paradox）；"
            "与此同时，自动驾驶 CPS 已从单一控制器演变为车载 AI、基础模型、"
            "V2X、HD-map、OTA、远程运营商共同组成的分布式系统，"
            "责任链随技术进步而进一步分散。"
            "因此，问责必须从&ldquo;反射神经&rdquo;重构到&ldquo;系统能力边界&rdquo;——"
            "人类不应被踢出系统，而应被重新定位为 deliberative supervisor："
            "授权者（authority granter）、异常裁决者（exception adjudicator）、"
            "责任见证者（forensic witness）。"
            "只有当 TTT、SAT、CF 三个判据同时成立时，"
            "human handoff 才具有法律—伦理上的责任转移效力。",
            styles["callout"],
        )
    )

    s.append(heading("结构总览（章节—页数预算—评分锚点）", styles, 1))
    overview_rows = [
        ["#", "章节", "字数 / 页数", "工程接合点", "课程评分锚点"],
        [
            "I",
            "Introduction &amp; Thesis",
            "≈ 550 词 / 0.75 页",
            "CPS + SAE J3016 开场；人类三角色 + TTT/SAT/CF 预告；案例一段带过",
            "明确 1 个具体 domain（PDF 第 2 页 Q4）",
        ],
        [
            "II",
            "Capability-Bounded Handoff<br/>（核心框架 + Fig. 1）",
            "≈ 1000 词 / 1.5 页",
            "三判据定义 + 四条决策规则 + EDR/DSSAD 可审计性",
            "Depth + Technical（normative 钉到 measurable proxies）",
        ],
        [
            "III",
            "Why Emergency Takeover Fails<br/>（支柱 1：工程不可行性）",
            "≈ 1300 词 / 2.0 页",
            "Gold/Merat/Vogelpohl + MRM 几何耦合 + Long-Tail Paradox (Fig. 2)",
            "Depth of analysis 30%（人因 + 控制 + 演化三层）",
        ],
        [
            "IV",
            "Distributed CPS Stack<br/>（桥梁：责任链分散）",
            "≈ 800 词 / 1.25 页",
            "Fig. 3 七层 CPS 栈；NHTSA + CA DMV + UK AV Act 主体对照",
            "Technical grounding 30%（system-level thinking）",
        ],
        [
            "V",
            "AGV Comparison",
            "≈ 500 词 / 0.75 页",
            "PEMA / Kalmar 设计原语 + UK Law Commission remote driving 边界",
            "Novelty 20%（跨域 CPS 设计原语，但拒绝直接移植）",
        ],
        [
            "VI",
            "Responsibility Allocation",
            "≈ 650 词 / 1.0 页",
            "5×5 矩阵；五原则；US/UK 法规 cross-walk",
            "Critical thinking 20%",
        ],
        [
            "VII",
            "Human Roles",
            "≈ 500 词 / 0.75 页",
            "授权者 / 异常裁决者 / 责任见证者三角色 + VLM-mediated prompt",
            "PDF 第 2 页 &ldquo;defend 1-2 specific domains&rdquo;",
        ],
        [
            "VIII",
            "Conclusion",
            "≈ 350 词 / 0.5 页",
            "三条 limitation + 三个 future work + 一句 thesis 升级版",
            "Presentation quality 20%（Q&amp;A 诚实空间）",
        ],
        [
            "—",
            "References",
            "20-25 条 / 单独一页",
            "标准 + 人因 + 法规 + AGV 四层",
            "不计入 8 页正文",
        ],
    ]
    s.append(
        make_table(
            overview_rows,
            col_widths=[1.0 * cm, 4.4 * cm, 2.6 * cm, 4.9 * cm, 4.1 * cm],
            styles=styles,
        )
    )

    s.append(PageBreak())

    s.append(heading("I. Introduction &amp; Thesis（≈ 0.75 页 / 550 词）", styles, 1))
    s.append(
        para(
            "<b>章节定位。</b>第一页建立 CPS + 人因 + 标准框架，而非 2025 新闻堆叠。"
            "正面回答课程问题：人类应扮演什么角色——不是被踢出系统，"
            "而是从 reflex safety net 重构为 deliberative supervisor。",
            styles,
        )
    )
    s.append(heading("写作动作", styles, 2))
    s.append(
        bullet(
            "<b>Opening（第 1–2 段）：</b>SAE J3016 L3/L4 下 who can act / know / be accountable；"
            "人类三角色（授权者 / 异常裁决者 / 责任见证者）+ TTT/SAT/CF 预告（Fig. 1）。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>Illustrative cases（第 3 段，一段带过）：</b>PE25012、Waymo 25E084、"
            "<i>Benavides v. Tesla</i> —— 说明责任链分散，但不作为全文论证基础。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>范围：</b>L3/L4 passenger AV；AGV 仅 §V 类比；"
            "L3 = timed takeover；L4 = remote assistance / degraded ODD / UiC / post-MRM。",
            styles,
        )
    )
    s.append(heading("配图：Fig. 1（§II 核心框架）", styles, 2))
    s.append(
        para(
            "TTT ∧ SAT ∧ CF 三判据 + Fig. 1 双面板门控图（时间轴 + 顺序检查，非 Venn）；"
            "任一判据失败则 fallback 留在 system-side。",
            styles,
            "note",
        )
    )

    s.append(heading("II. Capability-Bounded Handoff（≈ 1.5 页 / 1000 词）", styles, 1))
    s.append(
        para(
            "<b>章节定位。</b>全文核心框架，前置至 §II。"
            "L3/L4 共用同一三判据，触发场景不同（takeover request vs. remote assistance 等）。"
            "正文排版采用 IEEE 加粗 run-in 小标题（如 <b>Time-to-Takeover (TTT).</b>），"
            "公式仅保留 Eq.(1) 总门控、II.A 末尾 align 块、Rule 3 的 cases 式。",
            styles,
        )
    )

    s.append(heading("II.A Operational Predicates（三判据定义）", styles, 2))
    s.append(
        bullet(
            "<b>Time-to-Takeover (TTT).</b> $\\Delta t \\geq L_{95}(D,S)+\\delta_M$；"
            "代理：95th-percentile takeover latency + MRM buffer；锚点 Merat / Pipkorn / Vogelpohl。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>Situational-Awareness Transfer (SAT).</b> HMI checklist $\\mathcal{I}$ + "
            "$\\tau_{\\mathrm{SAT}}$；Endsley L1–L3；gaze/response 确认，非 display alone。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>Control Feasibility (CF).</b> $\\exists u\\in\\mathcal{U}_H: J(u) \\lt J(u_M)-\\epsilon$；"
            "RSS + ISO 34502；Banks et al. 为 $\\neg\\mathrm{CF}$ 案例。",
            styles,
        )
    )
    s.append(
        para(
            "II.A 末尾用单个 <i>Collectively,</i> align 块汇总 (2)–(5)，避免每个判据单独占一行 equation。",
            styles,
            "note",
        )
    )
    s.append(heading("配图：Fig. 1（§II 核心框架）", styles, 2))
    s.append(
        para(
            "<b>不用三圆 Venn</b>（只重复 Eq.(1) 交集，信息太薄）。"
            "改为<b>双面板</b>：上 = TOR 时刻时间轴（$t_0$、$\\tau_{\\mathrm{SAT}}$、"
            "$t_h \\geq \\tau_{\\mathrm{SAT}}$、$t^\\*$、$\\Delta t$ 与 $L_{95}+\\delta_M$）；"
            "下 = TTT→SAT→CF 顺序门控 + 失败走 system-side / 全过走 Legit(t₀)。"
            "详见 <i>fig03_prompt.md</i>。",
            styles,
            "note",
        )
    )

    s.append(heading("II.B Decision Rules（四条决策规则）", styles, 2))
    rules = [
        ("Necessary Conjunction.", "仅当 Eq.(1) 成立才合法转移；PE25012 为 TTT 失败。"),
        ("SAT Before Authority.", "$t_h \\geq \\tau_{\\mathrm{SAT}}$；更早授权 = abandonment。"),
        ("CF Gates MRM Choice.", "唯一 display equation：$u^\\*$ cases 式选 MRM vs. human。"),
        ("Forensic Obligation Persists.", "无论 Legit 结果，双方保留 EDR/DSSAD/HMI 证据义务。"),
    ]
    for title_, case in rules:
        s.append(bullet(f"<b>{title_}</b> {case}", styles))

    s.append(heading("II.C Engineering Implementability &amp; Forensic Reconstructibility", styles, 2))
    s.append(
        bullet(
            "对接 ISO 21448 SOTIF、UL 4600、ISO 26262、ISO 34502；"
            "从 EDR/DSSAD/HMI logs 还原三判据。",
            styles,
        )
    )
    s.append(
        bullet(
            "Closing: <i>a handoff is legitimate only if it can be audited as legitimate.</i>",
            styles,
        )
    )

    s.append(heading("III. Why Emergency Takeover Fails: A Three-Layer Engineering Argument（≈ 2.0 页 / 1300 词）", styles, 1))
    s.append(
        para(
            "<b>章节定位。</b>支柱 1。把原大纲里的&ldquo;时间尺度&rdquo;与&ldquo;MRM&rdquo;两章合并；"
            "把 Long-Tail Paradox 升级为本章&ldquo;杀招&rdquo;。每一节都强制给出 measurable engineering anchor，"
            "避免论文滑入纯伦理讨论。",
            styles,
        )
    )

    s.append(heading("III.A Cognitive Time Budget（认知时间预算）", styles, 2))
    s.append(
        bullet(
            "<b>核心命题：</b>ToT（reaction onset）≠ stable control recovery；"
            "短时间窗 ↓ ToT 但 ↓ 接管质量。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>关键证据点：</b>Gold 2013（短窗与接管质量负相关）；"
            "Merat 2014 与 Vogelpohl 2018（脱环后横向控制稳定恢复 &gt; 10s）；"
            "Tan 2024 / Jia 2024（侧后方交通的 SA 重建被显著低估）。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>规范锚：</b>UNECE R157 ALKS 10s transition；"
            "ISO 21448 SOTIF 对 reasonably foreseeable misuse 的定义；"
            "NHTSA AV STEP NPRM 中的 fallback 语言。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>三段切分（0-2s / 2-10s / 10s+）的工程依据：</b>不是生理学阈值，"
            "而是&ldquo;闭环控制必须保持&rdquo;、&ldquo;SA 转移正在发生&rdquo;、"
            "&ldquo;责任有可能转移&rdquo;三个工程—规范状态。",
            styles,
        )
    )

    s.append(heading("III.B MRM-Geometry Coupling（MRM 与道路几何耦合）", styles, 2))
    s.append(
        bullet(
            "<b>形式化：</b>借 ISO 23793-1/2，MRM-1（直线减速停止）/ MRM-2（车道内停止）/ "
            "MRM-3（路肩或安全港停靠）。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>反直觉命题：</b>&ldquo;越高级越好&rdquo;是错觉。"
            "MRM 选择必须与时间窗、道路几何、剩余感知能力、基础设施条件耦合；"
            "在隧道、施工编织段、无路肩高速，MRM-3 反而引入更高风险。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>工程量化指标：</b>横向 control envelope（a<sub>y</sub>, μ, ψ̇）、"
            "TTC bound、执行器冗余度（双回路转向 / 双回路制动）、ISO 11270 lane keeping envelope。",
            styles,
        )
    )
    s.append(heading("配表：Tab. I（MRM × 道路几何 × 剩余感知 → 推荐选择）", styles, 3))
    table_i = [
        ["道路几何 / 场景", "感知剩余", "推荐 MRM", "工程约束"],
        ["高速带路肩 / 几何简单", "横向感知正常", "MRM-3（路肩）", "需要 ≥ 5-8s 与稳定 lateral envelope"],
        ["隧道 / 无路肩 / 编织段", "横向感知退化", "MRM-2（车道内停止）", "强照明 / V2X 后方告警 / 闪烁危险灯"],
        ["城市低速路口", "感知整体可用", "继续短距至安全港", "受限速度 + 不立即停车"],
        ["高速突发（爆胎 / 坠物）", "纵向感知正常", "MRM-1（直线减速）", "稳定车身优先，限幅转向"],
    ]
    s.append(make_table(table_i, col_widths=[4.6 * cm, 3.0 * cm, 3.6 * cm, 5.8 * cm], styles=styles))

    s.append(heading("III.C The Long-Tail Paradox（长尾稀有化悖论）", styles, 2))
    s.append(
        para(
            "<b>配图：Fig. 2</b> — 双曲线 + amber responsibility-gap band；"
            "deep-blue handoff request rate ↓ 缓；crimson conditional human reliability ↓ 陡。",
            styles,
            "note",
        )
    )
    s.append(
        para(
            "<b>结构性命题：</b>L3/L4 能力 ↑ → handoff 调用频次 ↓ → 用户 daily exposure ↓ → "
            "out-of-the-loop 加深 → 真正需要接管时认知差距 ↑。"
            "这不是预测&ldquo;AI 还会撞车&rdquo;，而是说：剩余的 handoff 场景会越来越稀有、极端、复杂、低频、高风险。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>类比证据：</b>航空领域 Sarter &amp; Woods 的 automation surprise 与 mode confusion 文献。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>实证锚：</b>NTSB Tempe（Uber ATG 2018）automation complacency 调查；"
            "Tesla FSD beta 远程接管的稀疏长尾分布。",
            styles,
        )
    )
    s.append(
        para(
            "<b>本章结论命题（直接引你的 quote）：</b>"
            "&ldquo;要求人类在认知盲区内进行紧急物理接管，不仅是 CPS 架构设计的失败，"
            "更是伦理责任的错配&rdquo;——更强的自动化，反而要求更严的&ldquo;系统侧 fallback 能力&rdquo;，"
            "而不是更强的&ldquo;人类警觉性义务&rdquo;。",
            styles,
            "callout",
        )
    )

    s.append(heading("IV. Distributed CPS Stack（≈ 1.25 页 / 800 词）", styles, 1))
    s.append(
        para(
            "<b>章节定位。</b>桥梁节，对应你的 Note 2。"
            "这一节把&ldquo;伦理 / 法律&rdquo;和&ldquo;CPS 系统架构&rdquo;咬合起来，"
            "也是规避 normative claim 雷区的关键——把法律责任直接钉在 system-level architecture 上。",
            styles,
        )
    )

    s.append(heading("IV.A 从单一控制器到分布式 CPS Stack", styles, 2))
    s.append(
        bullet(
            "<b>架构图（Fig. 3）七层栈：</b>"
            "remote operator → V2X/HD-map → OTA → foundation-model planner → "
            "on-vehicle ADS → actuators/ECU；外层 amber 虚线 envelope = governance (g)。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>每层失效模式：</b>foundation model hallucination；HD-map staleness；"
            "V2X latency / spoofing / GNSS jamming；OTA regression；"
            "remote operator situational delay；fleet-level 调度策略风险。",
            styles,
        )
    )

    s.append(heading("IV.B Liability Diffusion（责任链分散化）", styles, 2))
    s.append(
        bullet(
            "<b>美国主线：</b>NHTSA AV STEP NPRM 中的 ASDE / fleet operator 角色定义；"
            "California DMV 远程操作员监管；FMVSS 与 ADS 的适配。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>英国对照：</b>UK AV Act 2024 的 ASDE / NUiC operator / UiC 三主体；"
            "transition demand 与 transition period 的法律效果。",
            styles,
        )
    )
    s.append(heading("配表：Tab. II（US vs UK 责任主体对照）", styles, 3))
    table_ii = [
        ["主体角色", "US（NHTSA + CA DMV）", "UK（AV Act 2024）", "在分布式 CPS 中的位置"],
        ["系统设计/制造主体", "ADS Developer / OEM", "ASDE", "车载栈 + foundation models + safety case"],
        ["车队/运营组织", "Fleet Operator", "NUiC operator / Licensed operator", "调度、运维、ODD 维护"],
        ["远程协助主体", "Remote Operator（CA DMV 备案）", "Remote assistant（监管中）", "异常裁决、上层规划"],
        ["车内人员", "Driver / Passenger", "User-in-Charge（UiC）", "授权 + 异常裁决，非反射接管"],
    ]
    s.append(make_table(table_ii, col_widths=[3.4 * cm, 3.8 * cm, 3.8 * cm, 6.0 * cm], styles=styles))

    s.append(heading("IV.C Failure Mode", styles, 2))
    s.append(
        para(
            "<b>本章收束：</b>把 §II–§III 的人因/工程不可行性与 §IV 的分布式架构整合为一句结论："
            "<i>要求 L3/L4 用户在极短窗口内承接一个由多组织、多云端服务、多 foundation models "
            "共同失效的瞬时责任，不是用户失职，而是 CPS 架构的责任错配。</i>",
            styles,
            "callout",
        )
    )

    s.append(heading("V. AGV Comparison（≈ 0.75 页 / 500 词）", styles, 1))
    s.append(
        para(
            "<b>章节定位。</b>明确写为&ldquo;既是类比也是反例&rdquo;。"
            "压缩到 0.75 页双栏，避免 AGV 喧宾夺主。",
            styles,
        )
    )

    s.append(heading("V.A Transferable Primitives（可借鉴的设计原语）", styles, 2))
    s.append(
        bullet(
            "PEMA / Kalmar 文献中的 exception-handling tower 模式：远程操作员是 exception adjudicator，不是 driver。",
            styles,
        )
    )
    s.append(
        bullet(
            "三条原语：① safe-degrade-first（先安全降级再上送异常）；"
            "② 人类是 supervisor 不是 reflex；"
            "③ 责任锚定在组织层而非个体瞬时操作。",
            styles,
        )
    )

    s.append(heading("V.B Structural Limits（不能直接搬到乘用车的反例）", styles, 2))
    s.append(
        bullet(
            "<b>关键 disanalogy：</b>乘用车在车内有司机和乘客。AGV 是封闭场地、无车内人、远程可全权操作；"
            "公路 L3/L4 的物理紧急动作（爆胎稳定、紧急避让）无法靠远程在毫秒级完成。",
            styles,
        )
    )
    s.append(
        bullet(
            "UK Law Commission 2023 remote driving advice：连接、SA、cybersecurity、法律灰区四大障碍。",
            styles,
        )
    )
    s.append(
        para(
            "<b>本章结论：</b>AGV 给的是<i>组织设计原语</i>，不是<i>技术替代方案</i>；"
            "公路 L3/L4 必须在车端做 fail-operational，远程协助仅在 10s+ 长窗口或 pre-MRM 阶段作 supervision layer。",
            styles,
            "callout",
        )
    )

    s.append(heading("VI. Responsibility Allocation（≈ 1.0 页 / 650 词）", styles, 1))
    s.append(
        para(
            "<b>章节定位。</b>把 §II 的三判据落到 5×5 责任矩阵 + 五条规范性原则。",
            styles,
        )
    )

    s.append(heading("VI.A 5×5 责任矩阵", styles, 2))
    table_iii = [
        [
            "场景条件",
            "OEM / ASDE",
            "Fleet / Operator",
            "Remote Assistant",
            "UiC（车内用户）",
        ],
        [
            "0-2s 突发高风险",
            "<b>主责</b>",
            "次责（ODD 维护）",
            "—",
            "免责",
        ],
        [
            "2-10s SAT 不充分",
            "<b>主责</b>",
            "次责",
            "可能次责",
            "免责或最低次责",
        ],
        [
            "10s+ 合规 transition",
            "次责",
            "次责",
            "次责",
            "<b>责任随 transition period 上升</b>",
        ],
        [
            "用户故意越权 / 篡改 ODD",
            "次责（设计阻断不足）",
            "次责（监控不足）",
            "—",
            "<b>主责</b>",
        ],
        [
            "系统违反授权 / 未执行 MRM",
            "<b>主责</b>",
            "次责",
            "可能次责",
            "免责",
        ],
    ]
    s.append(make_table(table_iii, col_widths=[3.6 * cm, 2.8 * cm, 3.0 * cm, 3.2 * cm, 4.4 * cm], styles=styles))

    s.append(heading("VI.B Five Normative Principles", styles, 2))
    s.append(bullet("<b>① Capability-Boundary：</b>不能基于人类反射神经为系统能力缺口免责。", styles))
    s.append(bullet("<b>② Transferability：</b>handoff 在时间、信息和控制上都可转移，责任才可转移。", styles))
    s.append(bullet("<b>③ Retain-Control：</b>在不可行窗口，系统必须保留控制并执行 MRM。", styles))
    s.append(
        bullet(
            "<b>④ Organizational Accountability：</b>责任主体应包括 ASDE、fleet operator、licensed operator 等组织角色。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>⑤ Evidentiary Symmetry：</b>谁主张责任已转移，谁就必须证明 TTT / SAT / CF 与 HMI / 日志证据满足要求。",
            styles,
        )
    )

    s.append(heading("VI.C 法规 cross-walk", styles, 2))
    s.append(
        para(
            "用一段散文把矩阵的每一行对接到 NHTSA AV STEP NPRM、CA DMV remote operations、"
            "UK AV Act 2024 的 transition period / ASDE / NUiC operator 语言，"
            "证明这套框架不是空中楼阁，而是对现有法规的 forward-compatible 拓展。",
            styles,
        )
    )

    s.append(heading("VII. Human Roles（≈ 0.75 页 / 500 词）", styles, 1))
    s.append(
        para(
            "<b>章节定位。</b>正面回答 PDF 第 2 页&ldquo;人类在哪些 specific domain 仍不可替代&rdquo;。"
            "避免空洞，必须每个角色都有 engineering grounding。",
            styles,
        )
    )

    s.append(heading("VII.A Authority Granter（授权者）", styles, 2))
    s.append(
        bullet(
            "用户决定 ODD 启用边界、路线偏好、是否接受 remote assistance 介入。"
            "工程接合：opt-in scope-of-authority slider；可审计的 consent log；与 OTA 升级条款的法律联动。",
            styles,
        )
    )

    s.append(heading("VII.B Exception Adjudicator（异常裁决者）", styles, 2))
    s.append(
        bullet(
            "10s+ 长窗口或 pre-MRM 阶段进行<i>语义层</i>判断："
            "是否绕行学校区？是否在抗议人群中停车？是否优先保护非机动车？"
            "工程接合：<i>VLM-mediated semantic prompt to user</i>，把场景 caption 化为可阅读问题；"
            "本质是 deliberation，不是 reflex。",
            styles,
        )
    )

    s.append(heading("VII.C Post-hoc Explainer &amp; Liability Witness（责任见证者）", styles, 2))
    s.append(
        bullet(
            "事后在 EDR / DSSAD 数据基础上配合调查；与 V.C 的 forensic reconstructibility 直接对接。"
            "这一角色是你灵感点&ldquo;责任分配问题不会消失&rdquo;的镜像——人类作为责任链的可解释端点仍不可替代。",
            styles,
        )
    )

    s.append(
        para(
            "<b>defended specific domains：</b>"
            "(1) Authority granting &amp; ODD scoping；"
            "(2) Semantic-ethical adjudication in long-tail edge cases。"
            "<i>明确不是 reflex action。</i>",
            styles,
            "callout",
        )
    )

    s.append(heading("VIII. Conclusion（≈ 0.5 页 / 350 词）", styles, 1))

    s.append(heading("VIII.A Limitations", styles, 2))
    s.append(bullet("法域不一：刑事 / 行政 / 民事 / 保险机制差异；本文给的是可比较的通用框架。", styles))
    s.append(bullet("数据约束：L3/L4 真实道路 handoff 数据公开有限，许多证据来自模拟器和试验项目。", styles))
    s.append(bullet("10s 不是普适真理：在 ALKS 框架下有意义，但不能替代所有场景的有效接管阈值。", styles))

    s.append(heading("VIII.B Open Questions（也是 Q&amp;A 预留空间）", styles, 2))
    s.append(bullet("L4 的成熟是否最终消解 handoff，让本文问题主要收缩到 L3？", styles))
    s.append(bullet("Remote assistance 不是直接驾驶而是高层规划授权时，应是 operator control / fleet control / 新混合主体？", styles))
    s.append(bullet("&ldquo;先 MRM 后允许人类 override&rdquo;策略在法律上是 handoff、shared control，还是 system-retained control？", styles))

    s.append(heading("VIII.C Conclusion（一句话 thesis 升级版）", styles, 2))
    s.append(
        para(
            "在未来 L3/L4 自动驾驶乘用车中，"
            "只有当系统证明了&ldquo;可控态维持、与场景匹配的最小风险机动、情境感知转移与控制可行性&rdquo;同时成立时，"
            "human handoff 才具有法律—伦理上的责任转移效力；否则，人类不应继续充当 AI 失效时的责任海绵。",
            styles,
            "callout",
        )
    )

    s.append(heading("References（约 20-25 条；不计入 8 页正文）", styles, 1))
    s.append(
        bullet(
            "<b>第一层 标准与监管：</b>SAE J3016、ISO 26262、ISO 21448、ISO 34502、"
            "ISO 23793-1/2、UNECE R157、NHTSA ADS 2.0、NHTSA AV STEP NPRM、CA DMV §227 / §228、UL 4600。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>第二层 人因与 handoff：</b>Gold 2013、Merat 2014、Vogelpohl 2018、Tan 2024、Jia 2024、"
            "Sekadakis 2025、Sarter &amp; Woods automation surprise、takeover meta-analysis。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>第三层 法律与调查：</b>UK Automated Vehicles Act 2024 + explanatory notes；"
            "Law Commission 2022 AV report &amp; 2023 remote driving advice；"
            "Sever 2024 国际法规综述；NTSB Tempe report；NHTSA Tesla autopilot 调查。",
            styles,
        )
    )
    s.append(
        bullet(
            "<b>第四层 AGV / 工业对照：</b>PEMA container terminal automation、PEMA yard automation、"
            "Kalmar terminal automation white paper。",
            styles,
        )
    )

    s.append(heading("写作执行清单（4 周倒排）", styles, 1))
    schedule = [
        ["周次", "目标", "交付物"],
        ["W1", "锁定文献矩阵（25 条），对齐 NHTSA / CA DMV / UK AV Act 三套术语", "literature matrix.xlsx"],
        ["W2", "完成 §II–§IV 初稿（Fig.1 门控图 + Fig.2 + Fig.3 + Tab.I + Tab.II）", "section II–IV draft"],
        ["W3", "完成 §VI–§VII 初稿（含 Tab.III 责任矩阵）", "section VI/VII draft"],
        ["W4", "§I + §V + §VIII 收束 + IEEE 双栏排版 + 图表统一 + 摘要", "final IEEE PDF"],
    ]
    s.append(make_table(schedule, col_widths=[1.6 * cm, 7.6 * cm, 7.6 * cm], styles=styles))

    return s


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    styles = build_styles()
    doc = BaseDocTemplate(
        str(OUT_PATH),
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
        title="CPS 课程项目论文章节大纲",
        author="CPS Course Project",
    )
    frame = Frame(
        doc.leftMargin,
        doc.bottomMargin,
        doc.width,
        doc.height,
        id="normal",
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )
    template = PageTemplate(id="main", frames=[frame], onPage=make_page_decorations(styles))
    doc.addPageTemplates([template])

    story = build_story(styles)
    doc.build(story)
    print(f"WROTE: {OUT_PATH}")


if __name__ == "__main__":
    main()
