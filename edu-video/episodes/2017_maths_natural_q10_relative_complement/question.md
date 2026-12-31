# 2017 E.C. Mathematics (Natural), Question 10 (internal notes; not for publishing)

**Question (verbatim from the series manifest, option D restored):** Let $A = \{x|1 \leq x \leq 10\}$ and $B = \{x|-1 \leq x \leq 10\}$ be two sets of real numbers. What is the relative complement of $A$ with respect to $B$?

- A. $\{x|-1 \leq x \leq 0\}$
- B. $\emptyset$
- C. $\{x|-1 \leq x \leq 1\}$
- D. $\{x|-1 \leq x < 1\}$  (manifest text: `$\{x|-1 \leq x` — truncated)

**Manifest key: D. My answer: D (agrees).**

## Solution
- The relative complement of A with respect to B is B \ A (also written B − A) = {x | x ∈ B and x ∉ A}.
- B = [−1, 10], A = [1, 10]; A ⊂ B.
- Remove [1, 10] from [−1, 10]: what is left is [−1, 1). The point 1 satisfies 1 ≤ 1 ≤ 10, so 1 ∈ A and it is removed;
  −1 is not in A, so it stays.
- B \ A = {x | −1 ≤ x < 1}. **Answer D.**

## Why the others fail
- **A:** {−1 ≤ x ≤ 0} misses everything in (0, 1), e.g. 0.5 ∈ B and 0.5 ∉ A, so 0.5 must be in B \ A.
- **B:** ∅ is A \ B (the complement of B relative to A), because A ⊂ B. Mixing up the order gives B.
- **C (the trap):** {−1 ≤ x ≤ 1} includes x = 1, but 1 ∈ A, so it cannot be in B \ A. C and D differ only at the endpoint.

## Numbers / visuals for the animation
- Number line from −2 to 11. B as a blue bar [−1, 10] with filled dots; A as an orange bar [1, 10] with filled dots.
- "Remove A": the orange bar lifts off and takes the blue segment under it, including the dot at 1 (which flips to an open
  circle ○ on the remaining piece). Left: blue [−1, 1) with ● at −1, ○ at 1.
- Endpoint probes: x = 1 (1 ∈ A → out), x = −1 (−1 ∉ A → stays), x = 0.5 (in, kills option A).
- Option B: swap the roles (A \ B) → everything lifts off → ∅.
- Narration says "ስብስብ ኤ / ስብስብ ቢ" for the sets and "ምርጫ ኤ / ምርጫ ሲ" for options, because the letters clash.

## ⚠️ Answer check
- **Option D was restored.** In the manifest, D stops at `$\{x|-1 \leq x` (unclosed `$`, would also break typesetting).
  An HTML "<" in the source swallowed the rest, the same failure as maths_social Q2's option B. `script.json` restores it as
  `$\{x|-1 \leq x < 1\}$`, the only reading consistent with the key D and with the C/D endpoint contrast. Exact paper wording of
  the tail is not certain; the meaning is. Confidence in the answer: very high.

## Q11 tease
- Q11 (key D): f(x) = x³ − 3x² + 3 on (−2, 3); f'(x) = 3x(x − 2) → local max (0, 3), local min (2, −1) → D.
  Note for the Q11 agent: option A's "(−2, −27)" is not even on the curve (f(−2) = −17), and the interval is open, so no endpoint extrema.
  My `next` sub: "ቀጣይ ክፍል፦ ጥያቄ 11 — local minimum እና local maximum".
