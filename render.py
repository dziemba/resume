#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown"]
# ///
"""Render resume.md to resume.html and resume.pdf.

Converts the markdown to HTML, then prints that page to PDF with headless Chrome.
Needs uv and Google Chrome. Run it as ./render.py
"""

import html
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "resume.md"
HTML_OUTPUT = ROOT / "resume.html"
PDF_OUTPUT = ROOT / "resume.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page { size: A4; margin: 14mm 16mm; }
body {
  font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  font-size: 9.5pt;
  line-height: 1.35;
  color: #1a1a1a;
  margin: 0;
  font-kerning: normal;
  /* No fi/ff/fl ligatures: Chrome writes them to the PDF text layer as single
     ligature characters, which breaks search and ATS keyword matching. */
  font-variant-ligatures: none;
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
}
h1 { font-size: 22pt; letter-spacing: -0.015em; margin: 0 0 2pt; }
/* Tagline and contact line under the name. */
h1 + p { font-size: 10.5pt; }
h1 + p + p { color: #555; }
h2 {
  font-size: 9pt;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.09em;
  color: #333;
  margin: 13pt 0 5pt;
  padding-bottom: 2pt;
  border-bottom: 0.5pt solid #bbb;
}
h3 { font-size: 11pt; margin: 10pt 0 0; }
/* Place and dates under a job title. */
h3 + p { color: #555; margin-top: 1pt; }
h2, h3, h3 + p { break-after: avoid; }
/* A bold-only paragraph is a sub-heading: keep it with its first bullet. */
p:has(> strong:only-child) { break-after: avoid; margin-top: 6pt; }
p { margin: 4pt 0; }
ul { margin: 4pt 0; padding-left: 14pt; }
li { margin: 2pt 0; break-inside: avoid; }
/* Avoid single words alone on the last line. */
p, li { text-wrap: pretty; }
li::marker { color: #999; }
a { color: inherit; text-decoration: none; }
@media screen {
  body { max-width: 178mm; margin: 0 auto; padding: 32px 16px; }
}
"""


def main() -> int:
    text = SOURCE.read_text(encoding="utf-8")
    title = next(
        (line[2:].strip() for line in text.splitlines() if line.startswith("# ")),
        "Resume",
    )
    page = (
        "<!doctype html>\n"
        '<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{html.escape(title)}</title>"
        f"<style>{CSS}</style></head>"
        f"<body>{markdown.markdown(text)}</body></html>"
    )

    HTML_OUTPUT.write_text(page, encoding="utf-8")
    print(f"Wrote {HTML_OUTPUT.relative_to(ROOT)}")

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        pdf_file = tmp_dir / "resume.pdf"

        result = subprocess.run(
            [
                CHROME,
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                # Own profile, so a running Chrome does not swallow the request.
                f"--user-data-dir={tmp_dir / 'profile'}",
                f"--print-to-pdf={pdf_file}",
                HTML_OUTPUT.as_uri(),
            ],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0 or not pdf_file.exists():
            print("Chrome did not produce a PDF:", file=sys.stderr)
            print(result.stderr, file=sys.stderr)
            return 1
        shutil.move(pdf_file, PDF_OUTPUT)

    print(f"Wrote {PDF_OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
