"""29 Nov 2026 (Sun, science story) · Jocelyn Bell Burnell — the PhD student who found pulsars (1967), the Nobel went to her
supervisor (1974), and she gave her whole $3M Breakthrough Prize (2018) to students.
Physics link: Plus One Ch6 — conservation of angular momentum (no external torque → L = Iω constant, I₁ω₁ = I₂ω₂):
a collapsing star core shrinks to a ~20 km neutron star → I falls hugely → ω rises hugely → spinning radio 'lighthouse' → pulses.
Quiz: PYQ · Plus One Improvement (Say) 2016 — classical dancers bring their hands closer → spin faster.
Sources: Scientific American "Jocelyn Bell Burnell and the Discovery of Pulsars"; Breakthrough Prize news (2018);
Physics World (2018, $3M to support diversity in physics). No portrait (real person), no quotes.
No voice by default: captions word by word at reading pace."""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reelkit
from storykit import *
from captions import Captions
reelkit.SYMBOLS |= set("✓✗↻₁₂ω")

HANDLE = "@jmk.space"
random.seed(29)

LINES = [
    ("ഇത് *aliens* അല്ല — ഒരു *PhD student* കണ്ടെത്തിയ ആകാശത്തെ ഏറ്റവും കൃത്യമായ *clock* ആണ്!", YELLOW),             # 0 hook
    ("1967, Cambridge. 24 വയസ്സുള്ള *PhD student* ജോസ്‌ലിൻ ബെൽ ദിവസവും *radio telescope*-ന്റെ *chart paper* പരിശോധിച്ചു.", CYAN),  # 1
    ("മീറ്ററുകൾ നീളമുള്ള *paper*-ൽ ഒരു ചെറിയ *'scruff'* — മറ്റാരും ശ്രദ്ധിക്കാത്ത ഒരു അടയാളം — അവർ കണ്ടു.", ORANGE),         # 2
    ("Zoom ചെയ്തപ്പോൾ: *pulses*, കൃത്യം *1.337* സെക്കൻഡ് ഇടവിട്ട്! തമാശയ്ക്ക് പേരിട്ടു: *LGM-1* — *Little Green Men*!", YELLOW),  # 3
    ("ശരിക്കും ഇത് എന്താണ്? ഒരു വലിയ *star*-ന്റെ *core* തകർന്ന് ഏകദേശം 20 km മാത്രമുള്ള *neutron star* ആകുന്നു.", CYAN),       # 4
    ("*External torque* ഇല്ല → *angular momentum* *L = Iω* മാറില്ല. *Radius* കുറഞ്ഞ് *I* കുറയുമ്പോൾ *ω* കൂടും!", GREEN),          # 5
    ("കറങ്ങുന്ന കസേരയിൽ കൈ മടക്കുമ്പോൾ വേഗം കൂടുന്ന അതേ *physics* — പക്ഷേ ഒരു *star*-ന്!", PINK),                             # 6
    ("അതിൽ നിന്നുള്ള *radio beam* ഒരു *lighthouse* പോലെ കറങ്ങുന്നു. *Earth*-ന് നേരെ വരുമ്പോൾ ഒരു *pulse*!", YELLOW),            # 7
    ("ഇതാണ് *pulsar*. 1974-ൽ ഈ കണ്ടുപിടിത്തത്തിന് *Physics Nobel* — പക്ഷേ കിട്ടിയത് *supervisor* ആന്റണി ഹ്യൂയിഷിന്.", ORANGE),   # 8
    ("ജോസ്‌ലിൻ പരാതിപ്പെട്ടില്ല. പഠനവും *research*-ഉം തുടർന്നു.", CYAN),                                                       # 9
    ("2018-ൽ *3 million dollar* *Breakthrough Prize* അവർക്ക്. ആ മുഴുവൻ തുകയും *physics* പഠിക്കുന്ന *students*-ന് നൽകി!", GREEN),  # 10
]
PACE = 0.42
def _dur(i, extra): return len(LINES[i][0].split()) * PACE + extra

PLAN = [[0], [1, 2, 3], [4, 5, 6], [7], [8, 9, 10], []]
GAP = {0: 1.2, 1: 1.3, 2: 1.3, 3: 1.6, 4: 1.4, 5: 1.8, 6: 1.4, 7: 1.6, 8: 1.6, 9: 1.2, 10: 2.0}
HOOK_T = 2.6
S, ST, starts = [], [0.0], []
for k, idx in enumerate(PLAN):
    t = HOOK_T if k == 0 else 0.3
    for i in idx:
        starts.append(ST[-1] + t); t += _dur(i, GAP[i])
    S.append(t if idx else 10.5)
    ST.append(ST[-1] + S[-1])
CAP = Captions([(txt, st, None, hl) for (txt, hl), st in zip(LINES, starts)], None, size=50, wpm_pace=PACE)
def caps(fr, s_idx, t, y=1335): CAP.draw(fr, ST[s_idx] + t, y)
def ls(i, sc): return starts[i] - ST[sc]

BG_IMG = grad(W, H, [(0, (4, 6, 20)), (0.5, (14, 10, 40)), (1, (6, 8, 24))])
random.seed(3)
SKY = [(random.uniform(0, W), random.uniform(0, 1300), random.uniform(0.8, 2.6), random.uniform(0, 6.3)) for _ in range(160)]
def sky(fr, t):
    fr.paste(BG_IMG, (0, 0))
    d = ImageDraw.Draw(fr)
    for x, y, r, ph in SKY:
        b = int(140 + 100 * math.sin(t * 1.3 + ph))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(b, b, min(255, b + 30)))

# ---------- neutron star with lighthouse beams ----------
OMEGA = 2 * math.pi / 1.337 * 0.75   # drawn spin (slowed a bit so the eye can follow)
def pulsar(fr, cx, cy, t, R=60, omega=OMEGA, beam_len=620, a=1.0, tilt=0.35):
    ang = omega * t
    L = SS(W, H); d = L.d; k = L.k
    for sgn in (1, -1):
        th = ang + (0 if sgn > 0 else math.pi)
        dx, dy = math.cos(th), math.sin(th) * tilt
        for w, al in ((0.34, 40), (0.22, 70), (0.11, 120)):
            ex, ey = cx + dx * beam_len, cy + dy * beam_len - sgn * 0
            px, py = -dy, dx
            nrm = math.hypot(px, py) or 1; px, py = px / nrm, py / nrm
            spread = beam_len * w
            d.polygon([(cx * k, cy * k), ((ex + px * spread) * k, (ey + py * spread) * k), ((ex - px * spread) * k, (ey - py * spread) * k)],
                      fill=(140, 200, 255, int(al * a)))
    for rr, al in ((R * 2.2, 40), (R * 1.6, 80)):
        d.ellipse(((cx - rr) * k, (cy - rr) * k, (cx + rr) * k, (cy + rr) * k), fill=(120, 180, 255, int(al * a)))
    d.ellipse(((cx - R) * k, (cy - R) * k, (cx + R) * k, (cy + R) * k), fill=(225, 240, 255, int(255 * a)))
    # surface streak to show rotation
    sx = cx + R * 0.7 * math.cos(ang * 1.0)
    d.ellipse(((sx - R * 0.18) * k, (cy - R * 0.5) * k, (sx + R * 0.18) * k, (cy + R * 0.5) * k), fill=(150, 190, 240, int(160 * a * (math.sin(ang) > 0))))
    img = L.done(); fr.paste(img, (0, 0), img)
    return ang

def facing(ang, tol=0.22):
    """beam points to the viewer (down-ish the screen = towards 'Earth')?"""
    a = (ang % (2 * math.pi))
    return min(abs(a - math.pi / 2), abs(a - 3 * math.pi / 2)) < tol

def pulse_strip(fr, t, y0, x0=90, x1=W - 90, period=1.337, speed=260, col=CYAN, a=1.0):
    """scrolling 'chart' line with sharp pulses every period."""
    L = SS(W, 220); d = L.d; k = L.k
    pts = []
    for x in range(x0, x1, 3):
        tt = t - (x1 - x) / speed
        ph = (tt % period) / period
        y = 120 + 6 * math.sin(x * 0.37 + t * 9) * 0.5
        if ph < 0.04: y -= 90 * math.sin(math.pi * ph / 0.04)
        pts.append((x * k, y * k))
    d.line(pts, fill=col + (int(255 * a),), width=int(5 * k))
    img = L.done(); fr.paste(img, (0, int(y0)), img)

# ---------- S0 hook ----------
H0 = headline("BEEP... EVERY *1.3 s*", hl=YELLOW, size=96)
HOOK = text_img("ആകാശത്ത് നിന്ന് ഓരോ *1.3* സെക്കൻഡിലും ഒരു *signal*! *Aliens* ആണോ?", 62, max_w=980, hl=YELLOW)
def s0(fr, t, d):
    sky(fr, t)
    ang = pulsar(fr, W / 2, 830, t, R=58)
    if facing(ang):
        ov = Image.new("RGBA", (W, H), (200, 230, 255, 46)); fr.paste(ov, (0, 0), ov)
    pulse_strip(fr, t, 1080)
    paste(fr, H0, W / 2, 120)
    paste(fr, HOOK, W / 2, 270, 1.0, 1 + 0.015 * math.sin(t * 4))
    caps(fr, 0, t)

# ---------- S1 Cambridge 1967: chart paper, scruff, pulses ----------
H1 = headline("CAMBRIDGE · *1967*", hl=CYAN, size=94)
NAME = pill("JOCELYN BELL · PhD student, 24", 36, fg=(9, 14, 38), bg=CYAN)
SCRUFF = boxed(text_img("*scruff*?", 44, max_w=300, hl=ORANGE), pad=12, outline=(255, 159, 67, 200))
PER = boxed(text_img("*1.337 s*", 50, max_w=320, hl=YELLOW), pad=12, outline=(255, 209, 102, 200))
LGM = pill("LGM-1  ·  “Little Green Men”", 40, fg=WHITE, bg=(40, 150, 80))
random.seed(11)
NOISE = [random.uniform(-1, 1) for _ in range(2000)]
def chart(fr, t, y0, scroll, zoom=False, a=1.0):
    """paper strip with a pen trace; a 'scruff' patch passes by; zoom shows clean pulses."""
    L = SS(W, 420); d = L.d; k = L.k
    d.rounded_rectangle((60 * k, 20 * k, (W - 60) * k, 400 * k), radius=18 * k, fill=(246, 240, 222, int(255 * a)), outline=(180, 170, 140, int(255 * a)), width=int(3 * k))
    for gx in range(80, W - 60, 40):
        off = (gx + scroll) % 40
        d.line(((gx - off + 20) * k, 30 * k, (gx - off + 20) * k, 390 * k), fill=(215, 205, 180, int(255 * a)), width=k)
    pts = []
    for x in range(70, W - 70, 3):
        u = int(x + scroll)
        y = 210 + 22 * NOISE[u % 2000]
        if zoom:
            ph = ((x + scroll) % 190) / 190
            y = 230 + 4 * NOISE[u % 2000]
            if ph < 0.05: y -= 150 * math.sin(math.pi * ph / 0.05)
        else:
            sc = (u % 1800)
            if 900 < sc < 1020: y += 70 * NOISE[(u * 7) % 2000]
        pts.append((x * k, y * k))
    d.line(pts, fill=(40, 40, 120, int(255 * a)), width=int(3 * k))
    img = L.done(); fr.paste(img, (0, int(y0)), img)
def s1(fr, t, d):
    sky(fr, t)
    paste(fr, H1, W / 2, 120)
    appear(fr, NAME, W / 2, 270, t, 0.4, pop=True)
    z = t > ls(3, 1)
    scroll = t * 180
    chart(fr, t, 560, scroll, zoom=z)
    if not z:
        u0 = (900 - (scroll + 70)) % 1800
        sx = 70 + ((900 - scroll) % 1800)
        if 70 < sx < W - 150 and t > ls(2, 1):
            paste(fr, SCRUFF, min(W - 170, sx + 80), 470)
    else:
        appear(fr, PER, W / 2, 1010, t, ls(3, 1) + 1.0, pop=True)
        appear(fr, LGM, W / 2, 1140, t, ls(3, 1) + 3.6, pop=True)
    caps(fr, 1, t)

# ---------- S2 collapse → spin up (angular momentum) ----------
H2 = headline("STAR *COLLAPSE*", hl=ORANGE, size=96)
H2B = headline("ANGULAR *MOMENTUM*", hl=GREEN, size=96)
EQ = boxed(text_img("I₁ω₁ = I₂ω₂", 62, max_w=600, color=WHITE), pad=18, outline=(91, 228, 155, 220))
TORQ = boxed(text_img("*External torque* = 0", 44, max_w=600, hl=CYAN), pad=12, outline=(79, 209, 255, 200))
KM = boxed(text_img("≈ 20 km", 44, max_w=260, color=YELLOW), pad=10, outline=(255, 209, 102, 200))
CHAIR = boxed(text_img("കൈ മടക്കി → വേഗം ↑", 42, max_w=520, hl=PINK, color=PINK), pad=12, outline=(255, 107, 157, 200))
def s2(fr, t, d):
    sky(fr, t)
    tc0, tc1 = 0.6, ls(4, 2) + 4.5
    p = ease_in_out(prog(t, tc0, tc1 - tc0))
    R = 330 * (1 - p) + 46 * p
    # spin rate grows as 1/R² (I ∝ R²)
    # integrate angle approximately: ω = ω0 (R0/R)²
    w0 = 0.35
    cx, cy = W / 2, 760
    ang = 0.0
    n = int(t * 30)
    for j in range(n):
        pj = ease_in_out(prog(j / 30, tc0, tc1 - tc0)); Rj = 330 * (1 - pj) + 46 * pj
        ang += min(w0 * (330 / Rj) ** 2, 14) / 30
    L = SS(W, H); dd = L.d; k = L.k
    glow = (255, 140, 60) if p < 0.6 else (200, 225, 255)
    dd.ellipse(((cx - R * 1.2) * k, (cy - R * 1.2) * k, (cx + R * 1.2) * k, (cy + R * 1.2) * k), fill=glow + (40,))
    col = tuple(int(a * (1 - p) + b * p) for a, b in zip((255, 120, 50), (225, 240, 255)))
    dd.ellipse(((cx - R) * k, (cy - R) * k, (cx + R) * k, (cy + R) * k), fill=col + (255,))
    for j in range(6):  # surface marks show rotation
        th = ang + j * math.pi / 3
        x = cx + R * 0.75 * math.cos(th)
        if math.sin(th) > -0.2:
            dd.ellipse(((x - R * 0.09) * k, (cy - R * 0.55 + j % 2 * R * 0.5 - R * 0.05) * k, (x + R * 0.09) * k, (cy - R * 0.45 + j % 2 * R * 0.5 + R * 0.05) * k), fill=(140, 60, 30, 180) if p < 0.6 else (130, 170, 230, 200))
    img = L.done(); fr.paste(img, (0, 0), img)
    # inward arrows during collapse
    if 0.05 < p < 0.95:
        for th in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
            r1, r2 = R + 150, R + 40
            arrow(d, cx + r1 * math.cos(th), cy + r1 * math.sin(th), cx + r2 * math.cos(th), cy + r2 * math.sin(th), ORANGE, 9, 28)
    if p >= 1: paste(fr, KM, cx + 210, cy - 30)
    # spin-rate meter
    spin = min(w0 * (330 / R) ** 2, 14) / (2 * math.pi)
    meter = text_img(f"ω ↑  ({spin:4.1f} rev/s)" if p > 0.02 else "ω", 40, max_w=600, color=GREEN)
    if t < ls(5, 2):
        paste(fr, H2, W / 2, 120)
    else:
        paste(fr, H2B, W / 2, 120)
        appear(fr, TORQ, W / 2, 300, t, ls(5, 2) + 0.2, pop=True)
        appear(fr, EQ, W / 2, 1110, t, ls(5, 2) + 2.5, pop=True)
    paste(fr, meter, W / 2, 1220 if t < ls(5, 2) + 2.5 else 1240, 0.9 if p > 0.02 else 0)
    appear(fr, CHAIR, W / 2, 420, t, ls(6, 2) + 0.8, pop=True)
    caps(fr, 2, t)

# ---------- S3 lighthouse → pulses at Earth ----------
H3 = headline("COSMIC *LIGHTHOUSE*", hl=YELLOW, size=92)
EARTH = pin_label("Earth", 30, dot=CYAN)
def s3(fr, t, d):
    sky(fr, t)
    paste(fr, H3, W / 2, 120)
    ang = pulsar(fr, W / 2, 640, t, R=46, beam_len=760, tilt=1.0)
    # Earth below
    L = SS(W, H); dd = L.d; k = L.k
    ex, ey = W / 2, 1120
    dd.ellipse(((ex - 70) * k, (ey - 70) * k, (ex + 70) * k, (ey + 70) * k), fill=(40, 110, 210, 255))
    dd.ellipse(((ex - 40) * k, (ey - 45) * k, (ex + 10) * k, (ey + 5) * k), fill=(70, 170, 90, 255))
    dd.ellipse(((ex + 5) * k, (ey + 5) * k, (ex + 45) * k, (ey + 40) * k), fill=(70, 170, 90, 255))
    img = L.done(); fr.paste(img, (0, 0), img)
    paste(fr, EARTH, ex + 160, ey - 30)
    if facing(ang, 0.18):
        ov = Image.new("RGBA", (W, H), (210, 235, 255, 60)); fr.paste(ov, (0, 0), ov)
        paste(fr, pill("PULSE!", 44, fg=(9, 14, 38), bg=YELLOW), ex - 220, ey - 40)
    pulse_strip(fr, t, 260, period=2 * math.pi / OMEGA / 2, speed=300, col=YELLOW, a=0.85)
    caps(fr, 3, t)

# ---------- S4 Nobel twist + $3M to students ----------
H4 = headline("1974 *NOBEL* PRIZE", hl=YELLOW, size=96)
H4B = headline("2018 · *$3 MILLION*", hl=GREEN, size=96)
WHO1 = pill("Antony Hewish (supervisor) ✓", 38, fg=(9, 14, 38), bg=YELLOW)
WHO2 = pill("Jocelyn Bell ✗", 38, fg=WHITE, bg=(150, 50, 60))
GAVE = boxed(text_img("മുഴുവൻ തുകയും *students*-ന്!", 50, max_w=760, hl=GREEN), pad=16, outline=(91, 228, 155, 220))
def medal(fr, cx, cy, t, a):
    L = SS(W, H); dd = L.d; k = L.k
    dd.polygon([((cx - 70) * k, (cy - 260) * k), ((cx - 10) * k, (cy - 100) * k), ((cx - 50) * k, (cy - 100) * k)], fill=(60, 90, 200, int(255 * a)))
    dd.polygon([((cx + 70) * k, (cy - 260) * k), ((cx + 10) * k, (cy - 100) * k), ((cx + 50) * k, (cy - 100) * k)], fill=(200, 60, 70, int(255 * a)))
    dd.ellipse(((cx - 130) * k, (cy - 130) * k, (cx + 130) * k, (cy + 130) * k), fill=(240, 190, 70, int(255 * a)), outline=(255, 230, 140, int(255 * a)), width=int(8 * k))
    dd.ellipse(((cx - 95) * k, (cy - 95) * k, (cx + 95) * k, (cy + 95) * k), outline=(200, 150, 40, int(255 * a)), width=int(5 * k))
    img = L.done(); fr.paste(img, (0, 0), img)
    paste(fr, text_img("1974", 66, max_w=260, color=(90, 60, 10)), cx, cy - 55, a)
def caps_hat(d, cx, cy, s, col):
    d.polygon([(cx - 60 * s, cy), (cx, cy - 28 * s), (cx + 60 * s, cy), (cx, cy + 28 * s)], fill=col)
    d.rectangle((cx - 30 * s, cy + 6 * s, cx + 30 * s, cy + 34 * s), fill=col)
    d.line((cx + 50 * s, cy + 2 * s, cx + 50 * s, cy + 40 * s), fill=YELLOW, width=4)
def s4(fr, t, d):
    sky(fr, t)
    tb = ls(10, 4) - 0.3
    if t < tb:
        paste(fr, H4, W / 2, 120)
        a = ease_out(prog(t, 0.2, 0.6))
        medal(fr, W / 2, 620, t, a)
        appear(fr, WHO1, W / 2, 860, t, ls(8, 4) + 3.6, pop=True)
        appear(fr, WHO2, W / 2, 960, t, ls(8, 4) + 4.6, pop=True)
        if t > ls(9, 4):
            pulsar(fr, W / 2, 1150, t, R=24, beam_len=240, a=0.8)
    else:
        a = ease_out(prog(t, tb, 0.6))
        paste(fr, H4B, W / 2, 120, a)
        # money → students: coins flowing into a row of caps
        L = SS(W, H); dd = L.d; k = L.k
        tt = t - tb
        for j in range(14):
            u = ((tt * 0.6 + j / 14) % 1)
            x = 540 + (j - 7) * 52 * u
            y = 420 + u * 560
            dd.ellipse(((x - 22) * k, (y - 22) * k, (x + 22) * k, (y + 22) * k), fill=(250, 200, 60, int(230 * a)))
        img = L.done(); fr.paste(img, (0, 0), img)
        for j in range(5):
            caps_hat(d, 180 + j * 180, 1060 + 10 * math.sin(tt * 3 + j), 1.0, (30, 40, 90))
        appear(fr, GAVE, W / 2, 330, t, tb + 2.6, pop=True)
    caps(fr, 4, t)

# ---------- S5 PYQ quiz + comment question ----------
QZ = pill("QUIZ TIME", 46, fg=(9, 14, 38), bg=PINK)
PYQ = pill("PYQ · Plus One Improvement (Say) 2016", 32, fg=WHITE, bg=(80, 60, 160))
Q = text_img("*Classical dancer* കറങ്ങുമ്പോൾ കൈകൾ ശരീരത്തോട് അടുപ്പിച്ചാൽ *angular speed*?", 56, max_w=940, hl=YELLOW)
OPT_A = card(440, 140, fill=(79, 209, 255, 40), outline=(79, 209, 255, 200))
OPT_B = card(440, 140, fill=(255, 159, 67, 40), outline=(255, 159, 67, 200))
TA = text_img("A) കൂടും", 46, max_w=420)
TB = text_img("B) കുറയും", 46, max_w=420)
CQ = text_img("ജോസ്‌ലിന്റെ കഥയിൽ നിങ്ങളെ ഏറ്റവും *inspire* ചെയ്തത് എന്ത്? കമന്റിൽ പറയൂ", 46, max_w=940, hl=CYAN)
FOL = text_img("*Follow* ചെയ്യൂ", 58, max_w=900, hl=YELLOW)
def s5(fr, t, d):
    sky(fr, t)
    appear(fr, QZ, W / 2, 150, t, 0.1, pop=True)
    appear(fr, PYQ, W / 2, 250, t, 0.3)
    appear(fr, Q, W / 2, 350, t, 0.5)
    for i, (c, tx, cx) in enumerate(((OPT_A, TA, 290), (OPT_B, TB, 790))):
        pulse = 1 + 0.03 * math.sin((t - 4) * 6 + i * 3) if t > 4.5 else 1
        appear(fr, c, cx, 720, t, 3.6 + i * 0.4, pop=True)
        if t > 3.9 + i * 0.4:
            paste(fr, tx, cx, 752, ease_out(prog(t, 3.8 + i * 0.4, 0.4)), pulse)
    pulsar(fr, W / 2, 1000, t, R=22, beam_len=200, a=0.7)
    appear(fr, CQ, W / 2, 1120, t, 6.0)
    appear(fr, FOL, W / 2, 1400, t, 8.6, pop=True)

SCENES = [(S[i], f) for i, f in enumerate((s0, s1, s2, s3, s4, s5))]
VOICE = None
MUSIC_GAIN = 0.42
MUSIC = [(0.0, "space"), (ST[1], "cinematic"), (ST[2], "tension"), (ST[2] + ls(5, 2), "curious"), (ST[3], "space"), (ST[4], "cinematic"), (ST[4] + ls(10, 4), "uplift"), (ST[5], "tension")]
MUSIC_SEED = 2911
SFX = [(0.0, "whoosh"), (0.25, "ticks"), (ST[0] + HOOK_T, "pop"),
       (ST[1] + 0.1, "swoosh"), (ST[1] + 0.4, "pop"), (starts[2] + 1.0, "ding"), (starts[3] + 1.0, "pop"), (starts[3] + 3.6, "boing"),
       (ST[2] + 0.1, "whoosh"), (ST[2] + ls(5, 2) + 0.2, "pop"), (ST[2] + ls(5, 2) + 2.5, "ding"), (ST[2] + ls(6, 2) + 0.8, "pop"),
       (ST[3] + 0.1, "swoosh"), (ST[3] + 1.5, "ticks"),
       (ST[4] + 0.1, "swoosh"), (ST[4] + 0.3, "chime"), (starts[8] + 3.6, "pop"), (starts[8] + 4.6, "thud"),
       (starts[10] - 0.3, "whoosh"), (starts[10] + 2.6, "chime"),
       (ST[5] + 0.1, "pop"), (ST[5] + 3.6, "ticks"), (ST[5] + 6.0, "pop"), (ST[5] + 8.6, "chime")]
if __name__ == "__main__": print("total", round(ST[-1], 1), [round(x, 1) for x in S])
