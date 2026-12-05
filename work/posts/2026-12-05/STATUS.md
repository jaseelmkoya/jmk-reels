# 2026-12-05 (Sat) · SPACE FACT — ISS-ൽ gravity ≈ 89%: astronauts float because of free fall (Plus One Ch7 Gravitation)
SCHEDULED
- Feed (3-slide carousel) 5 Dec 20:30 IST: post_4a0b7d7dcac5e665 (med_cb70a52930186f8c, med_c19a3cc4715db467, med_a543828fbab54c8f)
- Story B ("ഇന്നലത്തെ post miss ചെയ്തോ?" preview of today's slide 1) 6 Dec 07:30 IST: post_e26e7459d0dce977 (med_5293f15774e820de)
- Uplika scheduledAt confirmed: 15:00Z (= 20:30 IST) and 6 Dec 02:00Z (= 07:30 IST). Uploaded byte sizes matched local files.
- Last 14 days: Gravitation used 21 Nov (black hole / Schwarzschild radius) — different topic; space post 28 Nov was light travel time → no repeat.
- No reel/video mention (grep of caption, YouTube text, build.py clean). Footer "@jmk.space" + "JMK Space" with icons on all 4 images.
- add_repo tool not offered; existing clone fetched (main = origin/main).
- Rebuild: python3 build.py (fonts + icons in this folder).
## Accuracy check
- g at height: g′ = GM/(R+h)² = g(R/(R+h))² (NCERT Ch7). Python: 9.8 × (6400/6800)² = 8.681 → "≈ 8.7 m/s²"; ratio 0.886 → "≈ 89%" ✓. With GM = 3.986e14, R = 6371 km, h = 400 km: 8.69 m/s² (88.5%) — same answer. Sky at Night / NASA microgravity pages: ISS gravity ≈ 90% of surface ✓.
- Weightlessness = astronaut and satellite both in free fall (textbook Ch7 line; Ch4 lift in free fall R = 0). Wrote normal reaction as "N = 0" so it does not clash with R = Earth's radius on slide 1.
- Orbital speed v = √(GM/r) = √(gR²/r), r = R + h (textbook Ch7): Python 7683 m/s → "≈ 7.7 km/s", ×3.6 = 27,659 → "≈ 27,700 km/h" ✓ (NASA: ~17,500 mph ≈ 28,000 km/h, consistent).
- T = 2πr/v: 5561 s = 92.7 min → "≈ 93 min" ✓ (NASA: about 90 min). 1440/92.7 = 15.5 orbits/day → "≈ 16 sunrise" ✓ (NASA: 16 sunrises/sunsets a day).
- ISS altitude ≈ 400 km ✓ (NASA facts: ~250 miles).
- DIAGRAM (slide 2): Earth at centre, dashed circular orbit, ISS on the orbit at the top. v drawn along the tangent (horizontal, perpendicular to the radius) ✓; mg′ drawn from ISS straight down towards Earth's centre (radial, centripetal) ✓; arrowheads correct direction; labels ISS, v, mg′, Earth clear of all lines (arrowhead size fixed after first render, orbit enlarged so mg′ ends above Earth); "(not to scale)" ✓.
- Caption question (lift in free fall → apparent weight 0) matches textbook Ch4 lift line R = m(g − a) = 0 ✓.
- Final JPEGs re-read: Malayalam intact, superscripts ² render, ≈ signs present, footer correct; story text within y 250–1650.
- No PYQ used → no exam label. No corrections to the material needed.
