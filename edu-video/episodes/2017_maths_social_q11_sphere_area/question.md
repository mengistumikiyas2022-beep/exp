# 2017 E.C. Mathematics (Social), Question 11 (internal notes; not for publishing)

**Question (verbatim):** What is the surface area (in cm$^2$) of leather material required to make a spherical shape ball of radius 25cm?

- A. $625\pi$
- B. $2500\pi$
- C. $100\pi$
- D. $1250\ sphere$

**Manifest key: none. My answer: B.** (`question.key` in script.json stays null, copied verbatim like Q10.)

## Solution
- Leather needed = the outer surface of the ball = surface area of a sphere, S = 4πr².
- r = 25 cm ⇒ r² = 625 ⇒ S = 4π · 625 = 2500π cm² (≈ 7854 cm², about 0.785 m²). **Answer B.**
- Checked numerically: 4π·25² = 7853.98… = 2500π.

## Why the others fail
- **A (the trap):** 625π = πr², the area of one flat great circle; a sphere's surface is four of those.
- **C:** 100π = 4πr (forgot to square r); also has the wrong units (cm, not cm²).
- **D:** "1250 sphere" has no π, so as written it is not even a number of cm² in the same form. 1250 = 2r²; 1250π would be
  2πr², the curved surface of a hemisphere (half the ball) only.

## Numbers / visuals for the animation
- Ball of radius 25 cm with a radius arrow; "peel" the surface into 4 great-circle discs of area πr² = 625π each
  (orange-peel picture) → 4 × 625π = 2500π.
- Live readout: r² = 625 → × 4π → 2500π ≈ 7854 cm².
- Why-wrong chips: A = one disc only, C = 4πr (r not squared), D = no π / half ball.

## ⚠️ Answer check
- **No manifest key.** Computation is unambiguous: 4πr² = 2500π cm² → B. Confidence very high (≈ 99 %).
- **Option D looks broken on the paper/manifest:** "$1250\ sphere$" (the word "sphere" where π or a unit should be).
  Kept verbatim in `question.options.D`; narration reads it as "1250" and the why-cue treats it as "no π; 1250π would be
  only half the ball (2πr²)". It does not affect the answer.

## Q12 tease
- Q12 (no key): Mr. Bekele's two investments as a linear programme. Constraints from the wording: total one million
  (x + y ≤ 1,000,000, or = if fully invested), x ≥ 50,000, y ≤ 300,000, x, y ≥ 0 → D among the options
  (B has x + y ≥ 1,000,000). For the Q12 agent to verify.
  My `next` sub: "ቀጣይ ክፍል፦ ጥያቄ 12 — የ investment ችግርን በ linear programming መግለጽ".
