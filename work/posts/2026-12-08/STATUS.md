# 2026-12-08 (Tue) · FORMULA CARD — Motion in a Straight Line (Plus One Ch2)
SCHEDULED
- Feed (1 image) 8 Dec 20:30 IST: post_9421a1e73eddc127 (med_4d6d18a1ac2c359f)
- Story B ("ഇന്നലത്തെ post miss ചെയ്തോ?" preview) 9 Dec 07:30 IST: post_849293354985a298 (med_8429927a1e2564b6)
- Uplika scheduledAt confirmed: 15:00Z (= 20:30 IST) and 02:00Z on 9 Dec (= 07:30 IST). Uploaded byte sizes matched local files (319819 / 272666).
- Uplika workspace: "jaseelmkoya" = ws_5e2225c37aa33483 (the one holding conn_ab2a55cfffecc11d @jmk.space; Uplika now asks for workspaceId because a second workspace "Jmk personal" exists).
- Last formula card (1 Dec) was Plus Two → this one Plus One. Motion in a Straight Line not posted in the last 14 days (projectile quiz 23 Nov was Motion in a Plane, outside window).
- No reel/video mention (grep of caption, YouTube text, build.py clean). Footer "@jmk.space" + "JMK Space".
- add_repo tool not offered; existing clone fetched (main = origin/main).
- Rebuild: run build.py (renders out/*.png), then convert to JPEG.
## Accuracy check
- Formulas vs plus-one-physics-textbook Ch2 and NCERT Class 11 Ch2: v_av = Δx/Δt, average speed = total path length / total time, v = dx/dt, a = dv/dt (m s⁻²) ✓
- Graphs: slope x–t = velocity, slope v–t = acceleration, area under v–t = displacement ✓
- v = u + at, s = ut + ½at², v² = u² + 2as — Python (u=10, a=2, t=3): v=16, s=39, v²=256 = u²+2as=256 ✓
- s_n = u + a(2n − 1)/2 — Python n=3: 15 both ways (from s(3) − s(2)) ✓ (labelled "uniform acceleration")
- Stopping distance s = u²/2a with a = retardation magnitude; u doubled → s ×4 (Python 25 m for u=10, a=2) ✓
- Vertical throw (u up): H = u²/2g, T = 2u/g; u=19.6 → H=19.6 m, T=4 s ✓; at top v = 0 but a = g downward ✓
- Relative velocity v_AB = v_A − v_B = velocity of A relative to B ✓
- Exam label: plus-one-christmas-pyq section A rank 2 "Equations of motion from the v–t graph": 2017, 2018, 2022, 2023, 2024, 2025 = 6/7 papers → "Plus One Christmas Exam 2017, 2018, 2022, 2023, 2024, 2025 — 7-ൽ 6 തവണ" ✓
- DIAGRAM: no diagram on this card (formulas only) → nothing to compute.
- Final images re-read: subscripts (v_av, s_n, v_AB, v_A, v_B), superscripts (², ⁻²), ½, Δ; first render had "n-ാം" split by the font → changed to "nth"; Malayalam lines no longer break mid-word; no overlaps; footer icons + "@jmk.space" / "JMK Space" on both; story text within y 250–1650.
- No corrections to the material needed.
