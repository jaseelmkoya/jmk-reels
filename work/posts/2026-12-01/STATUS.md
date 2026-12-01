# 2026-12-01 (Tue) · FORMULA CARD — Alternating Current (Plus Two Ch7)
SCHEDULED
- Feed (1 image) 1 Dec 20:30 IST: post_8fe51393ba656a03 (med_dce2d4554be54535)
- Story B ("ഇന്നലത്തെ post miss ചെയ്തോ?" preview) 2 Dec 07:30 IST: post_6e41bcad36e8c421 (med_21f9291f99624b80)
- Uplika scheduledAt confirmed: 15:00Z (= 20:30 IST) and 02:00Z on 2 Dec (= 07:30 IST). Uploaded byte sizes matched local files (276143 / 242720).
- Last formula card (24 Nov) was Plus One → this one Plus Two. Last 14 days: EMI, black hole, projectile, work-energy, prism, laws of motion, pressure cooker, light travel time, opinion, Gauss's law → AC not repeated.
- No reel/video mention anywhere (grep of caption, YouTube text, build.py clean). Footer "@jmk.space" + "JMK Space" (no old handle).
- add_repo tool not offered; existing clone fetched (main = origin/main).
- Rebuild: fonts + icons are in this folder; run build.py (renders out/*.png), then convert to JPEG.
## Accuracy check
- Formulas vs plus-two-physics-material Ch7 and NCERT Class 12 Ch7: v = v_m sin ωt, ω = 2πν; rms V = v_m/√2, I = i_m/√2; 220√2 = 311.1 V (Python) ✓
- X_L = ωL, current lags voltage by 90° (π/2); X_C = 1/ωC, current leads by 90° ✓
- Z = √[R² + (X_C − X_L)²], tan φ = (X_C − X_L)/R — same convention as material/NCERT (i = i_m sin(ωt + φ)) ✓
- Resonance X_L = X_C, ν₀ = 1/(2π√LC), Z = R minimum, current maximum ✓ (Python: L = 0.1 H, C = 10 µF → X_L = X_C = 100 Ω at ω₀, Z = R; ν₀ = 159.15 Hz both ways)
- Q = ω₀L/R (NCERT) = (1/R)√(L/C) = 1/(ω₀CR) — Python gave 5.0 for all three; higher Q → sharper resonance ✓
- P = VI cos φ, cos φ = R/Z (Python check at 50 Hz) ✓; pure R cos φ = 1, pure L/C cos φ = 0 → wattless current ✓
- Transformer (ideal): V_s/V_p = N_s/N_p = I_p/I_s; step-up N_s > N_p; does not work on DC (no changing flux) ✓
- Exam label: plus-two-christmas-pyq section A "Impedance of series LCR using phasor diagram" — checked in the year bank: 2019 Q27, 2022 Q27, 2023 Q27, 2024 Q28 ✓ (2018 only "write the expression", left out). Label "Plus Two Christmas Exam 2019, 2022, 2023, 2024".
- DIAGRAM: no diagram on this card (formulas only) → nothing to compute.
- Final images re-read: subscripts (v_m, i_m, X_L, X_C, ν₀, ω₀, V_s, N_p, I_s), superscript ² in Z, √, φ; ν drawn in serif italic so it is not mistaken for v; "|" separators instead of "·" so no formula reads as a product; Malayalam intact; no overlaps; footer icons + "@jmk.space" / "JMK Space" on both; story text within y 250–1650.
- No corrections to the material needed.
