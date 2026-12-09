# 2026-12-09 (Wed) · PYQ CAROUSEL — Motional emf (Plus Two · Electromagnetic Induction)
SCHEDULED
- Feed (5-slide carousel) 9 Dec 20:30 IST: post_3f47426289811d82 (med_10c9b901979fb571, med_e2a861b19bf603c9, med_a835ce01c75bd06e, med_94b6351cce0f4911, med_94873ab6fe4ea958)
- Story B (answer recap) 10 Dec 07:30 IST: post_c250eb6e053c1aec (med_9a4d8392496f8a8f)
- Uplika scheduledAt confirmed: 15:00Z (= 20:30 IST) and 02:00Z on 10 Dec (= 07:30 IST). Uploaded byte sizes matched local files.
- Christmas season: last Wed PYQ (2 Dec) was Plus One → this one Plus Two.
- Last 14 days: prism (25 Nov), laws-of-motion mistakes, pressure cooker, light time, opinion, Gauss, AC, banked road, current electricity, shielding, ISS, angular momentum, straight-line formulas → motional emf not repeated (EMI last used 20 Nov wireless charging = mutual induction, >14 days, different concept).
- No reel/video mention (grep clean on caption, YouTube text, build.py). Footer "@jmk.space" + "JMK Space" on all 6 images.
- add_repo tool not offered; existing clone fetched (main = origin/main).
- Uplika workspace "jaseelmkoya" = ws_5e2225c37aa33483; conn_ab2a55cfffecc11d health ok.
- Rebuild: python3 build.py → out/*.png → JPEG (fonts + icons in this folder).
## Accuracy check
- Label: plus-two-physics-christmas-pyq 2025 5-mark section (Q26–29), Q26 "Motional emf: meaning, derivation with diagram; is an emf produced across a plane flying over the earth?" → "PYQ · Plus Two Christmas Exam 2025 · Q26 (5 marks)". Slide 2 question is a faithful English rendering (not claimed verbatim).
- Hook "7-ൽ 4": skill rank-2 row — motional emf 2017 (Q16, 4-mark), 2018 (Q19, 4-mark), 2022 (Q19, 3-mark), 2025 (Q26, 5-mark) = 4 of 7 Christmas papers ✓.
- Slide 4 example label: 2017 4-mark section is Q15–18 → "Plus Two Christmas Exam 2017 · Q16 (4 marks)" ✓; data 10 m wire falling at 5 m/s, B_H = 0.30×10⁻⁴ T (= NCERT Ex. 6.x). Python: 0.30e-4 × 10 × 5 = 1.5×10⁻³ V ✓ (units T·m·m/s = V).
- Derivation vs plus-two-physics-material Ch6 (ε = Blv) and NCERT §6.5 / Fig 6.10: Φ_B = Blx, ε = −dΦ/dt = −Bl dx/dt, dx/dt = −v (rod moves towards RS, x = RQ decreases) → ε = Blv ✓. Lorentz route: F = qvB, W = qvBl, ε = W/q = Blv ✓ (NCERT).
- Plane: wings (horizontal) moving horizontally cut the vertical component B_V → ε = B_V l v ✓; at the magnetic equator B_V = 0 (dip 0) so v × B is vertical, ⟂ horizontal wings → ε = 0 ✓.
- DIAGRAM (slide 2), NCERT Fig 6.10 layout: closed end SR on the left (S top, R bottom), movable rod PQ on the right (P top, Q bottom); v arrow points LEFT (towards SR) ✓ matching dx/dt = −v; x dimension from R to Q along the bottom rail ✓; l = rail separation = rod length, dimension drawn beside the rails ✓; B into page shown by uniform × marks, legend "× B — page-ന് ഉള്ളിലേക്ക്" ✓; no current direction drawn (not needed, avoids error); no label on a line (crosses kept off rails/rod) ✓.
- Variables l, v, x set in italic serif so l is not misread as I (current); minus and × in DejaVu.
- Final JPEGs re-read: Φ_B subscript, ε, B_V/B_H subscripts, 10⁻⁴ / 10⁻³ superscripts, Malayalam not cut, story text inside y 250–1650.
- No corrections to the material needed.
