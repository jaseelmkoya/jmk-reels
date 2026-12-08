"""8 Dec 2026 (Tue, little-known phenomenon) · Spaghetti രണ്ടായി ഒടിക്കാൻ പറ്റില്ല — Feynman's puzzle, solved by MIT (2018) with twisting.
Facts (MIT News, 13 Aug 2018 "MIT mathematicians solve age-old spaghetti mystery"; PNAS 2018, "Controlling fracture cascades through
twisting and quenching", R. Heisser, V. Patil, N. Stoop, E. Villermaux, J. Dunkel):
- R. Feynman once spent a good part of an evening breaking spaghetti looking for an explanation.
- 2005, France (B. Audoly & S. Neukirch; 2006 Ig Nobel): a rod bent from both ends breaks first near the middle (most curved);
  the snap-back sends a bending wave along each piece that raises the curvature locally → more breaks → usually 3+ pieces.
- MIT: twist almost 360° (model: ~270° for a 10-inch stick), then bend slowly → exactly 2 pieces. After the break the stick
  untwists ("twist-back"): a twist wave travels faster than the bending wave and carries energy away → no second break.
Syllabus link: Plus One Ch8 Mechanical Properties of Solids (elasticity). PYQ: Model 2026 [1] "Which of the following has maximum
elasticity? a) Rubber b) Steel c) Glass d) Silver → Steel" = PYQ · Plus One Model Exam 2026.
No voice by default: captions word by word at reading pace."""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reelkit
from storykit import *
from captions import Captions
reelkit.SYMBOLS |= set("✓✗↻°")

HANDLE = "@jmk.space"

LINES = [
    ("3 കഷ്ണം... 4 കഷ്ണം... ഒരിക്കലും *2* അല്ല! വീട്ടിൽ ഒന്ന് try ചെയ്തു നോക്കൂ.", YELLOW),
    ("*Nobel* ജേതാവ് *Richard Feynman* ഒരു രാത്രി മുഴുവൻ *spaghetti* ഒടിച്ചു നോക്കി — ഉത്തരം കിട്ടിയില്ല!", CYAN),
    ("വളയ്ക്കുമ്പോൾ *stick*-ൽ *elastic potential energy* നിറയുന്നു. ഏറ്റവും വളഞ്ഞ നടുഭാഗം ആദ്യം പൊട്ടുന്നു.", YELLOW),
    ("പൊട്ടിയ ഉടൻ ഓരോ കഷ്ണവും തിരിച്ച് നിവരുന്നു — *snap-back*. ഒരു *bending wave* കഷ്ണത്തിലൂടെ ഓടുന്നു.", ORANGE),
    ("ആ *wave* ചില സ്ഥലത്ത് വളവ് താങ്ങാവുന്നതിലും കൂട്ടും — വീണ്ടും പൊട്ടൽ! (*2005*, France)", PINK),
    ("Twist: *2018*-ൽ *MIT*-യിലെ Ronald Heisser, Vishal Patil ഇതിന് വഴി കണ്ടെത്തി — ആദ്യം *twist* ചെയ്യുക!", YELLOW),
    ("ഏകദേശം *270°–360°* തിരിച്ച്, പിന്നെ പതുക്കെ വളയ്ക്കൂ — കൃത്യം *2* കഷ്ണം!", GREEN),
    ("പൊട്ടുമ്പോൾ ആദ്യം *twist* അഴിയുന്നു. ഈ *twist wave* *bending wave*-നെക്കാൾ വേഗത്തിൽ ഓടി *energy* കൊണ്ടുപോകും — രണ്ടാമത്തെ പൊട്ടൽ ഇല്ല!", CYAN),
]
PACE = 0.42
def _dur(i, extra): return len(LINES[i][0].split()) * PACE + extra

PLAN = [[0], [1], [2, 3, 4], [5, 6, 7], []]
GAP = {0: 1.3, 1: 1.4, 2: 1.5, 3: 1.6, 4: 1.6, 5: 1.4, 6: 1.6, 7: 2.0}
HOOK_T = 2.4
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

BG_IMG = grad(W, H, [(0, (12, 14, 34)), (0.55, (36, 22, 46)), (1, (12, 14, 34))])
PASTA = (246, 214, 120)
PASTA_D = (196, 160, 70)
SKIN = (214, 160, 120)

# ---------- spaghetti geometry ----------
HALF = 400          # half length (px)
N = 121
SS_ = [-1 + 2 * j / (N - 1) for j in range(N)]

def bent_pts(b, cx=W / 2, cy=900):
    """Stick bent into a circular arc (ends lower, middle up). b = total arc angle (rad)."""
    if b < 1e-3:
        return [(cx + s * HALF, cy) for s in SS_]
    R = HALF / (b / 2)
    out = []
    for s in SS_:
        ph = s * b / 2
        out.append((cx + R * math.sin(ph), cy - R * (1 - math.cos(ph)) + R * (1 - math.cos(b / 2)) * 0.5))
    return out

def draw_line(L, pts, col, w, k):
    d = L.d
    d.line([(x * k, y * k) for x, y in pts], fill=col, width=int(w * k), joint="curve")
    r = w / 2
    for x, y in (pts[0], pts[-1]):
        d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=col)

def stick(L, pts, k, glow=None, stripes=None):
    """glow: per-point 0..1 strain (red tint). stripes: twist phase → spiral marks."""
    draw_line(L, pts, PASTA_D + (255,), 20, k)
    draw_line(L, pts, PASTA + (255,), 14, k)
    if glow is not None:
        for j in range(len(pts) - 1):
            g = glow[j]
            if g > 0.05:
                c = (255, int(120 - 80 * g), int(60 - 40 * g), int(255 * min(1, g)))
                L.d.line([(pts[j][0] * k, pts[j][1] * k), (pts[j + 1][0] * k, pts[j + 1][1] * k)], fill=c, width=int(16 * k))
    if stripes is not None:
        for j in range(len(pts) - 1):
            if math.sin(stripes[j]) > 0.82:
                x, y = pts[j]
                L.d.ellipse(((x - 7) * k, (y - 7) * k, (x + 7) * k, (y + 7) * k), fill=(150, 100, 30, 255))

def hands(L, p0, p1, k, a=1.0):
    for (x, y), sgn in ((p0, -1), (p1, 1)):
        L.d.rounded_rectangle(((x - 34 + sgn * 6) * k, (y - 40) * k, (x + 34 + sgn * 6) * k, (y + 44) * k), radius=int(26 * k), fill=SKIN + (int(255 * a),))
        L.d.rounded_rectangle(((x - 30 + sgn * 6) * k, (y - 52) * k, (x + 8 + sgn * 6) * k, (y - 24) * k), radius=int(14 * k), fill=(226, 176, 136, int(255 * a)))

def pieces_from(pts, cuts):
    """Split point list at indices `cuts` → list of point lists."""
    idx = [0] + cuts + [len(pts) - 1]
    return [pts[idx[i]:idx[i + 1] + 1] for i in range(len(idx) - 1)]

def fly(piece, tt, vx, vy, w, straighten=1.0):
    """Piece after the break: snaps straight, flies and spins (gravity on)."""
    cx = sum(p[0] for p in piece) / len(piece); cy = sum(p[1] for p in piece) / len(piece)
    x0, y0 = piece[0]; x1, y1 = piece[-1]
    ln = sum(math.hypot(piece[j + 1][0] - piece[j][0], piece[j + 1][1] - piece[j][1]) for j in range(len(piece) - 1))
    ang = math.atan2(y1 - y0, x1 - x0)
    f = min(1, tt / 0.12) * straighten
    wob = math.exp(-tt * 6) * math.sin(tt * 60) * 18 * straighten   # leftover vibration
    out = []
    n = len(piece)
    for j, (x, y) in enumerate(piece):
        u = j / (n - 1) - 0.5
        sx, sy = cx + u * ln * math.cos(ang), cy + u * ln * math.sin(ang)
        rx, ry = (x * (1 - f) + sx * f) - cx, (y * (1 - f) + sy * f) - cy
        ry += wob * math.sin(math.pi * (u + 0.5)) if n > 4 else 0
        th = w * tt
        X = cx + vx * tt + rx * math.cos(th) - ry * math.sin(th)
        Y = cy + vy * tt + 900 * tt * tt + rx * math.sin(th) + ry * math.cos(th)
        out.append((X, Y))
    return out

def crack_flash(L, x, y, a, k):
    if a <= 0: return
    for j in range(8):
        th = j * math.pi / 4 + 0.3
        r0, r1 = 14, 14 + 46 * a
        L.d.line(((x + r0 * math.cos(th)) * k, (y + r0 * math.sin(th)) * k, (x + r1 * math.cos(th)) * k, (y + r1 * math.sin(th)) * k),
                 fill=(255, 255, 255, int(255 * (1 - a))), width=int(5 * k))

# ---------- S0 hook: bend → 4 pieces ----------
H0 = headline("ONLY *2* PIECES?", hl=YELLOW, size=100)
HOOK = text_img("ഒരു *spaghetti* രണ്ടായി ഒടിക്കാമോ? ആർക്കും പറ്റില്ല! എന്തുകൊണ്ട്?", 62, max_w=980, hl=YELLOW)
BREAK0 = 1.5
CUTS0 = [36, 60, 88]
VEL0 = [(-260, -520, -7), (-90, -760, 9), (140, -700, -10), (300, -480, 8)]
def hook_stick(L, t, k, cy=950):
    if t < BREAK0:
        b = 2.4 * ease_in_out(min(1, t / BREAK0))
        pts = bent_pts(b, cy=cy)
        stick(L, pts, k, glow=[max(0, b / 2.4 - 0.5) * 2 * math.cos(s * 1.5) ** 2 for s in SS_])
        hands(L, pts[0], pts[-1], k)
    else:
        tt = t - BREAK0
        pts = bent_pts(2.4, cy=cy)
        for pc, (vx, vy, w) in zip(pieces_from(pts, CUTS0), VEL0):
            stick(L, fly(pc, tt, vx, vy, w), k)
        for c in CUTS0:
            crack_flash(L, pts[c][0], pts[c][1], min(1, tt / 0.35), k)
def s0(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    L = SS(W, H); hook_stick(L, t % 4.2 if t > 4.2 else t, L.k)
    img = L.done(); fr.paste(img, (0, 0), img)
    paste(fr, H0, W / 2, 120)
    paste(fr, HOOK, W / 2, 270, 1.0, 1 + 0.015 * math.sin(t * 4))
    caps(fr, 0, t)

# ---------- S1 Feynman ----------
H1 = headline("FEYNMAN'S *PUZZLE*", hl=CYAN, size=96)
CARD = card(820, 300, fill=(255, 255, 255, 22), outline=(79, 209, 255, 200))
NAME = text_img("Richard Feynman", 66, max_w=780, color=WHITE)
SUB = text_img("Nobel Prize in Physics · 1965", 40, max_w=780, color=YELLOW)
Q3 = text_img("? ? ?", 90, max_w=500, color=CYAN)
SRC1 = source(["MIT News, 13 Aug 2018"], 22)
def s1(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    paste(fr, H1, W / 2, 140)
    appear(fr, CARD, W / 2, 420, t, 0.3, pop=True)
    appear(fr, NAME, W / 2, 460, t, 0.6)
    appear(fr, SUB, W / 2, 570, t, 0.9)
    # little stick breaking again and again (his evening)
    L = SS(W, H); k = L.k
    tt = (t % 2.6)
    if tt < 1.0:
        pts = bent_pts(2.2 * ease_in_out(tt), cy=980)
        stick(L, pts, k); hands(L, pts[0], pts[-1], k)
    else:
        pts = bent_pts(2.2, cy=980)
        for pc, (vx, vy, w) in zip(pieces_from(pts, [44, 76]), [(-200, -420, -6), (0, -640, 8), (220, -420, 7)]):
            stick(L, fly(pc, tt - 1.0, vx, vy, w), k)
    img = L.done(); fr.paste(img, (0, 0), img)
    appear(fr, Q3, W / 2, 1120, t, 2.0)
    appear(fr, SRC1, W / 2, 1250, t, 1.2)
    caps(fr, 1, t)

# ---------- S2 why: energy → middle breaks → snap-back → bending wave → second break ----------
H2 = headline("WHY *3+* PIECES?", hl=ORANGE, size=96)
EN = boxed(text_img("*elastic potential energy* ↑", 46, max_w=900, hl=YELLOW), pad=12, outline=(255, 209, 102, 200))
MID = boxed(text_img("നടുവിൽ വളവ് കൂടുതൽ → പൊട്ടൽ 1", 46, max_w=960, color=WHITE), pad=12, outline=(255, 92, 92, 200))
SNAP = boxed(text_img("*snap-back* → *bending wave*", 46, max_w=900, hl=ORANGE), pad=12, outline=(255, 159, 67, 200))
BR2 = boxed(text_img("വളവ് കൂടി → പൊട്ടൽ *2* !", 48, max_w=900, hl=PINK), pad=12, outline=(255, 107, 157, 200))
SRC2 = source(["Audoly & Neukirch, 2005"], 22)
def half_with_wave(tw, k, L, broke2, cy=900):
    """Right half after the first break: fixed in the right hand; a bending wave runs from the broken end (left) to the right."""
    x0, x1 = W / 2 - 20, W / 2 + HALF + 40
    n = 70
    pos = 0.12 + 0.75 * min(1, tw / 1.6)       # wave front position (0 = broken end)
    pts, glow = [], []
    for j in range(n):
        u = j / (n - 1)
        amp = 70 * math.exp(-((u - pos) / 0.09) ** 2) * math.sin((u - pos) * 30)
        pts.append((x0 + (x1 - x0) * u, cy + amp))
        glow.append(min(1, abs(math.exp(-((u - pos) / 0.07) ** 2)) * (0.4 + 0.6 * min(1, tw / 1.0))))
    return pts, glow, pos
BREAK2 = 1.2      # wave time when the second break happens
def s2(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    paste(fr, H2, W / 2, 140)
    t_b1 = ls(2, 2) + 4.8            # first break after the "energy" line is read
    t_w = ls(3, 2) + 1.0             # wave starts
    L = SS(W, H); k = L.k
    if t < t_b1:
        b = 2.3 * ease_in_out(prog(t, 0.3, 3.5))
        pts = bent_pts(b, cy=900)
        stick(L, pts, k, glow=[(b / 2.3) * math.cos(s * 1.6) ** 4 for s in SS_]); hands(L, pts[0], pts[-1], k)
    elif t < t_w:
        tt = t - t_b1
        pts = bent_pts(2.3, cy=900)
        for pc, (vx, vy, w), keep in zip(pieces_from(pts, [60]), [(-160, -260, -2.5), (160, -260, 2.5)], (0, 1)):
            p = fly(pc, min(tt, 0.25), vx * 0.3, vy * 0.3, w * 0.3)
            stick(L, p, k)
        crack_flash(L, pts[60][0], pts[60][1], min(1, tt / 0.35), k)
    else:
        tw = t - t_w
        # left half flies off, right half held in the hand carries the wave
        pts = bent_pts(2.3, cy=900)
        left = pieces_from(pts, [60])[0]
        stick(L, fly(left, 0.25 + tw, -160, -300, -4), k)
        if tw < BREAK2:
            p, g, pos = half_with_wave(tw, k, L, False)
            stick(L, p, k, glow=g)
            hands(L, (W / 2 + HALF + 40, 900), (W / 2 + HALF + 40, 900), k)
        else:
            p, g, pos = half_with_wave(BREAK2, k, L, True)
            c = int(pos * (len(p) - 1))
            a, b2 = p[:c + 1], p[c:]
            stick(L, fly(a, tw - BREAK2, -120, -520, -9), k)
            stick(L, b2, k)
            hands(L, (W / 2 + HALF + 40, 900), (W / 2 + HALF + 40, 900), k)
            crack_flash(L, p[c][0], p[c][1], min(1, (tw - BREAK2) / 0.35), k)
    img = L.done(); fr.paste(img, (0, 0), img)
    appear(fr, EN, W / 2, 440, t, ls(2, 2) + 0.8, out_at=t_b1 - 0.3, pop=True)
    appear(fr, MID, W / 2, 440, t, t_b1, out_at=t_w + 0.6, pop=True)
    appear(fr, SNAP, W / 2, 440, t, t_w + 0.9, out_at=t_w + BREAK2 + 2.2, pop=True)
    appear(fr, BR2, W / 2, 440, t, t_w + BREAK2 + 2.5, pop=True)
    appear(fr, SRC2, W / 2, 1210, t, ls(4, 2))
    caps(fr, 2, t)

# ---------- S3 MIT: twist then bend → exactly 2 ----------
H3 = headline("MIT · *2018*", hl=YELLOW, size=100)
H3B = headline("TWIST *+* BEND", hl=GREEN, size=96)
MIT = card(900, 250, fill=(255, 255, 255, 22), outline=(255, 209, 102, 200))
MT1 = text_img("Ronald Heisser · Vishal Patil", 50, max_w=860, color=WHITE)
MT2 = text_img("+ Jörn Dunkel · PNAS 2018", 38, max_w=860, color=YELLOW)
TW = boxed(text_img("↻ *twist* 270°–360°", 48, max_w=800, hl=GREEN), pad=12, outline=(91, 228, 155, 200))
TWO = boxed(text_img("കൃത്യം *2* കഷ്ണം ✓", 50, max_w=800, hl=GREEN), pad=12, outline=(91, 228, 155, 200))
FAST = boxed(text_img("*twist wave* വേഗത്തിൽ → *energy* പോകുന്നു", 44, max_w=980, hl=CYAN), pad=12, outline=(79, 209, 255, 200))
SRC3 = source(["MIT News 2018", "PNAS 2018"], 22)
def s3(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    t_tw = ls(6, 3) - 0.2
    t_bend = t_tw + 2.4
    t_brk = t_bend + 1.6
    L = SS(W, H); k = L.k
    if t < t_tw:
        paste(fr, H3, W / 2, 140)
        appear(fr, MIT, W / 2, 470, t, 0.3, pop=True)
        appear(fr, MT1, W / 2, 500, t, 0.6)
        appear(fr, MT2, W / 2, 600, t, 0.9)
        pts = bent_pts(0.0, cy=980)
        stick(L, pts, k, stripes=[s * 6 for s in SS_]); hands(L, pts[0], pts[-1], k)
        appear(fr, SRC3, W / 2, 1210, t, 1.2)
    else:
        paste(fr, H3B, W / 2, 140)
        twist = 5.5 * ease_in_out(prog(t, t_tw + 0.3, 1.8))       # spiral marks turn as one hand twists
        if t < t_brk:
            b = 2.2 * ease_in_out(prog(t, t_bend, 1.6))
            pts = bent_pts(b, cy=950)
            stick(L, pts, k, stripes=[s * 6 + twist * (s + 1) for s in SS_]); hands(L, pts[0], pts[-1], k)
            if t < t_bend + 0.3:
                d2 = ImageDraw.Draw(fr)
        else:
            tt = t - t_brk
            if t > ls(7, 3) + 0.5:      # replay the break while line 7 explains the twist wave
                tt = (t - ls(7, 3) - 0.5) % 2.6
            pts = bent_pts(2.2, cy=950)
            pcs = pieces_from(pts, [60])
            for pc, (vx, vy, w), side in zip(pcs, [(-120, -240, -2.0), (120, -240, 2.0)], (-1, 1)):
                p = fly(pc, min(tt, 0.3), vx, vy, w, straighten=0.6)
                # twist wave: bright band running fast from the broken end outwards (and dying out)
                n = len(p); pos = min(1, tt / 1.0)
                g = []
                for j in range(n):
                    u = j / (n - 1) if side == 1 else 1 - j / (n - 1)
                    g.append(0)
                stripes = []
                for j in range(n):
                    u = j / (n - 1) if side == 1 else 1 - j / (n - 1)
                    unw = twist * (1 - min(1, max(0, (pos - u) * 3)))   # untwisted behind the front
                    stripes.append(SS_[j] * 6 + unw * u)
                stick(L, p, k, stripes=stripes)
                if pos < 1:
                    j = int((pos if side == 1 else 1 - pos) * (n - 1))
                    x, y = p[j]
                    L.d.ellipse(((x - 26) * k, (y - 26) * k, (x + 26) * k, (y + 26) * k), outline=(79, 209, 255, 230), width=int(6 * k))
            crack_flash(L, pts[60][0], pts[60][1], min(1, tt / 0.35), k)
        appear(fr, TW, W / 2, 440, t, t_tw + 0.3, out_at=t_brk + 0.2, pop=True)
        appear(fr, TWO, W / 2, 440, t, t_brk + 0.4, out_at=ls(7, 3) + 0.6, pop=True)
        appear(fr, FAST, W / 2, 440, t, ls(7, 3) + 0.9, pop=True)
        if t > ls(7, 3) + 2.0:      # replay the break slowly-ish so the twist wave is seen again
            pass
    img = L.done(); fr.paste(img, (0, 0), img)
    caps(fr, 3, t)

# ---------- S4 PYQ quiz + comment ----------
QZ = pill("QUIZ TIME", 44, fg=(9, 14, 38), bg=PINK)
PYQ = pill("PYQ · Plus One Model Exam 2026", 30, fg=WHITE, bg=(80, 60, 160))
Q = text_img("ഇവയിൽ ഏറ്റവും കൂടുതൽ *elasticity* ഉള്ളത് ഏതിന്?", 56, max_w=940, hl=YELLOW)
OPT_A = card(440, 140, fill=(79, 209, 255, 40), outline=(79, 209, 255, 200))
OPT_B = card(440, 140, fill=(255, 159, 67, 40), outline=(255, 159, 67, 200))
TA = text_img("A) Rubber", 42, max_w=420)
TB = text_img("B) Steel", 42, max_w=420)
CQ = text_img("വീട്ടിൽ try ചെയ്തോ? എത്ര കഷ്ണം കിട്ടി? *കമന്റിൽ* പറയൂ!", 48, max_w=940, hl=CYAN)
FOL = text_img("*Follow* ചെയ്യൂ", 58, max_w=900, hl=YELLOW)
def s4(fr, t, d):
    fr.paste(BG_IMG, (0, 0))
    appear(fr, QZ, W / 2, 200, t, 0.1, pop=True)
    appear(fr, PYQ, W / 2, 300, t, 0.3)
    appear(fr, Q, W / 2, 400, t, 0.5)
    for i, (c, tx, cx) in enumerate(((OPT_A, TA, 290), (OPT_B, TB, 790))):
        pulse = 1 + 0.03 * math.sin((t - 4) * 6 + i * 3) if t > 4.5 else 1
        appear(fr, c, cx, 700, t, 3.6 + i * 0.4, pop=True)
        if t > 3.9 + i * 0.4:
            paste(fr, tx, cx, 742, ease_out(prog(t, 3.8 + i * 0.4, 0.4)), pulse)
    appear(fr, CQ, W / 2, 960, t, 6.2, pop=True)
    appear(fr, FOL, W / 2, 1200, t, 8.4, pop=True)

SCENES = [(S[i], f) for i, f in enumerate((s0, s1, s2, s3, s4))]
VOICE = None
MUSIC_GAIN = 0.42
MUSIC = [(0.0, "hype"), (ST[1], "curious"), (ST[2], "tension"), (ST[3], "uplift"), (ST[4], "drive")]
MUSIC_SEED = 1208
_b1 = ST[2] + ls(2, 2) + 4.8
_w = ST[2] + ls(3, 2) + 1.0
_t_tw = ST[3] + ls(6, 3) - 0.2
SFX = [(0.0, "whoosh"), (BREAK0, "snap"), (BREAK0 + 0.04, "snap"), (BREAK0 + 0.1, "snap"), (4.2 + BREAK0, "snap"), (ST[0] + HOOK_T, "pop"),
       (ST[1] + 0.1, "swoosh"), (ST[1] + 0.3, "pop"), (ST[1] + 1.0, "snap"), (ST[1] + 3.6, "snap"), (ST[1] + 6.2, "snap"), (ST[1] + 2.0, "ding"),
       (ST[2] + 0.1, "swoosh"), (ST[2] + ls(2, 2) + 0.8, "pop"), (_b1, "snap"), (_b1 + 0.02, "thud"), (_w + 0.9, "whoosh"), (_w + BREAK2, "snap"), (_w + BREAK2 + 2.5, "pop"),
       (ST[3] + 0.1, "swoosh"), (ST[3] + 0.4, "pop"), (_t_tw + 0.3, "ticks"), (_t_tw + 4.0, "snap"), (_t_tw + 4.4, "ding"), (_t_tw + 4.1, "zap"),
       (ST[4] + 0.1, "pop"), (ST[4] + 3.6, "ticks"), (ST[4] + 6.2, "pop"), (ST[4] + 8.4, "chime")]
if __name__ == "__main__": print("total", round(ST[-1], 1), [round(x, 1) for x in S])
