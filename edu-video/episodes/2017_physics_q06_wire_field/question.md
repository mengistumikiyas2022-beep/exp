# 2017 E.C. Physics, Question 6 (internal notes; not for publishing)

**Question (verbatim from the series manifest):** The magnetic field created by a long straight current-carrying wire

- A. is directed in the same direction as the current.
- B. forms a circular pattern around the wire.
- C. is directly proportional to the distance from the wire.
- D. is inversely proportional to the current in the wire.

**Manifest key:** B. **My answer:** B. Agrees with the key; confidence very high.

## Solution
- Ampère's law round a circle of radius r centred on a long straight wire: B·2πr = μ₀I, so
  **B = μ₀I / (2πr)**. By symmetry B has the same size everywhere on that circle and is tangent to it:
  the field lines are **concentric circles** round the wire (iron filings on a card show the rings) → **B**.
- Direction: right-hand grip rule — thumb along I, curled fingers give the sense of B. Seen end-on with the
  current out of the screen (⊙) the circles run counter-clockwise; with the current into the screen (⊗), clockwise.

## Why the other options fail
- **A** (field along the current): B is tangent to the circles, i.e. **perpendicular** to I at every point (90°).
  This is the main trap: students picture the field "flowing with" the current.
- **C** (B ∝ r): backwards. B ∝ 1/r — doubling the distance halves the field.
- **D** (B ∝ 1/I): backwards. B ∝ I — doubling the current doubles the field.

## Animation numbers (example values, labelled "ምሳሌ" on screen; the question gives none)
- μ₀ = 4π × 10⁻⁷ T·m/A. I = 10 A, r = 2 cm → B = 2×10⁻⁷ × 10 / 0.02 = **1.0 × 10⁻⁴ T = 100 μT** (verified numerically).
- r = 4 cm → 50 μT (halved). I = 20 A at r = 2 cm → 200 μT (doubled). In general B[μT] = 20·I[A] / r[cm].
- Graph: B (μT) vs r (cm), curve 20I/r; the what-if line for option C is B ∝ r (red, dashed).
- Perspective card: ellipse squash 0.33; filings radii sampled log-uniformly (denser near the wire), then
  snapped to rings. Field-ring stroke width ∝ I/r (thinner farther out).
- Compasses: 8 needles at r = 2.5 cm (north end cyan), start pointing north, turn to the tangent (CCW for ⊙);
  current reversed → all rotate 180°.
- Colours: current I orange · field B cyan · distance r pink · filings grey · wrong/what-if red · trap yellow.

Source of the exam text: see the series manifest (internal only).
