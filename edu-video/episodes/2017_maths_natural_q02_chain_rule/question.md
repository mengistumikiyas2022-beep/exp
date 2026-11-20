# 2017 E.C. Maths (Natural Science), Question 2 (internal notes; not for publishing)

**Question (verbatim):** Let $f(x) = (1 - 2x)^\frac{1}{2}$. Then what is the values of $f'(x)$?

- A. $\frac{1}{\sqrt{1 - 2x}}$
- B. $\frac{-1}{2} \sqrt{1 - 2x}$
- C. $\frac{1}{2} \sqrt{1 - 2x}$
- D. $-\frac{1}{\sqrt{1 - 2x}}$

**Manifest key:** D. **My answer:** D. Agrees with the key; confidence very high (one-line chain rule, checked numerically).

## Solution
Write $f = \sqrt{u}$ with $u = 1 - 2x$ (domain $x < \tfrac12$ for the derivative).
- Outer: $\frac{d}{du}\sqrt{u} = \frac{1}{2\sqrt{u}}$.
- Inner: $\frac{du}{dx} = -2$.
- Chain rule: $f'(x) = \frac{1}{2\sqrt{1-2x}} \cdot (-2) = -\frac{1}{\sqrt{1-2x}}$ → **D**. The 2s cancel, the minus stays.

Numerical check: at $x = 0$, $(f(0.0001) - f(-0.0001))/0.0002 = -1.0000$ and $-1/\sqrt{1} = -1$. At $x = -4$: slope $-1/3$.

## Why the other options fail (and the trap)
- **The trap:** taking only the outer derivative gives $\frac{1}{2\sqrt{1-2x}}$, which is not even listed. Students who then
  "half-remember" that a 2 cancels land on **A** $= \frac{1}{\sqrt{1-2x}}$: right size, wrong sign (the minus from the
  inner derivative $-2$ is lost). A positive slope is impossible: $f$ decreases everywhere on its domain.
- **B** $-\tfrac12\sqrt{1-2x}$: the exponent was not lowered (stays $+\tfrac12$, so the root is still "upstairs"). At
  $x = 0$ it gives $-\tfrac12$, but the true slope is $-1$.
- **C** $\tfrac12\sqrt{1-2x}$: same exponent mistake and no inner derivative at all; positive, so the sign check kills it.

## Animation numbers
- Two machines in series: $x \to [u = 1 - 2x] \to u \to [\sqrt{u}] \to f$, each with a gear whose angle is $-2\pi \cdot$
  (change of its output)/0.01, i.e. one full turn per 0.01 of change.
- Nudge at $x = 0$ by $dx = 0.01$: $u: 1.000 \to 0.980$ ($du = -0.020$, blue gear 2 turns the other way = × (−2)),
  $f: 1.000 \to 0.98995 \approx 0.990$ ($df \approx -0.010$, outer factor $1/(2\sqrt{1}) = \tfrac12$). $df/dx = \tfrac12 \cdot (-2) = -1$.
- Graph $y = \sqrt{1 - 2x}$ on $-4 \le x \le 0.5$ ($y$ from 3 down to 0). A tangent line slides from $x = -4$ to $x = 0.3$;
  the "slope" readout is a central difference (h = 1e-4) and matches $-1/\sqrt{1-2x}$: $-0.33 \to -1.58$, always negative.
- At $x = 0$: true tangent slope $-1$ (yellow) vs option B's value $-\tfrac12$ drawn as a red dashed line through $(0, 1)$.
- Exam rule: "derivative of the outside × derivative of the inside" (የውጩ × የውስጡ — ውስጡን አትርሱ!).

Source of the exam text: see the series manifest (internal only).
