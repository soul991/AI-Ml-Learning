#!/usr/bin/env python3
"""
build_notebook.py
-----------------
Builds "Python Notebook.pdf" from "Python_Notebook.md".

Run it from anywhere:
    python3 "Python Notebook/build_notebook.py"

What it does:
  1. Reads Python_Notebook.md (the single source of truth for all notes).
  2. Renders it to a temporary PDF next to the script.
  3. If "Python Notebook.pdf" already exists, it is replaced; otherwise it is created.
     (The old PDF is only replaced AFTER the new one is built successfully,
      so a failed build never leaves you without a PDF.)

One-time setup:
    pip3 install markdown-pdf
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_MD = HERE / "Python_Notebook.md"
OUTPUT_PDF = HERE / "Python Notebook.pdf"
TEMP_PDF = HERE / ".Python Notebook.building.pdf"

TITLE = "Python Notebook"
AUTHOR = "Istak Ahamed"
TOC_LEVEL = 3  # headings (#, ##, ###) that appear in the PDF outline / bookmarks

CSS = """
body { font-family: sans-serif; font-size: 10.5pt; line-height: 1.45; }
h1 { font-size: 22pt; color: #1f3a5f; border-bottom: 2px solid #1f3a5f; padding-bottom: 4px; margin-top: 18pt; }
h2 { font-size: 16pt; color: #1f3a5f; border-bottom: 1px solid #b8c4d6; padding-bottom: 2px; margin-top: 14pt; }
h3 { font-size: 12.5pt; color: #2d5a8c; margin-top: 10pt; }
h4 { font-size: 11pt; color: #444444; }
code { font-family: monospace; font-size: 9.5pt; background-color: #f1f3f5; color: #a61e4d; }
pre { background-color: #f6f8fa; border: 1px solid #d0d7de; padding: 6pt; font-size: 9pt; }
pre code { background-color: #f6f8fa; color: #1f2328; }
table { border-collapse: collapse; margin: 6pt 0; }
th { background-color: #e7eef7; border: 1px solid #b8c4d6; padding: 3pt 6pt; text-align: left; }
td { border: 1px solid #d0d7de; padding: 3pt 6pt; }
blockquote { border-left: 3px solid #2d5a8c; color: #444444; margin-left: 0; padding-left: 8pt; }
"""


def fail(message: str) -> None:
    print(f"\nERROR: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    try:
        from markdown_pdf import MarkdownPdf, Section
    except ImportError:
        fail("The 'markdown-pdf' package is missing.\n       Install it with:  pip3 install markdown-pdf")

    if not SOURCE_MD.exists():
        fail(f"Source file not found: {SOURCE_MD}")

    text = SOURCE_MD.read_text(encoding="utf-8")
    if not text.strip():
        fail("Python_Notebook.md is empty, nothing to build.")

    existed = OUTPUT_PDF.exists()
    if TEMP_PDF.exists():
        TEMP_PDF.unlink()

    pdf = MarkdownPdf(toc_level=TOC_LEVEL, optimize=True)
    pdf.meta["title"] = TITLE
    pdf.meta["author"] = AUTHOR
    pdf.add_section(Section(text, toc=True, root=str(HERE)), user_css=CSS)

    try:
        pdf.save(str(TEMP_PDF))
    except Exception as exc:  # keep the old PDF untouched if anything goes wrong
        if TEMP_PDF.exists():
            TEMP_PDF.unlink()
        fail(f"PDF generation failed: {exc}")

    # Replace the old PDF (if any) only now that the new one is ready.
    os.replace(TEMP_PDF, OUTPUT_PDF)

    size_kb = OUTPUT_PDF.stat().st_size / 1024
    action = "Replaced the old" if existed else "Created a new"
    print(f"{action} PDF: {OUTPUT_PDF.name} ({size_kb:.0f} KB)")
    print(f"Location: {OUTPUT_PDF}")


if __name__ == "__main__":
    main()
