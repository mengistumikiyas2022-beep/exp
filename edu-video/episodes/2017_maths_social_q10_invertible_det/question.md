# 2017 E.C. Mathematics (Social), Question 10 (internal notes; not for publishing)

**Question (verbatim):** For what value of $x$ is the matrix $\begin{pmatrix} 1 & 0 & 1 \\ 2x+1 & 3 & 0 \\ 1 & -1 & x \end{pmatrix}$ invertible?

- A. $\{x \in \mathbb{R}: x \neq -1\}$
- B. $\{x \in \mathbb{R}: x \neq 4\}$
- C. $\{x \in \mathbb{R}: x \neq 0\}$
- D. $\{x \in \mathbb{R}: x \neq 3\}$

**Manifest key: none. My answer: B.** (`question.key` in script.json stays null, copied verbatim like Q9.)

## Solution
- A square matrix is invertible ⇔ its determinant ≠ 0.
- Expand along row 1 (its middle entry is 0):
  det = 1·det(3 0; −1 x) − 0·(…) + 1·det(2x+1 3; 1 −1)
      = 1·(3x − 0) + 1·((2x+1)(−1) − 3·1)
      = 3x − 2x − 1 − 3 = **x − 4**.
- det = 0 ⇔ x = 4, so the matrix is invertible exactly for x ≠ 4. **Answer B.**
- Checked numerically (python): x = −1 → −5, 0 → −4, 3 → −1, 4 → 0, 5 → 1, 10 → 6 (linear, slope 1, zero at 4).
- Direct check at x = 4: rows (1, 0, 1), (9, 3, 0), (1, −1, 4): 1·(12 − 0) + 1·(−9 − 3) = 0 ✓.

## Why the others fail
- **A x ≠ −1:** at x = −1, det = −5 ≠ 0, so the matrix IS invertible there; excluding −1 is wrong.
- **C x ≠ 0 (the trap):** multiplying only the diagonal 1·3·x = 3x (valid only for triangular matrices) suggests x ≠ 0;
  at x = 0, det = −4 ≠ 0.
- **D x ≠ 3:** at x = 3, det = −1 ≠ 0. (A likely slip: dropping the "+1" of 2x + 1 gives x − 3.)

## Numbers / visuals for the animation
- Matrix with row 1 highlighted; the 0 entry fades (its term vanishes). Cross out row 1/column 1 → 2×2 minor (3 0; −1 x) = 3x;
  cross out row 1/column 3 → minor (2x+1 3; 1 −1) = −2x − 4. Sum → x − 4.
- Live readout: x slider from −2 to 6 with det = x − 4 shown as a line; it hits 0 only at x = 4 (red ✗ "singular").
  Pins at x = −1, 0, 3 show −5, −4, −1 (all ≠ 0 → those options fail).

## ⚠️ Answer check
- No manifest key. The computation is unambiguous; confidence very high (≈ 99 %).

## Q11 tease
- Q11 (no key): sphere of radius 25 cm, surface area 4πr² = 4π·625 = 2500π cm² → B. (Option D "1250 sphere" is garbled.)
  My `next` sub: "ቀጣይ ክፍል፦ ጥያቄ 11 — የኳስ (sphere) surface area".
