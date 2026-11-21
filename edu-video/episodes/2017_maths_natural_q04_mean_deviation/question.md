# 2017 E.C. Maths (Natural Science), Question 4 (internal notes; not for publishing)

**Question (verbatim):** Consider the following data: 1, 3, 7, 9, 11, 13, 18, 28. Then the coefficient of mean
deviation about the median is equal to:

- A. 1/4
- B. 8/5
- C. 5/8
- D. 1/2

**Manifest key:** C. **My answer:** C. Agrees with the key; confidence very high.

## Solution
- The data are already sorted; n = 8 (even), so median = (4th + 5th)/2 = (9 + 11)/2 = **10**.
- |x − 10| = 9, 7, 3, 1, 1, 3, 8, 18 → Σ = **50**.
- Mean deviation about the median MD = 50 / 8 = **6.25**.
- Coefficient of MD = MD / median = 6.25 / 10 = 0.625 = **5/8** → C.

## Why the other options fail
- **B (8/5):** the reciprocal — median ÷ MD = 10 / 6.25 = 1.6. The tempting trap: same two numbers, wrong way up.
  Sanity check: here MD (6.25) < median (10), so the coefficient must be below 1.
- **A (1/4):** no clean mistake produces it. Checked: MD about the mean ÷ mean = 6.3125 / 11.25 ≈ 0.561;
  MD about the median ÷ mean = 6.25 / 11.25 = 5/9; Σ|x−10|/(n−1) ÷ 10 ≈ 0.714; MD ÷ range = 6.25/27 ≈ 0.23. Plain distractor.
- **D (1/2):** also no clean source. Closest is the mean-based coefficient ≈ 0.56 (mean 11.25, Σ|x − 11.25| = 50.5,
  MD = 6.3125) or a quartile-based coefficient ≈ 0.51 ((15.5 − 5)/(15.5 + 5) with Q1 = 5, Q3 = 15.5), neither exactly 1/2.
  The video says only: "even using the mean it is ≈ 0.56, not 1/2".

## Animation numbers
- Number line 0–30; dots at 1, 3, 7, 9, 11, 13, 18, 28 (one hue each).
- Median walkers: 3 steps in from both ends (1|28, 3|18, 7|13 crossed off), meet on 9 and 11 → flag at 10.
- Distance bars in 8 lanes with live lengths 9, 7, 3, 1, 1, 3, 8, 18; stacked bar 0–50 with live Σ header.
- ÷ 8: 7 dividers at multiples of 6.25 → 8 green pieces labelled 6.25 (= MD).
- Coefficient: 6.25 (green) / 10 (yellow); ratio bars cut into 1.25 blocks: 5 blocks over 8 blocks → 0.625 = 5/8.
- Flip: numerator/denominator swap on arcs → 10/6.25 = 1.6 = 8/5, red, "median ÷ MD ✗ B".
- Colours: median yellow, distances one hue per point, MD green, wrong red.

Source of the exam text: see the series manifest (internal only).
