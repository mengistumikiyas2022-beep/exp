# 2017 E.C. Mathematics (Natural), Question 9 (internal notes; not for publishing)

**Question (verbatim):** Let $f(x) = x^3 + 2x + 1$ and $g(x) = x^2 + 1$ be given two polynomial functions. Then which of the following is true?

- A. $\frac{f(x)}{g(x)} = \frac{x^2 + 1}{x - 1}$
- B. $f(x) + g(x) = x^3 + x^2$
- C. $f(x) - g(x) = x^3 - x^2 + 2x$
- D. $f(x) g(x) = x^5 + x^3 + x^2 - 2x - 1$

**Manifest key: C. My answer: C (agrees).**

## Solution
Align by powers: f = x³ + 0x² + 2x + 1, g = x² + 1.
- f + g = x³ + x² + 2x + 2.
- f − g = x³ + 0x² + 2x + 1 − x² − 1 = **x³ − x² + 2x**. **Answer C.**
- f·g = x⁵ + x³ + 2x³ + 2x + x² + 1 = x⁵ + 3x³ + x² + 2x + 1.
- f ÷ g: x³ + 2x + 1 = x(x² + 1) + (x + 1), so f/g = x + (x + 1)/(x² + 1).

## Why the others fail
- **A:** at x = 0, f/g = 1/1 = 1 but (0 + 1)/(0 − 1) = −1. (True quotient is x + (x + 1)/(x² + 1).)
- **B:** drops the 2x and the constant 2 (true sum x³ + x² + 2x + 2).
- **D:** wrong product; e.g. the constant term is (+1)(+1) = +1, not −1, and the x³ coefficient is 3. True product
  x⁵ + 3x³ + x² + 2x + 1.

## Numbers for the animation
- Column layout with a 0x² placeholder; colour by power (x³ blue, x² orange, x green, constants grey).
- Subtraction: flip signs of g's row, +1 and −1 cancel with a puff.
- Spot checks: x = 0 (f = 1, g = 1, f/g = 1 vs A's −1); x = 1 (f = 4, g = 2, f − g = 2; C gives 1 − 1 + 2 = 2 ✓).
- Product check: constant term 1 × 1 = +1 vs D's −1.

## Q8 tease / Q10
- Q8's `next` cue is the generic stock line; nothing to match beyond the number.
- Q10: relative complement of A in B (B \ A = {x | −1 ≤ x < 1}); my `next` sub teases it. Note for the Q10 agent: the manifest's
  option D text looks truncated ("$\{x|-1 \leq x").
