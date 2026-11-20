# 2017 E.C. Biology, Question 2 (internal notes; not for publishing)

**Question (verbatim):** A grade 12 student marked two dots close to each other using a pen on a piece of paper and
observed them under a microscope. The two dots appeared well separated under the microscope. This was due to

- A. resolution
- B. magnification
- C. staining
- D. mounting

**Manifest key:** A. **My answer:** A. Agrees with the key; confidence high (textbook definition).

## Solution
- **Resolution (resolving power)** of a microscope is its ability to show two points that are very close together as
  two separate points (to show detail). The textbook values: unaided eye ≈ 0.1 mm (100 µm), light microscope ≈ 0.2 µm.
- Every lens images a point as a small blurred disc (the Airy disk, from diffraction). Two points closer than the radius of
  that disc (Rayleigh: d_min ≈ 0.61 λ / NA) overlap into one blob. Higher resolution = smaller blur = smaller d_min, so
  a gap opens between the two images: they "appear well separated" → **A**.
- **Magnification** only makes the image bigger. If resolution does not improve, the blur grows by the same factor as the
  gap ("empty magnification"): a bigger blob, still one blob.

## Why the other options fail
- **B magnification:** enlarges the image (the tempting answer, because a microscope is "the thing that makes things
  bigger"), but enlarging alone does not separate two points; separating them is the definition of resolution.
- **C staining:** adds colour/contrast so colourless structures become visible. The pen ink is already coloured, and
  colour does not split one blob into two.
- **D mounting:** preparing the specimen on a slide (with water/medium and a cover slip). A preparation step, not an
  optical property.

## ⚠️ Answer check (nuance, not a disagreement)
In real life a microscope separates the dots by *both* properties working together: magnification enlarges the image so
the gap becomes larger than the eye's own limit (~0.1 mm), and the objective's resolution makes sure the enlarged image is
not just a bigger blur. The exam's wording "appeared well separated" is the textbook definition of resolution, and every
Grade 12 text pairs "separate two close points" with resolution and "bigger" with magnification, so **A** is the intended
answer. The video shows the empty-magnification case honestly (fixed d_min, zoom only enlarges the blob) and states the
definition. Confidence in A: high.

## Animation numbers (chosen for the picture; the question gives none)
- Gap between the dots d = 0.05 mm (0.15 mm at the start of the "blur" beat, then the dots slide together).
- Resolution limit d_min: 0.10 mm (like the eye) → 0.02 mm. Each dot is drawn as a real Airy disk
  I(r) = (2·J1(v)/v)², v = 3.8317·r/r0, r0 = d_min on screen (plus a small floor for the ink dot's own size);
  two dots are summed incoherently. Display = clip(I, 0, 1)^0.6 (ink on paper colour).
- Verdict chip = Rayleigh criterion: d ≥ d_min → 2 dots, else 1 blob. A cyan dashed ring of radius d_min sits on the
  left dot; the right dot inside it = one blob.
- Magnification ×40 → ×100 (factor 2.5 on screen); screen scale 4.8·R units per mm at ×40.
- Profile graph: I along the line through both dots, normalised to its own peak (one hump vs two humps with a dip).
- Headlights: separation on screen 2.5·f (f = 0.045 far → 1 near), eye's blur radius fixed at 0.42; they split when
  2.5·f > 0.42.
- Exam rule: magnification → BIGGER (ያሳድጋል) · resolution → SEPARATE (ይለያል).

Source of the exam text: see the series manifest (internal only).
