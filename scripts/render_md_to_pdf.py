#!/usr/bin/env python3
"""Render a Markdown document with embedded figures to a cleanly styled PDF via WeasyPrint."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import markdown
import weasyprint

CSS = """
@page {
    size: A4;
    margin: 18mm 16mm 20mm 16mm;
    @bottom-right {
        content: "Page " counter(page) " of " counter(pages);
        font-family: "DejaVu Sans", sans-serif;
        font-size: 8.5pt;
        color: #64748b;
    }
    @bottom-left {
        content: "UQ-FE Automated Build — Workflow Companion (uqfe-autom)";
        font-family: "DejaVu Sans", sans-serif;
        font-size: 8.5pt;
        color: #64748b;
    }
}
body {
    font-family: "DejaVu Sans", -apple-system, BlinkMacSystemFont, sans-serif;
    font-size: 9.8pt;
    line-height: 1.48;
    color: #0f172a;
}
h1 {
    font-size: 19pt;
    color: #0f172a;
    border-bottom: 2.5px solid #2563eb;
    padding-bottom: 6px;
    margin-top: 0;
    margin-bottom: 10px;
}
h2 {
    font-size: 13pt;
    color: #1e3a8a;
    border-bottom: 1px solid #cbd5e1;
    padding-bottom: 3px;
    margin-top: 18px;
    margin-bottom: 8px;
    page-break-after: avoid;
}
h3 {
    font-size: 10.8pt;
    color: #1e293b;
    margin-top: 12px;
    margin-bottom: 5px;
    page-break-after: avoid;
}
p { margin: 6px 0; }
ul, ol { margin: 5px 0 8px 0; padding-left: 20px; }
li { margin-bottom: 3px; }
blockquote {
    margin: 10px 0;
    padding: 9px 13px;
    background-color: #f1f5f9;
    border-left: 4px solid #2563eb;
    color: #1e293b;
    font-size: 9.3pt;
    border-radius: 0 4px 4px 0;
}
code {
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8.5pt;
    background-color: #f1f5f9;
    padding: 1px 4px;
    border-radius: 3px;
    color: #0f172a;
}
pre {
    background-color: #0f172a;
    color: #f8fafc;
    padding: 10px 12px;
    border-radius: 5px;
    font-size: 8.3pt;
    line-height: 1.35;
    overflow-x: auto;
}
pre code {
    background: transparent;
    color: #f8fafc;
    padding: 0;
}
table {
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0 12px 0;
    font-size: 8.6pt;
    page-break-inside: auto;
}
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
th {
    background-color: #1e3a8a;
    color: #ffffff;
    text-align: left;
    padding: 6px 7px;
    font-weight: 600;
}
td {
    border-bottom: 1px solid #cbd5e1;
    padding: 5px 7px;
    vertical-align: top;
}
tbody tr:nth-child(even) {
    background-color: #f8fafc;
}
img {
    display: block;
    max-width: 100%;
    height: auto;
    margin: 10px auto 12px auto;
    border: 1px solid #e2e8f0;
    border-radius: 4px;
    padding: 3px;
    background: #ffffff;
}
hr {
    border: none;
    border-top: 1px solid #cbd5e1;
    margin: 12px 0;
}
"""

_MATH_REPLACEMENTS = [
    (r"\$P_2/P_1\$", "P<sub>2</sub>/P<sub>1</sub>"),
    (r"\$\\mathrm\{Re\} = 20\$", "Re = 20"),
    (r"\$\\mathrm\{Re\} = 100\$", "Re = 100"),
    (r"\$\\mathrm\{Re\}_c = 51\.17\$", "Re<sub>c</sub> = 51.17"),
    (r"\$\\mathrm\{Re\}=20\$", "Re = 20"),
    (r"\$\\nu = 10\^\{-3\}\$", "&nu; = 10<sup>&minus;3</sup>"),
    (r"\$2\.2 \\times 0\.41\$", "2.2 &times; 0.41"),
    (r"\$D = 0\.1\$", "D = 0.1"),
    (r"\$\(0\.2, 0\.2\)\$", "(0.2, 0.2)"),
    (r"\$C_D, C_L, L_a, \\Delta p\$", "C<sub>D</sub>, C<sub>L</sub>, L<sub>a</sub>, &Delta;p"),
    (r"\$C_\{L,\\max\}\$", "C<sub>L,max</sub>"),
    (r"\$Q\^2 > 0\.98\$", "Q<sup>2</sup> &gt; 0.98"),
    (r"\$Q\^2 > 0\.999\$", "Q<sup>2</sup> &gt; 0.999"),
    (r"\$Q\^2 \\ge 0\.98\$", "Q<sup>2</sup> &ge; 0.98"),
    (r"\$L\^2 \\approx 3\.0\$", "L<sup>2</sup> &approx; 3.0"),
    (r"\$H\^1 \\approx 2\.0\$", "H<sup>1</sup> &approx; 2.0"),
    (r"\$L\^2 = 3\.02\$", "L<sup>2</sup> = 3.02"),
    (r"\$H\^1 = 2\.03\$", "H<sup>1</sup> = 2.03"),
    (r"\$2\.02 / 1\.50\$", "2.02 / 1.50"),
    (r"\$O\(\\Delta t\^2\)\$", "O(&Delta;t<sup>2</sup>)"),
    (r"\$<10\^\{-5\}\$", "&lt; 10<sup>&minus;5</sup>"),
    (r"\$<10\^\{-12\}\$", "&lt; 10<sup>&minus;12</sup>"),
    (r"\$3\.6\\times 10\^\{-15\}\$", "3.6 &times; 10<sup>&minus;15</sup>"),
    (r"\$\\Sigma_\{\\text\{obs\}\} \+ \\Sigma_\{\\text\{surr\}\}\(\\theta\)\$", "&Sigma;<sub>obs</sub> + &Sigma;<sub>surr</sub>(&theta;)"),
    (r"\$\\hat\{R\} \\le 1\.0055\$", "R&#770; &le; 1.0055"),
    (r"\$W\$", "W"),
    (r"\$\\not\\leftrightarrow\$", "&harr;&#824;"),
    (r"\$0\.923\$", "0.923"),
    (r"\$\[45, 55\]\$", "[45, 55]"),
]


def clean_inline_math(text: str) -> str:
    for pat, repl in _MATH_REPLACEMENTS:
        text = re.sub(pat, repl, text)
    return text


def render(md_path: Path, pdf_path: Path) -> None:
    raw = md_path.read_text(encoding="utf-8")
    cleaned = clean_inline_math(raw)
    body = markdown.markdown(cleaned, extensions=["tables", "fenced_code"])
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"
    weasyprint.HTML(string=html, base_url=str(md_path.parent)).write_pdf(str(pdf_path))
    print(f"Rendered {pdf_path} ({pdf_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    md_in = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("docs/WORKFLOW_COMPANION.md")
    pdf_out = Path(sys.argv[2]) if len(sys.argv) > 2 else md_in.with_suffix(".pdf")
    render(md_in, pdf_out)
