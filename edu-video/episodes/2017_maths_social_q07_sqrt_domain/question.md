# 2017 E.C. Maths (Social Science), Question 7 (internal notes; not for publishing)

**Question (verbatim from the series manifest):**
What is the domain of the function $f(x) = \sqrt{3 - x^2}$?

- A. $[\sqrt{3}, \infty)$
- B. $[-\sqrt{3}, \sqrt{3}]$
- C. $[-3, 3]$
- D. $(-\infty, \sqrt{3}] \cup [\sqrt{3}, \infty)$

**Answer: B, $[-\sqrt{3}, \sqrt{3}]$.** The manifest has no key (social-science paper); I worked this out myself.

## ⚠️ Answer check
- No published key, so the answer is my own. Confidence: very high (≈ 99 %).
- Real square root needs a non-negative radicand: $3 - x^2 \ge 0 \iff x^2 \le 3 \iff |x| \le \sqrt{3}$.
  Both endpoints give $f(\pm\sqrt3) = 0$, so they are included: closed interval $[-\sqrt3, \sqrt3]$. Only B matches.
- Numerical check: over a grid x ∈ [−5, 5] step 0.0001, the set where 3 − x² ≥ 0 runs from −1.7320 to 1.7320 = ±√3. ✓
- Option D as printed, $(-\infty, \sqrt3] \cup [\sqrt3, \infty)$, is all of ℝ (probably a typo for $(-\infty, -\sqrt3] \cup [\sqrt3, \infty)$,
  the set where $3 - x^2 \le 0$, i.e. the inequality flipped). Either reading is wrong: both contain x = 2, where
  3 − 4 = −1 < 0. The video only uses that test value, so it is correct under both readings and does not comment on the typo.
- `question.key` in script.json is set to "B" (my answer), as the earlier social-science episodes did; the manifest key stays null.

## Solution
$f(x) = \sqrt{3 - x^2}$ is defined (as a real number) exactly when $3 - x^2 \ge 0$.
$x^2 \le 3 \Rightarrow -\sqrt3 \le x \le \sqrt3$ (≈ −1.73 … 1.73). Domain $= [-\sqrt3, \sqrt3]$.
Graphically: $y = 3 - x^2$ is a downward parabola with vertex (0, 3) and x-intercepts ±√3; it is ≥ 0 only between the
intercepts. And $y = \sqrt{3 - x^2}$ itself is the upper half of the circle $x^2 + y^2 = 3$ (radius √3), which only exists
for $-\sqrt3 \le x \le \sqrt3$.

## Why the other options fail
- **C ([−3, 3]) — the trap.** Students go from $x^2 \le 3$ to $x \le 3$ (forgetting to take the square root) and make it
  symmetric. Test x = 3: 3 − 9 = −6, √(−6) is not real.
- **A ([√3, ∞)).** Only one side, and the wrong side: it misses x = 0 (where f(0) = √3 is fine) and contains x = 2
  (√(−1)). Typically from solving $x^2 \ge 3$ and keeping only the positive branch.
- **D ((−∞, √3] ∪ [√3, ∞)).** As printed it is all real numbers; as probably intended it is $|x| \ge \sqrt3$ (inequality
  flipped). Either way it contains x = 2 → √(−1).
- Exam tip used in the video: plugging in x = 2 alone eliminates A, C and D.

## Animation choices
- Hook: number line −3 … 3 with ticks at −3, −√3, 0, √3, 3 and two neutral white brackets [−√3, √3] and [−3, 3], each
  with a yellow "?". Subtitle colours: no interval is coloured anywhere (B must not stand out before the reveal).
- Rule: √(−1) ✗ next to √(3 − x²) whose radicand turns yellow with a brace "3 − x² ≥ 0".
- Slider (equal-unit axes, x ∈ [−2.8, 2.8], y ∈ [−3.3, 3.5]): a bar of height 3 − x² at x = 0 → 1 → 2 with live
  readouts x and 3 − x² and a ✓/✗; teal while ≥ 0, red at x = 2 (−1) with a "√−1 ✗" tag.
- Parabola y = 3 − x²: teal between ±√3, red outside; area above the axis shaded teal, the lower half-plane tinted red "< 0 ✗".
- Roots: pink dots and labels ±√3, panel 3 − x² = 0 → x² = 3 → x = ±√3 ≈ ±1.73; domain segment lit thick teal on the x-axis.
- Algebra panel: 3 − x² ≥ 0 → x² ≤ 3 (red struck-out "x ≤ 3" = the trap) → boxed −√3 ≤ x ≤ √3.
- Semicircle: parabola dimmed, f(x) drawn violet as the upper half of x² + y² = 3 with radius √3; ✗ marks outside the domain.
- Colours: radicand yellow · allowed/domain teal · negative red · roots pink · f(x) violet.
