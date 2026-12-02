"""2 Dec 2026 (Wed, syllabus reel with everyday hook) · Raw vs boiled egg — spin it and you know, without breaking it.
Class · Chapter: Plus One · Ch6 System of Particles and Rotational Motion (moment of inertia = rotational analogue of mass, textbook).
Why chain: boiled egg = solid inside → shell + inside turn together like one rigid body → spins fast and long.
Raw egg = liquid inside → when the shell turns, the liquid (inertia) does not turn with it at once → liquid–shell friction
(viscosity) wastes energy → wobbles and stops soon. Twist (stop test): stop it for a moment and let go → the raw egg starts
turning again, because the liquid inside kept rotating (inertia of motion) and drags the shell; the boiled egg stays still.
Bonus: a fast-spun hard-boiled egg rises up onto its end — explained by Keith Moffatt (Cambridge) & Yutaka Shimomura, Nature 2002.
Sources: University of Cambridge news (cam.ac.uk/node/21448); plus.maths.org "Hardboiled detectives"; Exploratorium egg-spin activity.
PYQ quiz: "The rotational analogue of mass (in linear motion) is … → Moment of inertia" = Plus One March 2019, March 2021,
Model 2024, Model 2026 (4 exams). No voice by default: captions word by word at reading pace."""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reelkit
from storykit import *
from captions import Captions
reelkit.SYMBOLS |= set("✓✗↻Σ")

HANDLE = "@jmk.space"
random.seed(12)

LINES = [
    ("രണ്ട് മുട്ട: ഒന്ന് *പച്ച*, ഒന്ന് *പുഴുങ്ങിയത്*. പൊട്ടിക്കാതെ എങ്ങനെ അറിയാം? *കറക്കി* നോക്കൂ!", YELLOW),
    ("ഒന്ന് വേഗത്തിൽ, ഏറെ നേരം കറങ്ങുന്നു. മറ്റേത് ആടിയാടി — വേഗം നിൽക്കുന്നു! ഏതാണ് പച്ചമുട്ട?", CYAN),
    ("പുഴുങ്ങിയ മുട്ടയുടെ ഉള്ള് *solid*. തോടും ഉള്ളും ഒന്നിച്ച് ഒരു *rigid body* പോലെ കറങ്ങുന്നു.", GREEN),
    ("പച്ചമുട്ടയിൽ *liquid*. തോട് കറങ്ങിയാലും *inertia* കാരണം ഉള്ളിലെ *liquid* ഉടനെ കൂടെ കറങ്ങില്ല.", YELLOW),
    ("*Liquid*-നും തോടിനും ഇടയിലെ *friction* (*viscosity*) *energy* കളയുന്നു — അതുകൊണ്ട് പച്ചമുട്ട വേഗം നിൽക്കുന്നു.", ORANGE),
    ("Twist: കറങ്ങുന്ന മുട്ടയെ വിരൽ കൊണ്ട് ഒരു നിമിഷം *നിർത്തി*, വിടൂ...", PINK),
    ("പച്ചമുട്ട തനിയെ *വീണ്ടും കറങ്ങും!* ഉള്ളിലെ *liquid* അപ്പോഴും കറങ്ങുകയാണ് — *inertia of motion*. അത് തോടിനെ വലിക്കുന്നു.", YELLOW),
    ("പുഴുങ്ങിയ മുട്ട അവിടെ തന്നെ നിൽക്കും — ഉള്ളും പുറവും ഒന്നിച്ച് നിന്നു.", GREEN),
    ("Bonus: പുഴുങ്ങിയ മുട്ട നല്ല വേഗത്തിൽ കറക്കിയാൽ അത് *എഴുന്നേറ്റ് നിൽക്കും!* 2002-ൽ *Nature*-ൽ ഇതിന്റെ കാരണം വന്നു.", CYAN),
    ("കറക്കത്തിലെ *inertia*-യുടെ അളവ്: *moment of inertia* — *rotational analogue of mass*.", YELLOW),
]
PACE = 0.42
def _dur(i, extra): return len(LINES[i][0].split()) * PACE + extra

PLAN = [[0], [1], [2, 3, 4], [5, 6, 7], [8, 9], []]
GAP = {0: 1.2, 1: 1.6, 2: 1.4, 3: 1.6, 4: 1.6, 5: 0.8, 6: 1.8, 7: 1.6, 8: 2.0, 9: 2.2}
HOOK_T = 2.4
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

BG_IMG = grad(W, H, [(0, (12, 16, 34)), (0.55, (34, 26, 48)), (1, (12, 14, 32))])
SHELL, SHELL_D = (246, 236, 214), (205, 188, 160)
YOLK = (255, 196, 40)

# ---------- egg drawing (top view, egg lying on its side) ----------
EL, EW = 300, 205        # egg length / width (px)
def egg_pts(cx, cy, ang, sc=1.0, n=80):
    """Egg outline points: slightly pointed at +x end, rotated by ang."""
    pts = []
    for j in range(n):
        u = 2 * math.pi * j / n
        x = math.cos(u) * EL / 2
        y = math.sin(u) * EW / 2 * (1 - 0.12 * math.cos(u))
        x, y = x * sc, y * sc
        pts.append((cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)))
    return pts
def rot(cx, cy, x, y, ang):
    return cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)

def table(fr):
    L = SS(W, H); d = L.d; k = L.k
    d.rounded_rectangle((40 * k, 560 * k, (W - 40) * k, 1250 * k), radius=50 * k, fill=(92, 60, 40, 255))
    for j in range(9):
        y = 600 + j * 75
        d.line((60 * k, y * k, (W - 60) * k, (y + 12) * k), fill=(110, 74, 50, 255), width=4 * k)
    img = L.done(); fr.paste(img, (0, 0), img)

def egg(fr, cx, cy, ang, mode="whole", inner=None, label=None, lab_col=WHITE, wob=0.0, sc=1.0, streak=0.0):
    """mode: whole | boiled_cut | raw_cut. inner = angle of the inside (cut views)."""
    L = SS(W, H); d = L.d; k = L.k
    ox, oy = wob * math.cos(ang * 0.5) * 22, wob * math.sin(ang * 0.5) * 22
    cx, cy = cx + ox, cy + oy
    sh = egg_pts(cx + 10, cy + 16, ang, sc)
    d.polygon([(x * k, y * k) for x, y in sh], fill=(0, 0, 0, 90))
    P = egg_pts(cx, cy, ang, sc)
    d.polygon([(x * k, y * k) for x, y in P], fill=SHELL + (255,))
    if streak > 0:
        r = EL / 2 * sc + 30
        for j in range(3):
            a0 = math.degrees(ang) + j * 120
            d.arc(((cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k), a0 - 40, a0, fill=(255, 255, 255, int(170 * streak)), width=int(6 * k))
    if mode == "whole":
        # shading + a small brown speck so the rotation is visible
        hx, hy = rot(cx, cy, -40 * sc, -40 * sc, ang)
        d.ellipse(((hx - 40 * sc) * k, (hy - 24 * sc) * k, (hx + 40 * sc) * k, (hy + 24 * sc) * k), fill=(255, 252, 244, 255))
        for (x, y, r) in ((90, 20, 9), (60, 45, 6), (-70, 30, 7)):
            px, py = rot(cx, cy, x * sc, y * sc, ang)
            d.ellipse(((px - r) * k, (py - r) * k, (px + r) * k, (py + r) * k), fill=(170, 120, 80, 255))
    else:
        ia = ang if inner is None else inner
        Pi = egg_pts(cx, cy, ang, sc * 0.9)
        if mode == "boiled_cut":
            d.polygon([(x * k, y * k) for x, y in Pi], fill=(255, 255, 250, 255))
            yx, yy = rot(cx, cy, -10 * sc, 0, ia)
            d.ellipse(((yx - 62 * sc) * k, (yy - 62 * sc) * k, (yx + 62 * sc) * k, (yy + 62 * sc) * k), fill=YOLK + (255,))
            dotc = (60, 120, 220)
        else:
            d.polygon([(x * k, y * k) for x, y in Pi], fill=(255, 236, 170, 255))
            yx, yy = rot(cx, cy, -10 * sc, 0, ia)
            d.ellipse(((yx - 60 * sc) * k, (yy - 60 * sc) * k, (yx + 60 * sc) * k, (yy + 60 * sc) * k), fill=(255, 170, 20, 235))
            dotc = (230, 60, 90)
        for j in range(8):  # marker dots that show how the INSIDE turns
            rr = (40 + 45 * (j % 2)) * sc
            px, py = rot(cx, cy, rr * math.cos(j * 0.785), rr * 0.62 * math.sin(j * 0.785), ia)
            d.ellipse(((px - 9) * k, (py - 9) * k, (px + 9) * k, (py + 9) * k), fill=dotc + (255,))
        # shell marker (black notch) shows how the SHELL turns
        px, py = rot(cx, cy, EL / 2 * sc * 0.95, 0, ang)
        d.ellipse(((px - 14) * k, (py - 14) * k, (px + 14) * k, (py + 14) * k), fill=(20, 20, 30, 255))
        d.polygon([(x * k, y * k) for x, y in P], outline=SHELL_D + (255,), width=int(12 * k))
    img = L.done(); fr.paste(img, (0, 0), img)
    if label is not None:
        paste(fr, label, cx - ox, cy - oy + 150 * sc + 20)

# angle helpers: theta(t) for exponentially decaying spin
def th_decay(t, w0, tau): return w0 * tau * (1 - math.exp(-max(0, t) / tau))
def w_decay(t, w0, tau): return w0 * math.exp(-max(0, t) / tau)

LAB_A = boxed(text_img("A", 44, max_w=120, color=WHITE), pad=10, outline=(79, 209, 255, 220))
LAB_B = boxed(text_img("B", 44, max_w=120, color=WHITE), pad=10, outline=(255, 159, 67, 220))
QM = text_img("?", 120, max_w=200, color=YELLOW)

# ---------- S0 hook ----------
H0 = headline("RAW or *BOILED?*", hl=YELLOW, size=100)
HOOK = text_img("മുട്ട പൊട്ടിക്കാതെ *പച്ചയോ പുഴുങ്ങിയതോ* എന്ന് അറിയാമോ?", 62, max_w=980, hl=YELLOW)
XA, XB, YE = 300, 780, 860
def s0(fr, t, d):
    fr.paste(BG_IMG, (0, 0)); table(fr)
    egg(fr, XA, YE, th_decay(t, 16, 14), label=LAB_A, sc=0.8, streak=0.9)
    egg(fr, XB, YE, th_decay(t, 9, 6) + 0.4, label=LAB_B, sc=0.8, wob=0.8, streak=0.6)
    paste(fr, H0, W / 2, 120)
    paste(fr, HOOK, W / 2, 280, 1.0, 1 + 0.015 * math.sin(t * 4))
    paste(fr, QM, W / 2, YE - 90, 0.5 + 0.5 * math.sin(t * 5) ** 2)
    caps(fr, 0, t)

# ---------- S1 spin test ----------
H1 = headline("SPIN *TEST*", hl=CYAN, size=100)
LONG = boxed(text_img("A: വേഗം, ഏറെ നേരം ✓", 38, max_w=460, hl=GREEN, color=WHITE), pad=12, outline=(91, 228, 155, 200))
STOP = boxed(text_img("B: ആടി, വേഗം നിന്നു", 38, max_w=460, color=WHITE), pad=12, outline=(255, 159, 67, 200))
T0S1 = S[0]
def s1(fr, t, d):
    fr.paste(BG_IMG, (0, 0)); table(fr)
    ta = T0S1 + t
    egg(fr, XA, YE, th_decay(ta, 16, 14), label=LAB_A, sc=0.8, streak=min(1, w_decay(ta, 16, 14) / 10))
    wb = w_decay(ta, 9, 2.4)
    egg(fr, XB, YE, th_decay(ta, 9, 2.4) + 0.4, label=LAB_B, sc=0.8, wob=min(1, wb / 4), streak=min(1, wb / 10))
    appear(fr, LONG, XA, 440, t, 2.2, pop=True)
    appear(fr, STOP, XB, 440, t, 3.6, pop=True)
    paste(fr, H1, W / 2, 140)
    caps(fr, 1, t)

# ---------- S2 why: cut-away eggs ----------
H2 = headline("WHY? *INERTIA!*", hl=ORANGE, size=96)
BOIL = boxed(text_img("BOILED · *solid*", 40, max_w=440, hl=GREEN), pad=12, outline=(91, 228, 155, 200))
RAW = boxed(text_img("RAW · *liquid*", 40, max_w=440, hl=YELLOW), pad=12, outline=(255, 209, 102, 200))
TOG = boxed(text_img("ഒന്നിച്ച് കറങ്ങുന്നു ✓", 36, max_w=440, hl=GREEN, color=WHITE), pad=10, outline=(91, 228, 155, 200))
LAG = boxed(text_img("ഉള്ള് *പിന്നിൽ* (*inertia*)", 36, max_w=460, hl=YELLOW), pad=10, outline=(255, 209, 102, 200))
FRI = boxed(text_img("*friction* → *energy* നഷ്ടം", 36, max_w=460, hl=ORANGE), pad=10, outline=(255, 159, 67, 200))
def s2(fr, t, d):
    fr.paste(BG_IMG, (0, 0)); table(fr)
    t3 = ls(3, 2)
    # boiled: inside = shell angle; raw: shell starts turning at t3, inside lags and catches up slowly
    ab = th_decay(t, 5, 30)
    egg(fr, XA, YE, ab, mode="boiled_cut", inner=ab, sc=0.82, streak=0.4)
    tr = max(0.0, t - t3)
    shell = 6 * tr * math.exp(-tr / 9) if tr > 0 else 0.0
    shell = th_decay(tr, 6, 6)
    inner = th_decay(tr, 6, 6) - 6 * 1.4 * (1 - math.exp(-tr / 1.4)) * 0.85
    egg(fr, XB, YE, shell, mode="raw_cut", inner=inner, sc=0.82, wob=0.3 if tr > 0 else 0)
    appear(fr, BOIL, XA, 440, t, 0.4, pop=True)
    appear(fr, TOG, XA, 1110, t, 2.5)
    appear(fr, RAW, XB, 440, t, t3, pop=True)
    appear(fr, LAG, XB, 1110, t, t3 + 3.0, out_at=ls(4, 2) + 1.2)
    appear(fr, FRI, XB, 1110, t, ls(4, 2) + 1.6, pop=True)
    paste(fr, H2, W / 2, 140)
    caps(fr, 2, t)

# ---------- S3 twist: stop test ----------
H3 = headline("STOP *TEST*", hl=PINK, size=100)
# simulate: shell and liquid; finger holds shell (and boiled egg) from TS for HOLD seconds
TS, HOLD = None, 0.7
def _sim_raw(t_stop, total, dt=1 / 120):
    ws, wl, th_s, th_l = 7.0, 7.0, 0.0, 0.0
    out = []
    n = int(total / dt)
    for j in range(n + 2):
        tt = j * dt
        held = t_stop <= tt < t_stop + HOLD
        c = 1.6 * (wl - ws)         # liquid drags shell
        if held:
            ws = 0.0
        else:
            ws += (c - 0.25 * ws) * dt
        wl += (-1.6 * (wl - ws) * 0.35 - 0.08 * wl) * dt
        th_s += ws * dt; th_l += wl * dt
        out.append((th_s, th_l, ws))
    return out, dt
FING = None
def finger(fr, x, y, a):
    if a <= 0: return
    L = SS(W, H); d = L.d; k = L.k
    d.rounded_rectangle(((x - 34) * k, (y - 330) * k, (x + 34) * k, (y + 10) * k), radius=34 * k, fill=(214, 160, 120, int(255 * a)))
    d.ellipse(((x - 22) * k, (y - 30) * k, (x + 22) * k, (y + 2) * k), fill=(240, 205, 185, int(255 * a)))
    img = L.done(); fr.paste(img, (0, 0), img)
AGAIN = boxed(text_img("B: *വീണ്ടും കറങ്ങുന്നു!*", 38, max_w=480, hl=YELLOW), pad=12, outline=(255, 209, 102, 220))
STAY = boxed(text_img("A: നിന്നു, അത്രതന്നെ", 38, max_w=460, color=WHITE), pad=12, outline=(91, 228, 155, 200))
INM = boxed(text_img("*inertia of motion*", 40, max_w=460, hl=CYAN), pad=12, outline=(79, 209, 255, 200))
def _s3_setup():
    global TS, SIM, DT
    TS = ls(5, 3) + 3.4
    SIM, DT = _sim_raw(TS, S[3] + 1)
def s3(fr, t, d):
    if TS is None: _s3_setup()
    fr.paste(BG_IMG, (0, 0)); table(fr)
    held = TS <= t < TS + HOLD
    # boiled (A): spins until the stop, then stays still
    ab = th_decay(min(t, TS), 7, 20)
    egg(fr, XA, YE, ab, mode="boiled_cut", inner=ab, sc=0.82, streak=0.5 if t < TS else 0)
    th_s, th_l, ws = SIM[min(len(SIM) - 1, int(t / DT))]
    egg(fr, XB, YE, th_s, mode="raw_cut", inner=th_l, sc=0.82, streak=min(1, abs(ws) / 7) * 0.7)
    fa = prog(t, TS - 0.35, 0.3) * (1 - prog(t, TS + HOLD, 0.3))
    finger(fr, XA, YE - 40, fa); finger(fr, XB, YE - 40, fa)
    appear(fr, STAY, XA, 440, t, ls(7, 3) + 0.2, pop=True)
    appear(fr, AGAIN, XB, 440, t, TS + HOLD + 0.8, pop=True)
    appear(fr, INM, XB, 1110, t, ls(6, 3) + 3.5, pop=True)
    paste(fr, H3, W / 2, 140)
    caps(fr, 3, t)

# ---------- S4 bonus: boiled egg stands up + moment of inertia card ----------
H4 = headline("BONUS · *IT STANDS UP!*", hl=CYAN, size=84)
SRC = source(["Moffatt & Shimomura, Nature 2002", "University of Cambridge"], 22)
H4B = headline("MOMENT OF *INERTIA*", hl=YELLOW, size=90)
ICARD = card(940, 200, fill=(255, 255, 255, 22), outline=(255, 209, 102, 200))
IEQ = text_img("I = Σ m r²", 84, max_w=860, color=YELLOW)
IML = text_img("*Rotational analogue of mass* — കറക്കത്തിലെ *inertia*-യുടെ അളവ്", 46, max_w=880, hl=CYAN)
def side_egg(fr, tilt, spin, a=1.0):
    """Side view: egg on the table, tilt 0 = lying, 1 = standing on its end."""
    L = SS(W, H); d = L.d; k = L.k
    gy = 1100
    d.rectangle((60 * k, gy * k, (W - 60) * k, (gy + 26) * k), fill=(110, 74, 50, 255))
    ang = -math.pi / 2 * tilt
    h = EW / 2 * (1 - tilt) + EL / 2 * tilt
    cx, cy = W / 2, gy - h
    P = egg_pts(cx, cy, ang, 1.0)
    d.polygon([(x * k, y * k) for x, y in P], fill=SHELL + (255,))
    # spin bands
    for j in range(4):
        ph = (spin + j * 1.57) % 6.283
        u = math.cos(ph)
        if math.sin(ph) > 0:
            px, py = rot(cx, cy, u * 40, 0, ang + math.pi / 2)
            qx, qy = rot(cx, cy, u * 40, 0, ang + math.pi / 2)
            for s in (-1, 1):
                pass
            bx0, by0 = rot(cx, cy, -EL * 0.3, u * EW * 0.42, ang)
            bx1, by1 = rot(cx, cy, EL * 0.3, u * EW * 0.36, ang)
            d.line((bx0 * k, by0 * k, bx1 * k, by1 * k), fill=(200, 160, 120, 255), width=int(8 * k))
    r = 230
    d.arc(((cx - r) * k, (cy - 60) * k, (cx + r) * k, (cy + 60) * k), 200, 340, fill=(255, 255, 255, 200), width=int(6 * k))
    img = L.done(); fr.paste(img, (0, 0), img)
def s4(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    tb = ls(9, 4) - 0.2
    if t < tb:
        tilt = ease_in_out(prog(t, 2.0, 3.5))
        side_egg(fr, tilt, t * 14)
        paste(fr, H4, W / 2, 140)
        appear(fr, SRC, W / 2, 1180, t, 1.5)
    else:
        a = ease_out(prog(t, tb, 0.5))
        paste(fr, H4B, W / 2, 140, a)
        appear(fr, ICARD, W / 2, 520, t, tb + 0.2, pop=True)
        appear(fr, IEQ, W / 2, 560, t, tb + 0.5, pop=True)
        appear(fr, IML, W / 2, 900, t, tb + 1.4)
    caps(fr, 4, t)

# ---------- S5 PYQ quiz + comment ----------
QZ = pill("QUIZ TIME", 44, fg=(9, 14, 38), bg=PINK)
PYQ = pill("PYQ · Plus One March 2019, 2021 · Model 2024, 2026", 28, fg=WHITE, bg=(80, 60, 160))
TIMES4 = text_img("*4 exam*-ൽ വന്ന ചോദ്യം!", 42, max_w=900, hl=YELLOW)
Q = text_img("*Linear motion*-ലെ *mass*-ന്റെ *rotational analogue* ഏത്?", 56, max_w=940, hl=YELLOW)
OPT_A = card(460, 140, fill=(79, 209, 255, 40), outline=(79, 209, 255, 200))
OPT_B = card(460, 140, fill=(255, 159, 67, 40), outline=(255, 159, 67, 200))
TA = text_img("A) Torque", 40, max_w=440)
TB = text_img("B) Moment of inertia", 36, max_w=440)
CQ = text_img("ഉത്തരം കമന്റിൽ പറയൂ! വീട്ടിൽ *try* ചെയ്ത് നോക്കൂ.", 50, max_w=940, hl=CYAN)
FOL = text_img("*Follow* ചെയ്യൂ", 58, max_w=900, hl=YELLOW)
def s5(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    appear(fr, QZ, W / 2, 190, t, 0.1, pop=True)
    appear(fr, PYQ, W / 2, 290, t, 0.3)
    appear(fr, TIMES4, W / 2, 360, t, 0.6)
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
MUSIC = [(0.0, "curious"), (ST[1], "drive"), (ST[2], "curious"), (ST[3], "tension"), (ST[3] + ls(6, 3), "uplift"), (ST[4], "cinematic"), (ST[5], "drive")]
MUSIC_SEED = 1202
SFX = [(0.0, "whoosh"), (0.2, "ticks"), (ST[0] + HOOK_T, "pop"),
       (ST[1] + 0.1, "swoosh"), (ST[1] + 2.2, "ding"), (ST[1] + 3.6, "thud"),
       (ST[2] + 0.1, "swoosh"), (ST[2] + 0.4, "pop"), (starts[3], "pop"), (starts[4] + 1.6, "pop"),
       (ST[3] + 0.1, "swoosh"), (starts[5] + 3.1, "thud"), (starts[5] + 3.4 + HOLD + 0.8, "boing"), (starts[7] + 0.2, "pop"),
       (ST[4] + 0.1, "whoosh"), (ST[4] + 2.0, "ticks"), (ST[4] + 5.5, "ding"), (starts[9] - 0.2, "swoosh"), (starts[9] + 0.5, "pop"),
       (ST[5] + 0.1, "pop"), (ST[5] + 4.0, "ticks"), (ST[5] + 6.4, "pop"), (ST[5] + 8.2, "chime")]
if __name__ == "__main__": print("total", round(ST[-1], 1), [round(x, 1) for x in S])
