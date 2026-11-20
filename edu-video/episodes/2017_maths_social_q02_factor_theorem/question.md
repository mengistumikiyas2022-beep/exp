# 2017 E.C. Maths (Social Science), Question 2 (internal notes; not for publishing)

**Question (verbatim from the series manifest, option B restored):**
Let $f(x)$ be a polynomial of degree at least 1, $g(x)$ be a non-zero polynomial and $c \in \mathbb{R}$.
Which of the following states the Factor Theorem?

- A. $f(c) = 0$ if and only if $x - c$ is a factor of $f(x)$.
- B. For distinct real numbers $a$ and $b$, if $f(a)f(b) < 0$, then there is a $c$ between $a$ and $b$ such that $f(c) = 0$.
- C. There exist polynomials $q(x)$ and $r(x)$ such that $f(x) = g(x)q(x) + r(x)$.
- D. If $f(x)$ is divided by $x - c$, then the remainder is $f(c)$.

**Answer: A.** The manifest has no key (social-science paper); I worked this out myself.

## ⚠️ Answer check
- **Option B was restored.** In the manifest, B stops at "For distinct real numbers $a$ and $b$, if $f(a)f(b)". An HTML
  "<" in the source swallowed the rest. It is clearly the Location Theorem (intermediate value property for polynomials),
  so `script.json` restores it as "…if $f(a)f(b) < 0$, then there is a $c$ between $a$ and $b$ such that $f(c) = 0$."
  The exact wording of the tail on the paper is not certain; the meaning is. This changes nothing about the answer.
- No doubt about the answer itself: confidence very high (about 99%). A is the textbook statement of the Factor Theorem
  (Ethiopian Grade 11/12 maths, "polynomial functions" unit), including the "if and only if".
- `question.key` in script.json is set to "A" (my answer), as Q1 did; the manifest's key stays null.

## Solution
- **A — Factor Theorem.** If $x - c$ is a factor, $f(x) = (x - c)q(x)$, so $f(c) = 0 \cdot q(c) = 0$.
  Conversely, divide by $x - c$: $f(x) = (x - c)q(x) + r$ with a constant $r$; putting $x = c$ gives $r = f(c)$.
  If $f(c) = 0$ the remainder is 0, so $x - c$ is a factor. Both directions hold, hence "if and only if".
- **D — Remainder Theorem.** True, and it is the lemma used in the proof above, but it is a different named theorem:
  it gives the remainder as the *value* $f(c)$ for every $c$, not the factor condition. This is the trap: same symbols,
  $x - c$ and $f(c)$.
- **B — Location Theorem.** True for polynomials (continuous functions): a sign change forces a root between a and b.
  It says a root exists, nothing about factors.
- **C — Division Algorithm.** True (with deg r < deg g, or r = 0, which the option even omits). It is about division by
  any non-zero g(x), not the Factor Theorem.
- The stem mentions $g(x)$ only because option C needs it (the paper defines all symbols up front).

## Animation numbers (chosen for the picture)
- $f(x) = x^3 - 2x^2 + x - 2 = (x - 2)(x^2 + 1)$: the only real root is $x = 2$ ($x^2 + 1 > 0$).
  Local max at $x = 1/3$ ($f \approx -1.85$), local min at $x = 1$ ($f = -2$), $f(2.62) \approx 5.2$.
  Graph window: $x \in [-0.5, 3]$, $y \in [-4, 6]$.
- Synthetic division by $x - 2$: 1, −2, 1, −2 → 1, 0, 1 | **0** (products 2, 0, 2). Quotient $x^2 + 1$.
- Contrast, by $x - 1$ (1 is not a root): 1, −2, 1, −2 → 1, −1, 0 | **−2** (products 1, −1, 0) and $f(1) = -2$:
  the remainder equals the value $f(1)$ → Remainder Theorem (D).
- Colours: f blue · root / zero remainder / factor $(x - 2)$ green · non-zero remainder $f(c)$ orange ·
  quotient $x^2 + 1$ violet · "Factor Theorem" in the stem yellow · Location Theorem pink.
- Naming rule (tip): "Remainder → f(c) is the value · Factor → f(c) = 0".

## Layout notes
- YouTube: the full verbatim card (LaTeX stem and options) fits on one screen.
- TikTok: the verbatim stem gets its own screen first, then the options take the whole height under the line
  "Which of the following states the Factor Theorem?", so the option text stays readable on a phone.

Source of the exam text: see the series manifest (internal only).
