"""6 Dec 2026 (Sun, science story) · Henrietta Swan Leavitt — the Harvard Observatory assistant who found the
period–luminosity law of Cepheid variables (1912), the 'ruler' Hubble used in 1924 to measure the distance to Andromeda.
Physics why: period → true luminosity; seen brightness falls as 1/d² (inverse square) → compare → distance.
Off-syllabus (inverse-square idea, like 1/r² in Gravitation). Concept quiz, no PYQ label (Plus One PYQ bank searched: no
inverse-square brightness question). Facts: Britannica "Henrietta Swan Leavitt" (b. 4 Jul 1868 Lancaster, Mass.;
d. 12 Dec 1921 Cambridge, Mass.; volunteer assistant 1895, permanent staff 1902; ~2,400 variable stars, more than half
of those known by 1930; 1912 discovery; Hubble 1924 Andromeda = first distance to a galaxy outside the Milky Way).
No portrait, no quotes. No voice by default: captions word by word at reading pace."""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reelkit
from storykit import *
from captions import Captions
reelkit.SYMBOLS |= set("✓✗∝²₁₂")

HANDLE = "@jmk.space"

LINES = [
    ("ആകാശത്തിലെ ഒരു *star* എത്ര ദൂരെയാണ്? അത് അളക്കാനുള്ള *ruler* കണ്ടെത്തിയത് ആരും അറിയാത്ത ഒരു സ്ത്രീ!", YELLOW),          # 0 hook
    ("1895, അമേരിക്കയിലെ ഹാർവാർഡ് *Observatory*. ഹെൻറിയേറ്റ ലീവിറ്റ് ഒരു *volunteer assistant* ആയി ചേർന്നു.", CYAN),              # 1
    ("ജോലി: ആകാശത്തിന്റെ *glass photographic plates*-ൽ ആയിരക്കണക്കിന് *stars*-ന്റെ *brightness* താരതമ്യം ചെയ്യുക.", ORANGE),   # 2
    ("അവർ ഏകദേശം *2,400 variable stars* കണ്ടെത്തി — 1930 വരെ അറിയപ്പെട്ടവയുടെ പകുതിയിലധികം!", YELLOW),                         # 3
    ("ചില *stars* — *Cepheids* — ഒരു നിശ്ചിത *period*-ൽ തെളിഞ്ഞും മങ്ങിയും കൊണ്ടിരിക്കും.", CYAN),                                 # 4
    ("1912-ൽ അവർ കണ്ടു: *period* കൂടുന്തോറും ആ *star*-ന്റെ യഥാർത്ഥ *luminosity* കൂടുതൽ!", GREEN),                                # 5
    ("*Period* അളന്നാൽ യഥാർത്ഥ *brightness* അറിയാം. നമ്മൾ കാണുന്ന *brightness* ദൂരം കൂടുമ്പോൾ കുറയും.", CYAN),                    # 6
    ("ഒരേ *bulb* രണ്ട് മടങ്ങ് ദൂരെ വെച്ചാൽ *brightness* നാലിലൊന്ന്. താരതമ്യം ചെയ്താൽ ദൂരം കിട്ടും!", YELLOW),                     # 7
    ("1924-ൽ എഡ്വിൻ ഹബിൾ ആൻഡ്രോമിഡയിലെ ഒരു *Cepheid* ഉപയോഗിച്ച് ദൂരം അളന്നു — *Milky Way*-ക്ക് പുറത്തുള്ള ഒരു *galaxy*-യുടെ ആദ്യ ദൂരം!", ORANGE),  # 8
    ("പക്ഷേ അത് കാണാൻ ലീവിറ്റ് ഉണ്ടായിരുന്നില്ല. 1921 ഡിസംബർ 12-ന്, 53-ആം വയസ്സിൽ അവർ മരിച്ചു.", PINK),                       # 9
    ("ഇന്നും *galaxies*-ലേക്കുള്ള ദൂരം അളക്കാൻ *astronomers* ഉപയോഗിക്കുന്നു — *Leavitt's law*!", GREEN),                          # 10
]
PACE = 0.42
def _dur(i, extra): return len(LINES[i][0].split()) * PACE + extra

PLAN = [[0], [1, 2, 3], [4, 5], [6, 7], [8, 9, 10], []]
GAP = {0: 1.2, 1: 1.2, 2: 1.3, 3: 1.6, 4: 1.4, 5: 1.8, 6: 1.4, 7: 2.0, 8: 1.6, 9: 1.6, 10: 2.0}
HOOK_T = 2.4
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

BG_IMG = grad(W, H, [(0, (4, 6, 20)), (0.5, (16, 10, 38)), (1, (6, 8, 24))])
random.seed(6)
SKY = [(random.uniform(0, W), random.uniform(0, 1300), random.uniform(0.8, 2.6), random.uniform(0, 6.3)) for _ in range(160)]
def sky(fr, t, a=1.0):
    fr.paste(BG_IMG, (0, 0))
    d = ImageDraw.Draw(fr)
    for x, y, r, ph in SKY:
        b = int((140 + 100 * math.sin(t * 1.3 + ph)) * a)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(b, b, min(255, b + 30)))

def ceph_b(t, period, ph=0.0):
    """Cepheid-like light curve: quick rise, slow fall (0..1)."""
    u = ((t / period) + ph) % 1.0
    return u / 0.2 if u < 0.2 else 1 - (u - 0.2) / 0.8

def star(fr, cx, cy, b, R=40, col=(255, 220, 150), a=1.0):
    L = SS(W, H); d = L.d; k = L.k
    for m, al in ((3.4, 30), (2.4, 60), (1.6, 110)):
        r = R * m * (0.6 + 0.6 * b)
        d.ellipse(((cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k), fill=col + (int(al * a * (0.4 + 0.6 * b)),))
    r = R * (0.85 + 0.25 * b)
    d.ellipse(((cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k), fill=(255, 250, 235, int(255 * a)))
    img = L.done(); fr.paste(img, (0, 0), img)

def curve(fr, x0, y0, w, h, t, period, col, a=1.0, label=None):
    L = SS(W, h + 40); d = L.d; k = L.k
    d.line((x0 * k, (h + 10) * k, (x0 + w) * k, (h + 10) * k), fill=(150, 160, 220, int(200 * a)), width=int(3 * k))
    d.line((x0 * k, 10 * k, x0 * k, (h + 10) * k), fill=(150, 160, 220, int(200 * a)), width=int(3 * k))
    pts = []
    for x in range(0, w, 3):
        tt = t - (w - x) / 120
        pts.append(((x0 + x) * k, (10 + h - 0.85 * h * ceph_b(tt, period)) * k))
    d.line(pts, fill=col + (int(255 * a),), width=int(5 * k))
    img = L.done(); fr.paste(img, (0, int(y0)), img)

# ---------- S0 hook ----------
H0 = headline("HOW FAR IS THIS *STAR?*", hl=YELLOW, size=92)
HOOK = text_img("ഈ *star* എത്ര ദൂരെ?", 70, max_w=980, hl=YELLOW)
QM = text_img("? km", 60, max_w=300, color=PINK)
def s0(fr, t, d):
    sky(fr, t)
    b = ceph_b(t, 1.6)
    star(fr, W / 2, 780, b, R=52)
    # dashed tape from Earth to the star
    a = ease_out(prog(t, 0.3, 0.6))
    for y in range(1240, 880, -36):
        d.line((W / 2, y, W / 2, y - 18), fill=(255, 107, 157), width=6)
    L = SS(W, H); dd = L.d; k = L.k
    dd.ellipse(((W / 2 - 60) * k, 1230 * k, (W / 2 + 60) * k, 1350 * k), fill=(40, 110, 210, 255))
    dd.ellipse(((W / 2 - 35) * k, 1250 * k, (W / 2 + 5) * k, 1290 * k), fill=(70, 170, 90, 255))
    img = L.done(); fr.paste(img, (0, 0), img)
    paste(fr, QM, W / 2 + 150, 1020, a, 1 + 0.05 * math.sin(t * 5))
    paste(fr, H0, W / 2, 120)
    paste(fr, HOOK, W / 2, 270, 1.0, 1 + 0.015 * math.sin(t * 4))
    caps(fr, 0, t, y=1380)

# ---------- S1 Harvard 1895: glass plates, 2,400 variable stars ----------
H1 = headline("HARVARD · *1895*", hl=CYAN, size=94)
NAME = pill("HENRIETTA LEAVITT · Harvard Observatory", 34, fg=(9, 14, 38), bg=CYAN)
random.seed(12)
DOTS = [(random.uniform(150, 930), random.uniform(560, 1110), random.uniform(1.5, 5.5)) for _ in range(420)]
VAR = random.sample(range(len(DOTS)), 40)
def plate(fr, t, a=1.0, marks=0.0):
    L = SS(W, H); d = L.d; k = L.k
    d.rounded_rectangle((120 * k, 530 * k, 960 * k, 1140 * k), radius=10 * k, fill=(232, 236, 232, int(255 * a)), outline=(160, 170, 180, int(255 * a)), width=int(4 * k))
    for x, y, r in DOTS:
        d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=(25, 25, 35, int(255 * a)))
    n = int(len(VAR) * marks)
    for j in VAR[:n]:
        x, y, r = DOTS[j]
        d.ellipse(((x - 16) * k, (y - 16) * k, (x + 16) * k, (y + 16) * k), outline=(230, 60, 60, int(255 * a)), width=int(3 * k))
    img = L.done(); fr.paste(img, (0, 0), img)
def loupe(fr, t):
    cx = 540 + 260 * math.sin(t * 0.6); cy = 830 + 160 * math.sin(t * 0.9 + 1)
    L = SS(W, H); d = L.d; k = L.k
    d.ellipse(((cx - 110) * k, (cy - 110) * k, (cx + 110) * k, (cy + 110) * k), fill=(255, 255, 255, 40), outline=(200, 160, 80, 255), width=int(10 * k))
    d.line(((cx + 78) * k, (cy + 78) * k, (cx + 160) * k, (cy + 160) * k), fill=(120, 80, 40, 255), width=int(22 * k))
    img = L.done(); fr.paste(img, (0, 0), img)
def s1(fr, t, d):
    sky(fr, t, 0.6)
    paste(fr, H1, W / 2, 120)
    appear(fr, NAME, W / 2, 270, t, 0.4, pop=True)
    pa = ease_out(prog(t, ls(2, 1) - 0.4, 0.6))
    if pa > 0:
        m = prog(t, ls(3, 1), 3.0)
        plate(fr, t, pa, m)
        if t < ls(3, 1) + 0.5:
            loupe(fr, t)
        if t > ls(3, 1):
            n = int(2400 * ease_out(m))
            cnt = boxed(text_img(f"*{n:,}* variable stars", 50, max_w=760, hl=YELLOW), pad=14, outline=(255, 209, 102, 200))
            paste(fr, cnt, W / 2, 1170)
    else:
        # observatory dome silhouette
        L = SS(W, H); dd = L.d; k = L.k
        dd.rectangle((340 * k, 900 * k, 740 * k, 1150 * k), fill=(40, 46, 80, 255))
        dd.pieslice((340 * k, 700 * k, 740 * k, 1100 * k), 180, 360, fill=(60, 68, 110, 255))
        dd.polygon([(520 * k, 700 * k), (560 * k, 700 * k), (600 * k, 860 * k), (480 * k, 860 * k)], fill=(20, 24, 50, 255))
        img = L.done(); fr.paste(img, (0, 0), img)
        star(fr, 660, 560, ceph_b(t, 1.6), R=16)
    caps(fr, 1, t)

# ---------- S2 Cepheids + 1912 law ----------
H2 = headline("*CEPHEID* STARS", hl=CYAN, size=96)
H2B = headline("THE *1912* DISCOVERY", hl=GREEN, size=94)
LAW = boxed(text_img("*Period* ↑  →  *Luminosity* ↑", 54, max_w=800, hl=GREEN), pad=16, outline=(91, 228, 155, 220))
LBL_S = text_img("short *period*", 36, max_w=360, hl=CYAN)
LBL_L = text_img("long *period*", 36, max_w=360, hl=ORANGE)
TL = text_img("brightness", 30, max_w=300, color=MUTED)
def s2(fr, t, d):
    sky(fr, t, 0.7)
    law = t > ls(5, 2)
    paste(fr, H2B if law else H2, W / 2, 120)
    if not law:
        b = ceph_b(t, 1.8)
        star(fr, W / 2, 560, b, R=58)
        curve(fr, 140, 860, 800, 260, t, 1.8, YELLOW, ease_out(prog(t, 1.0, 0.6)))
        paste(fr, TL, 230, 850, ease_out(prog(t, 1.0, 0.6)))
    else:
        u = t - ls(5, 2)
        star(fr, 300, 560, ceph_b(t, 0.9), R=30, col=(170, 210, 255))
        star(fr, 780, 560, ceph_b(t, 2.4), R=70)
        paste(fr, LBL_S, 300, 700, ease_out(prog(u, 0.3, 0.5)))
        paste(fr, LBL_L, 780, 700, ease_out(prog(u, 0.3, 0.5)))
        curve(fr, 90, 790, 400, 160, t, 0.9, CYAN, ease_out(prog(u, 0.6, 0.5)))
        curve(fr, 590, 760, 400, 190, t, 2.4, ORANGE, ease_out(prog(u, 0.6, 0.5)))
        appear(fr, LAW, W / 2, 1060, t, ls(5, 2) + 2.2, pop=True)
    caps(fr, 2, t)

# ---------- S3 inverse square: same bulb at d and 2d ----------
H3 = headline("DISTANCE FROM *LIGHT*", hl=YELLOW, size=92)
EQ = boxed(text_img("brightness ∝ 1/d²", 60, max_w=700, color=WHITE), pad=18, outline=(255, 209, 102, 220))
R1 = text_img("d  →  *1*", 46, max_w=300, hl=YELLOW)
R2 = text_img("2d  →  *1/4*", 46, max_w=320, hl=ORANGE)
def bulb(fr, cx, cy, glow, a=1.0):
    L = SS(W, H); d = L.d; k = L.k
    for m, al in ((3.0, 35), (2.0, 70), (1.4, 120)):
        r = 34 * m
        d.ellipse(((cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k), fill=(255, 220, 120, int(al * glow * a)))
    d.ellipse(((cx - 34) * k, (cy - 40) * k, (cx + 34) * k, (cy + 28) * k), fill=(255, 240, 180, int(255 * a)))
    d.rectangle(((cx - 18) * k, (cy + 24) * k, (cx + 18) * k, (cy + 50) * k), fill=(150, 150, 165, int(255 * a)))
    img = L.done(); fr.paste(img, (0, 0), img)
def eye(d, x, y):
    d.ellipse((x - 40, y - 24, x + 40, y + 24), fill=WHITE)
    d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(40, 60, 120))
def s3(fr, t, d):
    sky(fr, t, 0.5)
    paste(fr, H3, W / 2, 120)
    a = ease_out(prog(t, 0.4, 0.6))
    # row 1: bulb at d
    for (y, xb, g, lab, la) in ((560, 470, 1.0, R1, 1.0), (900, 860, 0.25, R2, 1.0)):
        eye(d, 140, y)
        d.line((190, y + 70, xb, y + 70), fill=(150, 160, 220), width=3)
        bulb(fr, xb, y, g, a)
        # light reaching the eye: fainter for the far bulb
        ov = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
        ImageDraw.Draw(ov).ellipse((0, 0, 119, 119), fill=(255, 230, 140, int(150 * g * a)))
        fr.paste(ov, (80, y - 60), ov)
        paste(fr, lab, (190 + xb) / 2, y + 85, ease_out(prog(t, ls(7, 3) + (1.0 if y > 600 else 0.2), 0.5)))
    appear(fr, EQ, W / 2, 1110, t, ls(7, 3) + 2.4, pop=True)
    caps(fr, 3, t)

# ---------- S4 Hubble 1924 Andromeda → she never saw it → Leavitt's law ----------
H4 = headline("1924 · *ANDROMEDA*", hl=ORANGE, size=96)
H4B = headline("1921 · *DEC 12*", hl=PINK, size=96)
H4C = headline("*LEAVITT'S* LAW", hl=GREEN, size=96)
MW = pin_label("Milky Way", 28, dot=CYAN)
AND = pin_label("Andromeda galaxy", 28, dot=ORANGE)
FIRST = boxed(text_img("*galaxy*-യിലേക്കുള്ള ആദ്യ ദൂരം!", 46, max_w=760, hl=ORANGE), pad=14, outline=(255, 159, 67, 200))
random.seed(24)
GAL = [(random.random(), random.uniform(-0.08, 0.08)) for _ in range(500)]
def galaxy(fr, cx, cy, size, t, a=1.0, col=(200, 190, 255)):
    L = SS(W, H); d = L.d; k = L.k
    for r, al in ((size * 0.35, 90), (size * 0.18, 160)):
        d.ellipse(((cx - r) * k, (cy - r * 0.45) * k, (cx + r) * k, (cy + r * 0.45) * k), fill=(255, 235, 200, int(al * a)))
    rot = t * 0.15
    for u, j in GAL:
        for arm in (0, math.pi):
            th = u * 4.2 + arm + rot
            r = size * (0.08 + 0.92 * u) * (1 + j)
            x = cx + r * math.cos(th); y = cy + r * math.sin(th) * 0.45
            s = 2.2
            d.ellipse(((x - s) * k, (y - s) * k, (x + s) * k, (y + s) * k), fill=col + (int(170 * a * (1 - 0.6 * u)),))
    img = L.done(); fr.paste(img, (0, 0), img)
def s4(fr, t, d):
    sky(fr, t)
    t9, t10 = ls(9, 4) - 0.2, ls(10, 4) - 0.2
    if t < t9:
        paste(fr, H4, W / 2, 120)
        galaxy(fr, 280, 1020, 170, t, 0.9, (170, 200, 255))
        paste(fr, MW, 280, 1120)
        z = ease_in_out(prog(t, 0.5, 3.0))
        galaxy(fr, 720, 560, 140 + 120 * z, t, 1.0)
        paste(fr, AND, 720, 760)
        b = ceph_b(t, 1.4)
        star(fr, 640 + 60 * z, 520, b, R=10 + 4 * z, col=(255, 200, 120))
        if t > ls(8, 4) + 2.5:
            for x in range(340, 640, 30):
                y = 960 - (x - 340) * 1.45
                d.line((x, y, x + 14, y - 20), fill=YELLOW, width=5)
        appear(fr, FIRST, W / 2, 300, t, ls(8, 4) + 5.0, pop=True)
    elif t < t10:
        a = ease_out(prog(t, t9, 0.6))
        paste(fr, H4B, W / 2, 120, a)
        # quiet candle-like Cepheid
        star(fr, W / 2, 700, 0.3 + 0.2 * ceph_b(t, 2.4), R=40, a=a)
        sub = text_img("1868 – 1921", 54, max_w=500, color=MUTED)
        paste(fr, sub, W / 2, 950, a)
    else:
        a = ease_out(prog(t, t10, 0.6))
        paste(fr, H4C, W / 2, 120, a)
        for j, (gx, gy, gs) in enumerate(((260, 520, 90), (560, 760, 120), (840, 560, 80), (420, 1020, 70), (800, 1000, 100))):
            galaxy(fr, gx, gy, gs, t + j, a * 0.9)
            star(fr, gx + gs * 0.4, gy - gs * 0.1, ceph_b(t, 1.0 + 0.4 * j), R=8, a=a)
        paste(fr, pill("STANDARD CANDLE", 36, fg=(9, 14, 38), bg=GREEN), W / 2, 300, a)
    caps(fr, 4, t)

# ---------- S5 concept quiz + comment question ----------
QZ = pill("QUIZ TIME", 46, fg=(9, 14, 38), bg=PINK)
CQZ = pill("Concept quiz", 32, fg=WHITE, bg=(80, 60, 160))
Q = text_img("ഒരു *bulb*-ൽ നിന്ന് 3 മടങ്ങ് ദൂരം മാറിയാൽ കാണുന്ന *brightness*?", 56, max_w=940, hl=YELLOW)
OPT_A = card(440, 140, fill=(79, 209, 255, 40), outline=(79, 209, 255, 200))
OPT_B = card(440, 140, fill=(255, 159, 67, 40), outline=(255, 159, 67, 200))
TA = text_img("A) 1/3", 48, max_w=420)
TB = text_img("B) 1/9", 48, max_w=420)
CQ = text_img("ലീവിറ്റിന്റെ കഥയിൽ നിങ്ങളെ *inspire* ചെയ്തത് എന്ത്? കമന്റിൽ പറയൂ", 46, max_w=940, hl=CYAN)
FOL = text_img("*Follow* ചെയ്യൂ", 58, max_w=900, hl=YELLOW)
def s5(fr, t, d):
    sky(fr, t)
    appear(fr, QZ, W / 2, 150, t, 0.1, pop=True)
    appear(fr, CQZ, W / 2, 250, t, 0.3)
    appear(fr, Q, W / 2, 350, t, 0.5)
    for i, (c, tx, cx) in enumerate(((OPT_A, TA, 290), (OPT_B, TB, 790))):
        pulse = 1 + 0.03 * math.sin((t - 4) * 6 + i * 3) if t > 4.5 else 1
        appear(fr, c, cx, 720, t, 3.6 + i * 0.4, pop=True)
        if t > 3.9 + i * 0.4:
            paste(fr, tx, cx, 752, ease_out(prog(t, 3.8 + i * 0.4, 0.4)), pulse)
    star(fr, W / 2, 990, ceph_b(t, 1.4), R=20)
    appear(fr, CQ, W / 2, 1110, t, 6.0)
    appear(fr, FOL, W / 2, 1400, t, 8.6, pop=True)

SCENES = [(S[i], f) for i, f in enumerate((s0, s1, s2, s3, s4, s5))]
VOICE = None
MUSIC_GAIN = 0.42
MUSIC = [(0.0, "space"), (ST[1], "cinematic"), (ST[2], "curious"), (ST[2] + ls(5, 2), "uplift"), (ST[3], "curious"),
         (ST[4], "space"), (ST[4] + ls(9, 4), "cinematic"), (ST[4] + ls(10, 4), "uplift"), (ST[5], "tension")]
MUSIC_SEED = 612
SFX = [(0.0, "whoosh"), (0.3, "ticks"), (ST[0] + HOOK_T, "pop"),
       (ST[1] + 0.1, "swoosh"), (ST[1] + 0.4, "pop"), (starts[2] - 0.4, "whoosh"), (starts[3], "ticks"), (starts[3] + 3.0, "ding"),
       (ST[2] + 0.1, "swoosh"), (starts[5] + 0.3, "pop"), (starts[5] + 2.2, "ding"),
       (ST[3] + 0.1, "swoosh"), (starts[7] + 0.2, "pop"), (starts[7] + 1.0, "pop"), (starts[7] + 2.4, "ding"),
       (ST[4] + 0.1, "whoosh"), (starts[8] + 2.5, "ticks"), (starts[8] + 5.0, "chime"), (starts[9] - 0.2, "thud"),
       (starts[10] - 0.2, "chime"),
       (ST[5] + 0.1, "pop"), (ST[5] + 3.6, "ticks"), (ST[5] + 6.0, "pop"), (ST[5] + 8.6, "chime")]
if __name__ == "__main__": print("total", round(ST[-1], 1), [round(x, 1) for x in S])
