# 2017 E.C. Maths (Natural Science) · Question 7 — internal notes

Internal file. Never publish anything from here.

## Question (series manifest `series/2017_maths_natural.json`, n = 7)
> Which one of the following statements defines favorable outcomes in a random experiment?
>
> A. The outcomes that insure the occurrence of a particular result.
> B. The outcomes containing all sample elements.
> C. The outcomes containing only one sample element.
> D. The outcomes that have equal chance of being chosen.

Copied verbatim, including the paper's "insure" (it means "ensure"; the card shows a small "insure = ensure" note).

Manifest key: **A**. My answer: **A** — agrees with the key.

## ⚠️ Answer check
The key matches my own solution, so there is nothing to correct in the video. Confidence ≈ 97 %.
- Standard textbook definition: the outcomes of an experiment that *ensure the occurrence of an event* are called the
  outcomes favourable to that event. That is option A word for word (with the paper's "insure" for "ensure").
- The only soft spot is wording: A says "a particular result" rather than "an event". In context this is the event,
  and none of B, C, D is a definition of favourable outcomes, so A is clearly the intended and best answer.

## Solution (as in the video)
Experiment: roll one fair die. Sample space S = {1, 2, 3, 4, 5, 6}, n(S) = 6.
Event E = "an even number" = {2, 4, 6}.
- Roll 4 → E happened; roll 3 → E did not happen. An outcome is favourable to E exactly when its occurrence
  guarantees that E occurs: 2, 4 and 6. So n(E) = 3 → option A.
- P(E) = n(E)/n(S) = 3/6 = 1/2 (number of favourable outcomes over total, when outcomes are equally likely).

## Why each wrong option fails
- B "containing all sample elements" — that is the sample space S itself (the sure event), not the favourable outcomes
  of a particular event (here S has 6 elements, E only 3).
- C "containing only one sample element" — that is a simple (elementary) event, e.g. {5}. Favourable outcomes can be
  any number (here 3).
- D "equal chance of being chosen" — that is "equally likely outcomes", a property of *all* outcomes of a fair die
  (each 1/6), and the condition for the classical formula P(E) = n(E)/n(S). It does not say which outcomes favour E.
  This is the trap: students remember "equally likely" from the probability formula.

## Exam rule
Name the event first; the outcomes that make it happen are its favourable outcomes; count them for n(E).

## Animation numbers
- Fair six-sided die, chosen for the demo (the question gives no numbers). E = even number = {2, 4, 6}.
- Live readouts: n(S) counts 0 → 6 as the faces appear; n(E) counts 0 → 3 as each outcome is tested on the "E lamp";
  P(E) bar fills 0 → 0.50.
- Rolls: 4 (lamp on ✓), then 3 (lamp off ✗). Pie of six equal slices (1/6 each, pink); slices 2, 4, 6 turn orange.
- Simple event example {5} (teal).
- Colours: favourable / event E orange · sample space S blue · equally likely pink · simple event teal.
