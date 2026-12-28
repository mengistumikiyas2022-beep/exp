# 2017 E.C. Physics, Question 9 (internal notes; not for publishing)

**Question (verbatim):** Which one of the following statements is correct about the current-voltage (I-V) characteristics of a typical semiconductor diode?

- A. The region of the I-V curve that rises very rapidly after the voltage exceeds the cut-in voltage is the forward bias region.
- B. The region of the I-V curve that increases very rapidly after the bias voltage exceeds the breakdown voltage is in the forward bias region.
- C. The current due to the minority charge carriers is represented in the forward bias region of the I-V curve.
- D. The current due to the majority charge carriers is represented in the reverse bias region of the I-V curve.

**Manifest key: A. My answer: A (agrees).**

## Solution
- A p-n junction diode conducts easily in one direction only. Forward bias: p side to (+), n side to (−); the depletion barrier
  shrinks. Reverse bias: p to (−), n to (+); the barrier widens.
- Forward branch (V > 0, right half of the I-V graph): below the cut-in (knee) voltage (≈ 0.7 V Si, ≈ 0.3 V Ge) the current is
  tiny; once V exceeds cut-in the barrier is overcome and the current rises very steeply (exponentially). This current is carried
  by **majority** carriers (holes from p, electrons from n). That is exactly statement A. **Answer A.**
- Reverse branch (V < 0, left half): only a tiny saturation/leakage current (µA or nA) carried by **minority** carriers flows,
  until |V| reaches the breakdown voltage, when the current shoots up (avalanche/Zener breakdown), drawn going down on the
  lower-left of the graph.

## Why the others fail
- **B:** the steep rise after the *breakdown* voltage happens in the **reverse** bias region, not forward. Trap: it copies A's
  "increases very rapidly" wording.
- **C:** minority-carrier current is the reverse saturation current, i.e. the reverse bias region.
- **D:** majority-carrier current is the forward current, i.e. the forward bias region. C and D swap the two regions.

## Numbers for the animation
- Silicon diode, cut-in 0.7 V; forward axis 0 → 1 V, current 0 → ~20 mA (steep after 0.7 V).
- Reverse axis 0 → −50 V with breakdown at about −40 V (illustrative, say "for the demo"); leakage drawn as a near-flat line
  just below zero (µA scale, exaggerated).
- One colour per idea: forward branch / majority carriers green-blue, reverse branch / minority carriers orange, breakdown red.
- p-n block with holes (+) and electrons (−) drifting across in forward bias; depletion band widening in reverse bias.

## Q8 tease / Q10
- Q8's `next` cue is the generic stock line ("Question 9"), so nothing to match beyond the number.
- Q10 (diode + load resistor on AC, half-wave rectifier) has an [IMG] figure and no key; my `next` sub teases "diode in an AC circuit".
