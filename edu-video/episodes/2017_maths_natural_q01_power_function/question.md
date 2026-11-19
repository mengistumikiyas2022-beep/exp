# 2017 E.C. Maths (Natural Science), Question 1 (internal notes; not for publishing)

**Question (verbatim):** Which one of the following function is NOT a power function?

- A. $f(x) = x^{-\frac{3}{5}}$
- B. $f(x) = \sqrt{2} x^{\frac{3}{2}}$
- C. $f(x) = \pi x^5$
- D. $f(x) = (\sqrt{3})^x$

**Answer: D** (matches the manifest key D).

## Solution
- Textbook definition (Grade 11/12): a **power function** is $f(x) = k\,x^{a}$ with $k$ and $a$ real constants
  ($k \neq 0$). The variable is in the **base**; the exponent is a fixed number, which may be negative or a fraction.
- A: $k = 1$, $a = -3/5$ → power function.
- B: $k = \sqrt{2}$, $a = 3/2$ → power function.
- C: $k = \pi$, $a = 5$ → power function (also a monomial).
- D: $(\sqrt{3})^x = 3^{x/2}$: constant base $\sqrt{3}$, the variable is in the **exponent** → exponential function, not a power function.

## Why the wrong options are tempting
- **A** is the usual trap: a negative fractional exponent "looks wrong", but any constant real exponent is allowed.
- **B / C**: irrational coefficients ($\sqrt{2}$, $\pi$) are just the constant $k$.
- D looks harmless because it contains the same "√3 and x" symbols, only x has moved up.

## Animation numbers
- Hook: $x^3$ vs $3^x$ (same symbols, x moved).
- Graph: $x^{3/2}$ (green, power) vs $(\sqrt{3})^x$ (orange, exponential) for $0 \le x \le 6$, $0 \le y \le 28$.
  They cross near $x \approx 2.48$ and exactly at $x = 3$ (both $3^{3/2} \approx 5.20$), so the narration says
  "x ሶስት አካባቢ" (around x = 3). At $x = 6$: $6^{1.5} \approx 14.70$ vs $(\sqrt{3})^6 = 27$. Each step of 1 multiplies
  the exponential by $\sqrt{3} \approx 1.73$.
- What-if: $x^{\sqrt{3}}$ is a power function (x in the base) while $(\sqrt{3})^x$ is exponential.

Source of the exam text: see the series manifest (internal only).
