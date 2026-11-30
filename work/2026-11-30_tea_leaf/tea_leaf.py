"""30 Nov 2026 (Mon, little-known phenomenon) · Einstein's tea leaf paradox — stir the tea and the leaves gather in the MIDDLE.
Syllabus link: centripetal force (Plus One · Laws of Motion / circular motion). PYQ quiz: Plus One Model Exam 2026 (Gravitation):
"The centripetal force required for an artificial satellite to revolve around the earth ... → Gravitational force".
Why chain: water spinning needs a centripetal force (inward) → water piles up at the rim (curved surface) → higher pressure at the rim
pushes water inward → near the bottom, friction slows the water → slower water needs less centripetal force, but the inward pressure
push is the same → bottom water flows INWARD → up in the middle, out at the top, down the walls (secondary flow) → the inward bottom
flow sweeps the leaves to the centre; too heavy to rise with the upward flow, they pile in the middle.
Twist: A. Einstein, "Die Ursache der Mäanderbildung der Flussläufe und des sogenannten Baerschen Gesetzes", Die Naturwissenschaften 14
(1926) — same secondary flow at a river bend: outer bank erodes, sand settles on the inner bank → bends grow (meanders).
Sources: Einstein Papers Project Vol. 15 (einsteinpapers.press.princeton.edu/vol15-trans/204); Wikipedia "Tea leaf paradox".
No voice by default: captions word by word at reading pace."""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reelkit
from storykit import *
from captions import Captions
reelkit.SYMBOLS |= set("✓✗↻")

HANDLE = "@jmk.space"
random.seed(30)

LINES = [
    ("ചായ ഇളക്കി നിർത്തൂ... ചായപ്പൊടി ഗ്ലാസിന്റെ *നടുവിൽ*, അടിയിൽ വന്ന് കൂടുന്നു!", YELLOW),
    ("പക്ഷേ കറങ്ങുന്നവ പുറത്തേക്കല്ലേ പോകേണ്ടത്? *Washing machine*-ൽ തുണി ഭിത്തിയിലേക്ക് പോകുന്നത് പോലെ?", CYAN),
    ("കറങ്ങാൻ വെള്ളത്തിന് നടുവിലേക്ക് ഒരു *force* വേണം — *centripetal force*.", YELLOW),
    ("അതിനായി വെള്ളം അരികിൽ പൊങ്ങുന്നു. അരികിൽ *pressure* കൂടും — ആ *pressure* വെള്ളത്തെ നടുവിലേക്ക് തള്ളുന്നു.", ORANGE),
    ("പക്ഷേ അടിയിലെ വെള്ളം ഗ്ലാസിൽ ഉരസുന്നു. *Friction* കാരണം അത് പതുക്കെയാണ് കറങ്ങുന്നത്.", PINK),
    ("പതുക്കെ കറങ്ങുന്നതിന് കുറച്ച് *centripetal force* മതി. പക്ഷേ *pressure* തള്ളൽ അതുതന്നെ — അതുകൊണ്ട് അടിയിലെ വെള്ളം *നടുവിലേക്ക്* ഒഴുകുന്നു!", YELLOW),
    ("നടുവിലൂടെ മുകളിലേക്ക്, മുകളിലൂടെ പുറത്തേക്ക്, ഭിത്തിയിലൂടെ താഴേക്ക് — ഒരു *secondary flow*.", CYAN),
    ("അടിയിലെ ഒഴുക്ക് ചായപ്പൊടിയെ നടുവിലെത്തിക്കും. ഭാരം കാരണം അത് മുകളിലേക്ക് കയറില്ല — നടുവിൽ കൂടുന്നു!", GREEN),
    ("Twist: 1926-ൽ *Albert Einstein* ഇതിനെക്കുറിച്ച് ഒരു *paper* എഴുതി — പുഴകൾ വളയുന്നതിനെക്കുറിച്ച്!", YELLOW),
    ("പുഴ വളയുമ്പോഴും ഇതേ *secondary flow*. പുറം കര ഇടിയുന്നു, അകം കരയിൽ മണൽ അടിയുന്നു — വളവ് കൂടിക്കൂടി വരും: *meanders*!", ORANGE),
]
PACE = 0.42
def _dur(i, extra): return len(LINES[i][0].split()) * PACE + extra

PLAN = [[0], [1], [2, 3], [4, 5, 6, 7], [8, 9], []]
GAP = {0: 1.4, 1: 1.4, 2: 1.3, 3: 1.5, 4: 1.3, 5: 1.6, 6: 1.4, 7: 1.8, 8: 1.4, 9: 2.0}
HOOK_T = 2.6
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

BG_IMG = grad(W, H, [(0, (14, 12, 30)), (0.55, (40, 24, 40)), (1, (14, 14, 36))])
TEA = (150, 82, 36)
TEA_D = (110, 58, 26)
LEAF = [(40, 26, 14), (58, 36, 18), (30, 20, 12)]

# ---------- top view (hook + paradox) ----------
CX, CY, CR = W / 2, 960, 310
random.seed(3)
TOPL = [(random.uniform(0, 6.283), random.uniform(0.45, 0.95), random.uniform(5, 10), random.choice(LEAF)) for _ in range(140)]
def top_view(fr, t, mode="in", a_out=0.0):
    """mode 'in': leaves spiral to the centre (reality). a_out: ghost leaves flying outward (expectation)."""
    L = SS(W, H); d = L.d; k = L.k
    d.ellipse(((CX - CR - 26) * k, (CY - CR - 26) * k, (CX + CR + 26) * k, (CY + CR + 26) * k), fill=(235, 235, 245, 255))
    d.ellipse(((CX - CR) * k, (CY - CR) * k, (CX + CR) * k, (CY + CR) * k), fill=TEA + (255,))
    # swirl streaks
    for j in range(7):
        r = CR * (0.25 + 0.1 * j)
        a0 = -t * (2.2 - 0.12 * j) + j
        d.arc(((CX - r) * k, (CY - r) * k, (CX + r) * k, (CY + r) * k), math.degrees(a0), math.degrees(a0) + 70, fill=(190, 120, 70, 200), width=int(5 * k))
    for th0, r0, sz, col in TOPL:
        if mode == "in":
            f = 1 - math.exp(-t / 2.2)
            r = CR * (r0 * (1 - f) + 0.12 * r0 * f)
        else:
            r = CR * r0
        th = th0 - t * (2.0 + 1.2 * (1 - r / CR))
        x, y = CX + r * math.cos(th), CY + r * math.sin(th)
        d.ellipse(((x - sz) * k, (y - sz * 0.6) * k, (x + sz) * k, (y + sz * 0.6) * k), fill=col + (255,))
        if a_out > 0:
            ro = CR * min(0.97, r0 + 0.5 * a_out)
            xo, yo = CX + ro * math.cos(th), CY + ro * math.sin(th)
            d.ellipse(((xo - sz) * k, (yo - sz * 0.6) * k, (xo + sz) * k, (yo + sz * 0.6) * k), fill=(255, 255, 255, int(120 * a_out)))
    img = L.done(); fr.paste(img, (0, 0), img)

# spoon for the hook
def spoon(fr, t, a=1.0):
    if a <= 0: return
    L = SS(W, H); d = L.d; k = L.k
    ang = -t * 5
    sx, sy = CX + 150 * math.cos(ang), CY + 150 * math.sin(ang)
    d.line(((sx) * k, (sy) * k, (sx + 220) * k, (sy - 330) * k), fill=(200, 205, 220, int(255 * a)), width=int(16 * k))
    d.ellipse(((sx - 34) * k, (sy - 24) * k, (sx + 34) * k, (sy + 24) * k), fill=(210, 215, 230, int(255 * a)))
    img = L.done(); fr.paste(img, (0, 0), img)

# ---------- S0 hook ----------
H0 = headline("TEA LEAF *PARADOX*", hl=YELLOW, size=96)
HOOK = text_img("ചായ ഇളക്കിയാൽ ചായപ്പൊടി പുറത്തേക്കല്ല — *നടുവിൽ* കൂടുന്നു! എന്തുകൊണ്ട്?", 60, max_w=980, hl=YELLOW)
def s0(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    top_view(fr, t + 0.6)
    spoon(fr, t, 1 - prog(t, 1.6, 0.6))
    paste(fr, H0, W / 2, 120)
    paste(fr, HOOK, W / 2, 270, 1.0, 1 + 0.015 * math.sin(t * 4))
    caps(fr, 0, t)

# ---------- S1 paradox ----------
H1 = headline("EXPECTED *vs* REAL", hl=CYAN, size=90)
EXP = boxed(text_img("പ്രതീക്ഷ: പുറത്തേക്ക് ✗", 40, max_w=520, color=WHITE), pad=12, outline=(255, 92, 92, 200))
REAL = boxed(text_img("സത്യം: *നടുവിൽ* ✓", 40, max_w=520, hl=GREEN), pad=12, outline=(91, 228, 155, 200))
def s1(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    a = ease_out(prog(t, 0.5, 1.2)) * (1 - prog(t, ls(1, 1) + 4.5, 0.8))
    top_view(fr, 6.0 + t, a_out=a)
    if a > 0.05:
        for j in range(6):
            th = j * 1.047 + 0.3
            x0, y0 = CX + 0.55 * CR * math.cos(th), CY + 0.55 * CR * math.sin(th)
            arrow(d, x0, y0, x0 + 110 * a * math.cos(th), y0 + 110 * a * math.sin(th), WHITE, 7, 24)
    appear(fr, EXP, W / 2, 430, t, 0.8, out_at=ls(1, 1) + 4.5, pop=True)
    appear(fr, REAL, W / 2, 430, t, ls(1, 1) + 5.0, pop=True)
    paste(fr, H1, W / 2, 140)
    caps(fr, 1, t)

# ---------- side view (cut-away glass) ----------
GX0, GX1, GY0, GY1 = 230, 850, 560, 1240   # glass outer box (top wider)
BOT0, BOT1 = 300, 780
WT = 650          # water level at the rim
def wall_x(y, side):
    f = (y - GY0) / (GY1 - GY0)
    return (GX0 + (BOT0 - GX0) * f) if side < 0 else (GX1 + (BOT1 - GX1) * f)
def surf_y(x, dip):
    half = (wall_x(WT, 1) - wall_x(WT, -1)) / 2
    u = (x - W / 2) / half
    return WT + dip * (1 - u * u)
random.seed(9)
SIDEL = [(random.uniform(-1, 1), random.uniform(0, 1), random.uniform(5, 9), random.choice(LEAF)) for _ in range(60)]
def side_view(fr, t, dip=0.0, leaves_f=0.0, loop_a=0.0, dots_t=0.0):
    L = SS(W, H); d = L.d; k = L.k
    # water body
    pts = [(wall_x(WT, -1), WT)]
    for j in range(41):
        x = wall_x(WT, -1) + (wall_x(WT, 1) - wall_x(WT, -1)) * j / 40
        pts.append((x, surf_y(x, dip)))
    pts += [(BOT1, GY1 - 18), (BOT0, GY1 - 18)]
    d.polygon([(x * k, y * k) for x, y in pts], fill=TEA + (255,))
    # glass outline
    d.line(((GX0) * k, GY0 * k, BOT0 * k, GY1 * k, BOT1 * k, GY1 * k, GX1 * k, GY0 * k), fill=(220, 230, 255, 230), width=int(10 * k), joint="curve")
    # leaves on the bottom: spread → pile in the middle
    for u, h, sz, col in SIDEL:
        x0 = W / 2 + u * 210
        x = x0 * (1 - leaves_f) + (W / 2 + u * 45) * leaves_f
        y = GY1 - 26 - h * 30 * leaves_f - (1 - leaves_f) * 4
        d.ellipse(((x - sz) * k, (y - sz * 0.6) * k, (x + sz) * k, (y + sz * 0.6) * k), fill=col + (255,))
    # moving water dots along the two loops
    if loop_a > 0:
        for side in (1, -1):
            for j in range(16):
                x, y = loop_pt(j / 16 + dots_t * 0.08, side)
                d.ellipse(((x - 8) * k, (y - 8) * k, (x + 8) * k, (y + 8) * k), fill=(255, 225, 170, int(230 * loop_a)))
    img = L.done(); fr.paste(img, (0, 0), img)
def loop_pt(s, side):
    cx = W / 2; xi = cx + side * 30
    ytop, ybot = WT + 90, GY1 - 60
    xo = wall_x(ytop, side) - side * 50; xob = wall_x(ybot, side) - side * 50
    segs = [((xob, ybot), (xi, ybot)), ((xi, ybot), (xi, ytop)), ((xi, ytop), (xo, ytop)), ((xo, ytop), (xob, ybot))]
    lens = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs]
    tot = sum(lens); s = (s % 1) * tot
    for (a, b), l in zip(segs, lens):
        if s <= l:
            f = s / l; return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        s -= l
    return segs[-1][1]
def spin_arrow(d, a, y=WT + 40):
    if a <= 0: return
    arrow(d, W / 2 - 150 * a, y, W / 2 + 150 * a, y, (255, 255, 255), 6, 22)
    d.text((W / 2 - 30, y - 60), "↻", font=font("sym", "bold", 50), fill=WHITE)

# ---------- S2 centripetal force + pressure ----------
H2 = headline("WHY? *PRESSURE!*", hl=ORANGE, size=96)
CF = boxed(text_img("*centripetal force* → നടുവിലേക്ക്", 38, max_w=640, hl=YELLOW), pad=12, outline=(255, 209, 102, 200))
PR = boxed(text_img("അരികിൽ *pressure* കൂടുതൽ", 38, max_w=600, hl=ORANGE), pad=12, outline=(255, 159, 67, 200))
def s2(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    dip = 90 * ease_out(prog(t, ls(3, 2) + 0.5, 1.2))
    side_view(fr, t, dip=dip)
    spin_arrow(d, ease_out(prog(t, 0.3, 0.5)), y=WT + 110)
    a = ease_out(prog(t, ls(2, 2) + 2.0, 0.6))
    if a > 0:
        for side in (1, -1):
            x = wall_x(900, side) - side * 30
            arrow(d, x, 900, x - side * 140 * a, 900, YELLOW, 10, 30)
    appear(fr, CF, W / 2, 440, t, ls(2, 2) + 2.0, out_at=ls(3, 2) + 3.0, pop=True)
    b = ease_out(prog(t, ls(3, 2) + 3.2, 0.6))
    if b > 0:
        for side in (1, -1):
            for y in (820, 1000, 1150):
                x = wall_x(y, side) - side * 25
                arrow(d, x, y, x - side * 120 * b, y, ORANGE, 9, 28)
    appear(fr, PR, W / 2, 440, t, ls(3, 2) + 3.2, pop=True)
    paste(fr, H2, W / 2, 140)
    caps(fr, 2, t)

# ---------- S3 friction → secondary flow → leaves to the middle ----------
H3 = headline("SECONDARY *FLOW*", hl=CYAN, size=96)
FR = boxed(text_img("*friction* → അടിയിൽ പതുക്കെ", 38, max_w=600, hl=PINK), pad=12, outline=(255, 107, 157, 200))
IN = boxed(text_img("അടിയിൽ: *നടുവിലേക്ക്* →←", 38, max_w=600, hl=YELLOW), pad=12, outline=(255, 209, 102, 200))
PILE = boxed(text_img("ചായപ്പൊടി *നടുവിൽ* ✓", 40, max_w=600, hl=GREEN), pad=12, outline=(91, 228, 155, 200))
def s3(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    t_in, t_loop, t_leaf = ls(5, 3) + 2.0, ls(6, 3), ls(7, 3)
    la = ease_out(prog(t, t_loop, 0.8))
    lf = ease_in_out(prog(t, t_leaf, 3.5))
    side_view(fr, t, dip=90, leaves_f=lf, loop_a=la, dots_t=max(0, t - t_loop))
    # top fast, bottom slow (speed bars)
    a = ease_out(prog(t, 0.4, 0.6)) * (1 - prog(t, t_loop, 0.5))
    if a > 0:
        for y, ln, col in ((WT + 120, 220, WHITE), (GY1 - 60, 80, PINK)):
            arrow(d, W / 2 - ln * a / 2, y, W / 2 + ln * a / 2, y, col, 9, 26)
    b = ease_out(prog(t, t_in, 0.6))
    if b > 0 and la < 0.99:
        for side in (1, -1):
            x = wall_x(GY1 - 60, side) - side * 40
            arrow(d, x, GY1 - 60, x - side * 170 * b, GY1 - 60, YELLOW, 11, 32)
    if la > 0:
        for side in (1, -1):
            xi = W / 2 + side * 30
            arrow(d, xi, GY1 - 110, xi, WT + 140, CYAN, 8, 26)
            xo = wall_x(WT + 120, side) - side * 50
            arrow(d, xo, WT + 140, wall_x(GY1 - 90, side) - side * 50, GY1 - 110, CYAN, 8, 26)
            arrow(d, wall_x(GY1 - 60, side) - side * 60, GY1 - 60, W / 2 + side * 80, GY1 - 60, YELLOW, 8, 26)
            arrow(d, W / 2 + side * 70, WT + 120, wall_x(WT + 120, side) - side * 70, WT + 120, CYAN, 8, 26)
    appear(fr, FR, W / 2, 440, t, ls(4, 3) + 1.5, out_at=t_in - 0.3, pop=True)
    appear(fr, IN, W / 2, 440, t, t_in, out_at=t_leaf + 1.0, pop=True)
    appear(fr, PILE, W / 2, 440, t, t_leaf + 1.4, pop=True)
    paste(fr, H3, W / 2, 140)
    caps(fr, 3, t)

# ---------- S4 Einstein 1926 + river meanders ----------
H4 = headline("EINSTEIN · *1926*", hl=YELLOW, size=96)
PAPER = card(920, 330, fill=(250, 246, 232, 240), outline=(255, 209, 102, 255))
PT1 = text_img("DIE NATURWISSENSCHAFTEN · 1926", 34, max_w=860, color=(70, 60, 50))
PT2 = text_img("“The Cause of the Formation of Meanders in the Courses of Rivers…”", 44, max_w=860, color=(20, 20, 30), lh=1.3)
PT3 = text_img("Albert Einstein", 38, max_w=860, color=(120, 70, 40))
H4B = headline("RIVER *MEANDERS*", hl=ORANGE, size=96)
ERO = boxed(text_img("പുറം കര ഇടിയുന്നു", 34, max_w=420, color=ORANGE), pad=10, outline=(255, 159, 67, 200))
DEP = boxed(text_img("അകം കരയിൽ മണൽ", 34, max_w=420, color=YELLOW), pad=10, outline=(255, 209, 102, 200))
SRC = source(["Einstein Papers Vol. 15", "Wikipedia: Tea leaf paradox"], 22)
def river(fr, t, amp):
    L = SS(W, H); d = L.d; k = L.k
    d.rectangle((60 * k, 480 * k, (W - 60) * k, 1270 * k), fill=(70, 120, 60, 255))
    lam = 520
    def cx(y): return W / 2 + amp * math.sin(2 * math.pi * (y - 480) / lam)
    ys = [480 + j * 8 for j in range(100)]
    for wdt, col in ((70, (225, 200, 130)), (52, (60, 130, 200))):
        for y in ys:
            x = cx(y); d.ellipse(((x - wdt) * k, (y - wdt * 0.5) * k, (x + wdt) * k, (y + wdt * 0.5) * k), fill=col + (255,))
    # flowing sparkles
    for j in range(18):
        y = 480 + ((j * 44 + t * 90) % 790)
        x = cx(y); d.ellipse(((x - 6) * k, (y - 6) * k, (x + 6) * k, (y + 6) * k), fill=(220, 240, 255, 220))
    yb = 480 + lam * 0.75; xb = cx(yb)
    d.arc(((xb - 80) * k, (yb - 70) * k, (xb + 80) * k, (yb + 70) * k), 120, 240, fill=(255, 159, 67, 255), width=int(12 * k))
    d.ellipse(((xb + 50) * k, (yb - 50) * k, (xb + 120) * k, (yb + 50) * k), fill=(255, 209, 102, 255))
    img = L.done(); fr.paste(img, (0, 0), img)
    return cx
def s4(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    tb = ls(9, 4) - 0.3
    if t < tb:
        paste(fr, H4, W / 2, 140)
        appear(fr, PAPER, W / 2, 560, t, 0.4, pop=True)
        appear(fr, PT1, W / 2, 585, t, 0.7)
        appear(fr, PT2, W / 2, 650, t, 1.0)
        appear(fr, PT3, W / 2, 800, t, 1.3)
        side_view_small = t  # small glass under the paper
        appear(fr, SRC, W / 2, 960, t, 1.6)
    else:
        a = ease_out(prog(t, tb, 0.6))
        amp = 80 + 120 * ease_in_out(prog(t, tb + 1.0, 6.0))
        cx = river(fr, t, amp)
        paste(fr, H4B, W / 2, 140, a)
        yb = 480 + 520 * 0.75          # bend apex (x is minimum there → outer bank on the left)
        xb = cx(yb)
        appear(fr, ERO, 290, 400, t, tb + 2.5, pop=True)
        appear(fr, DEP, 790, 400, t, tb + 4.0, pop=True)
        paste(fr, SRC, W / 2, 1210, a)
    caps(fr, 4, t)

# ---------- S5 PYQ quiz + comment ----------
QZ = pill("QUIZ TIME", 44, fg=(9, 14, 38), bg=PINK)
PYQ = pill("PYQ · Plus One Model Exam 2026", 30, fg=WHITE, bg=(80, 60, 160))
Q = text_img("ഭൂമിയെ ചുറ്റുന്ന *satellite*-ന് വേണ്ട *centripetal force* നൽകുന്നത് ഏത് *force*?", 54, max_w=940, hl=YELLOW)
OPT_A = card(460, 140, fill=(79, 209, 255, 40), outline=(79, 209, 255, 200))
OPT_B = card(460, 140, fill=(255, 159, 67, 40), outline=(255, 159, 67, 200))
TA = text_img("A) Gravitational force", 36, max_w=440)
TB = text_img("B) Friction", 38, max_w=440)
CQ = text_img("ചായയിൽ ഇത് *pressure*. ഉത്തരം കമന്റിൽ പറയൂ!", 50, max_w=940, hl=CYAN)
FOL = text_img("*Follow* ചെയ്യൂ", 58, max_w=900, hl=YELLOW)
def s5(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    appear(fr, QZ, W / 2, 200, t, 0.1, pop=True)
    appear(fr, PYQ, W / 2, 300, t, 0.3)
    appear(fr, Q, W / 2, 400, t, 0.5)
    for i, (c, tx, cx) in enumerate(((OPT_A, TA, 290), (OPT_B, TB, 790))):
        pulse = 1 + 0.03 * math.sin((t - 4) * 6 + i * 3) if t > 4.5 else 1
        appear(fr, c, cx, 760, t, 4.0 + i * 0.4, pop=True)
        if t > 4.3 + i * 0.4:
            paste(fr, tx, cx, 800, ease_out(prog(t, 4.2 + i * 0.4, 0.4)), pulse)
    appear(fr, CQ, W / 2, 1000, t, 6.6, pop=True)
    appear(fr, FOL, W / 2, 1220, t, 8.6, pop=True)

SCENES = [(S[i], f) for i, f in enumerate((s0, s1, s2, s3, s4, s5))]
VOICE = None
MUSIC_GAIN = 0.42
MUSIC = [(0.0, "curious"), (ST[1], "tension"), (ST[2], "drive"), (ST[3], "curious"), (ST[4], "cinematic"), (ST[4] + ls(9, 4), "uplift"), (ST[5], "drive")]
MUSIC_SEED = 3011
SFX = [(0.0, "whoosh"), (0.3, "ticks"), (ST[0] + HOOK_T, "pop"),
       (ST[1] + 0.1, "swoosh"), (ST[1] + 0.8, "pop"), (starts[1] + 5.0, "ding"),
       (ST[2] + 0.1, "swoosh"), (starts[2] + 2.0, "pop"), (starts[3] + 3.2, "pop"),
       (ST[3] + 0.1, "swoosh"), (starts[4] + 1.5, "pop"), (starts[5] + 2.0, "whoosh"), (starts[7] + 1.4, "ding"),
       (ST[4] + 0.1, "swoosh"), (ST[4] + 0.4, "pop"), (starts[9] - 0.3, "whoosh"), (starts[9] + 2.5, "pop"), (starts[9] + 4.0, "pop"),
       (ST[5] + 0.1, "pop"), (ST[5] + 4.0, "ticks"), (ST[5] + 6.6, "pop"), (ST[5] + 8.6, "chime")]
if __name__ == "__main__": print("total", round(ST[-1], 1), [round(x, 1) for x in S])
