"""9 Dec 2026 (Wed) · Plus One Christmas exam eve (exam Thu 10 Dec) — the most repeated Christmas derivation.
Hook: speed on a curved road was asked in ALL 7 Christmas papers (banked road 2017, 2018, 2022, 2024, 2025;
level circular road 2019, 2023) — skill plus-one-physics-christmas-pyq, rank 1.
Class · Chapter: Plus One · Laws of Motion (circular motion: level road and banked road).
Textbook (plus-one-physics-textbook Ch4): level road v_max = √(μs r g); banked road
v_max = √[r g (μs + tanθ)/(1 − μs tanθ)]; optimum (no friction, least tyre wear) v₀ = √(r g tanθ).
Why chain: turning needs centripetal force mv²/R towards the centre → level road: only friction gives it →
banked road: N sinθ + f cosθ give it, N cosθ = mg + f sinθ → f = μs N → divide → v_max. Twist: μs = 0 still turns.
PYQ quiz: "The optimum speed of a car on a banked road to avoid wear and tear on its tyres is … → √(Rg tanθ)"
= Plus One Improvement (Say) 2023 [1 mark] (plus-one-physics-pyq Ch4)."""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reelkit
from storykit import *
from captions import Captions

HANDLE = "@jmk.space"

LINES = [
    ("നാളെ *Plus One Christmas exam*! 7 വർഷത്തെ *paper*-ലും വന്ന *derivation*: വളവിലെ *maximum speed*!", YELLOW),
    ("ചുരം റോഡിലെ വളവുകൾ ചെരിഞ്ഞിരിക്കുന്നത് എന്തിന്? 5 തവണ *banked road*, 2 തവണ *level road*.", CYAN),
    ("വളവ് തിരിയാൻ *centripetal force* വേണം: *mv²/R*, വളവിന്റെ *centre*-ലേക്ക്.", GREEN),
    ("നിരപ്പായ റോഡിൽ അത് തരുന്നത് *friction* മാത്രം. മഴയത്ത് *μs* കുറയും, *car* *skid* ചെയ്യും!", ORANGE),
    ("*Banked road*: പുറംവശം ഉയർത്തി റോഡ് *θ* ചെരിച്ചു. *mg* താഴേക്ക്, *N* റോഡിന് *perpendicular*, *f* ചരിവിലൂടെ താഴേക്ക്.", CYAN),
    ("*Vertical*: N cosθ = mg + f sinθ. *Horizontal*: N sinθ + f cosθ = mv²/R.", YELLOW),
    ("*f = μsN* കൊടുത്ത്, രണ്ട് *equation*-ഉം *divide* ചെയ്താൽ *v max* കിട്ടും.", GREEN),
    ("*Friction* മാത്രമല്ല, *N sinθ*-ഉം *centre*-ലേക്ക് വലിക്കുന്നു. അതാണ് *banking*-ന്റെ ഗുണം!", PINK),
    ("Twist: *μs = 0* ആയാലും (എണ്ണ വീണ റോഡ്) *car* തിരിയും! *N sinθ* മതി.", PINK),
    ("ആ *speed* ആണ് *optimum speed*: v₀ = √(Rg tanθ). *Tyre*-ന് തേയ്മാനം ഏറ്റവും കുറവ്.", YELLOW),
]
PACE = 0.42
def _dur(i, extra): return len(LINES[i][0].split()) * PACE + extra

PLAN = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9], []]
GAP = {0: 1.0, 1: 1.4, 2: 1.4, 3: 2.4, 4: 2.2, 5: 3.0, 6: 2.0, 7: 2.4, 8: 2.0, 9: 2.4}
HOOK_T = 1.4
S, ST, starts = [], [0.0], []
for k, idx in enumerate(PLAN):
    t = HOOK_T if k == 0 else 0.3
    for i in idx:
        starts.append(ST[-1] + t); t += _dur(i, GAP[i])
    S.append(t if idx else 11.0)
    ST.append(ST[-1] + S[-1])
CAP = Captions([(txt, st, None, hl) for (txt, hl), st in zip(LINES, starts)], None, size=52, wpm_pace=PACE)
def caps(fr, s_idx, t, y=1335): CAP.draw(fr, ST[s_idx] + t, y)
def ls(i, sc): return starts[i] - ST[sc]

BG_IMG = grad(W, H, [(0, (10, 16, 36)), (0.55, (24, 28, 56)), (1, (10, 14, 30))])

def crop(img):
    bb = img.getbbox() or (0, 0, img.width, img.height)
    return img.crop(bb)

# ---------- top view: circular road ----------
CX, CY, RR = 540, 830, 290
ROAD_W = 120

def car_top(d, k, x, y, ang, col=(255, 92, 92)):
    """Small car seen from above, heading `ang` (radians, screen coords)."""
    c, s = math.cos(ang), math.sin(ang)
    def P(u, v): return ((x + u * c - v * s) * k, (y + u * s + v * c) * k)
    L2, W2 = 46, 26
    d.polygon([P(-L2, -W2), P(L2, -W2), P(L2, W2), P(-L2, W2)], fill=col + (255,))
    d.polygon([P(8, -W2 + 5), P(28, -W2 + 7), P(28, W2 - 7), P(8, W2 - 5)], fill=(150, 215, 255, 255))
    d.polygon([P(-34, -W2 + 6), P(-20, -W2 + 6), P(-20, W2 - 6), P(-34, W2 - 6)], fill=(150, 215, 255, 255))

def top_road(fr, t, car_phase, skid_from=None, rain=0.0):
    L = SS(W, H); d = L.d; k = L.k
    ro, ri = RR + ROAD_W / 2, RR - ROAD_W / 2
    d.ellipse(((CX - ro - 30) * k, (CY - ro - 30) * k, (CX + ro + 30) * k, (CY + ro + 30) * k), fill=(40, 90, 60, 255))
    d.ellipse(((CX - ro) * k, (CY - ro) * k, (CX + ro) * k, (CY + ro) * k), fill=(60, 64, 80, 255))
    d.ellipse(((CX - ri) * k, (CY - ri) * k, (CX + ri) * k, (CY + ri) * k), fill=(40, 90, 60, 255))
    for j in range(24):  # dashed centre line
        a0 = j * 2 * math.pi / 24 + 0.05
        a1 = a0 + 0.13
        d.arc(((CX - RR) * k, (CY - RR) * k, (CX + RR) * k, (CY + RR) * k), math.degrees(a0), math.degrees(a1), fill=(230, 230, 240, 255), width=5 * k)
    d.ellipse(((CX - 9) * k, (CY - 9) * k, (CX + 9) * k, (CY + 9) * k), fill=(255, 209, 102, 255))
    # car (anticlockwise on screen)
    if skid_from is not None and t > skid_from:
        a = car_phase(skid_from)
        x0, y0 = CX + RR * math.cos(a), CY - RR * math.sin(a)
        dx, dy = -math.sin(a), -math.cos(a)        # tangent direction
        s = (t - skid_from) * 260
        x, y = x0 + dx * s, y0 + dy * s
        heading = math.atan2(dy, dx) + 0.5 * math.sin(min(1, (t - skid_from)) * 3.1)
    else:
        a = car_phase(t)
        x, y = CX + RR * math.cos(a), CY - RR * math.sin(a)
        heading = math.atan2(-math.cos(a), -math.sin(a))
    if rain > 0:
        for j in range(60):
            rx = (j * 97 + 37) % W
            ry = (j * 211 + t * 900) % 1100 + 250
            d.line((rx * k, ry * k, (rx - 8) * k, (ry + 30) * k), fill=(160, 200, 255, int(150 * rain)), width=2 * k)
    car_top(d, k, x, y, heading)
    img = L.done(); fr.paste(img, (0, 0), img)
    return x, y

# ---------- cross-section: banked road ----------
TH = math.radians(22)
BX0, BX1, BASE = 110, 990, 1190

def surf_y(x): return BASE - (x - BX0) * math.tan(TH)
GX = 560                                   # car contact point x
NUX, NUY = -math.sin(TH), -math.cos(TH)    # normal (up-left)
DUX, DUY = -math.cos(TH), math.sin(TH)     # down the slope (left-down)

def bank(fr, oil=False):
    L = SS(W, H); d = L.d; k = L.k
    d.polygon([(BX0 * k, BASE * k), (BX1 * k, surf_y(BX1) * k), (BX1 * k, (BASE + 40) * k), (BX0 * k, (BASE + 40) * k)], fill=(70, 72, 92, 255))
    d.line((BX0 * k, BASE * k, BX1 * k, surf_y(BX1) * k), fill=(210, 215, 235, 255), width=8 * k)
    d.line((BX0 * k, BASE * k, BX1 * k, BASE * k), fill=(120, 125, 160, 255), width=3 * k)
    d.arc(((BX0 - 120) * k, (BASE - 120) * k, (BX0 + 120) * k, (BASE + 120) * k), -math.degrees(TH), 0, fill=(255, 209, 102, 255), width=5 * k)
    if oil:
        for j, (u, w) in enumerate(((-150, 90), (120, 70))):
            x = GX + u; y = surf_y(x)
            d.ellipse(((x - w) * k, (y - 10) * k, (x + w) * k, (y + 6) * k), fill=(20, 20, 30, 230))
    # car (side/back view) on the slope
    c, s = math.cos(-TH), math.sin(-TH)
    ox, oy = GX, surf_y(GX)
    def P(u, v): return ((ox + u * c - v * s) * k, (oy + u * s + v * c) * k)
    d.polygon([P(-120, -14), P(120, -14), P(120, -95), P(-120, -95)], fill=(255, 92, 92, 255))
    d.polygon([P(-80, -95), P(80, -95), P(60, -150), P(-60, -150)], fill=(235, 70, 80, 255))
    d.polygon([P(-55, -100), P(55, -100), P(42, -140), P(-42, -140)], fill=(150, 215, 255, 255))
    for u in (-80, 80):
        d.polygon([P(u - 26, 0), P(u + 26, 0), P(u + 26, -26), P(u - 26, -26)], fill=(25, 25, 35, 255))
    img = L.done(); fr.paste(img, (0, 0), img)
    return ox + NUX * 75, oy + NUY * 75      # centre of mass G

TH_L = text_img("θ", 46, max_w=80, color=YELLOW)
LMG = boxed(text_img("mg", 40, max_w=120, color=PINK), pad=10, outline=(255, 107, 157, 200))
LN = boxed(text_img("N", 40, max_w=80, color=CYAN), pad=10, outline=(79, 209, 255, 200))
LF = boxed(text_img("f", 40, max_w=80, color=ORANGE), pad=10, outline=(255, 159, 67, 200))
LCEN = boxed(text_img("← വളവിന്റെ *centre*", 34, max_w=420, hl=GREEN), pad=10, outline=(91, 228, 155, 200))
LNS = boxed(text_img("N sinθ", 36, max_w=220, color=GREEN), pad=10, outline=(91, 228, 155, 200))
LNC = boxed(text_img("N cosθ", 36, max_w=220, color=CYAN), pad=10, outline=(79, 209, 255, 200))

def forces(fr, t, t_mg, t_n, t_f, t_cen=None, comps=None, no_f=False):
    G = (GX + NUX * 75, surf_y(GX) + NUY * 75)
    dd = ImageDraw.Draw(fr)
    paste(fr, TH_L, BX0 + 160, BASE - 70)
    a = ease_out(prog(t, t_mg, 0.4))
    if a > 0:
        arrow(dd, G[0], G[1], G[0], G[1] + 200 * a, PINK, 10, 30)
        appear(fr, LMG, G[0] + 70, G[1] + 160, t, t_mg + 0.2)
    a = ease_out(prog(t, t_n, 0.4))
    if a > 0:
        arrow(dd, G[0], G[1], G[0] + NUX * 240 * a, G[1] + NUY * 240 * a, CYAN, 10, 30)
        appear(fr, LN, G[0] + NUX * 240 - 50, G[1] + NUY * 240 - 60, t, t_n + 0.2)
    a = ease_out(prog(t, t_f, 0.4))
    if a > 0 and not no_f:
        cx0, cy0 = GX - 150 * math.cos(TH), surf_y(GX - 150 * math.cos(TH)) - 10
        arrow(dd, cx0, cy0, cx0 + DUX * 150 * a, cy0 + DUY * 150 * a, ORANGE, 10, 28)
        appear(fr, LF, cx0 + DUX * 150 - 10, cy0 + 20, t, t_f + 0.2)
    if t_cen is not None and t > t_cen:
        a = ease_out(prog(t, t_cen, 0.5))
        y = G[1] - 320
        for j in range(8):
            x1 = G[0] - j * 60 * a
            dd.line((x1, y, x1 - 30, y), fill=GREEN, width=5)
        appear(fr, LCEN, G[0] - 250, y - 80, t, t_cen + 0.2)
    if comps is not None and t > comps:
        a = ease_out(prog(t, comps, 0.5))
        L = 240
        nx, ny = G[0] + NUX * L, G[1] + NUY * L
        dd.line((nx, ny, nx, G[1]), fill=(79, 209, 255), width=3)
        arrow(dd, G[0], G[1], G[0], G[1] - L * math.cos(TH) * a, CYAN, 8, 24)
        arrow(dd, G[0], G[1], G[0] - L * math.sin(TH) * a, G[1], GREEN, 9, 26)
        appear(fr, LNC, G[0] + 110, G[1] - 230, t, comps + 0.2)
        appear(fr, LNS, G[0] - 200, G[1] + 20, t, comps + 0.4)
    return G

# ---------- formula helper (proper fraction under a root) ----------
def root_frac(pre, num, den, size=54, col=YELLOW):
    P = crop(text_img(pre, size, max_w=500, color=WHITE))
    Nm = crop(text_img(num, size, max_w=800, color=col))
    Dn = crop(text_img(den, size, max_w=800, color=col))
    fw = max(Nm.width, Dn.width) + 30
    gap = 16
    h = Nm.height + Dn.height + gap * 2 + 30
    w = P.width + 24 + 50 + fw + 10
    img = Image.new("RGBA", (w, h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    top = 8; mid = top + 12 + Nm.height + gap
    img.paste(P, (0, mid - P.height // 2), P)
    x0 = P.width + 24
    d.line([(x0, mid + 6), (x0 + 14, mid - 2), (x0 + 30, h + 6), (x0 + 48, top), (w - 4, top)], fill=col + (255,), width=5, joint="curve")
    fx = x0 + 52
    img.paste(Nm, (fx + (fw - Nm.width) // 2, top + 12), Nm)
    d.line([(fx, mid), (fx + fw, mid)], fill=WHITE + (255,), width=4)
    img.paste(Dn, (fx + (fw - Dn.width) // 2, mid + gap), Dn)
    return img

# ---------- S0 hook ----------
H0 = headline("7 OUT OF 7 *YEARS!*", hl=YELLOW, size=96)
HOOK = text_img("ചുരം റോഡിലെ വളവുകൾ *ചെരിഞ്ഞിരിക്കുന്നത്* എന്തിന്?", 58, max_w=960, hl=YELLOW)
YEARS = [("2017", CYAN), ("2018", CYAN), ("2019", ORANGE), ("2022", CYAN), ("2023", ORANGE), ("2024", CYAN), ("2025", CYAN)]
CHIPS = [pill(y, 30, fg=(9, 14, 38), bg=c) for y, c in YEARS]
LEG = text_img("*Banked road*   ·   *Level road*", 32, max_w=700, color=MUTED, hl=CYAN)
LEG2 = text_img("Christmas Exam · *Banked* 5 തവണ · *Level* 2 തവണ", 30, max_w=900, color=MUTED, hl=ORANGE)
def phase0(t): return 0.6 * t
def s0(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    top_road(fr, t, phase0)
    paste(fr, H0, W / 2, 105, 1.0, 1 + 0.02 * math.sin(t * 5))
    paste(fr, HOOK, W / 2, 245)
    x = W / 2 - (sum(c.width for c in CHIPS) + 12 * 6) / 2
    for j, c in enumerate(CHIPS):
        appear(fr, c, x + c.width / 2, 1185, t, 0.3 + j * 0.25, pop=True)
        x += c.width + 12
    appear(fr, LEG2, W / 2, 1255, t, 2.2)
    caps(fr, 0, t, y=1330)

# ---------- S1 level road ----------
H1 = headline("LEVEL *ROAD*", hl=ORANGE, size=100)
FC = boxed(text_img("*mv²/R*", 44, max_w=300, hl=GREEN), pad=12, outline=(91, 228, 155, 200))
VL = root_frac("v max =", "μs R g", "1", 52, ORANGE)
VL1 = boxed(text_img("v max = √(μs R g)", 54, max_w=800, color=ORANGE), pad=18, outline=(255, 159, 67, 200))
SKID = pill("SKID!", 44, fg=WHITE, bg=RED)
FR = boxed(text_img("*friction* മാത്രം", 36, max_w=360, hl=ORANGE), pad=10, outline=(255, 159, 67, 200))
def phase1(t): return 0.6 * (ST[1] + t)
def s1(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    t3 = ls(3, 1)
    sk = t3 + 3.2
    x, y = top_road(fr, t, phase1, skid_from=sk, rain=ease_out(prog(t, t3 + 1.6, 0.8)))
    dd = ImageDraw.Draw(fr)
    if t < sk:
        a = ease_out(prog(t, 0.6, 0.5))
        if a > 0:
            ux, uy = CX - x, CY - y; L = math.hypot(ux, uy)
            arrow(dd, x, y, x + ux / L * 200 * a, y + uy / L * 200 * a, GREEN, 10, 30)
        appear(fr, FC, CX, CY + 60, t, 1.0)
        appear(fr, FR, CX, CY - 120, t, t3 + 0.4)
    else:
        paste(fr, SKID, min(x, 900), max(300, y - 90), 1.0, 0.7 + 0.3 * ease_back(prog(t, sk, 0.3)))
    paste(fr, H1, W / 2, 105)
    appear(fr, VL1, W / 2, 245, t, t3 + 0.6, pop=True)
    caps(fr, 1, t, y=1330)

# ---------- S2 banked road forces ----------
H2 = headline("BANKED *ROAD*", hl=CYAN, size=100)
EQV = text_img("*Vertical:*  N cosθ = mg + f sinθ", 46, max_w=980, hl=CYAN)
EQH = text_img("*Horizontal:*  N sinθ + f cosθ = mv²/R", 46, max_w=980, hl=GREEN)
EQC = card(1000, 210, fill=(255, 255, 255, 20), outline=(255, 209, 102, 200))
def s2(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    bank(fr)
    t5 = ls(5, 2)
    forces(fr, t, 1.6, 3.0, 4.6, t_cen=6.2, comps=t5 + 0.2)
    paste(fr, H2, W / 2, 105)
    appear(fr, EQC, W / 2, 240, t, t5)
    appear(fr, EQV, W / 2, 255, t, t5 + 0.2)
    appear(fr, EQH, W / 2, 345, t, t5 + 2.4)
    caps(fr, 2, t, y=1330)

# ---------- S3 derivation ----------
H3 = headline("THE *DERIVATION*", hl=GREEN, size=96)
D1 = text_img("N cosθ − μsN sinθ = mg", 46, max_w=980, color=WHITE)
D2 = text_img("N sinθ + μsN cosθ = mv²/R", 46, max_w=980, color=WHITE)
D3 = text_img("*÷*   →   v²/Rg = (sinθ + μs cosθ) / (cosθ − μs sinθ)", 40, max_w=1000, hl=PINK)
DC = card(1010, 330, fill=(255, 255, 255, 18), outline=(255, 255, 255, 60))
FIN = root_frac("v max =", "Rg (μs + tanθ)", "1 − μs tanθ", 60, YELLOW)
FINC = card(FIN.width + 60, FIN.height + 50, fill=(255, 209, 102, 30), outline=(255, 209, 102, 230))
MK = pill("Christmas 2017 · 2022 · 2024 · 2025: 5 marks", 28, fg=WHITE, bg=(80, 60, 160))
HELP = boxed(text_img("*N sinθ* + *f cosθ* → *centre*-ലേക്ക്", 40, max_w=900, hl=GREEN), pad=14, outline=(91, 228, 155, 200))
def s3(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    paste(fr, H3, W / 2, 105)
    appear(fr, DC, W / 2, 235, t, 0.2)
    appear(fr, D1, W / 2, 255, t, 0.5)
    appear(fr, D2, W / 2, 335, t, 1.3)
    appear(fr, D3, W / 2, 430, t, 2.6)
    tf = 4.2
    appear(fr, FINC, W / 2, 620, t, tf)
    appear(fr, FIN, W / 2, 645, t, tf + 0.2, pop=True)
    if t > tf + 0.8:
        paste(fr, FINC, W / 2, 620, 0.25 * (0.5 + 0.5 * math.sin(t * 4)))
    appear(fr, MK, W / 2, 920, t, tf + 1.4, pop=True)
    appear(fr, HELP, W / 2, 1060, t, ls(7, 3) + 0.4, pop=True)
    caps(fr, 3, t, y=1330)

# ---------- S4 twist: μs = 0 ----------
H4 = headline("TWIST: *NO FRICTION?*", hl=PINK, size=88)
OIL = boxed(text_img("എണ്ണ വീണ റോഡ് · *μs = 0*", 38, max_w=600, hl=PINK), pad=12, outline=(255, 107, 157, 200))
V0 = root_frac("v₀ =", "R g tanθ", "1", 60, YELLOW)
V0L = boxed(text_img("v₀ = √(Rg tanθ)", 64, max_w=800, color=YELLOW), pad=20, outline=(255, 209, 102, 230))
OPT = pill("OPTIMUM SPEED · least tyre wear", 30, bg=YELLOW)
def s4(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    bank(fr, oil=True)
    forces(fr, t, 0.3, 0.6, 99, t_cen=1.2, comps=1.8, no_f=True)
    paste(fr, H4, W / 2, 105)
    appear(fr, OIL, W / 2, 230, t, 0.6, out_at=ls(9, 4) - 0.2)
    t9 = ls(9, 4)
    appear(fr, V0L, W / 2, 220, t, t9, pop=True)
    appear(fr, OPT, W / 2, 380, t, t9 + 1.4, pop=True)
    caps(fr, 4, t, y=1330)

# ---------- S5 PYQ quiz ----------
QZ = pill("QUIZ TIME", 44, fg=(9, 14, 38), bg=PINK)
PYQ = pill("PYQ · Plus One Improvement (Say) 2023", 30, fg=WHITE, bg=(80, 60, 160))
Q = text_img("*Banked road*-ൽ *tyre*-ന്റെ തേയ്മാനം ഒഴിവാക്കാനുള്ള *optimum speed* ഏത്?", 54, max_w=940, hl=YELLOW)
OPT_A = card(460, 140, fill=(79, 209, 255, 40), outline=(79, 209, 255, 200))
OPT_B = card(460, 140, fill=(255, 159, 67, 40), outline=(255, 159, 67, 200))
TA = text_img("A) √(Rg tanθ)", 44, max_w=440)
TB = text_img("B) √(μs R g)", 44, max_w=440)
CQ = text_img("ഉത്തരം കമന്റിൽ പറയൂ!", 52, max_w=940, hl=CYAN)
BEST = text_img("നാളത്തെ *exam*-ന് *All the best!*", 48, max_w=940, hl=GREEN)
FOL = text_img("*Follow* ചെയ്യൂ", 58, max_w=900, hl=YELLOW)
def s5(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    appear(fr, QZ, W / 2, 190, t, 0.1, pop=True)
    appear(fr, PYQ, W / 2, 290, t, 0.3)
    appear(fr, Q, W / 2, 400, t, 0.6)
    for i, (c, tx, cx) in enumerate(((OPT_A, TA, 290), (OPT_B, TB, 790))):
        pulse = 1 + 0.03 * math.sin((t - 4) * 6 + i * 3) if t > 4.5 else 1
        appear(fr, c, cx, 720, t, 4.0 + i * 0.4, pop=True)
        if t > 4.3 + i * 0.4:
            paste(fr, tx, cx, 762, ease_out(prog(t, 4.2 + i * 0.4, 0.4)), pulse)
    appear(fr, CQ, W / 2, 950, t, 6.2, pop=True)
    appear(fr, BEST, W / 2, 1080, t, 7.4)
    appear(fr, FOL, W / 2, 1220, t, 8.6, pop=True)

SCENES = [(S[i], f) for i, f in enumerate((s0, s1, s2, s3, s4, s5))]
VOICE = None
MUSIC_GAIN = 0.42
MUSIC = [(0.0, "hype"), (ST[1], "curious"), (ST[2], "drive"), (ST[3], "tension"), (ST[4], "cinematic"), (ST[5], "drive")]
MUSIC_SEED = 1209
SFX = [(0.0, "whoosh"), (0.3, "pop"), (0.8, "pop"), (1.3, "pop"), (1.8, "pop"), (2.2, "ding"),
       (ST[1] + 0.1, "swoosh"), (ST[1] + 0.6, "pop"), (ST[1] + ls(3, 1) + 0.6, "ding"), (ST[1] + ls(3, 1) + 1.6, "hum"), (ST[1] + ls(3, 1) + 3.2, "boing"),
       (ST[2] + 0.1, "whoosh"), (ST[2] + 1.6, "thud"), (ST[2] + 3.0, "pop"), (ST[2] + 4.6, "pop"), (ST[2] + 6.2, "swoosh"), (ST[2] + ls(5, 2), "ticks"), (ST[2] + ls(5, 2) + 2.4, "pop"),
       (ST[3] + 0.1, "swoosh"), (ST[3] + 0.5, "pop"), (ST[3] + 1.3, "pop"), (ST[3] + 2.6, "ticks"), (ST[3] + 4.4, "ding"), (ST[3] + 5.6, "pop"), (ST[3] + ls(7, 3) + 0.4, "pop"),
       (ST[4] + 0.1, "whoosh"), (ST[4] + 0.6, "boing"), (ST[4] + 1.8, "hum"), (ST[4] + ls(9, 4), "ding"), (ST[4] + ls(9, 4) + 1.4, "pop"),
       (ST[5] + 0.1, "pop"), (ST[5] + 4.0, "ticks"), (ST[5] + 6.2, "pop"), (ST[5] + 7.4, "ding"), (ST[5] + 8.6, "chime")]
if __name__ == "__main__": print("total", round(ST[-1], 1), [round(x, 1) for x in S])
