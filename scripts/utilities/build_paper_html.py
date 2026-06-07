"""Build a single-page HTML preview of the paper draft.

Reads every Markdown file under ``documents/paper/sections/`` (sorted by filename so that
``00_meta.md`` -> ``99_references.md`` order is preserved), renders each with
Python-Markdown (extensions: tables, fenced_code, toc, attr_list), and concatenates
them into one HTML page with:

* a sticky left-hand Table of Contents that links to each ``§X.Y`` heading;
* a top-of-page paper-status banner that aggregates per-section ``status:`` lines
  declared in the leading HTML comment of each Markdown file;
* light-typography CSS tuned for reading long-form academic drafts;
* automatic highlighting of ``[R##]`` citation tokens and ``§X.Y`` cross-refs;
* per-section status pill (DRAFT / SKELETON / PLACEHOLDER) computed from the leading
  comment header.

Output: ``documents/paper/paper_preview.html`` (relative to the project root).

Usage (from project root):

    python scripts/utilities/build_paper_html.py

Open the resulting file in any browser; refresh after each Markdown edit.
"""
from __future__ import annotations

import html as _html
import re
from datetime import datetime
from pathlib import Path

import markdown

PROJECT_ROOT = Path(__file__).resolve().parents[2]
PAPER_DIR = PROJECT_ROOT / "documents" / "paper" / "sections"
OUT_PATH = PROJECT_ROOT / "documents" / "paper" / "paper_preview.html"

# Files matching this glob, sorted by name, define section order.
SECTION_GLOB = "[0-9][0-9]_*.md"

STATUS_PILL_STYLES = {
    "DRAFT": ("#16a34a", "#dcfce7"),
    "MIXED": ("#0891b2", "#cffafe"),
    "SKELETON": ("#d97706", "#fef3c7"),
    "PLACEHOLDER": ("#6b7280", "#f3f4f6"),
}

# Regex helpers ---------------------------------------------------------------

# Match the leading ``<!-- ... -->`` HTML comment at the top of each section file.
_LEADING_COMMENT_RE = re.compile(r"\A\s*<!--(.*?)-->\s*", re.DOTALL)
# ``status:`` or ``status\n  foo: STATE`` entries inside the leading comment.
_STATUS_LINE_RE = re.compile(r"status\s*:?\s*(.*)", re.IGNORECASE)
# In-text citation tokens: [R52], [R10]–[R12] are common forms.
_CITATION_RE = re.compile(r"\[(R\d{2}(?:supp)?)\]")
# Section cross-references: §V.A, §II.B.
_SECTION_REF_RE = re.compile(r"§\s*([IVX]+(?:\.[A-Z])?)")


def parse_section_metadata(text: str) -> dict[str, str]:
    """Extract simple ``key: value`` pairs from the leading HTML comment."""
    m = _LEADING_COMMENT_RE.match(text)
    if not m:
        return {}
    body = m.group(1)
    meta: dict[str, str] = {}
    for raw_line in body.splitlines():
        line = raw_line.strip().lstrip("-").strip()
        if not line or ":" not in line:
            continue
        key, _, value = line.partition(":")
        key = key.strip().lower()
        value = value.strip()
        if value and key not in meta:
            meta[key] = value
    return meta


def strip_leading_comment(text: str) -> str:
    return _LEADING_COMMENT_RE.sub("", text, count=1)


_MATH_DISPLAY_RE = re.compile(r"\$\$(.+?)\$\$", re.DOTALL)
_MATH_INLINE_RE = re.compile(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", re.DOTALL)


def protect_math(text: str) -> tuple[str, list[str]]:
    """Stash ``$...$`` / ``$$...$$`` blocks so Markdown emphasis rules cannot break LaTeX."""
    stash: list[str] = []

    def _stash(match: re.Match[str]) -> str:
        stash.append(match.group(0))
        return f"MATHBLOCK{len(stash) - 1}ENDMATH"

    text = _MATH_DISPLAY_RE.sub(_stash, text)
    text = _MATH_INLINE_RE.sub(_stash, text)
    return text, stash


def restore_math(html_text: str, stash: list[str]) -> str:
    for index, block in enumerate(stash):
        html_text = html_text.replace(f"MATHBLOCK{index}ENDMATH", block)
    return html_text


def infer_status(meta: dict[str, str], body: str) -> str:
    """Return the dominant status pill label for a section."""
    raw = meta.get("status", "").upper()
    if not raw:
        # Heuristic fallback: scan the section body for ``Status: SKELETON`` lines.
        match = re.search(r"\*\*Status:\s*([A-Z]+)", body)
        raw = match.group(1).upper() if match else "PLACEHOLDER"

    for label in STATUS_PILL_STYLES:
        if label in raw:
            return label
    return "PLACEHOLDER"


def render_status_pill(label: str) -> str:
    fg, bg = STATUS_PILL_STYLES.get(label, STATUS_PILL_STYLES["PLACEHOLDER"])
    return (
        f'<span class="status-pill" '
        f'style="background:{bg};color:{fg};border-color:{fg};">{label}</span>'
    )


def annotate_citations(html_text: str) -> str:
    """Wrap ``[R##]`` and ``§X.Y`` references in styled spans for emphasis."""
    html_text = _CITATION_RE.sub(
        lambda m: f'<span class="ref-token">[{m.group(1)}]</span>',
        html_text,
    )
    html_text = _SECTION_REF_RE.sub(
        lambda m: f'<span class="sec-ref">§{m.group(1)}</span>',
        html_text,
    )
    return html_text


def collect_sections() -> list[dict]:
    sections: list[dict] = []
    md_files = sorted(PAPER_DIR.glob(SECTION_GLOB))
    if not md_files:
        raise SystemExit(f"No markdown sections found under {PAPER_DIR}")

    for md_file in md_files:
        raw = md_file.read_text(encoding="utf-8")
        meta = parse_section_metadata(raw)
        body = strip_leading_comment(raw)
        status = infer_status(meta, body)
        body_protected, math_stash = protect_math(body)

        md_engine = markdown.Markdown(
            extensions=["extra", "tables", "fenced_code", "toc", "attr_list", "sane_lists"],
            extension_configs={"toc": {"toc_depth": "2-3", "anchorlink": False}},
        )
        rendered = md_engine.convert(body_protected)
        rendered = restore_math(rendered, math_stash)
        rendered = annotate_citations(rendered)

        sections.append(
            {
                "filename": md_file.name,
                "anchor": md_file.stem,
                "title": meta.get("section", md_file.stem.replace("_", " ")),
                "status": status,
                "meta": meta,
                "html": rendered,
                "toc": md_engine.toc_tokens,  # type: ignore[attr-defined]
            }
        )
    return sections


def build_sidebar(sections: list[dict]) -> str:
    """Emit a nested TOC linking to anchors in each section."""
    items: list[str] = []
    for sec in sections:
        items.append(
            f'<li><a class="toc-section" href="#{sec["anchor"]}">'
            f'<span class="toc-section-title">{_html.escape(sec["title"])}</span>'
            f'{render_status_pill(sec["status"])}</a>'
        )
        if sec["toc"]:
            items.append("<ul>")
            for h in sec["toc"]:
                items.append(
                    f'<li><a href="#{h["id"]}">{_html.escape(h["name"])}</a></li>'
                )
                if h.get("children"):
                    items.append("<ul>")
                    for ch in h["children"]:
                        items.append(
                            f'<li><a href="#{ch["id"]}">{_html.escape(ch["name"])}</a></li>'
                        )
                    items.append("</ul>")
            items.append("</ul>")
        items.append("</li>")
    return "<ul class=\"toc-root\">" + "\n".join(items) + "</ul>"


def build_status_banner(sections: list[dict]) -> str:
    counts = {label: 0 for label in STATUS_PILL_STYLES}
    for sec in sections:
        counts[sec["status"]] = counts.get(sec["status"], 0) + 1
    pills = " ".join(
        f'{render_status_pill(label)} <span class="pill-count">×{counts.get(label, 0)}</span>'
        for label in ("DRAFT", "MIXED", "SKELETON", "PLACEHOLDER")
    )
    return f'<div class="banner-status">{pills}</div>'


def build_html(sections: list[dict]) -> str:
    body_parts: list[str] = []
    for sec in sections:
        body_parts.append(
            f'<section id="{sec["anchor"]}" class="paper-section">'
            f'  <header class="section-header">'
            f'    <h1 class="section-file">{sec["filename"]}</h1>'
            f'    {render_status_pill(sec["status"])}'
            f'  </header>'
            f'  <div class="section-body">{sec["html"]}</div>'
            f'</section>'
        )

    sidebar = build_sidebar(sections)
    status_banner = build_status_banner(sections)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return f"""<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\"/>
  <title>Paper Preview — Capability-Bounded Accountability</title>
  <meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"/>
  <style>
    :root {{
      --fg: #1f2937;
      --fg-muted: #4b5563;
      --bg: #fafaf9;
      --panel: #ffffff;
      --accent: #1e3a8a;
      --accent-soft: #dbeafe;
      --border: #e5e7eb;
      --ref-bg: #ecfdf5;
      --ref-fg: #065f46;
      --sec-bg: #fef3c7;
      --sec-fg: #92400e;
      --maxw: 880px;
    }}
    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0; padding: 0;
      background: var(--bg);
      color: var(--fg);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue",
                   "Source Sans 3", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei",
                   Arial, sans-serif;
      line-height: 1.62;
      font-size: 16px;
    }}
    a {{ color: var(--accent); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    code, pre, tt {{
      font-family: "JetBrains Mono", "SF Mono", Menlo, Consolas, monospace;
      font-size: 0.92em;
    }}
    pre {{ background: #f3f4f6; padding: 0.8em 1em; border-radius: 6px; overflow-x: auto; }}
    blockquote {{
      border-left: 3px solid var(--accent-soft);
      padding: 0.25em 1em;
      margin: 1em 0;
      color: var(--fg-muted);
      background: #f8fafc;
    }}
    table {{
      border-collapse: collapse;
      margin: 1em 0;
      width: 100%;
      font-size: 0.94em;
    }}
    th, td {{
      border: 1px solid var(--border);
      padding: 6px 10px;
      text-align: left;
      vertical-align: top;
    }}
    th {{ background: var(--accent-soft); color: var(--accent); font-weight: 600; }}

    .layout {{
      display: grid;
      grid-template-columns: 280px 1fr;
      min-height: 100vh;
    }}
    aside.toc {{
      position: sticky; top: 0; align-self: start;
      max-height: 100vh; overflow-y: auto;
      background: var(--panel);
      border-right: 1px solid var(--border);
      padding: 18px 14px 60px;
      font-size: 0.91em;
    }}
    aside.toc h2 {{
      margin: 4px 0 12px;
      font-size: 0.78em;
      letter-spacing: 0.08em;
      color: var(--fg-muted);
      text-transform: uppercase;
    }}
    aside.toc ul {{ list-style: none; padding-left: 14px; margin: 0; }}
    aside.toc ul.toc-root {{ padding-left: 0; }}
    aside.toc li {{ margin: 3px 0; }}
    aside.toc a {{ color: var(--fg); }}
    aside.toc a:hover {{ color: var(--accent); }}
    .toc-section {{
      display: flex; justify-content: space-between; align-items: center;
      gap: 8px; padding: 4px 0; font-weight: 600;
      border-bottom: 1px dashed transparent;
    }}
    .toc-section:hover {{ border-bottom-color: var(--accent-soft); }}
    .toc-section-title {{ font-size: 0.95em; }}

    main {{
      padding: 28px clamp(28px, 5vw, 80px) 80px;
      max-width: 100%;
    }}
    .paper-header {{
      max-width: var(--maxw);
      margin: 0 auto 28px;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border);
    }}
    .paper-header h1 {{
      margin: 0 0 6px; font-size: 1.32em; color: var(--accent);
    }}
    .paper-header .subline {{
      color: var(--fg-muted); font-size: 0.88em;
    }}
    .banner-status {{
      margin-top: 10px; display: flex; gap: 16px; flex-wrap: wrap;
      align-items: center;
    }}
    .pill-count {{ font-size: 0.85em; color: var(--fg-muted); }}

    .paper-section {{
      max-width: var(--maxw);
      margin: 0 auto 48px;
      padding: 22px 26px;
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 10px;
      box-shadow: 0 1px 2px rgba(0,0,0,0.03);
    }}
    .section-header {{
      display: flex; justify-content: space-between; align-items: center;
      gap: 10px; padding-bottom: 10px;
      border-bottom: 1px solid var(--border);
      margin-bottom: 14px;
    }}
    .section-file {{
      margin: 0;
      font-size: 0.82em;
      font-family: "JetBrains Mono", "SF Mono", Menlo, monospace;
      color: var(--fg-muted);
      font-weight: 500;
    }}

    .section-body h2 {{
      color: var(--accent);
      margin: 0.2em 0 0.6em;
      font-size: 1.32em;
      border-bottom: 2px solid var(--accent-soft);
      padding-bottom: 4px;
    }}
    .section-body h3 {{
      margin-top: 1.6em;
      font-size: 1.10em;
      color: #0f172a;
    }}
    .section-body h4 {{ font-size: 1.0em; color: #1f2937; }}
    .section-body p {{ margin: 0.7em 0; text-align: justify; }}
    .section-body li {{ margin: 0.25em 0; }}

    .status-pill {{
      display: inline-block;
      padding: 1px 7px;
      border-radius: 999px;
      font-size: 0.74em;
      font-weight: 700;
      letter-spacing: 0.04em;
      border: 1px solid;
      vertical-align: middle;
    }}
    .ref-token {{
      background: var(--ref-bg);
      color: var(--ref-fg);
      padding: 0 4px;
      border-radius: 4px;
      font-size: 0.86em;
      font-weight: 600;
    }}
    .sec-ref {{
      background: var(--sec-bg);
      color: var(--sec-fg);
      padding: 0 3px;
      border-radius: 3px;
      font-size: 0.92em;
      font-weight: 600;
    }}

    @media (max-width: 900px) {{
      .layout {{ grid-template-columns: 1fr; }}
      aside.toc {{ position: static; max-height: none; border-right: 0; border-bottom: 1px solid var(--border); }}
    }}
  </style>
</head>
<body>
  <div class=\"layout\">
    <aside class=\"toc\">
      <h2>Table of contents</h2>
      {sidebar}
    </aside>
    <main>
      <header class=\"paper-header\">
        <h1>Capability-Bounded Accountability — Paper Preview</h1>
        <div class=\"subline\">
          Build time: {timestamp} &nbsp;·&nbsp; Source: <code>documents/paper/sections/*.md</code>
        </div>
        {status_banner}
      </header>
      {''.join(body_parts)}
    </main>
  </div>
</body>
</html>"""


def main() -> None:
    sections = collect_sections()
    html_doc = build_html(sections)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(html_doc, encoding="utf-8")
    print(f"Wrote {OUT_PATH.relative_to(PROJECT_ROOT)} ({OUT_PATH.stat().st_size:,} bytes)")
    print("Sections rendered:")
    for sec in sections:
        print(f"  - {sec['filename']:<32} [{sec['status']}]")


if __name__ == "__main__":
    main()
