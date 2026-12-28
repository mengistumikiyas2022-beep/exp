# 2017 E.C. Mathematics (Social), Question 9 (internal notes; not for publishing)

**Question (verbatim):** Dibabe was hired in an elementary school with a monthly salary of Birr 30,000. The agreement was to raise her salary every year by Birr 3,000. What is the total amount of money that Dibabe will earn at the end of the 8th year in Birr?

- A. 2,964,000
- B. 3,888,000
- C. 2,976,000
- D. 324,000

**Manifest key: none. My answer: B.**

## Solution
- The salary quoted is monthly, so the raise is to the monthly salary: year k pays 30,000 + 3,000(k − 1) per month.
- Monthly salaries: 30,000, 33,000, …, a₈ = 30,000 + 7 × 3,000 = 51,000 (arithmetic sequence, a₁ = 30,000, d = 3,000, n = 8).
- Sum of the eight monthly amounts: S₈ = 8/2 × (30,000 + 51,000) = 4 × 81,000 = 324,000.
- Each year has 12 months: total = 12 × 324,000 = **3,888,000 Birr. Answer B.**
- Check with annual salaries: 360,000, 396,000, …, 612,000 → 8/2 × (360,000 + 612,000) = 3,888,000 ✓.

## Why the others fail
- **D 324,000:** sums one month from each year; forgets × 12 (the main trap).
- **A 2,964,000:** = 8/2 × (2 × 360,000 + 7 × 3,000): treats the 3,000 as a raise to the *annual* salary (only 250 Birr a month).
- **C 2,976,000:** = 8/2 × (2 × 360,000 + 8 × 3,000): the same annual reading plus the formula slip n·d instead of (n − 1)·d.

## Numbers for the animation
- Staircase of 8 bars (years 1–8) at 30k, 33k, …, 51k per month; pair first + last = 81k (4 pairs, Gauss trick).
- 324,000 lands on the D chip, then "× 12 months" grid (8 years × 12 months) turns it into 3,888,000.
- Check bar: annual 360k → 612k, same total.

## ⚠️ Answer check
- No manifest key. The wording "raise her salary every year by Birr 3,000" is mildly ambiguous: B reads it as +3,000 on the
  monthly salary (the salary that was just stated), A reads it as +3,000 on the annual total. The distractors come in two
  families (D = B ÷ 12; C = A's reading with a formula slip), so the setter may have had either in mind. I teach B because the
  only salary named in the stem is monthly, so "her salary" most naturally means the monthly amount. Confidence about 70%.
  The video's why_ac cue states A's reading honestly (raise of only 3,000 a year).

## Q8 tease / Q10
- Q8's `next` cue is the generic stock line; nothing to match beyond the number.
- Q10 (no key): matrix invertibility; det = x − 4, so invertible for x ≠ 4 (option B). My `next` sub teases it.
