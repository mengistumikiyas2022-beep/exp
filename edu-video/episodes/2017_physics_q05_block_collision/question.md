# 2017 E.C. Physics, Question 5 (internal notes; not for publishing)

**Question (verbatim; manifest writes subscripts as m$_1$, re-marked as $m_1$ for typesetting):** Block A of mass m₁ = 8.0 kg travelling initially at u₁ = 6 m/s in the positive x-direction collides with block B of mass m₂ = 12 kg moving in the same direction at u₂ = 3 m/s. If the velocity of block A, immediately after the collision, is v₁ = 4 m/s to the positive x-axis, what is the velocity of block B, immediately after the collision?

- A. 4.33 m/s to the negative x-axis
- B. 3.71 m/s to the negative x-axis
- C. 3.71 m/s to the positive x-axis
- D. 4.33 m/s to the positive x-axis

**Manifest key:** D. **My answer:** D. Agrees with the key; confidence very high.

## Solution (momentum conservation, +x positive; no external horizontal force during the impact)
- p_before = m₁u₁ + m₂u₂ = 8·6 + 12·3 = 48 + 36 = 84 kg·m/s.
- p_after = m₁v₁ + m₂v₂ = 8·4 + 12·v₂ = 32 + 12 v₂.
- 84 = 32 + 12 v₂ → 12 v₂ = +52 → v₂ = 52/12 = 4.333 m/s, **positive → +x → D**.
- "Bank" picture: A's momentum falls 48 → 32, so A pays 16 kg·m/s into B; B goes 36 → 52.
- Sanity check: B was ahead of A. After the impact B must move at least as fast as A (v₂ ≥ v₁ = 4 m/s), otherwise
  A would pass through B. 4.33 ≥ 4 ✓ (they separate slowly).
- Energy: KE before = ½·8·6² + ½·12·3² = 144 + 54 = 198 J.
  KE after = ½·8·16 + ½·12·4.333² = 64 + 112.7 = 176.7 J. Loss ≈ 21 J (≈ 11 %): inelastic, momentum conserved.

## ⚠️ Energy numbers (brief vs. my check)
The episode brief suggested KE before = 360 + 54 = 414 J. That is wrong: ½·8·6² = 144 J (not 360), so KE before
= 198 J. The video uses **198 J → 176.7 J** (≈ 21 J lost, 11 %): still inelastic, momentum still 84 → 84.

## Where the wrong options come from (honest)
- **A (−4.33, the trap used in the video):** right size, wrong sign: subtracting in the wrong order,
  (32 − 84)/12 = −4.33, or the intuition "after a collision B bounces back". Then p_after = 32 − 52 = −20 ≠ 84.
- **B (−3.71) and C (+3.71):** 3.71 = 52/14 — the right momentum change divided by 14 instead of m₂ = 12.
  No sound physics step gives 14 (it is not m₁ + m₂ = 20, nor m₂ − m₁ = 4); elastic-collision formulas give 5.4 m/s,
  sticking together gives 4.2 m/s. Checks: B gives p_after = 32 − 44.6 = −12.6 ≠ 84; C gives 32 + 44.6 = 76.6 ≠ 84,
  and C (3.71 < 4) would also have A drive through B. The video shows C's what-if world (red overlap, total 76.6).

## Animation numbers
- Track, A (8 kg, blue) behind B (12 kg, orange); velocity arrows ∝ v; live readouts v₁, v₂ (v₂ shown as "?" until
  solved). A covers twice B's distance on the approach (6 vs 3 m/s), so they meet at the contact point.
- Momentum bar: one bar 84 units long, A part 8·v₁ blue + B part 12·v₂ orange, both driven by the velocity trackers;
  live p_total. During the impact v₁ 6 → 4 and v₂ 3 → 4.33 together, the divider slides 16 left, total stays 84.0.
- After: both move on (4 vs 4.33 m/s), a small gap opens. What-if v₂ = 3.71: red overlap, p_total 76.6.
- Energy bars: p 84 → 84 (✓), KE 198 J → 176.7 J (✗, lost ≈ 21 J to heat/sound).
- Colours: A/v₁/p_A blue · B/v₂/p_B orange · total momentum violet · KE yellow · wrong red.

Source of the exam text: see the series manifest (internal only).
