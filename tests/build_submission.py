"""Builds submission/01_Report.pdf, 03_AI_Evidence.pdf and 05_presentation.pptx
from the Markdown and CSV working sources, so the PDFs say the same thing.

Usage: .venv/Scripts/python tests/build_submission.py
Needs: markdown, python-pptx (dev only) and Google Chrome for HTML -> PDF.
Mermaid diagrams are rendered in the PDF with mermaid@10.9.1 from jsDelivr.
"""

import csv
import html
import json
import pathlib
import re
import subprocess

import markdown
from pptx import Presentation
from pptx.util import Inches, Pt

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS, SUB, AI = ROOT / "docs", ROOT / "submission", ROOT / "ai"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
INFO = json.loads((ROOT / "submission.json").read_text("utf-8"))

CSS = """
@page { size: A4; margin: 14mm 12mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 9.4pt; line-height: 1.38; color: #111; }
h1 { font-size: 17pt; border-bottom: 2px solid #333; padding-bottom: 3px; page-break-before: always; }
h1.first { page-break-before: avoid; }
h2 { font-size: 12.5pt; margin-top: 14px; border-bottom: 1px solid #aaa; page-break-after: avoid; }
h3 { font-size: 10.5pt; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px; font-size: 7.8pt; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #999; padding: 2px 4px; vertical-align: top; text-align: left; overflow-wrap: anywhere; }
th { background: #e8e8e8; }
code { font-family: Consolas, monospace; font-size: 8pt; background: #f2f2f2; padding: 0 2px; overflow-wrap: anywhere; }
pre { background: #f4f4f4; border: 1px solid #ccc; padding: 6px; font-size: 7.6pt; white-space: pre-wrap; }
pre code { background: none; }
blockquote { border-left: 3px solid #999; margin: 6px 0; padding: 2px 8px; color: #222; }
img { max-width: 100%; border: 1px solid #bbb; margin: 4px 0; page-break-inside: avoid; }
.shots img { width: 32%; vertical-align: top; }
.mermaid { page-break-inside: avoid; margin: 8px 0; }
.cover td { font-size: 10pt; }
"""


def md(text):
    return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])


def csv_table(path):
    rows = list(csv.reader(path.open(encoding="utf-8")))
    head = "".join(f"<th>{html.escape(c)}</th>" for c in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>"
                   for r in rows[1:])
    return f"<table><tr>{head}</tr>{body}</table>"


def mermaid_block(path):
    return f'<h3>{path.name}</h3><pre class="mermaid">{html.escape(path.read_text("utf-8"))}</pre>'


def page(title, body):
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title>"
            f"<style>{CSS}</style></head><body>{body}"
            "<script src='https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js'></script>"
            "<script>mermaid.initialize({startOnLoad:true, theme:'neutral'});</script>"
            "</body></html>")


def to_pdf(html_path, pdf_path):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", "--virtual-time-budget=8000",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()], check=True,
                   capture_output=True)


def cover():
    rows = [("Student", INFO["full_name"]), ("Student ID", INFO["student_id"]),
            ("Group", INFO["group"]), ("Course", "Software Engineering, TSIS #01"),
            ("Website", INFO["site_url"]), ("Repository", INFO["repo_url"]),
            ("Release", f'tag {INFO["release_tag"]}'),
            ("Vibe-coding platform", INFO["vibe_platform"]),
            ("Languages", ", ".join(INFO["languages"])), ("Authentication", "none")]
    t = "".join(f"<tr><th>{a}</th><td>{html.escape(str(b))}</td></tr>" for a, b in rows)
    return (f"<h1 class='first'>TSIS #01: Vibe-coded personal website</h1>"
            f"<table class='cover'>{t}</table>")


def report():
    parts = [cover()]
    order = ["01_requirements.md", "02_content_privacy.md", "03_design.md", "04_testing.md",
             "05_ai_review.md", "06_deployment.md", "07_reflection.md", "08_checkpoints.md"]
    for name in order:
        text = (DOCS / name).read_text("utf-8")
        parts.append(md(text))
        if name == "01_requirements.md":
            parts.append("<h2>requirements.csv</h2>" + csv_table(DOCS / "requirements.csv"))
        if name == "03_design.md":
            parts.append("<h2>Diagram sources (rendered)</h2>")
            for p in sorted((DOCS / "diagrams").glob("*.mmd")):
                parts.append(mermaid_block(p))
            parts.append(md((DOCS / "diagrams" / "wireframes.md").read_text("utf-8")))
        if name == "04_testing.md":
            parts.append("<h2>tests.csv</h2>" + csv_table(DOCS / "tests.csv"))
    body = "\n".join(parts).replace('src="evidence/', 'src="../docs/evidence/')
    out = SUB / "_report.html"
    out.write_text(page("01_Report", body), "utf-8")
    to_pdf(out, SUB / "01_Report.pdf")
    out.unlink()


def ai_evidence():
    parts = [cover().replace("TSIS #01: Vibe-coded personal website",
                             "TSIS #01: AI evidence")]
    parts.append(md("All exchanges below are real. Exact prompts and complete responses are "
                    "kept as they happened; the evaluation sections are my assessment. "
                    "Agentic review table: see `docs/05_ai_review.md` (also in 01_Report)."))
    for p in sorted(AI.glob("exchange-*.md")):
        text = p.read_text("utf-8")
        meta = re.match(r"---\n(.*?)\n---\n", text, re.S)
        head = meta.group(1) if meta else ""
        body = text[meta.end():] if meta else text
        parts.append(f"<h1>{p.stem}</h1><pre>{html.escape(head)}</pre>" + md(body))
    out = SUB / "_ai.html"
    out.write_text(page("03_AI_Evidence", "\n".join(parts)), "utf-8")
    to_pdf(out, SUB / "03_AI_Evidence.pdf")
    out.unlink()


def presentation(slides):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for title, bullets, image in slides:
        s = prs.slides.add_slide(prs.slide_layouts[5])
        s.shapes.title.text = title
        s.shapes.title.text_frame.paragraphs[0].font.size = Pt(34)
        width = Inches(7.2) if image else Inches(12.3)
        box = s.shapes.add_textbox(Inches(0.5), Inches(1.5), width, Inches(5.6)).text_frame
        box.word_wrap = True
        for i, b in enumerate(bullets):
            para = box.paragraphs[0] if i == 0 else box.add_paragraph()
            para.text = "• " + b
            para.font.size = Pt(18)
            para.space_after = Pt(8)
        if image and (ROOT / image).exists():
            s.shapes.add_picture(str(ROOT / image), Inches(8.0), Inches(1.5),
                                 height=Inches(5.6))
    prs.save(SUB / "05_presentation.pptx")


if __name__ == "__main__":
    report()
    ai_evidence()
    slides = json.loads((DOCS / "presentation.json").read_text("utf-8"))
    presentation(slides)
    for f in ("01_Report.pdf", "03_AI_Evidence.pdf", "05_presentation.pptx"):
        print(f, (SUB / f).stat().st_size, "bytes")
