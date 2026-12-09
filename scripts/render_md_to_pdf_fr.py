#!/usr/bin/env python3
"""Rendu PDF de la version française du compagnon (docs/fr/), via WeasyPrint.

Copie adaptée de render_md_to_pdf.py : pied de page en français, légendes de
figures, encadrés, et typographie française (espaces insécables avant « ; : ! ? »,
à l'intérieur des guillemets et comme séparateur de milliers).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import markdown
import weasyprint

CSS = """
@page {
    size: A4;
    margin: 18mm 17mm 20mm 17mm;
    @bottom-right {
        content: "Page " counter(page) " sur " counter(pages);
        font-family: "Inter", "DejaVu Sans", sans-serif; font-size: 8pt; color: #64748b;
    }
    @bottom-left {
        content: "Construction automatisée UQ-FE · compagnon méthodologique (version française)";
        font-family: "Inter", "DejaVu Sans", sans-serif; font-size: 8pt; color: #64748b;
    }
}
@page :first { @bottom-left { content: none; } }
body {
    font-family: "Inter", "DejaVu Sans", sans-serif;
    font-size: 9.9pt; line-height: 1.52; color: #0f172a;
    text-align: justify; hyphens: auto;
}
h1 { font-size: 21pt; line-height: 1.2; margin: 0 0 6px 0; color: #0f172a; text-align: left; }
.sous-titre { font-size: 11.5pt; color: #334155; margin: 0 0 6px 0; text-align: left; }
.meta { font-size: 8.6pt; color: #64748b; border-bottom: 2.5px solid #2563eb;
        padding-bottom: 8px; margin-bottom: 12px; text-align: left; }
h2 { font-size: 13.5pt; color: #1e3a8a; border-bottom: 1px solid #cbd5e1; padding-bottom: 3px;
     margin-top: 20px; margin-bottom: 8px; page-break-after: avoid; text-align: left; }
h3 { font-size: 11pt; color: #1e293b; margin-top: 13px; margin-bottom: 5px; page-break-after: avoid; }
p { margin: 6px 0; }
ul, ol { margin: 5px 0 8px 0; padding-left: 20px; }
li { margin-bottom: 4px; }
blockquote { margin: 10px 0; padding: 9px 13px; background: #f1f5f9; border-left: 4px solid #2563eb;
             color: #1e293b; font-size: 9.3pt; border-radius: 0 4px 4px 0; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.4pt; background: #f1f5f9;
       padding: 1px 4px; border-radius: 3px; }
table { width: 100%; border-collapse: collapse; margin: 10px 0 12px 0; font-size: 8.5pt;
        text-align: left; hyphens: manual; }
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
th { background: #1e3a8a; color: #fff; text-align: left; padding: 6px 7px; font-weight: 600; }
td { border-bottom: 1px solid #cbd5e1; padding: 5px 7px; vertical-align: top; }
tbody tr:nth-child(even) { background: #f8fafc; }
figure { margin: 12px 0 14px 0; page-break-inside: avoid; }
figure img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
figcaption { font-size: 8.6pt; color: #475569; line-height: 1.42; margin-top: 6px; text-align: left; }
figure.accroche { margin-top: 4px; }
figure.accroche figcaption { font-size: 9pt; color: #334155; }
.encadre { background: #eff6ff; border: 1px solid #bfdbfe; border-left: 5px solid #2563eb;
           border-radius: 4px; padding: 6px 14px 4px 14px; margin: 12px 0; }
.encadre p:first-child { margin-top: 4px; font-size: 11pt; color: #1e3a8a; }
hr { border: none; border-top: 1px solid #cbd5e1; margin: 14px 0; }
"""

NBSP, NNBSP = " ", " "


def _typo(text: str) -> str:
    text = re.sub(r"\s+([;:!?»])", NNBSP + r"\1", text)
    text = re.sub(r"«\s+", "«" + NNBSP, text)
    text = re.sub(r"(\d) (\d{3})\b", r"\1" + NNBSP + r"\2", text)
    text = re.sub(r"(\d) (%|h|min|s|m|cm|Go|Ko|k)\b", r"\1" + NBSP + r"\2", text)
    text = re.sub(r"(\d) %", r"\1" + NBSP + "%", text)
    text = re.sub(r"§ ", "§" + NBSP, text)
    return text


def french_typography(html: str) -> str:
    """Applique la typographie aux nœuds texte, hors code/pre et hors balises."""
    out, skip = [], 0
    for part in re.split(r"(<[^>]+>)", html):
        if part.startswith("<"):
            tag = re.match(r"</?\s*(\w+)", part)
            if tag and tag.group(1).lower() in ("code", "pre"):
                skip += -1 if part.startswith("</") else 1
            out.append(part)
        else:
            out.append(part if skip else _typo(part))
    return "".join(out)


def render(md_path: Path, pdf_path: Path) -> None:
    body = markdown.markdown(md_path.read_text(encoding="utf-8"),
                             extensions=["tables", "fenced_code", "md_in_html"])
    body = french_typography(body)
    html = (f"<!DOCTYPE html><html lang='fr'><head><meta charset='utf-8'>"
            f"<style>{CSS}</style></head><body>{body}</body></html>")
    weasyprint.HTML(string=html, base_url=str(md_path.parent)).write_pdf(str(pdf_path))
    print(f"PDF généré : {pdf_path} ({pdf_path.stat().st_size:,} octets)")


if __name__ == "__main__":
    md_in = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("docs/fr/WORKFLOW_COMPANION_FR.md")
    pdf_out = Path(sys.argv[2]) if len(sys.argv) > 2 else md_in.with_suffix(".pdf")
    render(md_in, pdf_out)
