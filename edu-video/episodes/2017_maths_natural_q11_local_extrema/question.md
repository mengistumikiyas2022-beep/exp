# 2017 E.C. Mathematics (Natural), Question 11 (internal notes; not for publishing)

**Question (verbatim):** Consider the function $f(x) = x^3 - 3x^2 + 3$ on $(-2, 3)$. Then which of the following point is local minimum and local maximum of $f(x)$ respectively?

- A. $(-2, -27)$ and $(0, 3)$
- B. $(0, 3)$ and $(2, -1)$
- C. $(3, 3)$ and $(-2, -27)$
- D. $(2, -1)$ and $(0, 3)$

**Manifest key: D. My answer: D (agrees).**

## Solution
- f'(x) = 3x² − 6x = 3x(x − 2) = 0 ⇒ x = 0 or x = 2, both inside the open interval (−2, 3).
- f''(x) = 6x − 6: f''(0) = −6 < 0 ⇒ local maximum at x = 0; f''(2) = 6 > 0 ⇒ local minimum at x = 2.
  (Sign chart agrees: f' > 0 on (−2, 0), < 0 on (0, 2), > 0 on (2, 3).)
- f(0) = 3, f(2) = 8 − 12 + 3 = −1. Local min (2, −1), local max (0, 3).
- Asked "local minimum and local maximum, respectively" ⇒ (2, −1) and (0, 3). **Answer D.**
- Checked numerically: f(−2) = −17, f(0) = 3, f(2) = −1, f(3) = 3.

## Why the others fail
- **A:** (−2, −27) is not on the curve (f(−2) = −17), and x = −2 is an endpoint excluded from the open interval anyway.
- **B (the trap):** the right two points in the wrong order (max first, min second).
- **C:** x = 3 and x = −2 are endpoints, not in (−2, 3); (−2, −27) again is not on the curve. (3, 3) is on the curve but
  would only matter for absolute extrema on a closed interval.

## Numbers / visuals for the animation
- Axes x ∈ [−2.5, 3.5], y ∈ [−18, 5] (or clip at y ≈ −6 with an arrow down to −17 at the open end); curve drawn on the
  open interval with hollow endpoints ○ at (−2, −17) and (3, 3).
- Tangent-line slider with live f'(x) readout; horizontal tangents at x = 0 (hill, max, red) and x = 2 (valley, min, blue).
- f'' sign chips: "f''(0) = −6 ⇒ ∩" and "f''(2) = 6 ⇒ ∪".
- "respectively" order bar: [min | max] slots filled (2, −1) then (0, 3); B's swapped order flips with a red ✗.

## ⚠️ Answer check
- Answer is unambiguous (D). Paper quirks: "which of the following point is" (grammar), and option A/C's point (−2, −27) is
  not on the curve; both are distractors only and do not affect the answer. Confidence very high.

## Q12 tease
- Q12 (key B): class midpoint of the fourth class (30–39) of a grouped frequency table = (30 + 39)/2 = 34.5.
  Note for the Q12 agent: the manifest stem has the table flattened ("X0–910–19…f43652"); it needs to be rebuilt as a table.
  My `next` sub: "ቀጣይ ክፍል፦ ጥያቄ 12 — የ grouped frequency table class midpoint".
