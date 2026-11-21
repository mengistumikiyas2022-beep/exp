# 2017 E.C. Maths (Natural Science) · Question 5 — internal notes

Internal file. Never publish anything from here.

## Question (verbatim, series manifest `series/2017_maths_natural.json`, n = 5)
> Which one of the following is an irrational number?
>
> A. $3.4000$  B. $\sqrt{0.04}$  C. $1.16222...$  D. $\sqrt{29}$

Manifest key: **D**. My answer: **D** (agrees; confidence: certain).

## Solution
A number is rational when it can be written as p/q (integers, q ≠ 0); in decimal form that means the decimal
either terminates or repeats.

- **A. 3.4000** terminates: 3.4000 = 3.4 = 34/10 = 17/5 → rational. (Trailing zeros change nothing.)
- **B. √0.04**: 0.2 × 0.2 = 0.04, so √0.04 = 0.2 = 1/5 → rational. (In fractions: √(4/100) = 2/10.)
  The trap: "a square root sign means irrational".
- **C. 1.16222…** (only the 2 repeats, read as 1.16 with 2̄): repeating → rational.
  x = 1.16222…; 1000x = 1162.222…, 100x = 116.222…; subtract: 900x = 1046 → x = 1046/900 = 523/450.
  Check: 523/450 = 1.162222… ✓ (523 is prime, so 523/450 is in lowest terms).
  Even if the reader takes "1.16222…" as some other repeating pattern, any eventually-repeating decimal is rational.
- **D. √29**: 25 < 29 < 36, so 5 < √29 < 6 and 29 is not a perfect square (29 is prime, so it has no square factor
  either). The square root of a positive integer that is not a perfect square is irrational:
  √29 = 5.385164807134504… never terminates or repeats → **irrational**.

## Why each wrong option fails (as said in the video)
- A = 17/5 (terminating) · B = 0.2 = 1/5 (√ of a perfect square 0.2²) · C = 523/450 (repeating).

## Exam rule
√(n) is rational exactly when n is a perfect square (of a rational: 0.04 = 0.2², 4/9 = (2/3)²); otherwise irrational.
Terminating or repeating decimal → rational.

## Animation numbers
- Fraction machine: tickets A 17/5, B 1/5, C 523/450; D jams ("?" ticket, red lamp).
- B area model: 1 × 1 square in 10 × 10 cells; the 2 × 2 corner = 0.04 (4 of 100 cells), side 0.2.
- C conveyor: tiles 1 . 1 6 then yellow 2 tiles; 1000x = 1162.222…, 100x = 116.222…, tails cancel, 900x = 1046.
- Tiles: 29 unit squares → 5 × 5 = 25 + 4 left over; a 6 × 6 frame needs 36, 7 holes remain.
- Zoom: [5, 6] → [5.3, 5.4] → [5.38, 5.39] → [5.385, 5.386]; √29 = 5.385164807…
- Colours: rational / p/q blue, irrational / √29 pink, repeating digit yellow, wrong red.
