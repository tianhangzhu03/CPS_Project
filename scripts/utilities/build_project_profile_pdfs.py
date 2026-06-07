#!/usr/bin/env python3
"""Build bilingual project-profile PDFs for the CPS course project."""

from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Flowable,
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "documents" / "project" / "profiles"
FIG_MODEL = ROOT / "figures" / "paper" / "fig04.png"
FIG_VALIDATION = ROOT / "figures" / "paper" / "fig05_validation.png"
FIG_CARLA_VALID = (
    ROOT / "figures" / "carla_v3" / "screenshots" / "carla_v3_valid_handoff_chase.png"
)
FIG_CARLA_LATE = (
    ROOT
    / "figures"
    / "carla_v3"
    / "screenshots"
    / "carla_v3_obstacle_late_trigger_chase.png"
)

NAVY = colors.HexColor("#17324D")
TEAL = colors.HexColor("#0A817A")
CRIMSON = colors.HexColor("#B23A48")
SLATE = colors.HexColor("#526675")
MID = colors.HexColor("#D7E0E4")
LIGHT = colors.HexColor("#F3F6F7")
PALE_TEAL = colors.HexColor("#E7F3F1")
PALE_BLUE = colors.HexColor("#EAF0F5")
WHITE = colors.white


def register_fonts() -> None:
    pdfmetrics.registerFont(
        TTFont("HeitiLight", "/System/Library/Fonts/STHeiti Light.ttc")
    )
    pdfmetrics.registerFont(
        TTFont("HeitiMedium", "/System/Library/Fonts/STHeiti Medium.ttc")
    )
    pdfmetrics.registerFont(
        TTFont("Arial", "/System/Library/Fonts/Supplemental/Arial.ttf")
    )
    pdfmetrics.registerFont(
        TTFont("ArialBold", "/System/Library/Fonts/Supplemental/Arial Bold.ttf")
    )


class AccentRule(Flowable):
    def __init__(self, width: float, color=TEAL, thickness: float = 3):
        super().__init__()
        self.width = width
        self.height = thickness
        self.color = color
        self.thickness = thickness

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, 0, self.width, 0)


def make_styles(lang: str):
    base = getSampleStyleSheet()
    body_font = "HeitiLight" if lang == "zh" else "Arial"
    bold_font = "HeitiMedium" if lang == "zh" else "ArialBold"
    cjk = "CJK" if lang == "zh" else None

    styles = {
        "title": ParagraphStyle(
            "Title",
            parent=base["Title"],
            fontName=bold_font,
            fontSize=23.2 if lang == "zh" else 25,
            leading=30 if lang == "zh" else 32,
            textColor=NAVY,
            alignment=TA_LEFT,
            spaceAfter=8,
            wordWrap=cjk,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle",
            parent=base["Normal"],
            fontName=body_font,
            fontSize=11.5,
            leading=17,
            textColor=SLATE,
            spaceAfter=13,
            wordWrap=cjk,
        ),
        "kicker": ParagraphStyle(
            "Kicker",
            parent=base["Normal"],
            fontName=bold_font,
            fontSize=8.5,
            leading=11,
            textColor=TEAL,
            spaceAfter=6,
            wordWrap=cjk,
        ),
        "section": ParagraphStyle(
            "Section",
            parent=base["Heading1"],
            fontName=bold_font,
            fontSize=17,
            leading=22,
            textColor=NAVY,
            spaceBefore=3,
            spaceAfter=9,
            wordWrap=cjk,
        ),
        "subsection": ParagraphStyle(
            "Subsection",
            parent=base["Heading2"],
            fontName=bold_font,
            fontSize=11.5,
            leading=15,
            textColor=NAVY,
            spaceBefore=7,
            spaceAfter=4,
            wordWrap=cjk,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName=body_font,
            fontSize=9.4,
            leading=14.2,
            textColor=colors.HexColor("#263746"),
            spaceAfter=6,
            wordWrap=cjk,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base["BodyText"],
            fontName=body_font,
            fontSize=9.2,
            leading=13.6,
            leftIndent=11,
            firstLineIndent=-8,
            textColor=colors.HexColor("#263746"),
            spaceAfter=4,
            wordWrap=cjk,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["BodyText"],
            fontName=body_font,
            fontSize=7.8,
            leading=11,
            textColor=SLATE,
            wordWrap=cjk,
        ),
        "metric": ParagraphStyle(
            "Metric",
            parent=base["Normal"],
            fontName=bold_font,
            fontSize=18,
            leading=21,
            alignment=TA_CENTER,
            textColor=TEAL,
            wordWrap=cjk,
        ),
        "metric_label": ParagraphStyle(
            "MetricLabel",
            parent=base["Normal"],
            fontName=body_font,
            fontSize=7.6,
            leading=10,
            alignment=TA_CENTER,
            textColor=SLATE,
            wordWrap=cjk,
        ),
        "card_title": ParagraphStyle(
            "CardTitle",
            parent=base["Normal"],
            fontName=bold_font,
            fontSize=9.4,
            leading=12,
            textColor=NAVY,
            wordWrap=cjk,
        ),
        "card_body": ParagraphStyle(
            "CardBody",
            parent=base["Normal"],
            fontName=body_font,
            fontSize=8.2,
            leading=11.5,
            textColor=colors.HexColor("#344A5B"),
            wordWrap=cjk,
        ),
        "resume": ParagraphStyle(
            "Resume",
            parent=base["BodyText"],
            fontName=body_font,
            fontSize=8.7,
            leading=13,
            leftIndent=11,
            firstLineIndent=-8,
            textColor=colors.HexColor("#263746"),
            spaceAfter=5,
            wordWrap=cjk,
        ),
    }
    return styles, body_font, bold_font


def footer(canvas, doc, lang: str):
    canvas.saveState()
    page_w, _ = A4
    body_font = "HeitiLight" if lang == "zh" else "Arial"
    label = (
        "Tianhang Zhu | EE 464 CPS Project | 项目介绍与复盘"
        if lang == "zh"
        else "Tianhang Zhu | EE 464 CPS Project | Project Profile and Retrospective"
    )
    canvas.setStrokeColor(MID)
    canvas.setLineWidth(0.5)
    canvas.line(1.65 * cm, 1.28 * cm, page_w - 1.65 * cm, 1.28 * cm)
    canvas.setFont(body_font, 7.2)
    canvas.setFillColor(SLATE)
    canvas.drawString(1.65 * cm, 0.82 * cm, label)
    canvas.drawRightString(page_w - 1.65 * cm, 0.82 * cm, str(doc.page))
    canvas.restoreState()


def image_scaled(path: Path, width: float, max_height: float | None = None):
    image = Image(str(path))
    ratio = image.imageHeight / image.imageWidth
    image.drawWidth = width
    image.drawHeight = width * ratio
    if max_height and image.drawHeight > max_height:
        scale = max_height / image.drawHeight
        image.drawWidth *= scale
        image.drawHeight *= scale
    return image


def bullet(text: str, styles):
    return Paragraph(f"<font color='#0A817A'>■</font>&nbsp;&nbsp;{text}", styles["bullet"])


def page_title(kicker: str, title: str, styles):
    return [
        Paragraph(kicker.upper(), styles["kicker"]),
        Paragraph(title, styles["section"]),
        AccentRule(17.7 * cm, TEAL, 2),
        Spacer(1, 0.25 * cm),
    ]


def metrics_table(items, styles):
    cells = []
    for value, label in items:
        cells.append(
            [
                Paragraph(value, styles["metric"]),
                Paragraph(label, styles["metric_label"]),
            ]
        )
    table = Table(
        [
            [
                Table([[cell[0]], [cell[1]]], colWidths=[4.25 * cm])
                for cell in cells
            ]
        ],
        colWidths=[4.42 * cm] * len(cells),
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
                ("BOX", (0, 0), (-1, -1), 0.7, MID),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, MID),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return table


def two_column_cards(cards, styles, widths=(8.55 * cm, 8.55 * cm)):
    rows = []
    for index in range(0, len(cards), 2):
        row = []
        for title, body in cards[index : index + 2]:
            row.append(
                Table(
                    [
                        [Paragraph(title, styles["card_title"])],
                        [Paragraph(body, styles["card_body"])],
                    ],
                    colWidths=[widths[len(row)] - 0.2 * cm],
                )
            )
        if len(row) == 1:
            row.append("")
        rows.append(row)
    table = Table(rows, colWidths=list(widths), hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
                ("BOX", (0, 0), (-1, -1), 0.7, MID),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, WHITE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return table


ZH = {
    "cover_kicker": "NORTHWESTERN UNIVERSITY · EE 464 CPS COURSE PROJECT · SPRING 2026",
    "title": "面向 L3/L4 自动驾驶接管的能力边界责任框架",
    "subtitle": "Capability-Bounded Accountability for L3/L4 Autonomous Driving Handoffs",
    "author": "Tianhang Zhu  |  tianhangzhu2027@u.northwestern.edu",
    "summary_title": "项目摘要",
    "summary": (
        "本项目研究一个常被自动驾驶等级定义掩盖的问题：系统发出接管请求，并不意味着责任已经合理地转移给人。"
        "我将接管建模为一个可计算的 CPS 责任转移过程，要求时间、情境理解、控制能力和证据完整性同时成立。"
        "在此基础上，RMMA 将失败通道映射到 ADS、HMI、车队运营、OTA/地图和基础设施等系统侧主体，"
        "为事故复盘和 L4 内部责任设计提供技术先验，而不是直接给出法律判决。"
    ),
    "question_title": "核心问题",
    "question": (
        "什么时候人类确实有能力承担接管责任？当接管无效时，失败来自哪个 CPS 通道，"
        "又应如何在车端及运营组织内部进行可审计的责任分配？"
    ),
    "metrics": [
        ("4", "signed margins"),
        ("1,000", "合成 replay 事件"),
        ("80", "CARLA V3 事件"),
        ("25,680", "原始时序记录"),
    ],
    "page2_kicker": "01 · TECHNICAL APPROACH",
    "page2_title": "从“接管请求”到可验证的责任转移",
    "gate_intro": (
        "模型由两层组成。第一层判断接管是否成立；第二层只在接管失败后进行系统侧分配。"
        "这样可以避免把“驾驶员在车内”误当作“驾驶员具备恢复能力”。"
    ),
    "margin_cards": [
        (
            "M_T · 时间裕度 / s",
            "可用危险视界减去高分位接管延迟和平台时序缓冲。它回答：在最后有效干预点前，是否真的还有时间。",
        ),
        (
            "M_S · 情境理解裕度 / s",
            "接管延迟预算减去 HMI/DMS 确认完成情境传递所需时间。它回答：驾驶员是否在获得控制权前理解了场景。",
        ),
        (
            "M_C · 控制可行性 / cost unit",
            "系统 MRM 与最佳人类可达动作之间的风险成本改善量，并扣除不确定性 deadband。它回答：人类动作是否能实质性改善结果。",
        ),
        (
            "M_E · 证据裕度 / unitless",
            "关键 DSSAD、EDR、HMI、DMS、planner 和通信记录的最低完整度减去门槛。它回答：上述判断能否被可靠复现。",
        ),
    ],
    "dimension_note_title": "量纲处理",
    "dimension_note": (
        "四个原始 margin 不直接相加。有效性门控只检查每个 margin 的符号；只有在失败后的分配层，"
        "才使用预先声明的尺度 s_j 将 deficit 归一化，再通过 actor-channel matrix W 计算系统侧 allocation prior。"
    ),
    "page3_kicker": "02 · EXPERIMENTAL VALIDATION",
    "page3_title": "两层实验分别验证模型逻辑与 trace 可实现性",
    "synthetic_title": "Synthetic replay",
    "synthetic_text": (
        "构建 10 个 seeds、共 1,000 个带测量噪声的有效、单通道失败和混合失败事件。"
        "通过 median latency、average fusion、移除 evidence margin、移除 timing-interface slack 和 post-hoc weights 等消融，"
        "检查门控结构和预声明权重是否必要。"
    ),
    "synthetic_results": [
        "<b>0.8 ± 0.9%</b>：受控数据中的 false-valid rate",
        "<b>99.2 ± 0.9%</b>：failed-channel recall",
        "<b>98.6 ± 1.5%</b>：top-actor accuracy",
        "average fusion 的 false-valid rate 上升至 <b>83.1 ± 2.6%</b>，说明独立安全条件不能互相抵消",
    ],
    "carla_title": "CARLA V3 trace instantiation",
    "carla_text": (
        "使用 CARLA 0.9.16 Town04 waypoint-based kinematic replay，覆盖 8 类场景、10 个 seeds。"
        "从障碍物或 ODD-exit horizon、HMI/DMS 状态、planner/MRM rollout 和日志连续性中重建四个 margin，"
        "而不是由场景标签直接指定结果。"
    ),
    "carla_results": [
        "80 个 event rows，25,680 个 raw time-series rows",
        "52 个 obstacle-horizon 事件，28 个 ODD-exit 事件",
        "有效场景四个 margin 全部非负；单通道与混合失败命中预设失败通道",
        "零碰撞标志是实验边界：模型评估 point of no return 之前的接管有效性，而非车辆损伤动力学",
    ],
    "claim_boundary": (
        "<b>实验结论边界：</b>结果支持 RMMA 的逻辑一致性、消融必要性和 simulator trace 重建能力；"
        "它不估计真实事故率、不证明闭环 ADS 安全，也不替代法律责任认定。"
    ),
    "page4_kicker": "03 · WORK AND RESPONSIBILITY",
    "page4_title": "工作开展与个人责任",
    "ownership": [
        (
            "研究问题与框架主导",
            "将 L3/L4 接管问题转化为 capability-bounded responsibility transfer，定义 TTT/SAT/CF 与 evidence audit layer 的关系。",
        ),
        (
            "模型与公式设计",
            "建立四个 signed margins、conjunctive validity gate、归一化 failure vector 和预声明 actor-channel allocation matrix。",
        ),
        (
            "Synthetic 实验实现",
            "开发 Python replay generator、噪声注入、mixed-failure cases、10-seed 统计、消融和 parameter sweep，并核对表格与图。",
        ),
        (
            "CARLA 协同与结果集成",
            "定义 V1-V3 实验需求、场景族、日志字段和验收边界；协同推进 simulator package，并负责 V3 数据审计、RMMA 计算、可视化和论文集成。",
        ),
        (
            "论文与证据链",
            "完成文献与规范调研，将 human factors、CPS timing、MRM、日志审计和责任设计组织为一条连续论证。",
        ),
        (
            "工程交付",
            "整理可复现脚本、数据、图表、LaTeX 论文、项目文档、英文 presentation 和答辩材料，并重构最终仓库。",
        ),
    ],
    "workflow_title": "实施路线",
    "workflow": [
        "<b>Problem framing：</b>区分 L3 fallback-ready user 与 L4 system-side fallback，明确模型不恢复 L4 乘客接管义务。",
        "<b>Formalization：</b>从 time、awareness、control、evidence 四个不可替代条件建立 margin state。",
        "<b>Controlled testing：</b>先用 synthetic replay 隔离变量，再用 CARLA trace 替换手工输入。",
        "<b>Audit and revision：</b>检查单位、参数来源、图表一致性、实验 claim boundary 和可复现路径。",
        "<b>Communication：</b>将技术模型压缩为论文、图表、演讲和 oral-defense 问答。",
    ],
    "stack_title": "技术栈",
    "stack": "Python · pandas · NumPy · Matplotlib · CARLA 0.9.16 · YAML · LaTeX/IEEE · Git/GitHub · data logging and replay analysis",
    "page5_kicker": "04 · RETROSPECTIVE AND RESUME",
    "page5_title": "项目复盘与简历表达",
    "worked_title": "有效的设计选择",
    "worked": [
        "坚持使用一个连续模型：Section II 的接管条件在 RMMA 中变成 signed margins，减少概念重复。",
        "先定义实验能证明什么，再选择 simulator；因此 Synthetic 与 CARLA 分别承担不同验证任务。",
        "将异构单位限制在各自的 zero-threshold test 中，仅在分配层归一化，解决 margin 量纲不一致问题。",
        "将日志完整性作为独立 margin，使“无法证明接管有效”不会自动变成驾驶员责任。",
    ],
    "challenge_title": "主要困难与不足",
    "challenges": [
        "L_q、epsilon、E_min、s_j 和 W 目前是透明的 pilot settings，尚未由真实 fleet 或 human-subject 数据标定。",
        "CARLA V3 采用运动学回放，不包含闭环 ADS、车辆碰撞动力学和真实网络/RTOS 硬件时序。",
        "actor allocation 对 W 和归一化尺度敏感，因此现阶段更适合作为 diagnostic prior，而非精确责任比例。",
        "跨人因、控制、实时系统和法律责任的论证容易失焦，需要持续约束 strongest claim 为 engineering accountability design。",
    ],
    "future_title": "下一步",
    "future": [
        "使用真实驾驶员实验或 fleet logs 标定接管延迟分布、SAT checklist 和不确定性区间。",
        "加入 closed-loop ADS、HIL、CAN/Ethernet、RTOS jitter、clock drift 与 fail-safe logging 原型。",
        "对 W 和 s_j 开展 uncertainty propagation、ranking stability 和跨版本治理测试。",
        "面向 L4，将 RMMA 接入 ODD-exit、remote assistance、OTA/map governance 和 ASDE safety case。",
    ],
    "resume_title": "简历项目介绍（可直接使用）",
    "resume_heading": "Capability-Bounded Accountability for L3/L4 Autonomous Driving Handoffs",
    "resume_meta": "Northwestern University EE 464 CPS Course Project | Spring 2026",
    "resume_bullets": [
        "提出 RMMA 责任接管框架，将自动驾驶 handoff 分解为 timing、situational awareness、control feasibility 和 evidence completeness 四个 signed margins，并设计归一化 actor-channel allocation。",
        "使用 Python 构建包含 1,000 个事件、10 个 seeds 的 synthetic replay 与 5 类消融；受控实验的 false-valid rate 为 0.8 ± 0.9%，failed-channel recall 为 99.2 ± 0.9%。",
        "设计并集成 CARLA 0.9.16 V3 trace pipeline，覆盖 8 类场景、80 个 events 和 25,680 条时序记录，从 hazard/HMI/planner/log traces 重建 RMMA margins。",
        "完成 IEEE 风格论文、可复现实验仓库、数据可视化和 10 分钟英文技术答辩，连接 human factors、real-time CPS timing、MRM 和 post-incident audit。",
    ],
}


EN = {
    "cover_kicker": "NORTHWESTERN UNIVERSITY · EE 464 CPS COURSE PROJECT · SPRING 2026",
    "title": "Capability-Bounded Accountability for L3/L4 Automated-Driving Handoffs",
    "subtitle": "Project profile, implementation retrospective, and resume-ready ownership summary",
    "author": "Tianhang Zhu  |  tianhangzhu2027@u.northwestern.edu",
    "summary_title": "Project summary",
    "summary": (
        "A takeover request does not, by itself, make a human responsible for fallback. "
        "This project models handoff as a computable CPS responsibility-transfer process that requires sufficient time, "
        "successful situation-awareness transfer, feasible human control, and reconstructible evidence. "
        "RMMA then maps failed channels to system-side actors such as the ADS developer, HMI owner, fleet operator, "
        "OTA/map provider, and infrastructure or logging provider. The result is an engineering diagnostic prior for "
        "incident review and L4 internal accountability, not a legal verdict."
    ),
    "question_title": "Research question",
    "question": (
        "When is a human technically able to accept fallback responsibility, and when a transfer fails, "
        "which CPS channel and system-side actor controlled the failure?"
    ),
    "metrics": [
        ("4", "signed margins"),
        ("1,000", "synthetic events"),
        ("80", "CARLA V3 events"),
        ("25,680", "raw trace rows"),
    ],
    "page2_kicker": "01 · TECHNICAL APPROACH",
    "page2_title": "From a takeover request to an auditable transfer",
    "gate_intro": (
        "The framework separates two decisions. The capability gate first determines whether responsibility can move to a human. "
        "Only after a failed gate does the allocation layer distribute a technical prior across system-side actors. "
        "This avoids treating physical proximity to the steering wheel as proof of recovery capability."
    ),
    "margin_cards": [
        (
            "M_T · Time margin / s",
            "Available hazard horizon minus a high-quantile takeover delay and platform timing buffer. It asks whether useful intervention time remains.",
        ),
        (
            "M_S · Awareness margin / s",
            "Takeover-delay budget minus the HMI/DMS time required to confirm scene delivery. It asks whether understanding precedes authority.",
        ),
        (
            "M_C · Control margin / cost unit",
            "Risk-cost improvement of the best human-reachable action over the system MRM, after an uncertainty deadband. It asks whether intervention can help.",
        ),
        (
            "M_E · Evidence margin / unitless",
            "Minimum completeness of critical DSSAD, EDR, HMI, DMS, planner, and communication records minus its threshold. It asks whether the event is reconstructible.",
        ),
    ],
    "dimension_note_title": "Dimensional treatment",
    "dimension_note": (
        "The raw margins are never added. Transfer validity is a conjunction of four independent zero-threshold tests. "
        "Only the post-failure allocation layer divides each deficit by a predeclared reference scale s_j and applies the "
        "actor-channel matrix W."
    ),
    "page3_kicker": "02 · EXPERIMENTAL VALIDATION",
    "page3_title": "Two experiments answer two different questions",
    "synthetic_title": "Synthetic replay",
    "synthetic_text": (
        "A 1,000-event suite across 10 seeds covers valid handoffs, single-channel failures, and mixed failures under measurement noise. "
        "Ablations replace the tail-latency gate, average heterogeneous margins, remove evidence or timing-interface slack, "
        "and allow post-hoc actor weights."
    ),
    "synthetic_results": [
        "<b>0.8 ± 0.9%</b> false-valid rate in the controlled suite",
        "<b>99.2 ± 0.9%</b> failed-channel recall",
        "<b>98.6 ± 1.5%</b> top-actor accuracy",
        "Average fusion raises the false-valid rate to <b>83.1 ± 2.6%</b>, showing that independent safety requirements cannot compensate for one another",
    ],
    "carla_title": "CARLA V3 trace instantiation",
    "carla_text": (
        "CARLA 0.9.16 Town04 is used as a waypoint-based kinematic trace generator across eight scenario families and 10 seeds. "
        "The pipeline reconstructs margins from obstacle or ODD-exit horizons, HMI/DMS states, planner/MRM rollouts, "
        "and log continuity rather than assigning results from scenario labels."
    ),
    "carla_results": [
        "80 event rows and 25,680 raw time-series rows",
        "52 obstacle-horizon events and 28 ODD-exit events",
        "Valid traces keep all four margins nonnegative; invalid and mixed cases recover the injected failed channels",
        "Zero collision flags are deliberate: the experiment evaluates transfer before the point of no return, not impact dynamics",
    ],
    "claim_boundary": (
        "<b>Claim boundary:</b> the experiments support RMMA's functional logic, ablation behavior, and trace reconstructibility. "
        "They do not estimate real crash frequency, prove closed-loop ADS safety, or determine legal liability."
    ),
    "page4_kicker": "03 · WORK AND RESPONSIBILITY",
    "page4_title": "Implementation and personal ownership",
    "ownership": [
        (
            "Research framing",
            "Formulated L3/L4 handoff as capability-bounded responsibility transfer and connected TTT/SAT/CF to an evidence-aware audit layer.",
        ),
        (
            "Model design",
            "Defined four signed margins, a conjunctive validity gate, normalized failure vectors, and a predeclared actor-channel allocation matrix.",
        ),
        (
            "Synthetic validation",
            "Implemented the Python replay generator, noise model, mixed-failure cases, 10-seed statistics, ablations, and parameter sweeps.",
        ),
        (
            "CARLA collaboration and integration",
            "Specified V1-V3 experiment requirements, scenario families, logging fields, and acceptance boundaries; coordinated simulator implementation and owned V3 data audit, RMMA evaluation, visualization, and paper integration.",
        ),
        (
            "Paper and evidence chain",
            "Integrated human factors, CPS timing, MRM feasibility, fail-safe logging, standards, and responsibility design into one technical argument.",
        ),
        (
            "Engineering delivery",
            "Produced reproducible scripts, retained datasets, figures, an IEEE-format paper, project documentation, an English presentation, and defense materials.",
        ),
    ],
    "workflow_title": "Execution path",
    "workflow": [
        "<b>Problem framing:</b> separate the L3 fallback-ready user from L4 system-side fallback and avoid recreating a passenger duty in L4.",
        "<b>Formalization:</b> derive four non-substitutable capability and evidence margins.",
        "<b>Controlled testing:</b> isolate logic with synthetic replay, then replace hand-filled values with CARLA-derived traces.",
        "<b>Audit and revision:</b> check units, parameter provenance, figure-table consistency, claim boundaries, and reproducibility.",
        "<b>Communication:</b> translate the model into a paper, visual system, presentation, and oral-defense answers.",
    ],
    "stack_title": "Technical stack",
    "stack": "Python · pandas · NumPy · Matplotlib · CARLA 0.9.16 · YAML · LaTeX/IEEE · Git/GitHub · data logging and replay analysis",
    "page5_kicker": "04 · RETROSPECTIVE AND RESUME",
    "page5_title": "What worked, what remains, and how to present it",
    "worked_title": "Effective design choices",
    "worked": [
        "Used one continuous model: the Section II handoff predicates become signed margins in RMMA rather than a second independent framework.",
        "Defined each experiment's claim before choosing the simulator, giving synthetic replay and CARLA distinct validation roles.",
        "Kept heterogeneous units inside independent zero-threshold tests and normalized only for post-failure allocation.",
        "Made evidence completeness a separate margin so missing records do not silently become presumed driver fault.",
    ],
    "challenge_title": "Main limitations",
    "challenges": [
        "L_q, epsilon, E_min, s_j, and W remain transparent pilot settings rather than parameters calibrated from fleet or human-subject data.",
        "CARLA V3 is kinematic replay without closed-loop ADS, collision dynamics, or measured network/RTOS hardware timing.",
        "Actor allocation is sensitive to W and normalization scales, so current percentages are diagnostic priors rather than precise liability shares.",
        "The cross-disciplinary scope can drift; the strongest defensible claim remains engineering accountability design.",
    ],
    "future_title": "Next steps",
    "future": [
        "Calibrate takeover tails, SAT criteria, and uncertainty intervals with driver studies and fleet logs.",
        "Add closed-loop ADS, hardware-in-the-loop, CAN/Ethernet delay, RTOS jitter, clock drift, and a fail-safe logging prototype.",
        "Evaluate uncertainty propagation, ranking stability, and version governance for W and s_j.",
        "Integrate RMMA with L4 ODD-exit handling, remote assistance, OTA/map governance, and ASDE safety cases.",
    ],
    "resume_title": "Resume-ready project entry",
    "resume_heading": "Capability-Bounded Accountability for L3/L4 Automated-Driving Handoffs",
    "resume_meta": "Northwestern University EE 464 CPS Course Project | Spring 2026",
    "resume_bullets": [
        "Proposed RMMA, a responsibility-transfer framework that models automated-driving handoffs using timing, situation awareness, control feasibility, and evidence-completeness margins with normalized actor-channel allocation.",
        "Built a Python 1,000-event, 10-seed synthetic replay and five ablations, achieving a 0.8 ± 0.9% false-valid rate and 99.2 ± 0.9% failed-channel recall in controlled test cells.",
        "Designed and integrated a CARLA 0.9.16 V3 trace pipeline spanning eight scenario families, 80 events, and 25,680 time-series rows to reconstruct RMMA margins from hazard, HMI, planner, and logging traces.",
        "Delivered an IEEE-format paper, reproducible experiment repository, technical visualizations, and a 10-minute English defense connecting human factors, real-time CPS timing, MRM, and post-incident audit.",
    ],
}


def build_pdf(lang: str, content: dict, filename: str):
    styles, body_font, bold_font = make_styles(lang)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUT_DIR / filename
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=1.65 * cm,
        rightMargin=1.65 * cm,
        topMargin=1.55 * cm,
        bottomMargin=1.55 * cm,
        title=content["title"],
        author="Tianhang Zhu",
        subject="CPS project profile and retrospective",
    )
    story = []

    # Page 1: project profile
    story.extend(
        [
            Spacer(1, 0.25 * cm),
            Paragraph(content["cover_kicker"], styles["kicker"]),
            Paragraph(content["title"], styles["title"]),
            Paragraph(content["subtitle"], styles["subtitle"]),
            AccentRule(17.7 * cm, TEAL, 4),
            Spacer(1, 0.35 * cm),
            Paragraph(content["author"], styles["small"]),
            Spacer(1, 0.45 * cm),
            metrics_table(content["metrics"], styles),
            Spacer(1, 0.55 * cm),
            Paragraph(content["summary_title"], styles["subsection"]),
            Paragraph(content["summary"], styles["body"]),
        ]
    )
    question_box = Table(
        [
            [Paragraph(content["question_title"], styles["card_title"])],
            [Paragraph(content["question"], styles["card_body"])],
        ],
        colWidths=[17.7 * cm],
    )
    question_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALE_TEAL),
                ("BOX", (0, 0), (-1, -1), 0.9, TEAL),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.extend(
        [
            Spacer(1, 0.18 * cm),
            question_box,
            Spacer(1, 0.5 * cm),
            image_scaled(FIG_MODEL, 17.2 * cm, 7.2 * cm),
            Paragraph(
                "RMMA model overview and validation loop."
                if lang == "en"
                else "RMMA 模型结构与验证闭环。",
                styles["small"],
            ),
        ]
    )

    # Page 2: technical design
    story.append(PageBreak())
    story.extend(page_title(content["page2_kicker"], content["page2_title"], styles))
    story.append(Paragraph(content["gate_intro"], styles["body"]))
    story.append(Spacer(1, 0.15 * cm))
    story.append(two_column_cards(content["margin_cards"], styles))
    story.append(Spacer(1, 0.35 * cm))
    formula_font = body_font
    formula_data = [
        [
            Paragraph("<b>M_T</b>", styles["card_title"]),
            Paragraph("Δt - (L_q + δ_M)", styles["card_body"]),
            Paragraph("time / s" if lang == "en" else "时间 / s", styles["small"]),
        ],
        [
            Paragraph("<b>M_S</b>", styles["card_title"]),
            Paragraph("L_q - d_SAT", styles["card_body"]),
            Paragraph("time / s" if lang == "en" else "时间 / s", styles["small"]),
        ],
        [
            Paragraph("<b>M_C</b>", styles["card_title"]),
            Paragraph("J(u_M) - min J(u) - ε", styles["card_body"]),
            Paragraph(
                "risk-cost unit" if lang == "en" else "风险成本单位",
                styles["small"],
            ),
        ],
        [
            Paragraph("<b>M_E</b>", styles["card_title"]),
            Paragraph("E - E_min", styles["card_body"]),
            Paragraph("unitless" if lang == "en" else "无量纲", styles["small"]),
        ],
    ]
    formula_table = Table(
        formula_data,
        colWidths=[2.0 * cm, 9.2 * cm, 6.5 * cm],
        hAlign="LEFT",
    )
    formula_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALE_BLUE),
                ("BOX", (0, 0), (-1, -1), 0.7, MID),
                ("INNERGRID", (0, 0), (-1, -1), 0.4, MID),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    story.extend(
        [
            Paragraph(
                "Margin definitions" if lang == "en" else "Margin 定义",
                styles["subsection"],
            ),
            formula_table,
            Spacer(1, 0.28 * cm),
        ]
    )
    dim_box = Table(
        [
            [Paragraph(content["dimension_note_title"], styles["card_title"])],
            [Paragraph(content["dimension_note"], styles["card_body"])],
        ],
        colWidths=[17.7 * cm],
    )
    dim_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALE_TEAL),
                ("BOX", (0, 0), (-1, -1), 0.9, TEAL),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.extend(
        [
            dim_box,
            Spacer(1, 0.35 * cm),
            Paragraph(
                "<b>Validity:</b> V(t0) = 1 only when M_T, M_S, M_C, and M_E are all nonnegative."
                if lang == "en"
                else "<b>有效性：</b>仅当 M_T、M_S、M_C 和 M_E 全部非负时，V(t0) = 1。",
                styles["body"],
            ),
            Paragraph(
                "<b>Allocation:</b> when V(t0) = 0, normalized deficits are mapped through a predeclared actor-channel matrix W."
                if lang == "en"
                else "<b>分配：</b>当 V(t0) = 0 时，将归一化后的失败 deficit 通过预声明 actor-channel matrix W 映射到系统侧主体。",
                styles["body"],
            ),
        ]
    )

    # Page 3: validation
    story.append(PageBreak())
    story.extend(page_title(content["page3_kicker"], content["page3_title"], styles))
    validation_img = image_scaled(FIG_VALIDATION, 13.1 * cm, 7.0 * cm)
    validation_img.hAlign = "CENTER"
    story.extend([validation_img, Spacer(1, 0.15 * cm)])

    experiment_table = Table(
        [
            [
                Paragraph(content["synthetic_title"], styles["card_title"]),
                Paragraph(content["carla_title"], styles["card_title"]),
            ],
            [
                Paragraph(content["synthetic_text"], styles["card_body"]),
                Paragraph(content["carla_text"], styles["card_body"]),
            ],
            [
                [bullet(item, styles) for item in content["synthetic_results"]],
                [bullet(item, styles) for item in content["carla_results"]],
            ],
        ],
        colWidths=[8.7 * cm, 8.7 * cm],
        hAlign="LEFT",
    )
    experiment_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), PALE_BLUE),
                ("BACKGROUND", (1, 0), (1, -1), PALE_TEAL),
                ("BOX", (0, 0), (-1, -1), 0.8, MID),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, WHITE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    story.extend(
        [
            experiment_table,
            Spacer(1, 0.25 * cm),
        ]
    )
    claim_box = Table(
        [[Paragraph(content["claim_boundary"], styles["card_body"])]],
        colWidths=[17.4 * cm],
    )
    claim_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F9ECEE")),
                ("BOX", (0, 0), (-1, -1), 0.8, CRIMSON),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.append(claim_box)

    # Page 4: work and ownership
    story.append(PageBreak())
    story.extend(page_title(content["page4_kicker"], content["page4_title"], styles))
    story.append(two_column_cards(content["ownership"], styles))
    story.extend(
        [
            Spacer(1, 0.35 * cm),
            Paragraph(content["workflow_title"], styles["subsection"]),
        ]
    )
    for item in content["workflow"]:
        story.append(bullet(item, styles))
    stack_box = Table(
        [
            [Paragraph(content["stack_title"], styles["card_title"])],
            [Paragraph(content["stack"], styles["card_body"])],
        ],
        colWidths=[17.7 * cm],
    )
    stack_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALE_TEAL),
                ("BOX", (0, 0), (-1, -1), 0.8, TEAL),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.extend(
        [
            Spacer(1, 0.25 * cm),
            stack_box,
            Spacer(1, 0.35 * cm),
            Table(
                [
                    [
                        image_scaled(FIG_CARLA_VALID, 8.25 * cm, 4.7 * cm),
                        image_scaled(FIG_CARLA_LATE, 8.25 * cm, 4.7 * cm),
                    ],
                    [
                        Paragraph(
                            "Valid handoff" if lang == "en" else "有效接管",
                            styles["small"],
                        ),
                        Paragraph(
                            "Obstacle-driven late trigger"
                            if lang == "en"
                            else "障碍物驱动的 late trigger",
                            styles["small"],
                        ),
                    ],
                ],
                colWidths=[8.55 * cm, 8.55 * cm],
                hAlign="LEFT",
                style=TableStyle(
                    [
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
                        ("LEFTPADDING", (0, 0), (-1, -1), 2),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
                        ("TOPPADDING", (0, 0), (-1, -1), 2),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                    ]
                ),
            ),
            Paragraph(
                "CARLA V3 trace scenes: valid handoff and obstacle-driven late trigger."
                if lang == "en"
                else "CARLA V3 trace 场景：有效接管与障碍物驱动的 late trigger。",
                styles["small"],
            ),
        ]
    )

    # Page 5: retrospective and resume
    story.append(PageBreak())
    story.extend(page_title(content["page5_kicker"], content["page5_title"], styles))
    retrospective = Table(
        [
            [
                Paragraph(content["worked_title"], styles["card_title"]),
                Paragraph(content["challenge_title"], styles["card_title"]),
            ],
            [
                [bullet(item, styles) for item in content["worked"]],
                [bullet(item, styles) for item in content["challenges"]],
            ],
        ],
        colWidths=[8.7 * cm, 8.7 * cm],
    )
    retrospective.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), PALE_TEAL),
                ("BACKGROUND", (1, 0), (1, -1), colors.HexColor("#F9ECEE")),
                ("BOX", (0, 0), (-1, -1), 0.8, MID),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, WHITE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.extend(
        [
            retrospective,
            Spacer(1, 0.25 * cm),
            Paragraph(content["future_title"], styles["subsection"]),
        ]
    )
    for item in content["future"]:
        story.append(bullet(item, styles))

    resume_content = [
        Paragraph(content["resume_title"], styles["card_title"]),
        Spacer(1, 0.08 * cm),
        Paragraph(f"<b>{content['resume_heading']}</b>", styles["body"]),
        Paragraph(content["resume_meta"], styles["small"]),
        Spacer(1, 0.12 * cm),
    ]
    for item in content["resume_bullets"]:
        resume_content.append(
            Paragraph(f"<font color='#0A817A'>■</font>&nbsp;&nbsp;{item}", styles["resume"])
        )
    resume_box = Table([[resume_content]], colWidths=[17.3 * cm])
    resume_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALE_BLUE),
                ("BOX", (0, 0), (-1, -1), 1.0, NAVY),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )
    story.extend([Spacer(1, 0.28 * cm), resume_box])

    doc.build(story, onFirstPage=lambda c, d: footer(c, d, lang), onLaterPages=lambda c, d: footer(c, d, lang))
    return output_path


def main() -> None:
    register_fonts()
    zh_path = build_pdf("zh", ZH, "CPS_Project_Profile_ZH.pdf")
    en_path = build_pdf("en", EN, "CPS_Project_Profile_EN.pdf")
    print(zh_path)
    print(en_path)


if __name__ == "__main__":
    main()
