# Written before any experiment was run (2026-12-23)
Question: when a receipt's amounts are misread, how often do its own arithmetic checks still pass?
Checks: A: subtotal+GST=total.  B: A + GST=round_half_up(rate*subtotal).  C: B + sum(items)=subtotal.
Predictions:
 P1 (provable) under C, a single wrong amount is always caught.
 P2 (provable) under B, shifting subtotal and total by d cents passes with probability max(0,1-rate*|d|).
 P3 (guess) real OCR errors are not independent across lines, so silent failures under C happen
    more often than a model that shuffles errors independently predicts.
Silent failure = every amount parsed, all checks pass, at least one amount differs from the printed one.
Data: synthetic receipts, rendered and degraded here; Tesseract OCR. No real customer data.

## Added after seeing the first 5,000 reads (exploratory, not predicted in advance)
The full rule set C had passed no wrong reading. New questions about what software does AFTER a rule fails:
 E1 retry: re-read with other preprocessing and accept the first reading that passes C.
 E2 repair: change one field so that C passes (only-typo-consistent candidate; or smallest change).
