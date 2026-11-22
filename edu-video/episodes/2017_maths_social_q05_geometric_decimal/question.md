# 2017 E.C. Maths (Social Science), Question 5 (internal notes; not for publishing)

**Question (verbatim from the series manifest):**
When converting the recurring decimal $0.\overline{25}$ into a fraction using convergent geometric series, then what are the first term and the common ratio respectively?

- A. $0.25$ and $0.01$
- B. $25$ and $0.01$
- C. $0.25$ and $0.1$
- D. $2.5$ and $0.1$

**Answer: A (a = 0.25, r = 0.01).** The manifest has no key (social-science paper); I worked this out myself.

## ⚠️ Answer check
- No published key, so the answer is my own. Confidence: very high (≈ 98 %).
- The repeating block "25" has two digits, so the decimal splits as
  $0.\overline{25} = 0.25 + 0.0025 + 0.000025 + \dots$ (each term = previous ÷ 100).
  First term $a = 0.25$, common ratio $r = 0.0025 / 0.25 = 0.01$. Only option A has both.
- Check: $|r| = 0.01 < 1$, so the series converges to $S = a/(1-r) = 0.25/0.99 = 25/99$, and $25 \div 99 = 0.2525\ldots$ ✓.
- The only other reading would be $0.\overline{25} = 25\cdot(0.01 + 0.0001 + \dots)$, i.e. first term $0.01$ — not
  offered. No option is defensible except A.
- `question.key` in script.json is set to "A" (my answer), as the earlier social-science episodes did; the manifest key stays null.

## Solution
$x = 0.252525\ldots = \dfrac{25}{100} + \dfrac{25}{100^2} + \dfrac{25}{100^3} + \dots$, a geometric series with
$a = \dfrac{25}{100} = 0.25$ and $r = \dfrac{1}{100} = 0.01$.
$S = \dfrac{a}{1-r} = \dfrac{0.25}{0.99} = \dfrac{25}{99}$.
Long division check: $25 \to 250 = 2\cdot 99 + 52$, $520 = 5\cdot 99 + 25$, remainder 25 returns → digits 2, 5 repeat.

## Why the other options fail
- **C (0.25 and 0.1) — the trap.** Treats each term as shifting ONE decimal place. But the block is two digits wide,
  so it shifts two places. With r = 0.1 the series is 0.25 + 0.025 + 0.0025 + … = 0.25/0.9 = 0.2777…, not 0.2525…
  (the blocks overlap in shared columns: 5 + 2 = 7).
- **B (25 and 0.01).** Right ratio, but the first term lost its decimal point: 25 + 0.25 + … = 25/0.99 = 25.2525….
- **D (2.5 and 0.1).** Both wrong: 2.5/0.9 = 2.777….

## Animation choices
- Place-value grid: units digit, decimal point, 8 decimal places; column stripes shaded in pairs (1–2, 3–4 …) to hint the 2-wide blocks.
- Hook: big 0.252525… and two identical strips with a "25" block hopping 1 column ("r = 0.1 ?") and 2 columns
  ("r = 0.01 ?"); same colours, neither singled out.
- Blocks coloured yellow → orange → pink → violet; the first term (a) is yellow. They drop straight down into stacked terms
  0.25 / 0.0025 / 0.000025 (same columns → column sums rebuild the decimal); zeros fade in grey; "a =" labels row 1.
- Jump: each block hops two columns right (cyan arc arrow, "÷100 · 2 ቦታ →"); panel r = 0.0025/0.25 = 0.01 = 1/100 (cyan).
- What-if (trap C): blocks hop ONE column, columns 2–3 hold two digits each (red boxes), the column sum reads 0.2777…
  (red) and is marked ≠ 0.2525….
- Convergence: live S_n readout (8 decimals) 0.25 → 0.2525 → 0.252525 → 0.25252525 and a "gap" bar drawn to scale that
  shrinks ÷100 each step; chip |r| = 0.01 < 1 ⇒ converges.
- Formula S = a/(1 − r) = 0.25/(1 − 0.01) = 0.25/0.99 = 25/99 (teal box, ×100/×100 note).
- Check: 25 ÷ 99 as a remainder loop (25 → 250 = 2·99 + 52 → 520 = 5·99 + 25 ↺), quotient 0.2525… ✓.
- Colours: blocks/terms yellow→orange→pink→violet · a yellow · r cyan · S teal · trap red.
