# 2017 E.C. Chemistry, Question 2 (internal notes; not for publishing)

**Question (verbatim):** Consider the following galvanic cell: [figure: `figure.webp`, downloaded from the archive image] When the Zn strip was connected to metal 'B' at 25°C, the voltmeter shows 0.51 V. Which of the following is the standard reduction potential of metal 'B'? ($E^\circ_{\mathrm{Zn}^{2+}/\mathrm{Zn}} = -0.76$ V)

- A. $E^\circ_{\mathrm{B}^{2+}/\mathrm{B}} = 1.27$ V
- B. $E^\circ_{\mathrm{B}^{2+}/\mathrm{B}} = 0.25$ V
- C. $E^\circ_{\mathrm{B}^{2+}/\mathrm{B}} = -1.27$ V
- D. $E^\circ_{\mathrm{B}^{2+}/\mathrm{B}} = -0.25$ V

**Figure:** Zn strip in 1.0 M Zn(NO₃)₂ (left) and metal "B" in 1.0 M BSO₄ (right), joined by a salt bridge. The wire carries a voltmeter (V), and two "e⁻ →" arrows point from Zn towards B.

**Manifest key: D. My answer: D (agrees).**

## Solution
- The figure's arrows show electrons leaving Zn and travelling through the wire to B. So Zn is oxidised (Zn → Zn²⁺ + 2e⁻) and is the **anode**. B²⁺ is reduced on B (B²⁺ + 2e⁻ → B), so B is the **cathode**.
- E°cell = E°cathode − E°anode, with both written as reduction potentials: 0.51 = E°B − (−0.76), so **E°B = 0.51 − 0.76 = −0.25 V**.
- Check: −0.25 V > −0.76 V, so B is the better oxidising couple and is the cathode, which matches the arrows. −0.25 V is the textbook value for Ni²⁺/Ni, and the Zn | Ni cell gives 0.51 V.

## Why the others fail
- **A (1.27 V)** comes from adding the numbers (0.51 + 0.76). This is the trap. With E°B = +1.27, the cell would read 1.27 − (−0.76) = 2.03 V, not 0.51 V.
- **B (0.25 V)** has the right size but the wrong sign (0.76 − 0.51). With it, E°cell = 1.01 V.
- **C (−1.27 V)** treats B as the anode: 0.51 = −0.76 − E°B. B would then sit below Zn, Zn would be the cathode, and electrons would flow B → Zn, against the figure's arrows.

## Answer check
I agree with the key and have high confidence. The voltmeter reading on its own gives only |E°cell|, so without the e⁻ arrows option C (B as the anode) would also be consistent. The arrows in the figure decide it, and the video says so ("follow the arrows").

## Animation numbers / design
- Cell: two beakers, salt bridge (K⁺ moves towards the cathode, NO₃⁻ towards the anode), wire and voltmeter. Electrons flow as yellow dots along the wire. Zn²⁺ ions leave the Zn strip, which thins; B²⁺ ions plate onto B, which grows.
- Colours: anode/Zn/oxidation blue, cathode/B/reduction red ("RED CAT"), electrons yellow, E°cell/voltmeter green, K⁺ orange, NO₃⁻ purple.
- Potential ladder from −1.5 to +1.5 V. The Zn marker is fixed at −0.76. The B marker climbs from −0.76 to −0.25 while a live readout shows E°cell = E°B − (−0.76) and the cell's voltmeter and electron speed follow it.
- What-if: B moves to +1.27 and the meter reads 2.03 V (red ✗). B then moves to −1.27, the electrons reverse and the meter reads −0.51 (✗). B returns to −0.25 (✓, with a small "≈ Ni" chip).
- Memory hook: AN OX / RED CAT, drawn as an ox and a red cat. Exam rule: follow the e⁻ arrow to the cathode; E°cell = E°cathode − E°anode; don't flip signs.

Source of the exam text and figure: see the series manifest (internal only).
