# Look again, don't solve: what a receipt's arithmetic can and cannot verify

By Navjot Singh. Research and writing done with Claude (AI). Preprint, not yet peer reviewed.
All code and data are included so you can check it.

**[Read the paper (PDF)](look-again-dont-solve.pdf)**

## Reproducing it
Needs Python 3, Tesseract 5, pillow, numpy, pytesseract, DejaVu and Liberation fonts.
Different versions of Tesseract or the fonts may change the raw readings.

    python3 ocr.py 0 8000 main.jsonl        # 32,000 readings (about 75 min on 2 cores)
    head -12000 main.jsonl > sub.jsonl
    python3 retry.py sub.jsonl retry.jsonl  # re-reading
    python3 theory.py                       # Proposition 3, exhaustive check
    python3 analyze.py main.jsonl           # rule sets A, B, C
    python3 independent.py                  # independent-error comparison
    python3 repair.py main.jsonl            # repair, all images
    python3 repair.py sub.jsonl             # repair, the subset in Table 2 (overwrites repair.json)
    python3 analyze_retry.py                # Table 2, re-reading rows

PLAN.md holds the predictions written before the runs, and the later additions.
