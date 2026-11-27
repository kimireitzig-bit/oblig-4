# Use of generative AI - Deliverable 4

> **Draft - edit before submitting.** This file was drafted by the AI tool itself. The parts in
> _italics with brackets_ must be filled in by us, and everything else should be checked so it
> matches what we actually did.

## Tool

- **Claude Code** (Anthropic, model Claude Opus 5.5), used through the Claude desktop app on
  26 November 2026.

## What we asked for

We gave Claude Code the assignment (`deliverable_4.ipynb` / `deliverable_4.pdf`) and asked for help
completing the deliverable, so that one of us could review it and submit it the next day.

## What the AI produced

- `temperature.py` (Task 1) and `fraction.py` (Task 2), with docstrings and input validation.
- `test_temperature.py` (120 tests) and `test_fraction.py` (101 tests), all passing.
- The notebook `deliverable_04_temperature_fraction.ipynb`: the design explanations, the demonstrations,
  the pytest output and the first draft of the discussion.
- `README.md`, `requirements.txt`, `.gitignore`, `export_pdf.py`, the PDF export, a handoff checklist and
  this draft.

Design choices the AI made that were not specified in the assignment, which we should be able to
explain:

**Temperature**
- The default unit is Celsius (the assignment asks to test a "default unit" but does not say which).
- A value that is not a number raises `TypeError`, and `nan`/`inf` raise `ValueError`.
- The absolute-zero check uses the 1e-9 tolerance, so exactly -459.67 °F is accepted even though floating-point
  rounding gives -5.7e-14 K. `convert_to("K")` rounds such tiny negative values up to 0.
- Kelvin is printed as `0.00 K` without a degree sign (SI convention), while Celsius and Fahrenheit use `°C`/`°F`.
- `__hash__ = None`, because equality with a tolerance cannot be consistent with a hash.
- `__slots__` is used, so no new attributes can be added to a `Temperature` object.

**Fraction**
- A negative denominator is not an error: its sign is moved to the numerator (`Fraction(1, -2)` becomes `-1/2`),
  so the stored denominator is always strictly positive. A zero denominator raises `ZeroDivisionError`.
- Fractions are always reduced to lowest terms with `math.gcd`.
- Fractions work together with `int` (comparisons and arithmetic), but not with `float` (returns
  `NotImplemented`, so Python raises `TypeError`).
- The "at least four other special methods" are `__repr__`, `__str__`, `__add__`/`__radd__`, `__sub__`/`__rsub__`,
  `__mul__`/`__rmul__`, `__truediv__`/`__rtruediv__`, `__pow__`, `__neg__`, `__abs__`, `__float__`, `__bool__` and
  `__hash__`.
- One of the tests compares every operation against Python's built-in `fractions.Fraction`.

## Summary of the chat log

1. **"Can you help me with this one as well, so I can record a video later today and have my teammate deliver it
   tomorrow?"** Claude Code read the assignment and looked at how our Deliverable 3 handoff was organised. It
   created a new virtual environment (Python 3.11) and wrote `temperature.py` and `test_temperature.py`, then
   `fraction.py` and `test_fraction.py`, running the tests after each step.
2. It built and ran the notebook. On the first run the notebook kernel used the global Python instead of the
   virtual environment, so pytest was not found. It fixed this by running Jupyter with the virtual environment
   activated, and added missing docstrings so the class overviews in the notebook were complete.
3. It exported the notebook to PDF and looked through the pages. It fixed three layout problems it found: long
   lines were cut off, the code listings lost their monospace font, and the pytest output took up too many pages.
   It also gave some tests shorter, more readable names.
4. It wrote `README.md`, this draft, a handoff checklist for the teammate who submits, and a two-part script for
   the video.
5. **"What is missing?"** Before sending everything to the teammate for review, we asked what was left. Claude
   listed the remaining steps and updated the handoff checklist.

## What we checked and changed ourselves

_[Fill in: e.g. which parts we read through line by line, which tests we ran, anything we changed,
rewrote or disagreed with, and anything we added ourselves.]_

## Reflection

_[Fill in: what worked well, what did not, what we learned about special methods, `NotImplemented`,
floating-point tolerance and testing with pytest, and whether we understand the code well enough to explain
it in the video.]_
