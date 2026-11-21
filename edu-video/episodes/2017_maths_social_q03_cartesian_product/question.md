# 2017 E.C. Maths (Social Science), Question 3 (internal notes; not for publishing)

**Question (verbatim from the series manifest):**
Let $A = \{1,2\}$ and $B = \{1,3\}$ be sets. Then which one of the following Cartesian products is correct?

- A. $B\times A = \{(1,1),(3,1),(1,2),(3,2),(2,3)\}$.
- B. $B\times B = \{(1,1),(1,3),(3,3),(2,3)\}$.
- C. $A\times B = \{(1,1),(1,3),(2,1),(2,3),(3,2)\}$.
- D. $A\times A = \{(1,1),(2,2),(2,1),(1,2)\}$.

**Answer: D.** The manifest has no key (social-science paper); I worked this out myself.

## ⚠️ Answer check
- No published key, so the answer is my own. I checked every listed pair of every option against the true product
  (table below). Exactly one option (D) equals its product; A, B and C each contain a pair that cannot be in it.
- Confidence: very high (≈ 99 %). The only possible objection to D is that its pairs are not listed in "row order"
  ((2,2) before (2,1)); but a set is determined by its elements, so listing order is irrelevant. The video says this
  explicitly (cue `order`) because it is the second trap.
- `question.key` in script.json is set to "D" (my answer), as Q1/Q2 did; the manifest key stays null.

| option | product | true product (n = 2·2 = 4)       | listed (n)  | pairs that do not belong          | missing |
|--------|---------|----------------------------------|-------------|-----------------------------------|---------|
| A      | B×A     | {(1,1),(1,2),(3,1),(3,2)}        | 5           | (2,3): 2 ∉ B and 3 ∉ A            | none    |
| B      | B×B     | {(1,1),(1,3),(3,1),(3,3)}        | 4           | (2,3): 2 ∉ B                      | (3,1)   |
| C      | A×B     | {(1,1),(1,3),(2,1),(2,3)}        | 5           | (3,2): 3 ∉ A and 2 ∉ B            | none    |
| D      | A×A     | {(1,1),(1,2),(2,1),(2,2)}        | 4           | none                              | none    |

Element-by-element:
- A: (1,1) ✓ (1∈B, 1∈A) · (3,1) ✓ · (1,2) ✓ · (3,2) ✓ · (2,3) ✗. Four correct pairs + one intruder → 5 ≠ 4.
- B: (1,1) ✓ · (1,3) ✓ · (3,3) ✓ · (2,3) ✗ (2 ∉ B). The count is right (4) but (3,1) is missing — the count check alone
  does not kill B; the "first element from the first set" check does.
- C: (1,1) ✓ · (1,3) ✓ · (2,1) ✓ · (2,3) ✓ · (3,2) ✗ (it looks like B×A's (3,2) leaked in). 5 ≠ 4.
- D: (1,1) ✓ · (2,2) ✓ · (2,1) ✓ · (1,2) ✓, all distinct, 4 = n(A)² → D = A×A.

## Solution
$A\times B = \{(a,b) : a\in A,\ b\in B\}$: the first entry always comes from the first set, the second from the second
set, and $n(A\times B) = n(A)\cdot n(B)$. Here every product has $2\cdot 2 = 4$ pairs, so A and C (5 pairs) fail at
once; B has 4 pairs but contains (2,3) with 2 ∉ B (and lacks (3,1)); D lists exactly A×A.

The trap: C contains all four correct pairs of A×B, so a student who only checks "are the right pairs there?" picks C.
Second trap: D's list "looks shuffled", so a student who expects (1,1),(1,2),(2,1),(2,2) rejects the right answer.

## Animation choices
- Ordered pair = a two-seat car facing left: seat 1 (front, orange) = element of the first set, seat 2 (blue) = element
  of the second set. Colour by ROLE (first/second), not by set name, because 1 is in both A and B.
- Product = a parking grid, first set's elements down the side (orange), second set's across the top (blue); each
  cell is one pair. A×B grid: rows 1, 2; columns 1, 3 → cells (1,1),(1,3),(2,1),(2,3).
- Count: braces n(A) = 2, n(B) = 2, live counter of cells 0 → 4, then n(A×B) = n(A)·n(B) = 2·2 = 4.
- Quick check board: all four options with their pair counts; A and C (5) are struck out at once.
- Option checks: each listed pair's car is born on its glyph in the option text and drives to its cell; a pair with
  no cell hits the fence's right side and bounces away in red with "2 ∉ B, 3 ∉ A" etc. A and C side by side
  (B×A and A×B grids), then B on B×B (intruder (2,3), empty dashed cell (3,1)), then D on A×A (4/4, all cells green).
- Order: D's list re-sorts itself into {(1,1),(1,2),(2,1),(2,2)} ("{ } ignores order"), then two cars whose digits
  swap seats: (1,2) ≠ (2,1) ("( ) keeps order").
- Hook: the B×A lot full with its four correct cars and the intruder (2,3) stopping at the fence with "?".

## Layout notes
- The option letters A–D clash with the set names A, B; the narration always says "ምርጫ ኤ" for an option.
- TikTok: the verbatim stem has its own screen, then a short head line with the sets plus the four options, each
  option on two lines (lhs, then the set) so the LaTeX stays readable on a phone.
