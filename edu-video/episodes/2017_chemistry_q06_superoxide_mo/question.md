# 2017 E.C. Chemistry, Question 6 (internal notes; not for publishing)

**Question (verbatim):** What is the electron configuration of $O_2^-$ molecule as per the molecular orbital model? (Atomic number of $O = 8$)

- A. σ₁s² σ₁s*² σ₂s² σ₂s*² σ₂px² (π₂py² = π₂pz²) (π*₂py¹ = π*₂pz¹)
- B. σ₁s² σ₁s*² σ₂s² σ₂s*² σ₂px² (π₂py² = π₂pz²) (π*₂pz²)
- C. σ₁s² σ₁s*² σ₂s² σ₂s*² σ₂px² (π₂py² = π₂pz²) (π*₂py² = π*₂pz²)
- D. σ₁s² σ₁s*² σ₂s² σ₂s*² σ₂px² (π₂py² = π₂pz²) (π*₂py² = π*₂pz¹)

(script.json keeps the manifest strings verbatim; on screen they are typeset as LaTeX, e.g. σ*₁s² as `\sigma_{1s}^{*2}`.)

**Manifest key: A. My answer: D (disagrees with the key; high confidence).**

## ⚠️ Answer check
Published key gives A; A has 16 electrons (neutral O₂). For O₂⁻ (17 e⁻) the configuration is D. Video teaches D — teacher check.

- Electron count: O₂⁻ = 8 + 8 + 1 = 17 electrons.
- A: 2+2+2+2+2+(2+2)+(1+1) = **16** → this is neutral O₂ (paramagnetic, two unpaired π* electrons). The classic
  slip: forgetting the extra electron of the negative charge, or recognising the famous O₂ picture.
- B: 2+2+2+2+2+4+2 = **16**, and it also violates Hund's rule (pairs two electrons in π*2pz while the degenerate
  π*2py is still empty).
- C: 2+2+2+2+2+4+4 = **18** → O₂²⁻ (peroxide), bond order 1, diamagnetic.
- D: 2+2+2+2+2+4+3 = **17** → O₂⁻ (superoxide). ✔
- The video never mentions any key; it simply counts electrons and says A is neutral O₂ ("a very common slip").

## Solution (MO theory)
- Fill the MOs bottom-up (Aufbau), max 2 per orbital (Pauli), equal-energy orbitals singly first (Hund).
  For O₂ (Z ≥ 8) σ2p lies below π2p, which is the order the options use.
- σ1s² σ*1s² σ2s² σ*2s² → 8; σ2px² → 10; π2py² π2pz² → 14; π*2py¹ π*2pz¹ → 16 (= O₂);
  the 17th electron pairs in one π* → (π*2py² = π*2pz¹).
- Bond order = (bonding − antibonding)/2 = (10 − 7)/2 = **1.5** (valence-only: (8 − 5)/2, same). One unpaired
  electron → paramagnetic. Trend: O₂ 2 → O₂⁻ 1.5 → O₂²⁻ 1; bond lengths ≈ 121 → 133 → 149 pm.

## Animation numbers
- Counter 0 → 17 as half-arrow electrons drop into the MO diagram; the 17th electron is violet (it comes from the charge).
- Energy fractions (layout only, not to scale): σ1s 0, σ*1s .10, σ2s .27, σ*2s .38, σ2px .555, π2p .665, π*2p .82, σ*2px .96.
- Bond-order meter 2 → 1.5 → 1 with an O–O bond whose thickness ∝ bond order and length ∝ 121/133/149 pm.
