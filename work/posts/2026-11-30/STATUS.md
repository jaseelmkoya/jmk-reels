# 2026-11-30 (Mon) · QUIZ — Gauss's law: total flux through a closed surface in water (Plus Two · Electric Charges and Fields)
SCHEDULED
- Feed (1 image) 30 Nov 20:30 IST: post_02ea9ccd99a3c5fa (med_6bb6642c1fa9458a)
- Story B (answer C + explanation) 1 Dec 07:30 IST: post_09e8885da7bf146f (med_a68ec63671d067a8)
- First versions (post_0c7d90a14f400d9c, post_94fb7c2c6d19b3d3) deleted after JMK flagged the water part (see Correction).
- Christmas season alternation: 23 Nov Monday quiz was Plus One → this Monday Plus Two.
- No reel/video mention anywhere (grep of caption, YouTube text, build.py clean). Last 14 days: EMI, black hole, projectile, work-energy, prism, laws of motion, pressure cooker, light travel time, opinion → no repeat (Gauss's law new).
- add_repo tool not offered; existing clone fetched (main = origin/main). Uploaded byte sizes matched local files (221357 / 205343).
- Rebuild: fonts + icons are in this folder; run build.py (renders out/*.png), then convert to JPEG.
## Accuracy check
- Source: plus-two-physics-christmas-pyq 2025 1-mark Q4 "Charges −q, +2q, −3q, +5q inside a closed surface in water (εr = 80): total flux (3q/80ε₀)" → label "PYQ · Plus Two Christmas Exam 2025 · Q4 (1 mark)".
- Hook "Christmas exam-ൽ 7-ൽ 5 തവണ" (Gauss's law): skill section B row — 2018, 2019, 2022, 2023, 2025 = 5/7; checked against the year-wise bank (2018 Q12, 2019 Q15, 2022 Q26, 2023 Q1, 2025 Q4) ✓. 2017 and 2024 have no electric Gauss's law question (2024 only Gauss's law in magnetism) ✓.
- Python: q_enc = −1+2−3+5 = 3 (×q); sum of magnitudes = 11 (distractor B); 3/80 → answer C = 3q/(80ε₀). Distractors: A forgets εr, B adds magnitudes, D multiplies by εr (3×80 = 240) — all wrong ✓.
- Physics: Gauss's theorem φ = q_enc/ε₀ (material Ch1, NCERT); in a dielectric medium ε₀ → ε₀εr, φ = q_enc/(ε₀εr) — standard answer, matches the bank's answer ✓.
- DIAGRAM: only a closed (dashed) surface with four point charges, all drawn inside the boundary, labels matching the question; no field lines, rays or vectors → nothing to compute; checked no label sits on the boundary line (εr caption placed below the surface).
- Final JPEGs re-read: tag, PYQ label, ε₀/εᵣ subscripts, fractions, Malayalam (ഉള്ള, closed surface-നുള്ളിൽ, ആകെ, എത്ര, ചെയ്യൂ, ഇന്നലത്തെ, ഉത്തരം, കൂട്ടണം, പകരം) intact; no overlap; footer "@jmk.space" + "JMK Space" with icons on both; story text inside y 250–1650.
- No corrections to the material needed.
## Correction (JMK, 30 Nov ~09:50 IST: "വാട്ടറിൽ ഉള്ളതെന്നൊക്കെ … തെറ്റുണ്ട്")
- Fault: the first diagram shaded water only INSIDE the closed surface, and the text "Water-ൽ ഉള്ള closed surface-നുള്ളിൽ" was unclear. If water fills only the inside, the (neutral) water's bound charges are all enclosed and cancel, so flux = 3q/ε₀ (option A) — the picture contradicted answer C.
- Fix: water now fills the whole box around the surface (surface and charges both in water, as in the exam question "in water"); question text "എല്ലാം water-ൽ (εᵣ = 80) ആണ്. Closed surface-ലൂടെ ആകെ electric flux എത്ര?"; story line "Surface മുഴുവൻ water-ൽ ആയതുകൊണ്ട് ε₀-ന് പകരം ε₀εᵣ"; caption and YouTube text updated the same way. Answer C = 3q/80ε₀ stays correct for this setup.
- Lesson for future posts: for any medium/dielectric question, draw the medium filling all the space around the Gaussian surface, and say so in words.
- Corrected images re-read: no overlaps, Malayalam intact, footer OK, story text within y 250–1650. Uploaded byte sizes matched (224582 / 226339).
