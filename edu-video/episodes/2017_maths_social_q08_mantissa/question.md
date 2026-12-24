# 2017 E.C. Mathematics (Social), Question 8 (internal notes; not for publishing)

**Question (verbatim):** If $x = 0.00471$, then which of the following gives the mantissa of $\log x$?

- A. $-3$
- B. $3$
- C. $\log 4.71$
- D. $\log 0.471$

**Manifest key: none. My answer: C.**

## Solution
- A common log splits into characteristic (whole-number part) + mantissa (decimal part, 0 ≤ m < 1).
- Write x in scientific notation: 0.00471 = 4.71 × 10⁻³.
- log x = log 4.71 + log 10⁻³ = log 4.71 + (−3).
- Characteristic = −3 (written 3̄), mantissa = **log 4.71** (≈ 0.6730). **Answer C.**

## Why the others fail
- **A −3:** that is the characteristic, not the mantissa (the trap).
- **B 3:** wrong sign and still the characteristic part.
- **D log 0.471:** log 0.471 = log 4.71 − 1 is negative, but a mantissa is always between 0 and 1.

## Note
Manifest key is blank; answer is certain from the definition.

## Animation ideas
- Decimal point hops 3 places right → × 10⁻³; split bar: characteristic | mantissa; same digits 4, 7, 1 always give the same mantissa.
