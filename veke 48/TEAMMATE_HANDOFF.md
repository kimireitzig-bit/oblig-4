# Handoff: INF201 Deliverable 4 (due 27 Nov 2026)

## Already done

- **Code:** `temperature.py` (Task 1) and `fraction.py` (Task 2).
- **Tests:** `test_temperature.py` (120 tests) and `test_fraction.py` (101 tests). All 221 pass.
- **Notebook:** `deliverable_04_temperature_fraction.ipynb`, already run with no errors. It explains the
  design of both classes, demonstrates them, includes the full pytest output for both test files, and ends with a
  discussion.
- **PDF:** `deliverable_04_temperature_fraction.pdf` (15 pages). It has to be exported again once names and the
  link are added (see below).
- **Other files:** `requirements.txt`, `README.md`, `.gitignore`, `export_pdf.py`, and `GENAI_USE.md` (a draft
  with two sections for us to fill in).

## Still to do

- [ ] **Look it over:** run the tests and the notebook (see "How to run it") and read through the code and the PDF.
- [ ] **Names and GitHub link:** replace the placeholders in the first cell of the notebook and in `README.md`.
      Then run the notebook again and export the PDF (see below).
- [ ] **GitHub repo:** create it and push everything. `.gitignore` already leaves out `.venv/`. If possible, we
      should both make commits, since the log shows who committed.
- [ ] **Git log:** after the last commit, run
      `git log --graph --pretty=format:"%h - %an, %ar : %s" > git_log.txt`
- [ ] **GENAI_USE.md:** both of us read it and fill in the two bracketed sections (what we checked or changed,
      and our reflection).
- [ ] **Submit (one person):** the files in the table at the bottom, plus the GitHub link.

## How to run it

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -v
jupyter notebook
```

Start Jupyter **with the virtual environment activated**. Otherwise the notebook may use another Python
that doesn't have pytest, and the two test cells will print `No module named pytest`.

## How to export the PDF again

1. In Jupyter: **Kernel → Restart & Run All**, then save (**Ctrl+S**).
2. In the terminal (with the venv activated): `python export_pdf.py`. This uses Edge or Chrome to write
   `deliverable_04_temperature_fraction.pdf`.

If that doesn't work (for example on a Mac without Chrome): in Jupyter, choose **File → Save and Export Notebook
As → HTML**, open the HTML file in a browser, press **Ctrl+P** and choose **Save as PDF**.

## Git commands (example)

```bash
git init
git add .
git commit -m "Add Temperature and Fraction classes with tests and notebook"
git branch -M main
git remote add origin https://github.com/<username>/<repo-name>.git
git push -u origin main
```

## What to upload

| What | File |
|---|---|
| Python scripts | `temperature.py`, `test_temperature.py`, `fraction.py`, `test_fraction.py` |
| Notebook and its PDF | `deliverable_04_temperature_fraction.ipynb`, `deliverable_04_temperature_fraction.pdf` |
| Git log and GitHub link | `git_log.txt`, plus the link in the notebook or the submission text |
| GenAI discussion | `GENAI_USE.md` |

The GitHub repo must also contain `requirements.txt`. Do not upload `.venv/`.
