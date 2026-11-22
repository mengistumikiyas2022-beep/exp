# 2017 E.C. Maths (Natural Science) · Question 6 — internal notes

Internal file. Never publish anything from here.

## Question (series manifest `series/2017_maths_natural.json`, n = 6)
> Consider the graph of a certain trigonometric function given below. [figure] Which one of the following functions
> represents the above graph for $-\frac{\pi}{2} \leq x \leq \frac{5\pi}{2}$?
>
> A. $y = \sec x$  B. $y = \sin x$  C. $y = \csc x$  D. $y = \cos x$

The manifest stem carries an image placeholder; it is removed from script.json and from everything shown. The figure
is NOT used — it is redrawn in Manim from its description: a smooth wave on −π/2 ≤ x ≤ 5π/2, x-ticks at
−π/2, 0, π/2, π, 3π/2, 2π, 5π/2, y-ticks ±1; it starts at (−π/2, −1), passes (0, 0) going up, peaks at (π/2, 1),
crosses (π, 0), minimum at (3π/2, −1), crosses (2π, 0), ends at (5π/2, 1).

Manifest key: **none**. My answer: **B** (y = sin x).

## ⚠️ Answer check
No key in the manifest, so the answer is my own. Confidence ≈ 99 %.
- The graph passes through the origin: sin 0 = 0 ✓, while cos 0 = 1 ✗ (D would start the wave at (0, 1)).
- Every listed point fits sin: sin(−π/2) = −1, sin(π/2) = 1, sin π = 0, sin(3π/2) = −1, sin 2π = 0, sin(5π/2) = 1.
- sec x = 1/cos x and csc x = 1/sin x have vertical asymptotes (sec at odd multiples of π/2, csc at multiples of π,
  including x = 0) and |sec|, |csc| ≥ 1 everywhere, so they never take values between −1 and 1 and can't be a
  continuous wave through (0, 0). A and C fail.
- The remaining 1 % is only the usual risk of an exam figure differing from the description I was given.

## Solution (as in the video)
1. Unit circle: sin θ is the height of a point rotating on the unit circle; as θ runs −π/2 → 5π/2 the height
   goes −1 → 0 → 1 → 0 → −1 → 0 → 1, exactly the given graph.
2. Test point x = 0: graph gives 0; sin 0 = 0, cos 0 = 1 → D out.
3. cos x = sin(x + π/2): the same wave shifted π/2 to the LEFT (why D is tempting: same shape).
4. sec, csc: asymptotes where cos / sin = 0, and |y| ≥ 1 → never inside −1 < y < 1 → A, C out.

## Why each wrong option fails
- A sec x: asymptotes at x = ±π/2, 3π/2, 5π/2; |y| ≥ 1.
- C csc x: asymptotes at x = 0, π, 2π (undefined at the origin, where the graph is 0); |y| ≥ 1.
- D cos x: cos 0 = 1, but the graph is 0 at x = 0 (cos is sin shifted π/2 left).

## Exam rule
Check x = 0: value 0 → sin, value 1 → cos; asymptotes / gaps → sec, csc (or tan, cot).

## Animation numbers
- Axes x ∈ [−π/2 − 0.35, 5π/2 + 0.35], y ∈ [−1.4, 1.4]; dashed guides at y = ±1; ticks every π/2.
- Unit circle (16:9 R = 1.3, 9:16 R = 1.0), graph y-scale equal to R so the height bar copies straight across;
  θ readout in degrees (−90° → 450°), y = sin θ to 2 decimals; checkpoints (π/2, 1), (π, 0), (3π/2, −1).
- sec/csc axes y ∈ [−3, 3]; branches clipped at |y| ≤ 3 (within acos(1/3) ≈ 1.23 of each branch centre).
- Colours: exam graph / sin blue · cos pink · sec orange · csc teal · height yellow · wrong red.
