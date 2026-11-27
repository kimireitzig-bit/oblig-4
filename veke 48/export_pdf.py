"""Export the notebook to PDF (HTML via nbconvert, then printed with Edge or Chrome in headless mode).

Usage (with the virtual environment activated):
    python export_pdf.py                      # exports deliverable_04_temperature_fraction.ipynb
    python export_pdf.py other_notebook.ipynb

The notebook is exported as it is saved, so run it first (Kernel -> Restart & Run All) and save it.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# Long lines in code cells and outputs are wrapped instead of cut off at the edge of the page
PRINT_CSS = """
<style>
  pre, .jp-OutputArea-output pre, .jp-RenderedText pre, .highlight pre, .CodeMirror pre {
    white-space: pre-wrap !important;
    overflow-wrap: anywhere !important;
  }
  .jp-OutputArea-output pre, .jp-OutputArea-output pre span {
    font-family: Consolas, "Cascadia Mono", Menlo, "DejaVu Sans Mono", monospace !important;
    font-size: 9px !important;
    line-height: 1.3 !important;
  }
  .jp-Cell { break-inside: auto; }
  @page { size: A4; margin: 12mm 10mm; }
</style>
"""

BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "msedge", "google-chrome", "chromium", "chromium-browser",
]


def find_browser() -> str:
    for candidate in BROWSERS:
        if Path(candidate).exists() or shutil.which(candidate):
            return candidate
    sys.exit("Could not find Edge or Chrome. Export to HTML in Jupyter and print it to PDF from a browser instead.")


def main() -> None:
    notebook = Path(sys.argv[1] if len(sys.argv) > 1 else "deliverable_04_temperature_fraction.ipynb").resolve()
    pdf = notebook.with_suffix(".pdf")

    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, "-m", "nbconvert", "--to", "html", str(notebook), "--output-dir", tmp],
                       check=True)
        html = Path(tmp) / notebook.with_suffix(".html").name
        html.write_text(html.read_text(encoding="utf-8").replace("</head>", PRINT_CSS + "</head>", 1),
                        encoding="utf-8")
        subprocess.run([find_browser(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=20000", f"--print-to-pdf={pdf}", html.as_uri()],
                       check=True, capture_output=True)
    print(f"Wrote {pdf}")


if __name__ == "__main__":
    main()
