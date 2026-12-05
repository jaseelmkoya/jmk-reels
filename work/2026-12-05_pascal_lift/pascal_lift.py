"""5 Dec 2026 (Sat, free / syllabus slot) · ഒരു വിരൽ കൊണ്ട് car പൊക്കാമോ? — Pascal's law & the hydraulic lift.
Viral hook: "Magic of Pascal's Law" — Vigyan Recharge, 4.6M views in 4 days (YouTube Short, 1 Dec 2026,
https://www.youtube.com/watch?v=-uw0GwctWt0). Their clip is NOT used — own animation only; credit in captions.
Class · Chapter: Plus One · Mechanical Properties of Fluids (Pascal's law, hydraulic lift — textbook: F2 = F1 A2/A1).
Why chain: closed liquid → pressure applied is transmitted undiminished (Pascal's law) → same P on both pistons →
P = F/A → big area gets big force. Twist: liquid volume is constant, A1 d1 = A2 d2 → F1 d1 = F2 d2 → same work,
the lift multiplies force, not energy.
History: Blaise Pascal (France, 1623–1662), SI unit of pressure pascal (Pa); Joseph Bramah patented the hydraulic
press in 1795 (Britannica / Wikipedia "Joseph Bramah", "Hydraulic press").
PYQ: "Principle of hydraulic lift is … → Pascal's law" = Plus One Model Exam 2022, Improvement (Say) 2022, March 2014.
Hydraulic lift working also asked: March 2021, March 2022, March 2024."""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reelkit
from storykit import *
from captions import Captions

HANDLE = "@jmk.space"

LINES = [
    ("Viral *'Pascal magic'*: ഒരു വിരൽ കൊണ്ട് ഒരു *car* പൊക്കാമോ? *Service station*-ലെ *hydraulic lift* നോക്കൂ!", YELLOW),
    ("ചെറിയ *piston* അമർത്തുന്നു... അപ്പുറത്തെ വലിയ *piston* *car*-നെ പൊക്കുന്നു!", CYAN),
    ("കാരണം: *Pascal's law*. അടച്ച *liquid*-ൽ കൊടുക്കുന്ന *pressure* എല്ലാ ഭാഗത്തും കുറയാതെ എത്തുന്നു.", GREEN),
    ("*Pressure* = *force* / *area*. രണ്ട് *piston*-ലും *pressure* ഒന്നുതന്നെ.", CYAN),
    ("അപ്പോൾ വലിയ *area*-യിൽ വലിയ *force*! *Area* 100 മടങ്ങ് എങ്കിൽ *force*-ഉം 100 മടങ്ങ്.", YELLOW),
    ("Twist: ഇത് *free energy* അല്ല! ചെറിയ *piston* ഏറെ താഴണം, *car* കുറച്ചേ ഉയരൂ.", PINK),
    ("*Liquid*-ന്റെ *volume* മാറില്ല: A₁d₁ = A₂d₂. അതുകൊണ്ട് *work* (F × d) രണ്ടിടത്തും ഒന്ന്.", ORANGE),
    ("1600-കളിൽ France-ലെ *Blaise Pascal* ഈ law പറഞ്ഞു. *Pressure*-ന്റെ *SI unit* *pascal* (Pa) അദ്ദേഹത്തിന്റെ പേരിൽ.", CYAN),
    ("1795-ൽ *Joseph Bramah* *hydraulic press* patent ചെയ്തു. ഇന്ന് *car lift*, *hydraulic brakes*, *excavator* — എല്ലാം ഇതേ law!", GREEN),
]
PACE = 0.42
def _dur(i, extra): return len(LINES[i][0].split()) * PACE + extra

PLAN = [[0, 1], [2], [3, 4], [5, 6], [7, 8], []]
GAP = {0: 1.0, 1: 1.6, 2: 2.0, 3: 1.4, 4: 2.0, 5: 1.4, 6: 2.2, 7: 1.6, 8: 2.2}
HOOK_T = 1.6
S, ST, starts = [], [0.0], []
for k, idx in enumerate(PLAN):
    t = HOOK_T if k == 0 else 0.3
    for i in idx:
        starts.append(ST[-1] + t); t += _dur(i, GAP[i])
    S.append(t if idx else 10.5)
    ST.append(ST[-1] + S[-1])
CAP = Captions([(txt, st, None, hl) for (txt, hl), st in zip(LINES, starts)], None, size=52, wpm_pace=PACE)
def caps(fr, s_idx, t, y=1335): CAP.draw(fr, ST[s_idx] + t, y)
def ls(i, sc): return starts[i] - ST[sc]

BG_IMG = grad(W, H, [(0, (10, 16, 36)), (0.55, (22, 30, 58)), (1, (10, 14, 30))])

# ---------- hydraulic lift geometry ----------
X1A, X1B = 150, 290          # small cylinder (inner)
X2A, X2B = 560, 940          # large cylinder (inner)
BOT, PIPE_T = 1210, 1130     # bottom of everything / top of the connecting pipe
TOP1, TOP2 = 600, 870        # top of cylinder walls
P1_0, P2_0 = 700, 960        # resting liquid levels (piston faces)
RATIO = ((X1B - X1A) / (X2B - X2A)) ** 2   # A1/A2 of the drawing
D1_MAX = 330
WATER = (60, 150, 255)
STEEL, STEEL_D = (170, 180, 200), (95, 105, 130)

def levels(d1):
    return P1_0 + d1, P2_0 - d1 * RATIO

def car(d, k, cx, base):
    """Simple side-view car, wheels resting on y=base."""
    d.rounded_rectangle(((cx - 175) * k, (base - 95) * k, (cx + 175) * k, (base - 25) * k), radius=26 * k, fill=(255, 92, 92, 255))
    d.polygon([((cx - 105) * k, (base - 95) * k), ((cx - 60) * k, (base - 160) * k), ((cx + 70) * k, (base - 160) * k), ((cx + 120) * k, (base - 95) * k)], fill=(235, 70, 80, 255))
    d.polygon([((cx - 85) * k, (base - 100) * k), ((cx - 52) * k, (base - 148) * k), ((cx + 2) * k, (base - 148) * k), ((cx + 2) * k, (base - 100) * k)], fill=(150, 215, 255, 255))
    d.polygon([((cx + 14) * k, (base - 100) * k), ((cx + 14) * k, (base - 148) * k), ((cx + 64) * k, (base - 148) * k), ((cx + 100) * k, (base - 100) * k)], fill=(150, 215, 255, 255))
    for wx in (cx - 100, cx + 100):
        d.ellipse(((wx - 36) * k, (base - 62) * k, (wx + 36) * k, (base + 10) * k), fill=(25, 25, 35, 255))
        d.ellipse(((wx - 15) * k, (base - 41) * k, (wx + 15) * k, (base - 11) * k), fill=(190, 195, 210, 255))
    d.ellipse(((cx + 150) * k, (base - 80) * k, (cx + 172) * k, (base - 62) * k), fill=(255, 240, 180, 255))

def lift(fr, d1, press=0.0, t=0.0, push=0.0, show_car=True):
    """Draw the hydraulic lift. d1 = how far the small piston is pushed down (px).
    press = alpha of the equal pressure arrows; push = alpha of the finger."""
    p1, p2 = levels(d1)
    L = SS(W, H); d = L.d; k = L.k
    # liquid (one connected body)
    d.rectangle((X1A * k, p1 * k, X1B * k, BOT * k), fill=WATER + (235,))
    d.rectangle((X1A * k, PIPE_T * k, X2B * k, BOT * k), fill=WATER + (235,))
    d.rectangle((X2A * k, p2 * k, X2B * k, BOT * k), fill=WATER + (235,))
    # shimmer lines
    for j in range(5):
        yy = 1150 + j * 12 + 4 * math.sin(t * 3 + j)
        d.line(((X1A + 20) * k, yy * k, (X2B - 20) * k, (yy + 3) * k), fill=(140, 200, 255, 90), width=2 * k)
    # walls
    wc = (210, 220, 240, 255); ww = 14
    d.line(((X1A - ww / 2) * k, TOP1 * k, (X1A - ww / 2) * k, (BOT + ww / 2) * k), fill=wc, width=ww * k)
    d.line(((X1B + ww / 2) * k, TOP1 * k, (X1B + ww / 2) * k, (PIPE_T - ww / 2) * k), fill=wc, width=ww * k)
    d.line(((X1B + ww / 2) * k, (PIPE_T - ww / 2) * k, (X2A - ww / 2) * k, (PIPE_T - ww / 2) * k), fill=wc, width=ww * k)
    d.line(((X2A - ww / 2) * k, TOP2 * k, (X2A - ww / 2) * k, (PIPE_T - ww / 2) * k), fill=wc, width=ww * k)
    d.line(((X2B + ww / 2) * k, TOP2 * k, (X2B + ww / 2) * k, (BOT + ww / 2) * k), fill=wc, width=ww * k)
    d.line(((X1A - ww) * k, (BOT + ww / 2) * k, (X2B + ww) * k, (BOT + ww / 2) * k), fill=wc, width=ww * k)
    # small piston + rod + pad
    d.rectangle(((X1A + 2) * k, (p1 - 26) * k, (X1B - 2) * k, p1 * k), fill=STEEL_D + (255,))
    d.rectangle(((X1A + 55) * k, (p1 - 190) * k, (X1B - 55) * k, (p1 - 26) * k), fill=STEEL + (255,))
    d.rounded_rectangle(((X1A - 10) * k, (p1 - 214) * k, (X1B + 10) * k, (p1 - 190) * k), radius=8 * k, fill=STEEL_D + (255,))
    # large piston + ram + platform
    d.rectangle(((X2A + 2) * k, (p2 - 30) * k, (X2B - 2) * k, p2 * k), fill=STEEL_D + (255,))
    d.rectangle(((X2A + 130) * k, (p2 - 150) * k, (X2B - 130) * k, (p2 - 30) * k), fill=STEEL + (255,))
    d.rounded_rectangle(((X2A - 30) * k, (p2 - 172) * k, (X2B + 30) * k, (p2 - 150) * k), radius=8 * k, fill=STEEL_D + (255,))
    if show_car:
        car(d, k, (X2A + X2B) / 2, p2 - 172)
    # finger pushing the small pad
    if push > 0:
        fy = p1 - 214
        d.rounded_rectangle(((X1A + 36) * k, (fy - 170) * k, (X1B - 36) * k, (fy + 4) * k), radius=34 * k, fill=(214, 160, 120, int(255 * push)))
        d.ellipse(((X1A + 48) * k, (fy - 30) * k, (X1B - 48) * k, (fy + 2) * k), fill=(240, 205, 185, int(255 * push)))
    img = L.done(); fr.paste(img, (0, 0), img)
    # equal pressure arrows (perpendicular to every surface, same length) — Pascal's law
    if press > 0:
        dd = ImageDraw.Draw(fr)
        ln = 46 + 10 * math.sin(t * 5)
        col = (255, 209, 102)
        pts = [(X1A + 18, p1 + 120, -1, 0), (X1B - 18, p1 + 80, 1, 0), (X1A + 70, p1 + 40, 0, -1),
               (X2A + 18, p2 + 100, -1, 0), (X2B - 18, p2 + 100, 1, 0), (X2A + 120, p2 + 40, 0, -1), (X2B - 120, p2 + 40, 0, -1),
               (380, BOT - 20, 0, 1), (760, BOT - 20, 0, 1), (430, PIPE_T + 18, 0, -1)]
        for x, y, ux, uy in pts:
            if y > BOT: continue
            arrow(dd, x - ux * ln / 2, y - uy * ln / 2, x + ux * ln / 2, y + uy * ln / 2, col, 7, 20)
    return p1, p2

def push_d1(t, t0, dur):
    return D1_MAX * ease_in_out(prog(t, t0, dur))

# ---------- S0 hook ----------
H0 = headline("ONE FINGER, *ONE CAR?*", hl=YELLOW, size=92)
HOOK = text_img("ഒരു വിരൽ കൊണ്ട് ഒരു *car* പൊക്കാമോ?", 64, max_w=700, hl=YELLOW)
VIRAL = boxed(text_img("Viral *'Pascal magic'* · 4.6M views", 34, max_w=700, hl=PINK), pad=12, outline=(255, 107, 157, 200))
UP = text_img("↑", 110, max_w=140, color=GREEN)
F1L = boxed(text_img("ചെറിയ *force*", 36, max_w=360, hl=PINK), pad=10, outline=(255, 107, 157, 200))
F2L = boxed(text_img("വലിയ *force*!", 36, max_w=360, hl=GREEN), pad=10, outline=(91, 228, 155, 200))
def s0(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    tp = ls(1, 0)
    d1 = push_d1(t, 0.6, 2.2) * 0.35 + push_d1(t, tp + 0.4, 3.0) * 0.65
    p1, p2 = lift(fr, d1, t=t, push=1.0)
    paste(fr, H0, W / 2, 110)
    paste(fr, HOOK, 640, 240, 1.0, 1 + 0.015 * math.sin(t * 4))
    appear(fr, VIRAL, 640, 450, t, 0.4, out_at=tp)
    if t > tp:
        dd = ImageDraw.Draw(fr)
        a = ease_out(prog(t, tp, 0.4))
        arrow(dd, 220, p1 - 330, 220, p1 - 230, PINK, 12, 34)
        appear(fr, F1L, 380, p1 - 360, t, tp + 0.2)
        appear(fr, F2L, 750, p2 - 420, t, tp + 2.6, pop=True)
        paste(fr, UP, 990, p2 - 280, a * (0.6 + 0.4 * math.sin(t * 6) ** 2))
    caps(fr, 0, t)

# ---------- S1 Pascal's law ----------
H1 = headline("PASCAL'S *LAW*", hl=GREEN, size=100)
LAWP = pill("TEXTBOOK", 30, bg=GREEN)
LAW = text_img("Pressure applied to an *enclosed fluid* is transmitted *undiminished* to every part.", 44, max_w=900, hl=GREEN, lh=1.4)
LAWC = card(960, LAW.height + 50, fill=(255, 255, 255, 20), outline=(91, 228, 155, 200))
SAME = boxed(text_img("എല്ലായിടത്തും *ഒരേ pressure*", 38, max_w=720, hl=YELLOW), pad=12, outline=(255, 209, 102, 200))
def s1(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    lift(fr, D1_MAX * 0.5, press=ease_out(prog(t, 2.5, 0.5)), t=t, show_car=True)
    paste(fr, H1, W / 2, 110)
    appear(fr, LAWP, W / 2, 245, t, 0.3, pop=True)
    appear(fr, LAWC, W / 2, 310, t, 0.4)
    appear(fr, LAW, W / 2, 330, t, 0.6)
    appear(fr, SAME, 560, 1235, t, 3.0, pop=True)
    caps(fr, 1, t)

# ---------- S2 P = F/A → F2 = F1 A2/A1 ----------
H2 = headline("P = F / A", hl=CYAN, size=100)
EQ1 = text_img("F₁ / A₁  =  F₂ / A₂", 64, max_w=900, color=WHITE)
EQ2 = text_img("F₂ = F₁ × A₂ / A₁", 72, max_w=900, color=YELLOW)
EQC = card(900, 250, fill=(255, 255, 255, 20), outline=(79, 209, 255, 200))
EX = boxed(text_img("ഉദാഹരണം: A₂ = 100 A₁ → *100 N* കൊണ്ട് *10,000 N*", 38, max_w=900, hl=YELLOW), pad=14, outline=(255, 209, 102, 200))
LA1 = boxed(text_img("A₁", 40, max_w=120, color=PINK), pad=8)
LA2 = boxed(text_img("A₂", 40, max_w=120, color=GREEN), pad=8)
def s2(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    p1, p2 = lift(fr, D1_MAX * 0.5, press=0.5 * (1 - prog(t, 1.5, 0.5)), t=t)
    paste(fr, H2, W / 2, 110)
    appear(fr, EQC, W / 2, 225, t, 0.3)
    appear(fr, EQ1, W / 2, 245, t, 0.5)
    t4 = ls(4, 2)
    appear(fr, EQ2, W / 2, 345, t, t4, pop=True)
    appear(fr, LA1, (X1A + X1B) / 2, p1 + 40, t, 1.0, pop=True)
    appear(fr, LA2, (X2A + X2B) / 2, p2 + 50, t, 1.2, pop=True)
    if t > t4 + 0.6:
        dd = ImageDraw.Draw(fr)
        a = ease_out(prog(t, t4 + 0.6, 0.5))
        arrow(dd, 220, p1 - 285, 220, p1 - 222, PINK, 10, 26)
        arrow(dd, (X2A + X2B) / 2 + 250, p2 + 20, (X2A + X2B) / 2 + 250, p2 + 20 - 240 * a, GREEN, 22, 50)
    appear(fr, EX, W / 2, 500, t, t4 + 2.5, pop=True)
    caps(fr, 2, t)

# ---------- S3 twist: distance trade-off ----------
H3 = headline("TWIST: *NO FREE ENERGY*", hl=PINK, size=84)
D1L = boxed(text_img("d₁ *ഏറെ*", 38, max_w=260, hl=CYAN), pad=10, outline=(79, 209, 255, 200))
D2L = boxed(text_img("d₂ *കുറച്ച്*", 38, max_w=300, hl=ORANGE), pad=10, outline=(255, 159, 67, 200))
V = text_img("A₁d₁ = A₂d₂", 62, max_w=800, color=WHITE)
WK = text_img("F₁d₁ = F₂d₂  →  *same work*", 54, max_w=960, color=WHITE, hl=YELLOW)
WKC = card(960, 230, fill=(255, 255, 255, 20), outline=(255, 107, 157, 200))
def s3(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    d1 = push_d1(t, 1.0, 3.0)
    p1, p2 = lift(fr, d1, t=t, push=1.0)
    dd = ImageDraw.Draw(fr)
    if d1 > 4:
        dd.line((X1A - 50, P1_0, X1A - 20, P1_0), fill=CYAN, width=4)
        arrow(dd, X1A - 35, P1_0, X1A - 35, p1, CYAN, 8, 22)
        dd.line((X2B + 20, P2_0 - 172, X2B + 60, P2_0 - 172), fill=ORANGE, width=4)
        arrow(dd, X2B + 40, P2_0 - 172, X2B + 40, p2 - 172 - 2, ORANGE, 8, 18)
    appear(fr, D1L, 140, 1235, t, 2.2, pop=True)
    appear(fr, D2L, 900, p2 - 260, t, 3.6, pop=True)
    paste(fr, H3, W / 2, 110)
    t6 = ls(6, 3)
    appear(fr, WKC, W / 2, 250, t, t6 - 0.2)
    appear(fr, V, W / 2, 265, t, t6)
    appear(fr, WK, W / 2, 360, t, t6 + 3.0, pop=True)
    caps(fr, 3, t)

# ---------- S4 history ----------
H4 = headline("BLAISE *PASCAL*", hl=CYAN, size=96)
YRS = text_img("France · 1623 – 1662", 44, max_w=800, color=MUTED)
PA = text_img("1 Pa = 1 N m⁻²", 80, max_w=900, color=YELLOW)
PAC = card(760, 170, fill=(255, 255, 255, 20), outline=(255, 209, 102, 200))
H4B = headline("1795 · *HYDRAULIC PRESS*", hl=GREEN, size=80)
BR = text_img("*Joseph Bramah* (England) patent ചെയ്തു", 46, max_w=940, hl=GREEN)
USES = [("car lift", CYAN), ("hydraulic brakes", ORANGE), ("excavator", YELLOW)]
UIMG = [boxed(text_img(u, 42, max_w=500, color=c), pad=16, outline=c + (200,)) for u, c in USES]
SRC4 = source(["Britannica", "Wikipedia: Joseph Bramah, Pascal's law"], 22)
def s4(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    t8 = ls(8, 4) - 0.2
    if t < t8:
        a = 1 - prog(t, t8 - 0.4, 0.4)
        paste(fr, H4, W / 2, 140, a)
        paste(fr, YRS, W / 2, 290, a * ease_out(prog(t, 0.4, 0.5)))
        if t > 2.0:
            paste(fr, PAC, W / 2, 560, a * ease_out(prog(t, 2.0, 0.5)))
            paste(fr, PA, W / 2, 590, a * ease_out(prog(t, 2.3, 0.5)))
        # small pressure gauge
        L = SS(W, H); g = L.d; k = L.k
        cx, cy, r = W / 2, 980, 170
        al = a * ease_out(prog(t, 1.0, 0.5))
        if al > 0:
            g.ellipse(((cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k), fill=(20, 26, 50, int(255 * al)), outline=(210, 220, 240, int(255 * al)), width=10 * k)
            for j in range(11):
                ang = math.radians(150 + j * 24)
                g.line(((cx + (r - 30) * math.cos(ang)) * k, (cy + (r - 30) * math.sin(ang)) * k, (cx + (r - 10) * math.cos(ang)) * k, (cy + (r - 10) * math.sin(ang)) * k), fill=(210, 220, 240, int(255 * al)), width=4 * k)
            ang = math.radians(150 + 240 * (0.15 + 0.7 * ease_in_out(prog(t, 1.5, 3.0))) + 3 * math.sin(t * 9))
            g.line((cx * k, cy * k, (cx + (r - 40) * math.cos(ang)) * k, (cy + (r - 40) * math.sin(ang)) * k), fill=(255, 92, 92, int(255 * al)), width=8 * k)
            g.ellipse(((cx - 16) * k, (cy - 16) * k, (cx + 16) * k, (cy + 16) * k), fill=(255, 92, 92, int(255 * al)))
        img = L.done(); fr.paste(img, (0, 0), img)
    else:
        tt = t - t8
        paste(fr, H4B, W / 2, 140, ease_out(prog(tt, 0, 0.4)))
        appear(fr, BR, W / 2, 290, tt, 0.3)
        for j, im in enumerate(UIMG):
            appear(fr, im, W / 2, 520 + j * 170, tt, 3.0 + j * 0.8, pop=True)
        appear(fr, SRC4, W / 2, 1160, tt, 1.0)
    caps(fr, 4, t)

# ---------- S5 PYQ quiz ----------
QZ = pill("QUIZ TIME", 44, fg=(9, 14, 38), bg=PINK)
PYQ = pill("PYQ · Plus One Model 2022 · Imp (Say) 2022 · March 2014", 26, fg=WHITE, bg=(80, 60, 160))
TIMES = text_img("*Hydraulic lift* working: March 2021, 2022, 2024-ലും!", 40, max_w=940, hl=YELLOW)
Q = text_img("*Hydraulic lift* പ്രവർത്തിക്കുന്നത് ഏത് law അനുസരിച്ച്?", 56, max_w=940, hl=YELLOW)
OPT_A = card(460, 140, fill=(79, 209, 255, 40), outline=(79, 209, 255, 200))
OPT_B = card(460, 140, fill=(255, 159, 67, 40), outline=(255, 159, 67, 200))
TA = text_img("A) Newton's 3rd law", 36, max_w=440)
TB = text_img("B) Pascal's law", 40, max_w=440)
CQ = text_img("ഉത്തരം കമന്റിൽ പറയൂ! 👇".replace(" 👇", ""), 52, max_w=940, hl=CYAN)
FOL = text_img("*Follow* ചെയ്യൂ", 58, max_w=900, hl=YELLOW)
def s5(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    appear(fr, QZ, W / 2, 190, t, 0.1, pop=True)
    appear(fr, PYQ, W / 2, 290, t, 0.3)
    appear(fr, TIMES, W / 2, 360, t, 0.6)
    appear(fr, Q, W / 2, 470, t, 0.8)
    for i, (c, tx, cx) in enumerate(((OPT_A, TA, 290), (OPT_B, TB, 790))):
        pulse = 1 + 0.03 * math.sin((t - 4) * 6 + i * 3) if t > 4.5 else 1
        appear(fr, c, cx, 780, t, 4.0 + i * 0.4, pop=True)
        if t > 4.3 + i * 0.4:
            paste(fr, tx, cx, 822, ease_out(prog(t, 4.2 + i * 0.4, 0.4)), pulse)
    appear(fr, CQ, W / 2, 1010, t, 6.4, pop=True)
    appear(fr, FOL, W / 2, 1220, t, 8.2, pop=True)

SCENES = [(S[i], f) for i, f in enumerate((s0, s1, s2, s3, s4, s5))]
VOICE = None
MUSIC_GAIN = 0.42
MUSIC = [(0.0, "hype"), (ST[1], "curious"), (ST[2], "drive"), (ST[3], "tension"), (ST[4], "cinematic"), (ST[5], "drive")]
MUSIC_SEED = 1205
SFX = [(0.0, "whoosh"), (0.4, "pop"), (ST[0] + ls(1, 0), "swoosh"), (ST[0] + ls(1, 0) + 0.5, "hum"), (ST[0] + ls(1, 0) + 2.6, "ding"),
       (ST[1] + 0.1, "swoosh"), (ST[1] + 0.3, "pop"), (ST[1] + 2.5, "ticks"), (ST[1] + 3.0, "pop"),
       (ST[2] + 0.1, "swoosh"), (ST[2] + 0.5, "pop"), (ST[2] + ls(4, 2), "pop"), (ST[2] + ls(4, 2) + 0.6, "thud"), (ST[2] + ls(4, 2) + 2.5, "ding"),
       (ST[3] + 0.1, "whoosh"), (ST[3] + 1.0, "hum"), (ST[3] + 2.2, "pop"), (ST[3] + 3.6, "boing"), (starts[6] + 3.0, "ding"),
       (ST[4] + 0.1, "whoosh"), (ST[4] + 1.5, "ticks"), (ST[4] + 2.3, "pop"), (starts[8] - 0.2, "swoosh"), (starts[8] + 2.8, "pop"), (starts[8] + 3.6, "pop"), (starts[8] + 4.4, "pop"),
       (ST[5] + 0.1, "pop"), (ST[5] + 4.0, "ticks"), (ST[5] + 6.4, "pop"), (ST[5] + 8.2, "chime")]
if __name__ == "__main__": print("total", round(ST[-1], 1), [round(x, 1) for x in S])
