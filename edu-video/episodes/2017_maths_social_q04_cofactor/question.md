# 2017 E.C. Maths (Social Science), Question 4 (internal notes; not for publishing)

**Question (verbatim from the series manifest):**
Consider the matrix $\begin{pmatrix} 2 & -3 & 1 \\ 0 & -1 & \pi \\ 3 & 1 & 4 \end{pmatrix}$. What is the cofactor of entry $\pi$?

- A. $7$
- B. $-11$
- C. $-11\pi$
- D. $-7\pi$

**Answer: B (−11).** The manifest has no key (social-science paper); I worked this out myself.

## ⚠️ Answer check
- No published key, so the answer is my own. Confidence: very high (≈ 99 %). The definition is standard
  (Grade 12 / Grade 11 textbook): the cofactor of $a_{ij}$ is $C_{ij} = (-1)^{i+j} M_{ij}$, where the minor $M_{ij}$ is
  the determinant left after deleting row $i$ and column $j$. The entry itself never appears in its own cofactor.
- The only way to defend C would be to confuse "cofactor" with "entry × cofactor" ($a_{ij}C_{ij}$, the entry's term in
  the Laplace expansion). That is not what "cofactor of entry π" means, so C is wrong; the video says this explicitly.
- `question.key` in script.json is set to "B" (my answer), as Q1–Q3 did; the manifest key stays null.

## Solution
π sits in row 2, column 3. Delete row 2 and column 3:

$M_{23} = \det\begin{pmatrix} 2 & -3 \\ 3 & 1 \end{pmatrix} = 2\cdot 1 - (-3)\cdot 3 = 2 + 9 = 11.$

Sign: $(-1)^{2+3} = -1$ (π's square is "−" on the $+-+ / -+- / +-+$ chessboard), so $C_{23} = -11$.

Check by expansion along row 2: $\det = 0\cdot C_{21} + (-1)\cdot C_{22} + \pi\cdot C_{23}$, with
$C_{22} = +\det\begin{pmatrix}2&1\\3&4\end{pmatrix} = 5$, so $\det = -5 - 11\pi$. Direct Sarrus:
$2(-4-\pi) - (-3)(0-3\pi) + 1(0+3) = -8 - 2\pi - 9\pi + 3 = -5 - 11\pi$ ✓ (consistent with $C_{23} = -11$).

## Where the wrong options come from
- **C (−11π)** = π × C₂₃: the entry's *term* (its contribution) in the determinant expansion, not its cofactor.
  The main trap: "π is in the question, so π must be in the answer".
- **A (7)**: lose the double negative in the minor: $2\cdot 1 - (-3)\cdot 3$ written as $2 - 9 = -7$; then the sign
  $(-1)^{5}$ is applied correctly → $+7$. (Clean, plausible slip.)
- **D (−7π)** = π × (−7): the same slipped minor, multiplied by the entry (and no cofactor sign). It is less clean — it
  needs two mistakes (the lost double negative + multiplying by π, sign skipped / or equivalently −π × A). The video
  says "D carries both mistakes". Pattern of the options: two pairs {−11, −11π} and {7, −7π}.

## Animation choices
- 3×3 matrix as tiles in parentheses; π tile yellow; "row 2" / "column 3" labels.
- Two red laser bars slide in (row from the left, column from the top); crossed tiles fade to 25 %.
- The 4 survivors fly (arc) into a blue 2×2 block with determinant bars, "M₂₃ =".
- Purple arrow 2·1 = 2 (main diagonal), orange arrow (−3)·3 = −9 (anti-diagonal); formula
  M₂₃ = 2·1 − (−3)·3 = [live readout]; "−(−9) = +9" pops and the −9 under the formula turns into +9; readout 2 → 11.
- Sign chessboard fades in over the 3×3 (green +, pink −, diagonal wave); π's square shows "−", which flies into
  C₂₃ = (−1)^{2+3}·M₂₃ = (−1)·11 = −11 (green box).
- Trap C: π tile flies in: π × (−11) = −11π in red, "C = term, not cofactor"; then row-2 expansion
  0·C₂₁ + (−1)·C₂₂ + π·C₂₃ with π·C₂₃ braced (= −11π, π's share) and only C₂₃ boxed green (cofactor = −11).
- A/D: 2·1 − (−3)·3 → slipped 2 − 9 = −7 (crossed "−", note −(−9) ≠ −9) vs correct 2 + 9 = 11 ✓; −7 branches into
  −(−7) = 7 (A) and π × (−7) = −7π (D).
- Colours: π yellow · lasers red · minor blue · diagonals purple / orange · + green / − pink · cofactor green · term red.
