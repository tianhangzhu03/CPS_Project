from __future__ import annotations

import html
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


PACKAGE_ROOT = Path(__file__).resolve().parents[1]
SOURCE_MD = PACKAGE_ROOT / "CARLA_EXP_V1_REPORT.md"
OUTPUT_PDF = PACKAGE_ROOT / "CARLA_EXP_V1_REPORT.pdf"


def split_markdown_table_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [cell.strip() for cell in line.split("|")]


def is_alignment_row(line: str) -> bool:
    cells = split_markdown_table_row(line)
    return bool(cells) and all(set(cell.replace(" ", "")) <= {":", "-"} for cell in cells)


def clean_inline(text: str) -> str:
    text = html.escape(text)
    return text.replace("`", "")


def add_table(story: list, lines: list[str], table_style: ParagraphStyle, header_style: ParagraphStyle, doc_width: float) -> None:
    rows = [split_markdown_table_row(line) for line in lines if not is_alignment_row(line)]
    if not rows:
        return
    max_cols = max(len(row) for row in rows)
    normalized = [row + [""] * (max_cols - len(row)) for row in rows]
    data = []
    for row_idx, row in enumerate(normalized):
        style = header_style if row_idx == 0 else table_style
        data.append([Paragraph(clean_inline(cell), style) for cell in row])

    col_width = doc_width / max_cols
    table = Table(data, colWidths=[col_width] * max_cols, repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF7")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#111827")),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 3),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    story.append(table)
    story.append(Spacer(1, 0.12 * inch))


def build_pdf() -> None:
    text = SOURCE_MD.read_text(encoding="utf-8")

    styles = getSampleStyleSheet()
    body = ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=12,
        alignment=TA_LEFT,
        spaceAfter=5,
    )
    h1 = ParagraphStyle("H1", parent=body, fontName="Helvetica-Bold", fontSize=18, leading=22, spaceAfter=12)
    h2 = ParagraphStyle("H2", parent=body, fontName="Helvetica-Bold", fontSize=13, leading=16, spaceBefore=10, spaceAfter=7)
    h3 = ParagraphStyle("H3", parent=body, fontName="Helvetica-Bold", fontSize=11, leading=14, spaceBefore=8, spaceAfter=5)
    quote = ParagraphStyle("Quote", parent=body, leftIndent=18, textColor=colors.HexColor("#334155"), italic=True)
    table_cell = ParagraphStyle("TableCell", parent=body, fontSize=6.4, leading=7.6)
    table_header = ParagraphStyle("TableHeader", parent=table_cell, fontName="Helvetica-Bold")
    code = ParagraphStyle(
        "Code",
        fontName="Courier",
        fontSize=7,
        leading=9,
        leftIndent=8,
        rightIndent=8,
        backColor=colors.HexColor("#F8FAFC"),
        borderColor=colors.HexColor("#CBD5E1"),
        borderWidth=0.25,
        borderPadding=5,
    )

    doc = SimpleDocTemplate(
        str(OUTPUT_PDF),
        pagesize=landscape(A4),
        leftMargin=0.35 * inch,
        rightMargin=0.35 * inch,
        topMargin=0.35 * inch,
        bottomMargin=0.35 * inch,
        title="CARLA RMMA Experiment V1 Report",
        author="CPS Project",
    )

    story: list = []
    lines = text.splitlines()
    i = 0
    in_code = False
    code_lines: list[str] = []

    while i < len(lines):
        line = lines[i]

        if line.startswith("```"):
            if in_code:
                story.append(Preformatted("\n".join(code_lines), code))
                story.append(Spacer(1, 0.1 * inch))
                code_lines = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        if line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].startswith("|"):
                table_lines.append(lines[i])
                i += 1
            add_table(story, table_lines, table_cell, table_header, doc.width)
            continue

        stripped = line.strip()
        if not stripped:
            story.append(Spacer(1, 0.06 * inch))
        elif stripped.startswith("# "):
            story.append(Paragraph(clean_inline(stripped[2:]), h1))
        elif stripped.startswith("## "):
            if stripped.startswith("## 10."):
                story.append(PageBreak())
            story.append(Paragraph(clean_inline(stripped[3:]), h2))
        elif stripped.startswith("### "):
            story.append(Paragraph(clean_inline(stripped[4:]), h3))
        elif stripped.startswith("> "):
            story.append(Paragraph(clean_inline(stripped[2:]), quote))
        else:
            story.append(Paragraph(clean_inline(stripped), body))
        i += 1

    doc.build(story)
    print(f"Wrote {OUTPUT_PDF}")


if __name__ == "__main__":
    build_pdf()

