"""6 Dec 2026 (Sun, science story) · Lise Meitner — the refugee physicist who first explained nuclear fission
(Christmas 1938, snowy walk with nephew Otto Frisch in Sweden); the 1944 Chemistry Nobel went to Otto Hahn alone;
element 109 is named Meitnerium after her.
Physics link: Plus Two Ch13 Nuclei — nuclear fission (heavy nucleus splits, ~200 MeV per U-235 fission), mass defect,
E = Δm c², chain reaction. The 'why': liquid-drop picture — nuclear force holds the drop together, the electric
repulsion of 92 protons pushes it apart; an extra neutron makes it wobble and stretch, the neck thins, repulsion wins.
Quiz: concept quiz, no PYQ label (searched plus-two-physics-christmas-pyq — Nuclei not in the Christmas portion —
and plus-two-physics-material: fission ★ but no exam-labelled question).
Sources: APS News "December 1938: Discovery of Nuclear Fission"; Britannica "Lise Meitner". No portrait, no quotes.
No voice by default: captions word by word at reading pace."""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reelkit
from storykit import *
from captions import Captions
reelkit.SYMBOLS |= set("✓✗→Δ²≈")

HANDLE = "@jmk.space"

LINES = [
    ("*Atom* പിളരുന്നത് ആദ്യം വിശദീകരിച്ചത് ഒരു സ്ത്രീ — പക്ഷേ *Nobel* കിട്ടിയത് മറ്റൊരാൾക്ക്!", YELLOW),                         # 0 hook
    ("1938, നാസി ജർമനി. ജൂത വംശജയായ *physicist* ലീസ് മൈറ്റ്നർക്ക് 30 വർഷം *research* ചെയ്ത *Berlin* വിടേണ്ടി വന്നു.", CYAN),       # 1
    ("അറുപതാം വയസ്സിൽ, രഹസ്യമായി, *Sweden*-ലേക്ക് ഒരു *refugee* ആയി രക്ഷപ്പെട്ടു.", ORANGE),                                       # 2
    ("*Berlin*-ൽ ഓട്ടോ ഹാൻ *uranium*-ൽ *neutron* ഇടിപ്പിച്ചു. കിട്ടിയത് *barium* — ഏകദേശം പകുതി വലുപ്പമുള്ള *atom*!", YELLOW),   # 3
    ("ഇത് എങ്ങനെ? ഹാൻ ലീസിന് കത്തെഴുതി.", PINK),                                                                               # 4
    ("*Christmas* 1938. മഞ്ഞിൽ ഒരു മരത്തടിയിൽ ഇരുന്ന് *nephew* ഓട്ടോ ഫ്രിഷിനൊപ്പം അവർ ഉത്തരം കണ്ടെത്തി.", CYAN),               # 5
    ("*Nucleus* ഒരു *liquid drop* പോലെ. *Nuclear force* അതിനെ ചേർത്ത് പിടിക്കുന്നു; 92 *protons*-ന്റെ *electric repulsion* പുറത്തേക്ക് തള്ളുന്നു.", GREEN),  # 6
    ("ഒരു *neutron* കൂടി വന്നാൽ *drop* ആടി നീളുന്നു, നടുവ് ഇടുങ്ങുന്നു — *repulsion* ജയിക്കുന്നു, രണ്ടായി പിളരുന്നു!", ORANGE),  # 7
    ("കഷണങ്ങളുടെ ആകെ *mass* അല്പം കുറവ് — ഒരു *proton*-ന്റെ ഏകദേശം അഞ്ചിലൊന്ന് *mass* കാണാനില്ല!", PINK),                     # 8
    ("ആ *mass* *energy* ആയി: *E = Δm c²* → ഒരു *fission*-ൽ ഏകദേശം *200 MeV*!", YELLOW),                                           # 9
    ("ഫ്രിഷ് പേരിട്ടു: *fission*. പുറത്തുവരുന്ന *neutrons* അടുത്ത *nuclei*-യെ പിളർത്തുന്നു — *chain reaction*, *nuclear reactor*-ന്റെ അടിസ്ഥാനം.", CYAN),  # 10
    ("1944: ഈ കണ്ടുപിടിത്തത്തിന് *Chemistry Nobel* — ഓട്ടോ ഹാന് മാത്രം. ലീസിന് ഇല്ല.", ORANGE),                                   # 11
    ("പക്ഷേ ഇന്ന് *periodic table*-ൽ *element 109*-ന്റെ പേര്: *Meitnerium*!", GREEN),                                             # 12
    ("*Nobel* കിട്ടിയില്ലെങ്കിലും അവരുടെ പേര് *periodic table*-ൽ എന്നേക്കും.", YELLOW),                                            # 13
]
PACE = 0.42
def _dur(i, extra): return len(LINES[i][0].split()) * PACE + extra

PLAN = [[0], [1, 2], [3, 4], [5], [6, 7], [8, 9, 10], [11, 12, 13], []]
GAP = {i: 1.3 for i in range(len(LINES))}
GAP.update({0: 1.2, 2: 1.4, 4: 1.2, 6: 1.8, 7: 1.8, 9: 1.8, 10: 1.6, 12: 1.8, 13: 2.0})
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

BG_IMG = grad(W, H, [(0, (6, 8, 22)), (0.5, (18, 12, 42)), (1, (6, 8, 24))])
random.seed(6)
SKY = [(random.uniform(0, W), random.uniform(0, 1300), random.uniform(0.8, 2.4), random.uniform(0, 6.3)) for _ in range(120)]
def sky(fr, t):
    fr.paste(BG_IMG, (0, 0))
    d = ImageDraw.Draw(fr)
    for x, y, r, ph in SKY:
        b = int(110 + 80 * math.sin(t * 1.3 + ph))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(b, b, min(255, b + 30)))

# ---------- nucleus as a liquid drop ----------
random.seed(92)
NUC = []  # nucleons inside unit circle: (x, y, is_proton)
while len(NUC) < 70:
    x, y = random.uniform(-1, 1), random.uniform(-1, 1)
    if x * x + y * y < 0.82 and all((x - a) ** 2 + (y - b) ** 2 > 0.025 for a, b, _ in NUC):
        NUC.append((x, y, len(NUC) % 2 == 0))
PROT, NEUT = (255, 92, 92), (170, 180, 210)

def drop(fr, cx, cy, R, p, wob=0.0, a=1.0, fly=0.0):
    """p: 0 round → 1 dumbbell (neck closed); fly>0: two fragments moving apart (px)."""
    L = SS(W, H); d = L.d; k = L.k
    sep = R * 0.95 * clamp(p) + fly
    r = R * (1 - 0.22 * clamp(p))
    sx = 1 + 0.08 * math.sin(wob)          # wobble: squash/stretch
    sy = 1 - 0.08 * math.sin(wob)
    glow = (255, 150, 80) if fly > 0 else (120, 170, 255)
    for side in (-1, 1):
        x0 = cx + side * sep
        d.ellipse(((x0 - r * 1.25 * sx) * k, (cy - r * 1.25 * sy) * k, (x0 + r * 1.25 * sx) * k, (cy + r * 1.25 * sy) * k), fill=glow + (int(40 * a),))
    if fly <= 0 and p < 1:   # neck
        nh = r * (1 - p) * 0.95
        d.rectangle(((cx - sep) * k, (cy - nh) * k, (cx + sep) * k, (cy + nh) * k), fill=(70, 80, 140, int(255 * a)))
    for side in (-1, 1):
        x0 = cx + side * sep
        d.ellipse(((x0 - r * sx) * k, (cy - r * sy) * k, (x0 + r * sx) * k, (cy + r * sy) * k), fill=(70, 80, 140, int(255 * a)))
    if p < 0.02 and fly <= 0:
        pts = [(cx + x * R * sx, cy + y * R * sy, pr) for x, y, pr in NUC]
    else:
        pts = []
        for j, (x, y, pr) in enumerate(NUC):
            side = -1 if x < 0 else 1
            pts.append((cx + side * sep + (x - side * 0.45) * r * 1.25 * sx, cy + y * r * 1.1 * sy, pr))
    nr = R * 0.105
    for x, y, pr in pts:
        c = PROT if pr else NEUT
        d.ellipse(((x - nr) * k, (y - nr) * k, (x + nr) * k, (y + nr) * k), fill=c + (int(255 * a),))
    img = L.done(); fr.paste(img, (0, 0), img)

def neutron(fr, x, y, a=1.0, r=16):
    L = SS(W, H); d = L.d; k = L.k
    d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=NEUT + (int(255 * a),), outline=(255, 255, 255, int(200 * a)), width=int(2 * k))
    img = L.done(); fr.paste(img, (0, 0), img)

def flash(fr, a):
    if a > 0.01:
        ov = Image.new("RGBA", (W, H), (255, 240, 200, int(140 * a))); fr.paste(ov, (0, 0), ov)

def fission_cycle(fr, cx, cy, R, tt, show_n=True):
    """one full cycle (0..4.4 s): neutron in → wobble → stretch → split + flash + 3 neutrons out."""
    if tt < 0.9:
        x = cx - 480 + 480 * (tt / 0.9) - R
        if show_n: neutron(fr, x, cy)
        drop(fr, cx, cy, R, 0)
    elif tt < 1.8:
        drop(fr, cx, cy, R, 0.0, wob=(tt - 0.9) * 14)
    elif tt < 2.6:
        drop(fr, cx, cy, R, ease_in_out((tt - 1.8) / 0.8), wob=(tt - 1.8) * 10)
    else:
        u = tt - 2.6
        drop(fr, cx, cy, R, 1.0, fly=ease_out(min(1, u / 1.2)) * 230)
        for j, th in enumerate((-1.2, 0.2, 1.7)):
            dd = 60 + u * 330
            neutron(fr, cx + dd * math.cos(th) * 0.6, cy + dd * math.sin(th) * 0.9, a=max(0, 1 - u / 1.8), r=13)
        flash(fr, max(0, 1 - u / 0.4))
    return tt

# ---------- S0 hook ----------
H0 = headline("ATOM *SPLIT!*", hl=ORANGE, size=104)
HOOK = text_img("*Atom* പിളർന്നത് വിശദീകരിച്ചത് അവർ — *Nobel* കിട്ടിയത് മറ്റൊരാൾക്ക്!", 62, max_w=980, hl=YELLOW)
def s0(fr, t, d):
    sky(fr, t)
    fission_cycle(fr, W / 2, 860, 150, (t + 1.7) % 4.4)
    paste(fr, H0, W / 2, 110)
    paste(fr, HOOK, W / 2, 280, 1.0, 1 + 0.015 * math.sin(t * 4))
    caps(fr, 0, t)

# ---------- S1 Berlin → Sweden escape ----------
H1 = headline("BERLIN · *1938*", hl=CYAN, size=96)
NAME = pill("LISE MEITNER · Physicist, Austria", 36, fg=(9, 14, 38), bg=CYAN)
P_BER = pin_label("Berlin", 32, dot=RED)
P_SWE = pin_label("Sweden", 32, dot=GREEN)
AGE = boxed(text_img("*60* വയസ്സ് · *refugee*", 46, max_w=600, hl=ORANGE), pad=14, outline=(255, 159, 67, 200))
B, SW = (360, 1080), (720, 560)
def s1(fr, t, d):
    sky(fr, t)
    paste(fr, H1, W / 2, 110)
    appear(fr, NAME, W / 2, 260, t, 0.4, pop=True)
    paste(fr, P_BER, B[0] + 40, B[1] + 20, ease_out(prog(t, 0.8, 0.5)))
    L = SS(W, H); dd = L.d; k = L.k
    dd.ellipse(((B[0] - 14) * k, (B[1] - 14) * k, (B[0] + 14) * k, (B[1] + 14) * k), fill=RED + (255,))
    t2 = ls(2, 1)
    p = ease_in_out(prog(t, t2 + 0.3, 3.5))
    if p > 0:
        n = 40
        for j in range(int(n * p)):
            u0, u1 = j / n, (j + 0.5) / n
            def pt(u): return (B[0] + (SW[0] - B[0]) * u + 120 * math.sin(math.pi * u), B[1] + (SW[1] - B[1]) * u)
            a0, a1 = pt(u0), pt(min(u1, p))
            dd.line((a0[0] * k, a0[1] * k, a1[0] * k, a1[1] * k), fill=YELLOW + (230,), width=int(7 * k))
        x, y = B[0] + (SW[0] - B[0]) * p + 120 * math.sin(math.pi * p), B[1] + (SW[1] - B[1]) * p
        dd.ellipse(((x - 18) * k, (y - 18) * k, (x + 18) * k, (y + 18) * k), fill=WHITE + (255,))
    if p >= 1:
        dd.ellipse(((SW[0] - 14) * k, (SW[1] - 14) * k, (SW[0] + 14) * k, (SW[1] + 14) * k), fill=GREEN + (255,))
    img = L.done(); fr.paste(img, (0, 0), img)
    if p >= 1: paste(fr, P_SWE, SW[0] + 30, SW[1] - 90, ease_out(prog(t, t2 + 3.8, 0.4)))
    appear(fr, AGE, W / 2, 400, t, t2 + 0.6, pop=True)
    caps(fr, 1, t)

# ---------- S2 Hahn's puzzle: uranium → barium? ----------
H2 = headline("URANIUM ... *BARIUM?*", hl=YELLOW, size=92)
U_T = boxed(text_img("*U*  (Z = 92)", 52, max_w=420, hl=CYAN), pad=16, outline=(79, 209, 255, 200))
BA_T = boxed(text_img("*Ba*  (Z = 56)", 52, max_w=420, hl=YELLOW), pad=16, outline=(255, 209, 102, 200))
Q_T = text_img("?", 160, max_w=200, color=PINK)
LETTER = pill("Hahn → Lise : “എങ്ങനെ?” ✉", 38, fg=WHITE, bg=(150, 60, 120))
def s2(fr, t, d):
    sky(fr, t)
    paste(fr, H2, W / 2, 110)
    appear(fr, U_T, 300, 300, t, 0.5, pop=True)
    # neutron hits a big nucleus, a smaller 'barium' appears
    cyc = t % 4.4
    fission_cycle(fr, W / 2, 760, 120, cyc)
    appear(fr, BA_T, 780, 300, t, ls(3, 2) + 3.4, pop=True)
    if t > ls(3, 2) + 3.4:
        arrow(d, 480, 345, 600, 345, WHITE, 8, 26)
    if t > ls(4, 2):
        paste(fr, Q_T, W / 2, 380, 1.0, 1 + 0.06 * math.sin(t * 6))
        appear(fr, LETTER, W / 2, 1060, t, ls(4, 2) + 0.6, pop=True)
    caps(fr, 2, t)

# ---------- S3 Christmas walk in the snow ----------
H3 = headline("CHRISTMAS *1938*", hl=CYAN, size=96)
NAMES = pill("Lise Meitner + Otto Frisch (nephew)", 34, fg=(9, 14, 38), bg=CYAN)
random.seed(12)
SNOW = [(random.uniform(0, W), random.uniform(0, H), random.uniform(2, 5), random.uniform(40, 110)) for _ in range(140)]
def person(d, x, y, col, s=1.0):
    d.ellipse((x - 26 * s, y - 150 * s, x + 26 * s, y - 98 * s), fill=(230, 200, 170))
    d.rounded_rectangle((x - 40 * s, y - 98 * s, x + 40 * s, y - 10 * s), radius=int(22 * s), fill=col)
    d.line((x - 20 * s, y - 10 * s, x - 40 * s, y + 50 * s), fill=col, width=int(16 * s))
    d.line((x + 20 * s, y - 10 * s, x + 30 * s, y + 50 * s), fill=col, width=int(16 * s))
def s3(fr, t, d):
    sky(fr, t)
    # snowy ground + trees
    d.rectangle((0, 1130, W, 1320), fill=(225, 232, 245))
    for x in (110, 960, 860):
        d.polygon([(x, 760), (x - 90, 1130), (x + 90, 1130)], fill=(30, 70, 60))
        d.polygon([(x, 700), (x - 60, 900), (x + 60, 900)], fill=(40, 90, 70))
    d.rounded_rectangle((300, 1080, 780, 1130), radius=20, fill=(110, 70, 40))   # tree trunk (log)
    person(d, 430, 1080, (120, 60, 90))
    person(d, 650, 1080, (40, 70, 140))
    # paper with a drop sketch
    pa = ease_out(prog(t, ls(5, 3) + 3.0, 0.6))
    if pa > 0:
        L = SS(W, H); dd = L.d; k = L.k
        dd.rounded_rectangle((390 * k, 640 * k, 690 * k, 860 * k), radius=12 * k, fill=(250, 246, 230, int(255 * pa)))
        dd.ellipse((440 * k, 705 * k, 560 * k, 800 * k), outline=(40, 40, 120, int(255 * pa)), width=int(4 * k))
        dd.ellipse((520 * k, 705 * k, 640 * k, 800 * k), outline=(40, 40, 120, int(255 * pa)), width=int(4 * k))
        img = L.done(); fr.paste(img, (0, 0), img)
        arrow(d, 540, 870, 540, 960, YELLOW, 7, 24)
    for x, y, r, sp in SNOW:
        yy = (y + t * sp) % H
        xx = x + 12 * math.sin(t + y)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(240, 245, 255))
    paste(fr, H3, W / 2, 110)
    appear(fr, NAMES, W / 2, 260, t, 0.6, pop=True)
    caps(fr, 3, t)

# ---------- S4 liquid drop physics ----------
H4 = headline("LIQUID *DROP*", hl=GREEN, size=100)
H4B = headline("NUCLEUS *SPLITS!*", hl=ORANGE, size=100)
NF = boxed(text_img("*Nuclear force*: ചേർത്ത് പിടിക്കുന്നു", 40, max_w=700, hl=GREEN), pad=12, outline=(91, 228, 155, 200))
REP = boxed(text_img("92 *protons*: *repulsion*", 40, max_w=600, hl=RED), pad=12, outline=(255, 92, 92, 200))
def s4(fr, t, d):
    sky(fr, t)
    cx, cy, R = W / 2, 780, 170
    t7 = ls(7, 4)
    if t < t7:
        paste(fr, H4, W / 2, 110)
        drop(fr, cx, cy, R, 0, wob=t * 2)
        a = ease_out(prog(t, 1.2, 0.6))
        if a > 0:   # inward arrows (nuclear force)
            for th in (0.4, 2.0, 3.6, 5.2):
                r1, r2 = R + 150, R + 40
                arrow(d, cx + r1 * math.cos(th), cy + r1 * math.sin(th), cx + r2 * math.cos(th), cy + r2 * math.sin(th), GREEN, 9, 28)
        b = ease_out(prog(t, 3.8, 0.6))
        if b > 0:   # outward arrows (repulsion)
            for th in (-0.4, 1.2, 2.8, 4.4):
                r1, r2 = R * 0.45, R + 110 * b
                arrow(d, cx + r1 * math.cos(th), cy + r1 * math.sin(th), cx + r2 * math.cos(th), cy + r2 * math.sin(th), RED, 8, 26)
        appear(fr, NF, W / 2, 300, t, 1.2, pop=True)
        appear(fr, REP, W / 2, 1060, t, 3.8, pop=True)
    else:
        u = t - t7
        paste(fr, H4B, W / 2, 110)
        fission_cycle(fr, cx, cy, R, min(u * 0.9, 4.39))
        if u > 3.2:
            appear(fr, REP, W / 2, 300, t, t7 + 3.2, pop=True)
    caps(fr, 4, t)

# ---------- S5 missing mass → energy → chain reaction ----------
H5 = headline("MISSING *MASS*", hl=PINK, size=100)
H5B = headline("CHAIN *REACTION*", hl=CYAN, size=96)
LB1 = text_img("U-235 + n", 42, max_w=400, color=WHITE)
LB2 = text_img("കഷണങ്ങൾ", 42, max_w=400, color=WHITE)
DM = boxed(text_img("*Δm*", 50, max_w=200, hl=PINK), pad=10, outline=(255, 107, 157, 200))
EQ = boxed(text_img("E = Δm c²", 66, max_w=600, color=WHITE), pad=18, outline=(255, 209, 102, 220))
MEV = pill("≈ 200 MeV / fission", 46, fg=(9, 14, 38), bg=YELLOW)
FIS = pill("FISSION", 46, fg=(9, 14, 38), bg=CYAN)
def chain(fr, d, u):
    """generations of splitting nuclei: 1 → 3 → 9 (simple tree)."""
    gens = [[(W / 2, 560)]]
    for g in range(2):
        nxt = []
        for (x, y) in gens[-1]:
            for j in (-1, 0, 1):
                nxt.append((x + j * (300 / (g + 1) ** 1.4), y + 230))
        gens.append(nxt)
    for g, row in enumerate(gens):
        a = ease_out(clamp(u - g * 1.1))
        if a <= 0: continue
        for (x, y) in row:
            if g > 0:
                pass
            lit = clamp(u - g * 1.1 - 0.5) > 0
            L = SS(W, H); dd = L.d; k = L.k
            r = 34 if g < 2 else 24
            col = (255, 170, 90) if lit else (90, 110, 190)
            dd.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=col + (int(255 * a),))
            img = L.done(); fr.paste(img, (0, 0), img)
        if g + 1 < len(gens):
            b = ease_out(clamp(u - g * 1.1 - 0.5))
            if b > 0:
                for (x, y) in row:
                    for (x2, y2) in gens[g + 1]:
                        if abs(x2 - x) < 330 and y2 > y:
                            arrow(d, x, y + 36, x + (x2 - x) * b * 0.8, y + 36 + (y2 - y - 72) * b, NEUT, 5, 16)
def s5(fr, t, d):
    sky(fr, t)
    t9, t10 = ls(9, 5), ls(10, 5)
    if t < t10:
        paste(fr, H5, W / 2, 110)
        # two mass bars
        a = ease_out(prog(t, 0.3, 0.6)); bshr = ease_out(prog(t, 1.6, 0.8))
        full, short = 720, 720 - 70 * bshr
        x0 = 180
        L = SS(W, H); dd = L.d; k = L.k
        dd.rounded_rectangle((x0 * k, 380 * k, (x0 + full * a) * k, 450 * k), radius=12 * k, fill=CYAN + (255,))
        dd.rounded_rectangle((x0 * k, 560 * k, (x0 + short * a) * k, 630 * k), radius=12 * k, fill=ORANGE + (255,))
        if bshr > 0.2:
            dd.rounded_rectangle(((x0 + short) * k, 560 * k, (x0 + full) * k, 630 * k), radius=12 * k, outline=PINK + (255,), width=int(4 * k))
        img = L.done(); fr.paste(img, (0, 0), img)
        paste(fr, LB1, x0 + 200, 300, a)
        paste(fr, LB2, x0 + 200, 480, a)
        if bshr > 0.6: paste(fr, DM, x0 + full - 35, 650, ease_out(prog(t, 2.2, 0.4)))
        appear(fr, EQ, W / 2, 820, t, t9 + 0.3, pop=True)
        appear(fr, MEV, W / 2, 1010, t, t9 + 4.0, pop=True)
        if t > t9 + 4.0: flash(fr, max(0, 1 - (t - t9 - 4.0) / 0.4))
    else:
        u = t - t10
        paste(fr, H5B, W / 2, 110)
        appear(fr, FIS, W / 2, 290, t, t10 + 0.2, pop=True)
        chain(fr, d, u * 0.8 - 0.5)
    caps(fr, 5, t)

# ---------- S6 Nobel twist + Meitnerium ----------
H6 = headline("1944 *NOBEL* PRIZE", hl=YELLOW, size=96)
H6B = headline("ELEMENT *109*", hl=GREEN, size=104)
WHO1 = pill("Otto Hahn ✓ (Chemistry)", 38, fg=(9, 14, 38), bg=YELLOW)
WHO2 = pill("Lise Meitner ✗", 38, fg=WHITE, bg=(150, 50, 60))
FOREVER = boxed(text_img("*Periodic table*-ൽ എന്നേക്കും", 48, max_w=760, hl=GREEN), pad=16, outline=(91, 228, 155, 220))
F_BIG = F(POP, 210); F_SM = F(POP, 44)
def tile(fr, cx, cy, a, glow):
    w, h = 420, 480
    img = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0)); dd = ImageDraw.Draw(img)
    g = int((90 + 60 * glow) * a)
    dd.rounded_rectangle((0, 0, w + 79, h + 79), radius=50, fill=(91, 228, 155, g // 3))
    dd.rounded_rectangle((40, 40, w + 40, h + 40), radius=30, fill=(20, 60, 50, int(240 * a)), outline=(91, 228, 155, int(255 * a)), width=6)
    dd.text((70, 66), "109", font=F_SM, fill=(255, 255, 255, int(255 * a)))
    dd.text((w / 2 + 40, h / 2 + 30), "Mt", font=F_BIG, fill=(91, 228, 155, int(255 * a)), anchor="mm")
    dd.text((w / 2 + 40, h - 10), "Meitnerium", font=F_SM, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    fr.paste(img, (int(cx - img.width / 2), int(cy)), img)
def medal(fr, cx, cy, a):
    L = SS(W, H); dd = L.d; k = L.k
    dd.polygon([((cx - 70) * k, (cy - 260) * k), ((cx - 10) * k, (cy - 100) * k), ((cx - 50) * k, (cy - 100) * k)], fill=(60, 90, 200, int(255 * a)))
    dd.polygon([((cx + 70) * k, (cy - 260) * k), ((cx + 10) * k, (cy - 100) * k), ((cx + 50) * k, (cy - 100) * k)], fill=(200, 60, 70, int(255 * a)))
    dd.ellipse(((cx - 130) * k, (cy - 130) * k, (cx + 130) * k, (cy + 130) * k), fill=(240, 190, 70, int(255 * a)), outline=(255, 230, 140, int(255 * a)), width=int(8 * k))
    img = L.done(); fr.paste(img, (0, 0), img)
    paste(fr, text_img("1944", 66, max_w=260, color=(90, 60, 10)), cx, cy - 55, a)
def s6(fr, t, d):
    sky(fr, t)
    tb = ls(12, 6) - 0.3
    if t < tb:
        paste(fr, H6, W / 2, 110)
        medal(fr, W / 2, 620, ease_out(prog(t, 0.2, 0.6)))
        appear(fr, WHO1, W / 2, 860, t, ls(11, 6) + 3.0, pop=True)
        appear(fr, WHO2, W / 2, 970, t, ls(11, 6) + 4.6, pop=True)
    else:
        a = ease_out(prog(t, tb, 0.6))
        paste(fr, H6B, W / 2, 110, a)
        tile(fr, W / 2, 330, a, 0.5 + 0.5 * math.sin(t * 3))
        appear(fr, FOREVER, W / 2, 1000, t, ls(13, 6) + 0.5, pop=True)
    caps(fr, 6, t)

# ---------- S7 concept quiz + comment question ----------
QZ = pill("QUIZ TIME", 46, fg=(9, 14, 38), bg=PINK)
CONC = pill("Concept quiz · Plus Two · Nuclei", 32, fg=WHITE, bg=(80, 60, 160))
Q = text_img("ഒരു *U-235* *fission*-ൽ ഏകദേശം എത്ര *energy* പുറത്തുവരും?", 56, max_w=940, hl=YELLOW)
OPT_A = card(440, 140, fill=(79, 209, 255, 40), outline=(79, 209, 255, 200))
OPT_B = card(440, 140, fill=(255, 159, 67, 40), outline=(255, 159, 67, 200))
TA = text_img("A) 200 MeV", 46, max_w=420)
TB = text_img("B) 2 eV", 46, max_w=420)
CQ = text_img("ലീസിന് *Nobel* കൊടുക്കേണ്ടതായിരുന്നോ? കമന്റിൽ പറയൂ", 46, max_w=940, hl=CYAN)
FOL = text_img("*Follow* ചെയ്യൂ", 58, max_w=900, hl=YELLOW)
def s7(fr, t, d):
    sky(fr, t)
    appear(fr, QZ, W / 2, 150, t, 0.1, pop=True)
    appear(fr, CONC, W / 2, 250, t, 0.3)
    appear(fr, Q, W / 2, 350, t, 0.5)
    for i, (c, tx, cx) in enumerate(((OPT_A, TA, 290), (OPT_B, TB, 790))):
        pulse = 1 + 0.03 * math.sin((t - 4) * 6 + i * 3) if t > 4.5 else 1
        appear(fr, c, cx, 640, t, 3.2 + i * 0.4, pop=True)
        if t > 3.5 + i * 0.4:
            paste(fr, tx, cx, 672, ease_out(prog(t, 3.4 + i * 0.4, 0.4)), pulse)
    fission_cycle(fr, W / 2, 960, 70, t % 4.4, show_n=False)
    appear(fr, CQ, W / 2, 1120, t, 5.6)
    appear(fr, FOL, W / 2, 1400, t, 8.4, pop=True)

SCENES = [(S[i], f) for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7))]
VOICE = None
MUSIC_GAIN = 0.42
MUSIC = [(0.0, "tension"), (ST[1], "cinematic"), (ST[2], "curious"), (ST[3], "space"), (ST[4], "curious"),
         (ST[5], "electric"), (ST[6], "cinematic"), (ST[6] + ls(12, 6), "uplift"), (ST[7], "tension")]
MUSIC_SEED = 612
SFX = [(0.0, "whoosh"), (0.9, "thunder"), (5.3, "zap"), (ST[1] + 0.1, "swoosh"), (ST[1] + 0.4, "pop"), (starts[2] + 0.3, "whoosh"), (starts[2] + 3.8, "ding"),
       (ST[2] + 0.1, "swoosh"), (ST[2] + 0.5, "pop"), (ST[2] + 2.6, "zap"), (starts[3] + 3.4, "ding"), (starts[4] + 0.6, "pop"),
       (ST[3] + 0.1, "whoosh"), (ST[3] + 0.6, "chime"), (starts[5] + 3.0, "ding"),
       (ST[4] + 0.1, "swoosh"), (ST[4] + 1.2, "pop"), (ST[4] + 3.8, "boing"), (starts[7] + 2.9, "thunder"),
       (ST[5] + 0.1, "swoosh"), (ST[5] + 2.2, "ding"), (starts[9] + 0.3, "pop"), (starts[9] + 4.0, "thunder"),
       (starts[10] + 0.2, "pop"), (starts[10] + 1.2, "zap"), (starts[10] + 2.6, "zap"),
       (ST[6] + 0.1, "swoosh"), (ST[6] + 0.3, "chime"), (starts[11] + 3.0, "pop"), (starts[11] + 4.6, "thud"),
       (starts[12] - 0.3, "whoosh"), (starts[12] + 0.4, "chime"), (starts[13] + 0.5, "ding"),
       (ST[7] + 0.1, "pop"), (ST[7] + 3.2, "ticks"), (ST[7] + 5.6, "pop"), (ST[7] + 8.4, "chime")]
if __name__ == "__main__": print("total", round(ST[-1], 1), [round(x, 1) for x in S])
