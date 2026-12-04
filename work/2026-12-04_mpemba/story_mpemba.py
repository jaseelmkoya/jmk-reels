"""4 Dec 2026 (Fri, little-known phenomenon + scientist) · Erasto Mpemba — the Tanzanian schoolboy who was laughed at
(1963, Magamba Secondary School, ice-cream mix put in the freezer while hot froze first), tested with Dr Denis Osborne
(University College, Dar es Salaam) → paper "Cool?" in Physics Education (1969) → the "Mpemba effect".
Still debated: careful 2016 experiments (Burridge & Linden) did not find it; other studies do under some conditions.
Physics link: Plus One Ch10 Thermal Properties of Matter — Newton's law of cooling (rate of heat loss ∝ temperature
difference). By that law alone hot water cannot overtake cold water → the 'paradox'; proposed extras: evaporation,
convection, dissolved gases, supercooling.
Quiz: PYQ · Plus One March 2024 + March 2025 ("State Newton's law of cooling").
Sources: Wikipedia "Erasto B. Mpemba" / "Mpemba effect"; PBS NOVA "The ice cream that changed physics";
Quanta Magazine 2022 "Does hot water freeze faster than cold? Physicists keep asking". No portrait (real person), no quotes.
No voice by default: captions word by word at reading pace."""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reelkit
from storykit import *
from captions import Captions
reelkit.SYMBOLS |= set("✓✗↻₁₂ω∝")

HANDLE = "@jmk.space"

LINES = [
    ("ചൂടുവെള്ളം തണുത്ത വെള്ളത്തേക്കാൾ വേഗം *ice* ആകുമോ? ഒരു സ്കൂൾ കുട്ടി പറഞ്ഞു: ആകും!", YELLOW),                    # 0 hook
    ("1963, *Tanzania*. 13 വയസ്സുള്ള എറാസ്റ്റോ എംപെംബ സ്കൂളിൽ *ice cream* ഉണ്ടാക്കുകയായിരുന്നു.", CYAN),                 # 1
    ("*Freezer*-ൽ സ്ഥലം കിട്ടാൻ, ചൂടുള്ള *milk mix* തണുക്കാൻ കാത്തുനിൽക്കാതെ നേരെ വെച്ചു.", ORANGE),                    # 2
    ("അത്ഭുതം! അവന്റെ ചൂടുള്ള *mix* ആണ് ആദ്യം *ice cream* ആയത്!", YELLOW),                                             # 3
    ("പറഞ്ഞപ്പോൾ *teacher* തെറ്റാണെന്ന് പറഞ്ഞു, കൂട്ടുകാർ കളിയാക്കി ചിരിച്ചു.", PINK),                                   # 4
    ("പക്ഷേ എംപെംബ ചോദ്യം ഉപേക്ഷിച്ചില്ല. സ്കൂളിൽ വന്ന *physicist* ഡോ. ഡെനിസ് ഓസ്ബോണിനോട് ചോദിച്ചു: എന്തുകൊണ്ട്?", CYAN),  # 5
    ("ഓസ്ബോൺ *lab*-ൽ പരീക്ഷിച്ചു. 1969-ൽ ഇരുവരും ചേർന്ന് *paper* എഴുതി — ഇന്ന് പേര് *Mpemba effect*!", GREEN),           # 6
    ("എന്താണ് ഇതിലെ വിചിത്രം? *Newton's law of cooling*: തണുക്കുന്ന *rate* ∝ *temperature difference*.", YELLOW),        # 7
    ("ചൂടുവെള്ളം ആദ്യം വേഗം തണുക്കും — പക്ഷേ തണുത്ത വെള്ളത്തിന്റെ *temperature*-ലൂടെ കടന്നുപോകണം. പിന്നെ എങ്ങനെ മുന്നിലെത്തും?", CYAN),  # 8
    ("ശാസ്ത്രജ്ഞരുടെ ഊഹങ്ങൾ: *evaporation* കൊണ്ട് *mass* കുറയുന്നു, *convection*, *dissolved gases*, *supercooling*.", ORANGE),  # 9
    ("ട്വിസ്റ്റ്: 2016-ലെ ശ്രദ്ധയോടെയുള്ള *experiments*-ൽ ഇത് കണ്ടില്ല! ഇന്നും *debate* തുടരുന്നു.", PINK),              # 10
    ("കളിയാക്കിയ ചോദ്യം 60 വർഷമായി *physicists*-നെ ചിന്തിപ്പിക്കുന്നു. ചോദ്യം ചോദിക്കാൻ മടിക്കരുത്!", GREEN),          # 11
]
PACE = 0.42
def _dur(i, extra): return len(LINES[i][0].split()) * PACE + extra

PLAN = [[0], [1, 2, 3, 4], [5, 6], [7, 8], [9, 10, 11], []]
GAP = {0: 1.4, 1: 1.2, 2: 1.2, 3: 1.4, 4: 1.6, 5: 1.4, 6: 1.8, 7: 2.0, 8: 1.8, 9: 1.8, 10: 1.8, 11: 2.0}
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

BG_IMG = grad(W, H, [(0, (6, 14, 34)), (0.55, (12, 30, 62)), (1, (6, 10, 26))])
random.seed(4)
SNOW = [(random.uniform(0, W), random.uniform(0, H), random.uniform(1.5, 4), random.uniform(20, 60), random.uniform(0, 6.3)) for _ in range(90)]
def frosty(fr, t):
    fr.paste(BG_IMG, (0, 0))
    d = ImageDraw.Draw(fr)
    for x, y, r, sp, ph in SNOW:
        yy = (y + t * sp) % H; xx = x + 12 * math.sin(t * 0.8 + ph)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(200, 225, 255))

# ---------- cups & freezer ----------
HOT, COLD = (255, 110, 60), (80, 170, 255)
def cup(L, cx, base, w, h, col, ice, steam_t=None, a=1.0):
    """beaker drawn on SS layer L; ice 0..1 = how frozen (white/blue crystal fill from top)."""
    d, k = L.d, L.k
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, base - h, base
    d.rounded_rectangle((x0 * k, (y0 + h * 0.18) * k, x1 * k, y1 * k), radius=14 * k, fill=col + (int(220 * a),))
    if ice > 0:
        ih = (h * 0.82) * ice
        d.rounded_rectangle((x0 * k, (y0 + h * 0.18) * k, x1 * k, (y0 + h * 0.18 + ih) * k), radius=14 * k, fill=(225, 245, 255, int(240 * a)))
        for j in range(int(6 * ice) + 1):
            sx = x0 + 15 + (j * 37) % max(1, int(w - 30)); sy = y0 + h * 0.18 + 12 + (j * 23) % max(1, int(ih))
            d.line((sx * k, (sy - 9) * k, sx * k, (sy + 9) * k), fill=(150, 200, 250, int(255 * a)), width=2 * k)
            d.line(((sx - 9) * k, sy * k, (sx + 9) * k, sy * k), fill=(150, 200, 250, int(255 * a)), width=2 * k)
    d.rounded_rectangle((x0 * k, y0 * k, x1 * k, y1 * k), radius=16 * k, outline=(235, 240, 255, int(230 * a)), width=5 * k)
    if steam_t is not None:
        for j in range(3):
            ph = (steam_t * 0.7 + j / 3) % 1
            sx = cx - w * 0.25 + j * w * 0.25 + 14 * math.sin(ph * 6 + j)
            sy = y0 - 10 - ph * 120
            r = 12 + ph * 16
            d.ellipse(((sx - r) * k, (sy - r) * k, (sx + r) * k, (sy + r) * k), fill=(235, 235, 245, int(150 * (1 - ph) * a)))

def freezer(fr, t, cy, ice_hot, ice_cold, steam=True, show_temp=True):
    L = SS(W, H); d = L.d; k = L.k
    fx0, fx1, fy0, fy1 = 150, 930, cy - 330, cy + 300
    d.rounded_rectangle((fx0 * k, fy0 * k, fx1 * k, fy1 * k), radius=40 * k, fill=(215, 230, 245, 255))
    d.rounded_rectangle(((fx0 + 40) * k, (fy0 + 40) * k, (fx1 - 40) * k, (fy1 - 40) * k), radius=24 * k, fill=(30, 60, 100, 255))
    for j in range(5):  # frost on the inner walls
        d.ellipse(((fx0 + 50 + j * 160) * k, (fy0 + 30) * k, (fx0 + 140 + j * 160) * k, (fy0 + 70) * k), fill=(235, 245, 255, 200))
    cup(L, 380, fy1 - 70, 220, 300, HOT, ice_hot, t if steam and ice_hot < 0.3 else None)
    cup(L, 700, fy1 - 70, 220, 300, COLD, ice_cold)
    img = L.done(); fr.paste(img, (0, 0), img)
    if show_temp:
        paste(fr, pill("HOT", 34, fg=WHITE, bg=(200, 70, 40)), 380, fy0 + 70)
        paste(fr, pill("COLD", 34, fg=(9, 14, 38), bg=(120, 200, 255)), 700, fy0 + 70)

# ---------- S0 hook ----------
H0 = headline("HOT *vs* COLD", hl=YELLOW, size=104)
HOOK = text_img("ഏത് ആദ്യം *ice* ആകും?", 66, max_w=980, hl=YELLOW)
WIN = pill("HOT WINS?!", 46, fg=(9, 14, 38), bg=YELLOW)
def s0(fr, t, d):
    frosty(fr, t)
    p = ease_in_out(prog(t, 1.0, S[0] - 1.6))
    freezer(fr, t, 800, min(1, p * 1.25), p * 0.7)
    paste(fr, H0, W / 2, 110)
    paste(fr, HOOK, W / 2, 255, 1.0, 1 + 0.015 * math.sin(t * 4))
    if p > 0.75: appear(fr, WIN, 380, 1000, t, 1.0 + 0.75 * (S[0] - 1.6) * 0.95, pop=True)
    caps(fr, 0, t)

# ---------- S1 Tanzania 1963: ice cream, laughed at ----------
H1 = headline("TANZANIA · *1963*", hl=CYAN, size=96)
NAME = pill("ERASTO MPEMBA · age 13", 38, fg=(9, 14, 38), bg=CYAN)
LAUGH = [boxed(text_img(s, 46, max_w=300, hl=PINK), pad=12, outline=(255, 107, 157, 200)) for s in ("*HA HA!*", "*തെറ്റ്!*", "*HA HA!*")]
def icecream(fr, cx, cy, s=1.0, melt=0.0, a=1.0):
    L = SS(W, H); d = L.d; k = L.k
    d.polygon([((cx - 70 * s) * k, cy * k), ((cx + 70 * s) * k, cy * k), (cx * k, (cy + 220 * s) * k)], fill=(215, 160, 90, int(255 * a)))
    for j in range(4):
        d.line(((cx - 60 * s + j * 35 * s) * k, (cy + 10) * k, (cx - 10 * s + j * 12 * s) * k, (cy + 150 * s) * k), fill=(170, 120, 60, int(255 * a)), width=3 * k)
    for (dx, dy, r, c) in ((-35, -40, 62, (255, 235, 245)), (38, -45, 58, (255, 190, 215)), (0, -105, 60, (250, 245, 230))):
        d.ellipse(((cx + dx * s - r * s) * k, (cy + dy * s - r * s) * k, (cx + dx * s + r * s) * k, (cy + dy * s + r * s) * k), fill=c + (int(255 * a),))
    img = L.done(); fr.paste(img, (0, 0), img)
def s1(fr, t, d):
    frosty(fr, t)
    paste(fr, H1, W / 2, 110)
    appear(fr, NAME, W / 2, 255, t, 0.4, pop=True)
    if t < ls(2, 1):
        icecream(fr, W / 2, 680, 1.4, a=ease_out(prog(t, 0.6, 0.5)))
    elif t < ls(4, 1):
        tt = t - ls(2, 1)
        p = ease_in_out(prog(tt, 1.5, max(1.0, ls(4, 1) - ls(2, 1) - 2.5)))
        freezer(fr, t, 760, min(1, p * 1.3), p * 0.6, show_temp=True)
        if p > 0.8:
            appear(fr, pill("FIRST! ✓", 44, fg=(9, 14, 38), bg=GREEN), 380, 960, t, ls(3, 1) + 0.8, pop=True)
    else:
        icecream(fr, W / 2, 640, 1.1)
        tt = t - ls(4, 1)
        for j, (lx, ly) in enumerate(((230, 520), (850, 640), (260, 930))):
            appear(fr, LAUGH[j], lx, ly + 8 * math.sin(t * 5 + j), t, ls(4, 1) + 0.5 + j * 0.6, pop=True)
    caps(fr, 1, t)

# ---------- S2 Osborne, 1969 paper ----------
H2 = headline("ASK *WHY?*", hl=YELLOW, size=104)
H2B = headline("PAPER · *1969*", hl=GREEN, size=100)
OSB = pill("Dr Denis Osborne · physicist", 36, fg=(9, 14, 38), bg=YELLOW)
SRC = source(["Physics Education, 1969", "Mpemba & Osborne"])
EFF = pill("MPEMBA EFFECT", 54, fg=(9, 14, 38), bg=GREEN)
QM = text_img("?", 300, max_w=300, color=YELLOW)
def paper(fr, cx, cy, a):
    L = SS(W, H); d = L.d; k = L.k
    d.rounded_rectangle(((cx - 230) * k, (cy - 300) * k, (cx + 230) * k, (cy + 300) * k), radius=10 * k, fill=(246, 242, 230, int(255 * a)))
    d.rectangle(((cx - 190) * k, (cy - 260) * k, (cx + 190) * k, (cy - 215) * k), fill=(40, 50, 90, int(255 * a)))
    for j in range(12):
        ww = 380 if j % 4 != 3 else 220
        d.rectangle(((cx - 190) * k, (cy - 180 + j * 36) * k, (cx - 190 + ww) * k, (cy - 168 + j * 36) * k), fill=(170, 170, 185, int(255 * a)))
    img = L.done(); fr.paste(img, (0, 0), img)
    paste(fr, text_img("Cool?", 40, max_w=360, color=WHITE), cx, cy - 272, a)
def s2(fr, t, d):
    frosty(fr, t)
    if t < ls(6, 2):
        paste(fr, H2, W / 2, 110)
        appear(fr, OSB, W / 2, 270, t, 0.6, pop=True)
        paste(fr, QM, W / 2, 520 + 12 * math.sin(t * 3), ease_out(prog(t, 0.3, 0.5)))
        L = SS(W, H)
        cup(L, 380, 1150, 200, 260, HOT, 0, steam_t=t); cup(L, 700, 1150, 200, 260, COLD, 0)
        img = L.done(); fr.paste(img, (0, 0), img)
    else:
        tt = t - ls(6, 2)
        paste(fr, H2B, W / 2, 110, ease_out(prog(tt, 0, 0.4)))
        paper(fr, W / 2, 720, ease_out(prog(tt, 0.2, 0.5)))
        appear(fr, SRC, W / 2, 1080, t, ls(6, 2) + 0.8)
        appear(fr, EFF, W / 2, 1170, t, ls(6, 2) + 4.5, pop=True)
    caps(fr, 2, t)

# ---------- S3 Newton's law of cooling graph ----------
H3 = headline("NEWTON'S LAW OF *COOLING*", hl=YELLOW, size=80)
LAW = boxed(text_img("−dQ/dt = k (T₂ − T₁)", 52, max_w=700, color=WHITE), pad=16, outline=(255, 209, 102, 220))
GX0, GX1, GY0, GY1 = 140, 960, 430, 1150   # graph box
TF, T0H, T0C = -18.0, 90.0, 35.0           # freezer, hot start, cold start (°C)
KC = 0.35
def temp(T0, tt): return TF + (T0 - TF) * math.exp(-KC * tt)
def gxy(tt, T): return GX0 + 60 + tt / 6.5 * (GX1 - GX0 - 90), GY1 - 40 - (T - TF) / (100 - TF) * (GY1 - GY0 - 80)
def graph(fr, t, draw_upto, a=1.0, gap_mark=False):
    L = SS(W, H); d = L.d; k = L.k
    d.rounded_rectangle((GX0 * k, GY0 * k, GX1 * k, GY1 * k), radius=24 * k, fill=(8, 12, 30, int(200 * a)), outline=(255, 255, 255, int(60 * a)), width=2 * k)
    ox, oy = GX0 + 60, GY1 - 40
    d.line((ox * k, (GY0 + 30) * k, ox * k, oy * k), fill=(200, 210, 240, int(255 * a)), width=3 * k)
    d.line((ox * k, oy * k, (GX1 - 30) * k, oy * k), fill=(200, 210, 240, int(255 * a)), width=3 * k)
    _, y0 = gxy(0, 0)
    for xx in range(int(ox), GX1 - 30, 28):
        d.line((xx * k, y0 * k, (xx + 14) * k, y0 * k), fill=(150, 220, 255, int(200 * a)), width=2 * k)
    for T0, col in ((T0H, HOT), (T0C, COLD)):
        pts = [gxy(s / 20, temp(T0, s / 20)) for s in range(int(draw_upto * 20) + 1)]
        if len(pts) > 1: d.line([(x * k, y * k) for x, y in pts], fill=col + (int(255 * a),), width=7 * k)
    if gap_mark:  # time for hot to reach the cold start temperature
        tc = math.log((T0H - TF) / (T0C - TF)) / KC
        x, y = gxy(tc, T0C); xs, _ = gxy(0, T0C)
        d.line((xs * k, y * k, x * k, y * k), fill=(255, 209, 102, int(220 * a)), width=3 * k)
        d.ellipse(((x - 12) * k, (y - 12) * k, (x + 12) * k, (y + 12) * k), fill=(255, 209, 102, int(255 * a)))
    img = L.done(); fr.paste(img, (0, 0), img)
    paste(fr, text_img("T", 40, max_w=80, color=MUTED), ox - 30, GY0 + 10, a)
    paste(fr, text_img("time", 36, max_w=160, color=MUTED), GX1 - 90, GY1 - 30, a)
    paste(fr, text_img("0°C", 32, max_w=120, color=CYAN), GX1 - 70, y0 - 50, a)
LBL_H = pill("90°C", 32, fg=WHITE, bg=(200, 70, 40)); LBL_C = pill("35°C", 32, fg=(9, 14, 38), bg=(120, 200, 255))
NEVER = boxed(text_img("ഈ *law* മാത്രം ആണെങ്കിൽ *HOT* ഒരിക്കലും മുന്നിലെത്തില്ല!", 40, max_w=780, hl=YELLOW), pad=14, outline=(255, 209, 102, 200))
def s3(fr, t, d):
    frosty(fr, t)
    paste(fr, H3, W / 2, 110)
    appear(fr, LAW, W / 2, 255, t, 0.5, pop=True)
    up = 6.5 * ease_in_out(prog(t, 1.2, ls(8, 3) + 3.0))
    graph(fr, t, up, ease_out(prog(t, 0.8, 0.5)), gap_mark=t > ls(8, 3) + 3.0)
    x, y = gxy(0, T0H); paste(fr, LBL_H, x + 90, y - 30, ease_out(prog(t, 1.2, 0.4)))
    x, y = gxy(0, T0C); paste(fr, LBL_C, x + 90, y - 10, ease_out(prog(t, 1.2, 0.4)))
    appear(fr, NEVER, W / 2, 1170, t, ls(8, 3) + 4.5, pop=True)
    caps(fr, 3, t)

# ---------- S4 possible reasons, debate twist, message ----------
H4 = headline("WHY? *NOBODY'S SURE*", hl=ORANGE, size=88)
H4B = headline("STILL *DEBATED*", hl=PINK, size=100)
H4C = headline("NEVER STOP *ASKING*", hl=GREEN, size=96)
CHIPS = [pill(s, 40, fg=(9, 14, 38), bg=c) for s, c in (("Evaporation → mass ↓", ORANGE), ("Convection", CYAN), ("Dissolved gases", YELLOW), ("Supercooling", GREEN))]
SCALE_SRC = source(["Burridge & Linden, Sci. Reports 2016"])
def scale(fr, t, cx, cy, tilt):
    L = SS(W, H); d = L.d; k = L.k
    d.polygon([(cx * k, (cy - 10) * k), ((cx - 40) * k, (cy + 120) * k), ((cx + 40) * k, (cy + 120) * k)], fill=(200, 205, 230, 255))
    dx, dy = 300 * math.cos(tilt), 300 * math.sin(tilt)
    d.line(((cx - dx) * k, (cy - dy) * k, (cx + dx) * k, (cy + dy) * k), fill=(230, 235, 255, 255), width=10 * k)
    img = L.done(); fr.paste(img, (0, 0), img)
    paste(fr, pill("YES ✓", 40, fg=(9, 14, 38), bg=GREEN), cx - dx, cy - dy - 20)
    paste(fr, pill("NO ✗", 40, fg=WHITE, bg=(170, 50, 60)), cx + dx, cy + dy - 20)
def s4(fr, t, d):
    frosty(fr, t)
    if t < ls(10, 4):
        paste(fr, H4, W / 2, 110)
        for j, c in enumerate(CHIPS):
            appear(fr, c, W / 2, 330 + j * 120, t, 1.2 + j * 1.3, pop=True)
        L = SS(W, H)
        cup(L, W / 2, 1180, 240, 300, HOT, 0, steam_t=t * 1.6)
        img = L.done(); fr.paste(img, (0, 0), img)
    elif t < ls(11, 4):
        paste(fr, H4B, W / 2, 110)
        scale(fr, t, W / 2, 700, 0.18 * math.sin(t * 2.2))
        appear(fr, SCALE_SRC, W / 2, 1000, t, ls(10, 4) + 1.0)
    else:
        paste(fr, H4C, W / 2, 110)
        paste(fr, QM, W / 2, 380 + 12 * math.sin(t * 3))
        icecream(fr, W / 2, 900, 1.0, a=ease_out(prog(t, ls(11, 4), 0.5)))
    caps(fr, 4, t)

# ---------- S5 PYQ quiz + comment question ----------
QZ = pill("QUIZ TIME", 46, fg=(9, 14, 38), bg=PINK)
PYQ = pill("PYQ · Plus One March 2024 · March 2025", 32, fg=WHITE, bg=(80, 60, 160))
Q = text_img("*Newton's law of cooling* പ്രകാരം ഒരു body തണുക്കുന്ന *rate* ആശ്രയിക്കുന്നത്?", 54, max_w=940, hl=YELLOW)
OPT_A = card(940, 160, fill=(79, 209, 255, 40), outline=(79, 209, 255, 200))
OPT_B = card(940, 120, fill=(255, 159, 67, 40), outline=(255, 159, 67, 200))
TA = text_img("A) Body-യും *surroundings*-ഉം തമ്മിലുള്ള *temperature difference*", 38, max_w=900, hl=CYAN)
TB = text_img("B) Body-യുടെ *colour* മാത്രം", 40, max_w=900, hl=ORANGE)
CQ = text_img("നിങ്ങളുടെ ഊഹം: *HOT* ആണോ *COLD* ആണോ ആദ്യം *ice*? കമന്റിൽ പറയൂ!", 46, max_w=940, hl=CYAN)
FOL = text_img("*Follow* ചെയ്യൂ", 58, max_w=900, hl=YELLOW)
def s5(fr, t, d):
    frosty(fr, t)
    appear(fr, QZ, W / 2, 150, t, 0.1, pop=True)
    appear(fr, PYQ, W / 2, 250, t, 0.3)
    appear(fr, Q, W / 2, 350, t, 0.5)
    for i, (c, tx, y) in enumerate(((OPT_A, TA, 640), (OPT_B, TB, 830))):
        pulse = 1 + 0.02 * math.sin((t - 4) * 6 + i * 3) if t > 4.5 else 1
        appear(fr, c, W / 2, y, t, 3.4 + i * 0.4, pop=True)
        if t > 3.7 + i * 0.4:
            paste(fr, tx, W / 2, y + 22 + (8 if i else 0), ease_out(prog(t, 3.6 + i * 0.4, 0.4)), pulse)
    appear(fr, CQ, W / 2, 1000, t, 6.0)
    appear(fr, FOL, W / 2, 1300, t, 8.4, pop=True)

SCENES = [(S[i], f) for i, f in enumerate((s0, s1, s2, s3, s4, s5))]
VOICE = None
MUSIC_GAIN = 0.42
MUSIC = [(0.0, "tension"), (ST[1], "curious"), (ST[1] + ls(4, 1), "tension"), (ST[2], "cinematic"), (ST[2] + ls(6, 2), "uplift"),
         (ST[3], "curious"), (ST[4], "tension"), (ST[4] + ls(11, 4), "uplift"), (ST[5], "tension")]
MUSIC_SEED = 412
SFX = [(0.0, "whoosh"), (0.3, "ticks"), (ST[0] + 1.0 + 0.75 * (S[0] - 1.6) * 0.95, "pop"),
       (ST[1] + 0.1, "swoosh"), (ST[1] + 0.4, "pop"), (starts[2] + 0.2, "thud"), (starts[3] + 0.8, "ding"),
       (starts[4] + 0.5, "boing"), (starts[4] + 1.1, "boing"), (starts[4] + 1.7, "boing"),
       (ST[2] + 0.1, "whoosh"), (ST[2] + 0.6, "pop"), (starts[6] + 0.2, "swoosh"), (starts[6] + 4.5, "chime"),
       (ST[3] + 0.1, "swoosh"), (ST[3] + 0.5, "pop"), (starts[8] + 3.0, "ding"), (starts[8] + 4.5, "pop"),
       (ST[4] + 0.1, "whoosh")] + [(ST[4] + 1.2 + j * 1.3, "pop") for j in range(4)] + [
       (starts[10], "thud"), (starts[11], "chime"),
       (ST[5] + 0.1, "pop"), (ST[5] + 3.4, "ticks"), (ST[5] + 6.0, "pop"), (ST[5] + 8.4, "chime")]
if __name__ == "__main__": print("total", round(ST[-1], 1), [round(x, 1) for x in S])
