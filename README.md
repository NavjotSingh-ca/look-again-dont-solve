# Look again, don't solve

**What a receipt's arithmetic can and cannot tell you about whether a computer read it correctly.**

![Preprint](https://img.shields.io/badge/status-preprint%2C%20not%20peer%20reviewed-lightgrey)
![Data](https://img.shields.io/badge/data-32%2C000%20synthetic%20receipts-blue)

**[Read the paper (PDF, 5 pages)](paper/look-again-dont-solve.pdf)** · By Navjot Singh

Receipts check themselves: items add up to a subtotal, tax follows from it, and both add up to a total.
If a computer's reading passes those checks, is it right? And if it fails, what should software do next?

## The short answer

![Share of wrong receipts under three ways of handling a failed check](figures/after-a-failed-check.png)

**If the numbers don't add up, look at the receipt again. Don't calculate the number that would make them add up.**
A forced number passes every check even when it is wrong.

```mermaid
flowchart LR
    A[Read the receipt] --> B{Adds up?}
    B -- yes --> C[Accept]
    B -- no --> D[Read the image again]
    D --> E{Adds up now?}
    E -- yes --> C
    E -- no --> F[Ask a person]
```

## What we found

| Finding | Result |
| --- | --- |
| One wrong amount, all checks on | Always caught (proved) |
| Two wrong amounts | Can cancel and pass (proved) |
| Wrong or incomplete readings accepted by all checks | 2 of 11,241 |
| Re-reading after a failed check | 0 wrong of 1,790 rescued |
| Forcing the balance, all images | 58% of fixes wrong (2,423 of 4,209) |

The re-reading and fix-it tests were designed after the first results, so treat them as exploratory.
The chart above uses the 12,000 images on which all three were run.

## A receipt that fooled every check

![A receipt with two misread items whose errors cancel](figures/fooled-receipt.png)

## The tax line has a blind spot

Change the subtotal and total by the same few cents and the printed tax may not move.
At tax rate *r*, a change of *d* cents goes unnoticed with probability **max(0, 1 − r·|d|)**.
The lower the tax rate, the blinder the check.

![Undetected share by size of change, for 5, 13 and 15 percent tax](figures/tax-blind-spot.png)

## If you build receipt software

1. Check every item line, not only the totals.
2. After a failed check, read the image again.
3. Never silently fill in a value because it balances.
4. Record whether each value was read, re-read, repaired or typed.

## Limits

The receipts are computer-made, with simulated damage. One OCR engine (Tesseract 5.3.4) and one 5% tax
were tested. Real photos, other engines and AI vision models may behave differently.
The search for earlier work was limited.

## Reproduce it

Needs Python 3, Tesseract 5, `pip install pillow numpy pytesseract matplotlib`, and the DejaVu and Liberation fonts.

```bash
cd data
python3 ../code/analyze.py main.jsonl        # the three rule sets
python3 ../code/independent.py               # independent-error comparison
head -12000 main.jsonl > sub.jsonl
python3 ../code/repair.py sub.jsonl          # repair results
python3 ../code/analyze_retry.py             # re-reading results
python3 ../code/theory.py                    # exhaustive check of the formula
```

To regenerate the readings from scratch (over an hour on 2 cores):

```bash
python3 ../code/ocr.py 0 8000 main.jsonl
head -12000 main.jsonl > sub.jsonl
python3 ../code/retry.py sub.jsonl retry.jsonl
```

## What is where

| Folder | Contents |
| --- | --- |
| [`paper/`](paper) | PDF and LaTeX source |
| [`code/`](code) | Receipt generator, OCR run, analysis |
| [`data/`](data) | Raw readings |
| [`figures/`](figures) | Images on this page |
| [`PLAN.md`](PLAN.md) | Predictions written before the runs, and later additions |

## Authorship

Research and writing done with Claude (AI), at the request of Navjot Singh. Not yet peer reviewed.
The paper states what Claude did. Found a mistake? Please open an issue.
