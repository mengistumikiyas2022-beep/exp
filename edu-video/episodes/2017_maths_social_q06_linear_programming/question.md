# 2017 E.C. Maths (Social Science), Question 6 (internal notes; not for publishing)

**Question (verbatim from the series manifest):**
What are the maximum and minimum values respectively of $z = 3x + y$ subject to constraints
$\begin{cases} 3x + 2y \leq 20 \\ 2x - y \geq 4 \\ x \geq 0, y \geq 0 \end{cases}$?

- A. $20$ and $6$
- B. $40$ and $6$
- C. $16$ and $6$
- D. $18$ and $8$

**Answer: A (max 20, min 6).** The manifest has no key (social-science paper); I worked this out myself.

## ⚠️ Answer check
- No published key, so the answer is my own. Confidence: very high (≈ 98 %).
- Feasible region = triangle with corners (2, 0), (20/3, 0), (4, 4); z = 6, 20, 16 there → max 20, min 6. Only A has both.
- Numerical check: brute-force grid over 0 ≤ x ≤ 8 (step 0.002), 0 ≤ y ≤ 12 (step 0.02) of all feasible points gives
  max z = 19.998 (→ 20 at x = 20/3, y = 0) and min z = 6.000 (at (2, 0)). ✓
- The region is bounded (closed triangle), so both extremes exist; no ambiguity in the wording.
- `question.key` in script.json is set to "A" (my answer), as the earlier social-science episodes did; the manifest key stays null.

## Solution
Boundary lines: $3x + 2y = 20$ (intercepts (20/3, 0), (0, 10)) and $2x - y = 4$ (i.e. y = 2x − 4, through (2, 0) and (5, 6)).
- $3x + 2y \le 20$: the side containing the origin (below/left of the orange line).
- $2x - y \ge 4$: the side NOT containing the origin (below/right of the sky line); test (0,0): 0 ≥ 4 false.
- $x, y \ge 0$: first quadrant.
Corners:
- y = 0 with 2x − y = 4 → x = 2 → (2, 0)
- y = 0 with 3x + 2y = 20 → x = 20/3 → (20/3, 0)
- 3x + 2y = 20 and y = 2x − 4 → 3x + 4x − 8 = 20 → x = 4, y = 4 → (4, 4)
z = 3x + y: (2, 0) → 6 · (4, 4) → 16 · (20/3, 0) → 20. Max 20, min 6.
Iso-line view: 3x + y = k has slope −3, steeper than both boundaries (−3/2 and +2 the other way), so as k grows it
first meets the region at (2, 0) (k = 6), sweeps across (passing (4, 4) at k = 16 while the region still continues to
the right) and last leaves at (20/3, 0) (k = 20).

## Why the other options fail
- **C (16 and 6) — the trap.** 16 is z at the "nice" intersection corner (4, 4) of the two drawn lines. Students who
  evaluate only the intersection (or think the max must be at the line crossing) miss the corner (20/3, 0) on the
  x-axis, where z = 20 > 16. In the video the line 3x + y = 16 still has part of the region beyond it.
- **B (40 and 6).** 40 is twice the true maximum (e.g. reading the x-intercept of 3x + 2y = 20 as 40/3, or doubling).
  No feasible point gives 40: the line 3x + y = 40 lies entirely outside the region.
- **D (18 and 8).** Arithmetic slips: neither 18 nor 8 is z at any corner; 8 is not the minimum (z = 6 at (2, 0)) and
  18 is not the maximum.

## Animation choices
- Axes x ∈ [0, 8], y ∈ [0, 6] with a light grid, numbers at even ticks.
- Each constraint line drawn (orange 3x + 2y = 20, sky 2x − y = 4) with a legend row; the wrong side is greyed out with
  a hatch in the line's colour and a red ✗ ("crossed out").
- x, y ≥ 0: the axes flash teal; the remaining triangle fills teal with a glow.
- Corners: pink dots with coordinate labels; side panel derives them (y = 0 → 2x = 4; y = 0 → 3x = 20; substitution).
- Iso-line 3x + y = k (yellow), always redrawn from a ValueTracker, with the already-swept part of the region filling
  yellow and a live readout "3x + y = k". It touches (2, 0) at k = 6 ("min = 6"), crosses (4, 4) at k = 16 with the
  remaining piece outlined red ("ገና አላለቀም"), leaves (20/3, 0) at k = 20 ("max = 20"), then overshoots to 23 and back.
- Corner table: (2, 0) → 6 · (4, 4) → 16 · (20/3, 0) → 20, max/min boxed.
- Hook: the triangle with neutral tags "z = 16 ?" at (4, 4) and "z = 20 ?" at (20/3, 0) — same colour, neither marked.
- Colours: constraint 1 orange · constraint 2 sky · region teal · z / k yellow · corners pink · trap red.
