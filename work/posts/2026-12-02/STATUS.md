# 2026-12-02 (Wed) · PYQ CAROUSEL — Banked road maximum safe speed (Plus One · Laws of Motion)
SCHEDULED
- Feed (5-slide carousel) 2 Dec 20:30 IST: post_4e906d68476113d9 (med_7a8e5a864af5d788, med_94fc92140dfcedf2, med_e6b9db3fbb7c6561, med_a2223715a7f02d86, med_cac971e8cf64ba2a)
- Story B (answer recap) 3 Dec 07:30 IST: post_f5247343e21fff97 (med_d47f2d375bf132b4)
- Uplika scheduledAt confirmed: 15:00Z (= 20:30 IST) and 02:00Z on 3 Dec (= 07:30 IST). Uploaded byte sizes matched local files.
- Christmas season: last Wed PYQ (25 Nov) was Plus Two → this one Plus One.
- Last 14 days: EMI, black hole, projectile, work-energy, prism, laws-of-motion mistakes (action-reaction, first law, mass/weight, impulse unit — not circular motion), pressure cooker, light time, opinion, Gauss, AC → banked road not repeated.
- No reel/video mention (grep clean). Footer "@jmk.space" + "JMK Space" on all 6 images.
- add_repo tool not offered; existing clone fetched (main = origin/main).
- Rebuild: copy tools/fonts (Anek Bold/ExtraBold/SemiBold, comic-neue 700) here; icons are here; python3 build.py → out/*.png → JPEG.
## Accuracy check
- Label: plus-one-physics-christmas-pyq 2025 5-mark section (Q26–29), Q27 "Banked road: mark N and f; derive max safe speed" → "PYQ · Plus One Christmas Exam 2025 · Q27 (5 marks)". Question on slide 2 is a faithful English rendering of that entry (no verbatim claim).
- Hook "7-ൽ 5": skill rank 1 — banked road in 2017 Q23, 2018 Q19, 2022 Q26, 2024 Q29, 2025 Q27 = 5 of 7 papers; level road 2019 Q26, 2023 Q27 → curved-road speed 7/7 ✓.
- Equations vs plus-one-physics-textbook Ch4 + NCERT 4.10: vertical N cosθ = mg + f sinθ; horizontal N sinθ + f cosθ = mv²/R; f = μs N at max; v_max = √[Rg(μs + tanθ)/(1 − μs tanθ)]; μs = 0 → v_o = √(Rg tanθ) (optimum, least tyre wear); θ = 0 → √(μs R g) ✓.
- Python: R = 300 m, θ = 15°, μs = 0.2 → v_o = 28.07 ≈ 28.1 m/s, v_max = 38.13 ≈ 38.1 m/s (matches NCERT example); also solved the two force equations directly for N and v → same 38.13 ✓.
- DIAGRAM (slide 2), drawn from computed vectors with θ = 20°: road rises to the outside, centre of curve on the lower (left) side, arrow "Centre of curve" points left ✓; N perpendicular to the road surface, away from it, tilted towards the centre; angle between N and the vertical marked θ (true: n = (−sinθ, cosθ)) ✓; f along the incline DOWNWARD (car tends to slide outward/up at max speed) → its horizontal component points to the centre ✓; mg vertically down ✓; base angle θ between road and horizontal ✓; forces drawn from the car's centre (free-body convention); no label on a line (f label moved off the road line) ✓.
- Final JPEGs re-read: μ with subscript s, θ, v_max, v_o, superscript ² in v² and mv²/R, radical covers the whole Rg(…)/(…) fraction, (2) ÷ (1) correct direction, Malayalam not cut, story text within y 250–1650.
- No corrections to the material needed.
