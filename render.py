#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown"]
# ///
"""Render resume.md to resume.pdf.

Converts the markdown to HTML, then prints it to PDF with headless Chrome.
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
OUTPUT = ROOT / "resume.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page { size: A4; margin: 16mm 18mm; }
body {
  font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  font-size: 10pt;
  line-height: 1.4;
  color: #111;
  margin: 0;
}
h1 { font-size: 22pt; margin: 0 0 2pt; }
h2 {
  font-size: 12pt;
  margin: 16pt 0 6pt;
  padding-bottom: 2pt;
  border-bottom: 0.5pt solid #999;
}
h3 { font-size: 11pt; margin: 12pt 0 0; }
h2, h3, h3 + p { break-after: avoid; }
p { margin: 4pt 0; }
ul { margin: 4pt 0; padding-left: 14pt; }
li { margin: 2pt 0; break-inside: avoid; }
a { color: inherit; text-decoration: none; }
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
        f"<title>{html.escape(title)}</title>"
        f"<style>{CSS}</style></head>"
        f"<body>{markdown.markdown(text)}</body></html>"
    )

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        html_file = tmp_dir / "resume.html"
        pdf_file = tmp_dir / "resume.pdf"
        html_file.write_text(page, encoding="utf-8")

        result = subprocess.run(
            [
                CHROME,
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                # Own profile, so a running Chrome does not swallow the request.
                f"--user-data-dir={tmp_dir / 'profile'}",
                f"--print-to-pdf={pdf_file}",
                html_file.as_uri(),
            ],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0 or not pdf_file.exists():
            print("Chrome did not produce a PDF:", file=sys.stderr)
            print(result.stderr, file=sys.stderr)
            return 1
        shutil.move(pdf_file, OUTPUT)

    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
