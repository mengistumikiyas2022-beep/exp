# 2017 E.C. Maths (Social Science), Question 1 (internal notes; not for publishing)

**Question (verbatim):** Consider the figure shown below.
[figure: `figure_q1.webp` in this folder, downloaded from the manifest's IMG url]
If $m(\angle BAE) = 50^\circ$ and $m(\angle CBD) = 80^\circ$, then $m(\widehat{BXE})$ is equal to:

- A. $65^\circ$
- B. $20^\circ$
- C. $60^\circ$
- D. $30^\circ$

**Answer: C (60°)**. The manifest has no key; I worked this out myself.

## What the figure shows
- A circle with B and C at the top, D at the bottom right and E at the left-bottom.
- X is a point on the minor arc BE, the arc that faces A.
- A is outside the circle. Segments A–B–C and A–E–D are two **secants** from A, and BD is a chord.
- The drawing is a rough hand sketch. The lines are slightly curved, but A, B, C and A, E, D are meant to be collinear (secants).

## Solution 1: inscribed angle, then the external-secant theorem
- ∠CBD is an inscribed angle that subtends arc CD (the arc not containing B), so arc CD = 2 × 80° = 160°.
- The angle between two secants drawn from an external point is half the difference of the intercepted arcs: ∠A = ½(arc CD − arc BXE).
- 50 = ½(160 − x), so x = **60°**.

## Solution 2 (check): exterior angle of △ABD
- A, B, C are collinear, so ∠CBD is the exterior angle of △ABD at B.
- 80° = ∠BAD + ∠BDA = 50° + ∠BDA, so ∠BDA = ∠BDE = 30°.
- ∠BDE is inscribed and subtends arc BXE, so arc BXE = 60°. This agrees with Solution 1.

## ⚠️ Answer check
- No published key; my answer is C, 60°.
- Confidence: high (about 95%). Two independent methods agree, and the figure was redrawn exactly to these numbers.
- The only assumption is that A–B–C and A–E–D are straight lines (secants), which is standard for this figure type.
  The wording "m(BXE arc)" denotes the measure of the minor arc through X.

## Why the wrong options fail
- **D 30°**: this is ∠BDE, the inscribed angle, not the arc. Students forget to double it. This is the main trap.
- **A 65°**: (80 + 50)/2, adding the angles instead of using the arc-difference rule.
- **B 20°**: from a wrong formula (e.g. 2·50 − 80); no valid reasoning gives 20°.

## Animation numbers (exact drawing)
- Points on the circle, in degrees: B 150°, X 180°, E 210°, C 80°, D −80°.
  - This gives arc BE = 60°, arc CD = 160° and arc BC = arc DE = 70°.
  - A lies on the horizontal axis at x = −1.938 r, so ∠A = 50.0° and ∠CBD = 80.0°.
- Colours:
  - secants: blue
  - 50° angle at A: yellow
  - ∠CBD and arc CD: pink
  - arc BXE and ∠BDE: green
  - chord BD: violet

Source of the exam text: see the series manifest (internal only).
