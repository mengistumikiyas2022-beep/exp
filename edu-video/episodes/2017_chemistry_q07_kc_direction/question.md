# 2017 E.C. Chemistry, Question 7 (internal notes; not for publishing)

**Question (verbatim):** At a particular temperature, the equilibrium constant, Kc = 0.36 for the reaction SO₃(g) ⇌ SO₂(g) + O₂(g). Which of the following predictions can be drawn from the given data?

- A. It is not possible to predict the direction of the reaction.
- B. The reaction will proceed to the right.
- C. The reaction will proceed to the left.
- D. The reaction is at equilibrium.

(script.json keeps the manifest string verbatim; on screen the stem is typeset as LaTeX — `STEM_TEX` in scenes.py:
$K_\mathrm{c} = 0.36$, $\mathrm{SO_3(g)} \rightleftharpoons \mathrm{SO_2(g)} + \mathrm{O_2(g)}$.)

**Manifest key: A. My answer: A (agrees; high confidence).**

## Solution
- The direction a reaction mixture moves is decided by comparing the **reaction quotient** Qc, computed from the
  *current* concentrations, with Kc (same expression, equilibrium concentrations):
  - Qc < Kc → net forward reaction (to the right) until Qc rises to Kc;
  - Qc > Kc → net reverse reaction (to the left);
  - Qc = Kc → the mixture is already at equilibrium.
- For the reaction as written, Qc = [SO₂][O₂] / [SO₃].
- The question gives **only Kc** and no concentrations (or amounts/volume) of SO₃, SO₂ or O₂, so Qc cannot be
  calculated → no prediction about the direction is possible. **Answer A.**
- Kc = 0.36 (< 1) says only that, *at equilibrium*, the reactant side is somewhat favoured (the equilibrium mixture
  is reactant-rich). It says nothing about which way a given starting mixture will shift.

## Why the others fail
- **B (right):** would need Qc < Kc — unknown without concentrations.
- **C (left):** the trap — "Kc < 1, so the reaction goes left". A small K describes the equilibrium position, not the
  direction of change; a mixture of pure SO₃ (Qc = 0) would still react forward. Needs Qc > Kc.
- **D (at equilibrium):** would need Qc = Kc — unknown.

## Note on the equation (not mentioned on screen)
The paper writes SO₃(g) ⇌ SO₂(g) + O₂(g), which is not balanced in oxygen; the usual form is 2SO₃ ⇌ 2SO₂ + O₂
(Kc = [SO₂]²[O₂]/[SO₃]²). The video typesets the equation exactly as printed and uses the as-written quotient
[SO₂][O₂]/[SO₃] in its examples; the balancing does not affect the answer (A holds for either form, since no
concentrations are given). The video makes no comment on the balancing.

## Animation numbers (chosen for the demo, labelled ምሳሌ on screen)
- Equilibrium picture (what Kc means): [SO₃] = 1.0 M, [SO₂] = [O₂] = 0.6 M → (0.6·0.6)/1.0 = 0.36 ✓.
  Flask 10 SO₃ : 6 SO₂ : 6 O₂; bars 1.0 / 0.6 / 0.6 M.
- Number line 0 … 1.3, K fixed at 0.36; the direction arrow points from Q toward K (= the way Q moves as the
  reaction runs).
- Mixture 1: [SO₃] = 1.0, [SO₂] = 0.2, [O₂] = 0.5 M → Qc = 0.10 < 0.36 → right. Shift x from
  (0.2+x)(0.5+x)/(1−x) = 0.36 → x ≈ 0.205 → Qc rises to 0.36; 2 SO₃ molecules turn into SO₂ + O₂ (×10 scale).
- Mixture 2: [SO₃] = 0.2, [SO₂] = 0.6, [O₂] = 0.4 M → Qc = 1.20 > 0.36 → left. (0.6−y)(0.4−y)/(0.2+y) = 0.36 →
  y ≈ 0.137 → Qc falls to 0.36; 1 SO₂ + 1 O₂ recombine to SO₃.
- Mixture 3: [SO₃] = 0.5, [SO₂] = 0.6, [O₂] = 0.3 M → Qc = 0.36 = Kc → at equilibrium, no net change.
- Same Kc, three different outcomes → Kc alone cannot predict the direction.
