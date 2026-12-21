"""Weekly image posts 22-28 Dec 2026 (JMK Space). Builds every day's feed slides + Story B.
Run from anywhere: python3 build_week.py  (needs fonts + icons copied into each day folder)."""
import asyncio, os, math, random
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------- themes ----------------
THEMES = {
 "chalk": dict(bg="radial-gradient(ellipse at 30% 20%,#2f5e4a 0%,#21473a 55%,#1a3a2f 100%)", frame="border:18px solid #7a4e2a;",
               fg="#f4f6ef", acc="#ffe27a", acc2="#9fe3ff", acc3="#ffb27a", muted="#cfe0d4", card="rgba(255,255,255,.07)",
               bd="rgba(255,255,255,.35)", ig="#ffb3d1", yt="#ffa08f", tag="#ffe27a", dark="#1a3a2f"),
 "space": dict(bg="linear-gradient(170deg,#05060f 0%,#1a0f3a 100%)", frame="", fg="#ffffff", acc="#ffd166", acc2="#4fd1ff",
               acc3="#ff9f43", muted="#dfe3ff", card="rgba(255,255,255,.07)", bd="rgba(79,209,255,.5)", ig="#ff9fc4",
               yt="#ff8a7a", tag="#ffd166", dark="#090e26"),
 "note": dict(bg="repeating-linear-gradient(180deg,#fdfcf6 0px,#fdfcf6 58px,#c9dcf2 58px,#c9dcf2 60px)", frame="",
              fg="#18223f", acc="#d62c5b", acc2="#1f6fd1", acc3="#d06a00", muted="#3b4566", card="rgba(255,255,255,.92)",
              bd="#9db7d9", ig="#c13584", yt="#d92b2b", tag="#1f6fd1", dark="#18223f"),
 "teal": dict(bg="#0f3d4a", frame="", fg="#ffffff", acc="#ffd23f", acc2="#7ff0e0", acc3="#ff7a3d", muted="#d7f1ee",
              card="rgba(255,255,255,.09)", bd="rgba(255,210,63,.6)", ig="#ffb3d1", yt="#ff9a8a", tag="#ffd23f", dark="#0f3d4a"),
 "deep": dict(bg="radial-gradient(ellipse at 50% 40%,#1b1030 0%,#05030c 60%,#000 100%)", frame="", fg="#ffffff",
              acc="#ffb347", acc2="#8fd3ff", acc3="#ff6f61", muted="#d9d4ee", card="rgba(255,255,255,.06)",
              bd="rgba(255,179,71,.5)", ig="#ff9fc4", yt="#ff8a7a", tag="#ffb347", dark="#05030c"),
 "purple": dict(bg="linear-gradient(160deg,#3b1d6e 0%,#24104a 100%)", frame="", fg="#ffffff", acc="#ffd23f", acc2="#7ff0e0",
                acc3="#ff7ab6", muted="#e6dcff", card="rgba(255,255,255,.08)", bd="rgba(255,255,255,.4)", ig="#ffb3d1",
                yt="#ff9a8a", tag="#ffd23f", dark="#24104a"),
}

random.seed(11)
STARS = ",".join(f"{random.randint(0,1080)}px {random.randint(0,1920)}px 0 {random.choice([0,0,1])}px rgba(255,255,255,{random.uniform(.25,.9):.2f})" for _ in range(160))

def css(th, h, top, bot, fb):
    t = THEMES[th]
    stars = f".stars{{position:absolute;left:0;top:0;width:2px;height:2px;border-radius:50%;box-shadow:{STARS}}}" if th in ("deep", "space") else ""
    return f"""
@font-face{{font-family:Anek;src:url(AnekMalayalam-Bold.ttf)}}
@font-face{{font-family:AnekX;src:url(AnekMalayalam-ExtraBold.ttf)}}
@font-face{{font-family:AnekS;src:url(AnekMalayalam-SemiBold.ttf)}}
@font-face{{font-family:Comic;src:url(comic-neue-latin-700-normal.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:{h}px;background:{t['bg']};{t['frame']}color:{t['fg']};font-family:Comic,Anek,'Noto Color Emoji',sans-serif;position:relative;overflow:hidden}}
{stars}
.wrap{{position:absolute;left:66px;right:66px;top:{top}px;bottom:{bot}px;display:flex;flex-direction:column;z-index:2}}
.tag{{align-self:flex-start;font:26px Comic;letter-spacing:2px;color:{t['tag']};border:3px solid {t['tag']};border-radius:30px;padding:8px 22px}}
.num{{position:absolute;right:0;top:10px;font:28px Comic;color:{t['muted']};z-index:3}}
h1{{font-family:Comic,AnekX,'Noto Color Emoji';font-size:78px;line-height:1.25;margin-top:30px}}
h2{{font-family:Comic,AnekX,'Noto Color Emoji';font-size:62px;line-height:1.28;margin-top:24px}}
.a1{{color:{t['acc']}}}.a2{{color:{t['acc2']}}}.a3{{color:{t['acc3']}}}.mu{{color:{t['muted']}}}
.sub{{font-family:Comic,AnekS,'Noto Color Emoji';font-size:42px;line-height:1.45;color:{t['muted']};margin-top:20px}}
.card{{background:{t['card']};border:3px solid {t['bd']};border-radius:26px;padding:22px 28px;margin-top:22px}}
.eq{{font:56px Comic;color:{t['acc']};border:3px dashed {t['acc']};border-radius:22px;padding:14px 28px;margin-top:24px;align-self:center;text-align:center}}
.pill{{align-self:flex-start;font:30px Comic;color:{t['dark']};background:{t['acc']};border-radius:30px;padding:8px 24px;margin-top:16px}}
sub{{font-size:.62em;vertical-align:-0.28em;line-height:0}} sup{{font-size:.62em;vertical-align:.55em;line-height:0}}
.brand{{position:absolute;left:0;right:0;bottom:{fb}px;display:flex;justify-content:center;gap:30px;z-index:3}}
.brand span{{display:flex;align-items:center;border:3px solid;border-radius:30px;padding:8px 24px;font:32px Comic;background:{'rgba(255,255,255,.85)' if th=='note' else 'transparent'}}}
.ico{{display:inline-block;width:34px;height:34px;background:currentColor;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;margin-right:12px}}
.ig{{color:{t['ig']}}}.yt{{color:{t['yt']}}}
.ml{{font-family:Comic,AnekS,'Noto Color Emoji'}}
.mid{{flex:1;display:flex;flex-direction:column;justify-content:center}}
.ln{{font-family:'DejaVu Serif',serif;font-size:.9em}}
"""

FOOT = """<div class="brand"><span class="ig"><i class="ico" style="-webkit-mask-image:url(icons/instagram-white.png)"></i>@jmk.space</span>
<span class="yt"><i class="ico" style="-webkit-mask-image:url(icons/youtube-white.png)"></i>JMK Space</span></div>"""

def page(th, body, h, extra="", decor=""):
    if h == 1350: top, bot, fb = 56, 120, 40
    else: top, bot, fb = 250, 300, 272
    stars = '<div class="stars"></div>' if th in ("deep", "space") else ""
    return (f"<html><head><meta charset='utf-8'><style>{css(th,h,top,bot,fb)}{extra}</style></head>"
            f"<body>{stars}{decor}<div class='wrap'>{body}</div>{FOOT}</body></html>")

def tag(s, size=26): return f'<div class="tag" style="font-size:{size}px">{s}</div>'
def num(i, n): return f'<div class="num">{i}/{n}</div>'

# =============== TUE 22 · FORMULA CARD · WAVE OPTICS (chalk) ===============
def ydse_svg():
    # schematic: source S, double slit (d), screen at distance D with fringes; beta between bright fringes
    s = '<svg width="440" height="300" viewBox="0 0 440 300">'
    c = "#f4f6ef"
    s += f'<circle cx="30" cy="150" r="9" fill="#ffe27a"/><text x="22" y="190" font-family="Comic" font-size="34" fill="{c}">S</text>'
    # slit barrier x=140, slits at y=120,180
    s += f'<line x1="140" y1="30" x2="140" y2="112" stroke="{c}" stroke-width="7"/><line x1="140" y1="128" x2="140" y2="172" stroke="{c}" stroke-width="7"/><line x1="140" y1="188" x2="140" y2="270" stroke="{c}" stroke-width="7"/>'
    # rays from S to slits and slits to point P
    for y in (120, 180):
        s += f'<line x1="38" y1="150" x2="140" y2="{y}" stroke="#ffe27a" stroke-width="2.5" stroke-dasharray="6 5"/>'
    s += '<line x1="140" y1="120" x2="380" y2="80" stroke="#9fe3ff" stroke-width="3"/><line x1="140" y1="180" x2="380" y2="80" stroke="#9fe3ff" stroke-width="3"/>'
    # screen with fringes x=380..400, bright at y=150 (centre), beta = 40 px
    s += f'<rect x="380" y="20" width="22" height="260" fill="#14302a" stroke="{c}" stroke-width="2"/>'
    for k in range(-3, 4):
        y = 150 + 40 * k
        s += f'<rect x="381" y="{y-10}" width="20" height="20" fill="#ffe27a" opacity="{1 if k==0 else .8}"/>'
    # d marker
    s += f'<line x1="118" y1="120" x2="118" y2="180" stroke="#ffb27a" stroke-width="3"/><text x="88" y="162" font-family="Comic" font-size="36" fill="#ffb27a">d</text>'
    # D marker below
    s += f'<line x1="140" y1="288" x2="380" y2="288" stroke="#ffb27a" stroke-width="3"/><polygon points="140,288 152,282 152,294" fill="#ffb27a"/><polygon points="380,288 368,282 368,294" fill="#ffb27a"/>'
    s += f'<text x="250" y="278" font-family="Comic" font-size="36" fill="#ffb27a">D</text>'
    # beta between y=150 and y=190 to the right
    s += f'<line x1="418" y1="150" x2="418" y2="190" stroke="#ffe27a" stroke-width="3"/><line x1="410" y1="150" x2="426" y2="150" stroke="#ffe27a" stroke-width="3"/><line x1="410" y1="190" x2="426" y2="190" stroke="#ffe27a" stroke-width="3"/>'
    s += f'<text x="404" y="232" font-family="Comic" font-size="38" fill="#ffe27a">β</text>'
    s += '</svg>'
    return s

FC_CSS = """.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:22px}
.fc{border:3px dashed rgba(255,255,255,.45);border-radius:20px;padding:12px 18px;display:flex;flex-direction:column;justify-content:center}
.fc .l{font:26px Comic;color:#9fe3ff;font-family:Comic,AnekS}.fc .f{font:40px Comic;color:#ffe27a;margin-top:4px;line-height:1.2}
.fc.d{padding:4px;align-items:center;border-style:solid}"""
TUE = f"""{tag('PLUS TWO PHYSICS · WAVE OPTICS')}
<h2 style="font-size:58px;margin-top:20px">Wave Optics — എല്ലാ <span class="a1">formulas</span> ഒറ്റ നോട്ടത്തിൽ 📌</h2>
<div class="grid">
<div class="fc"><div class="l">Huygens · refraction</div><div class="f" style="font-size:33px">sin i / sin r = v<sub>1</sub>/v<sub>2</sub> = n<sub>21</sub></div></div>
<div class="fc"><div class="l">Interference · intensity</div><div class="f">I = 4I<sub>0</sub> cos²(φ/2)</div></div>
<div class="fc"><div class="l">Bright (constructive)</div><div class="f">path diff. = nλ</div></div>
<div class="fc"><div class="l">Dark (destructive)</div><div class="f">path diff. = (n + ½)λ</div></div>
<div class="fc"><div class="l">YDSE · fringe width</div><div class="f" style="font-size:50px">β = λD/d</div></div>
<div class="fc"><div class="l">YDSE · n<sup>th</sup> bright fringe</div><div class="f">x<sub>n</sub> = nλD/d</div></div>
<div class="fc"><div class="l">Single slit · minima</div><div class="f">a sinθ = nλ</div><div class="l" style="color:#cfe0d4">n = ±1, ±2, …</div></div>
<div class="fc"><div class="l">Central maximum · angular width</div><div class="f">2λ/a</div></div>
<div class="fc"><div class="l">Malus's law</div><div class="f">I = I<sub>0</sub> cos²θ</div></div>
<div class="fc d">{ydse_svg().replace('width="440" height="300"','width="420" height="250"')}</div>
</div>
<div class="sub" style="text-align:center;margin-top:16px;font-size:40px;color:#ffe27a">Save ചെയ്തു വെച്ചോ 📌</div>"""

# =============== WED 23 · PYQ CAROUSEL · THERMODYNAMICS (space) ===============
def pv_svg(w=620):
    X = lambda V: 90 + V * 118      # V 0..4.4
    Y = lambda P: 390 - P * 95      # P 0..3.6
    k = 3.0
    s = f'<svg width="{w}" height="{int(w*440/640)}" viewBox="0 0 640 440">'
    V1, V2 = 1.2, 3.6
    # shaded area under curve V1..V2
    pts = [f"{X(V1):.1f},{Y(0):.1f}"] + [f"{X(V):.1f},{Y(k/V):.1f}" for V in [V1 + i*(V2-V1)/60 for i in range(61)]] + [f"{X(V2):.1f},{Y(0):.1f}"]
    s += f'<polygon points="{" ".join(pts)}" fill="rgba(79,209,255,.28)"/>'
    # curve 0.9..4.3
    cpts = " ".join(f"{X(V):.1f},{Y(k/V):.1f}" for V in [0.9 + i*(4.3-0.9)/120 for i in range(121)])
    s += f'<polyline points="{cpts}" fill="none" stroke="#ffd166" stroke-width="5"/>'
    # axes
    s += '<line x1="90" y1="390" x2="620" y2="390" stroke="#fff" stroke-width="4"/><line x1="90" y1="390" x2="90" y2="20" stroke="#fff" stroke-width="4"/>'
    s += '<polygon points="620,390 604,382 604,398" fill="#fff"/><polygon points="90,20 82,36 98,36" fill="#fff"/>'
    s += '<text x="52" y="42" font-family="Comic" font-size="32" fill="#fff">P</text><text x="600" y="430" font-family="Comic" font-size="32" fill="#fff">V</text>'
    # A and B
    for V, lab, dx in ((V1, "A", 14), (V2, "B", 10)):
        P = k / V
        s += f'<line x1="{X(V):.1f}" y1="{Y(P):.1f}" x2="{X(V):.1f}" y2="390" stroke="#dfe3ff" stroke-width="2" stroke-dasharray="7 6"/>'
        s += f'<circle cx="{X(V):.1f}" cy="{Y(P):.1f}" r="9" fill="#ff9f43"/>'
        s += f'<text x="{X(V)+dx:.1f}" y="{Y(P)-14:.1f}" font-family="Comic" font-size="30" fill="#ff9f43">{lab}</text>'
    s += f'<text x="{X(V1)-22:.1f}" y="428" font-family="Comic" font-size="28" fill="#dfe3ff">V<tspan font-size="18" dy="6">1</tspan></text>'
    s += f'<text x="{X(V2)-22:.1f}" y="428" font-family="Comic" font-size="28" fill="#dfe3ff">V<tspan font-size="18" dy="6">2</tspan></text>'
    # arrow on curve at V=2.3 pointing towards larger V
    Va, Vb = 2.25, 2.45
    xa, ya, xb, yb = X(Va), Y(k/Va), X(Vb), Y(k/Vb)
    ang = math.atan2(yb - ya, xb - xa)
    hx, hy = xb, yb
    p1 = (hx - 22*math.cos(ang-0.45), hy - 22*math.sin(ang-0.45)); p2 = (hx - 22*math.cos(ang+0.45), hy - 22*math.sin(ang+0.45))
    s += f'<polygon points="{hx:.1f},{hy:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="#ffd166"/>'
    s += f'<text x="{X(2.0):.1f}" y="{Y(0.55):.1f}" font-family="Comic" font-size="30" fill="#4fd1ff">W = area</text>'
    s += f'<text x="{X(1.55):.1f}" y="{Y(3.25):.1f}" font-family="Comic" font-size="28" fill="#ffd166">T = constant</text>'
    s += '</svg>'
    return s

WED_N = 5
WED = [
f"""{tag('PLUS ONE PHYSICS · THERMODYNAMICS')}{num(1,WED_N)}
<div class="mid"><h1 style="font-size:84px;margin-top:0">ഈ ചോദ്യം <span class="a1">3 exam-ലും</span> വന്നു! 🔥</h1>
<div class="card" style="margin-top:34px"><div style="font:40px Comic;line-height:1.6;color:#4fd1ff">• Plus One Improvement (Say) 2020<br>• Plus One Improvement (Say) 2021<br>• Plus One Model Exam 2025</div></div>
<h2 style="margin-top:44px;font-size:64px">Work done in an <span class="a3">isothermal process</span> — derivation</h2></div>
<div class="sub" style="text-align:right;font-size:44px;color:#ffd166">Swipe ചെയ്യൂ 👉</div>""",
f"""{tag('PLUS ONE PHYSICS · THERMODYNAMICS')}{num(2,WED_N)}
<div class="pill">PYQ · Plus One Improvement (Say) 2021</div>
<div class="card" style="font:48px Comic;line-height:1.35;margin-top:22px">Derive an equation for the work done in an <span class="a1">isothermal process</span>.</div>
<div style="align-self:center;margin-top:30px">{pv_svg(720)}</div>
<div class="sub" style="text-align:center;margin-top:8px">Temperature മാറാതെ gas A-ൽ നിന്ന് B-ലേക്ക് expand ചെയ്യുന്നു</div>""",
f"""{tag('PLUS ONE PHYSICS · THERMODYNAMICS')}{num(3,WED_N)}
<div class="mid"><h2 style="margin-top:0">Derivation <span class="a1">steps</span> ✍️</h2>
<div class="card" style="font:44px Comic;line-height:1.5"><span class="a2">1.</span> <span class="ml">ചെറിയ expansion dV-ക്ക്:</span><br><span class="a1">dW = P dV</span></div>
<div class="card" style="font:44px Comic;line-height:1.5"><span class="a2">2.</span> Ideal gas: PV = μRT<br><span class="a1">P = μRT / V</span></div>
<div class="card" style="font:44px Comic;line-height:1.5"><span class="a2">3.</span> <span class="ml">T constant ആയതിനാൽ μRT പുറത്ത്:</span><br><span class="a1">W = μRT ∫<sub>V1</sub><sup>V2</sup> dV / V</span></div>
<div class="card" style="font:44px Comic;line-height:1.5;border-color:#ffd166"><span class="a2">4.</span> <span class="a1" style="font-size:54px">W = μRT <span class="ln">ln</span>(V<sub>2</sub>/V<sub>1</sub>)</span></div></div>""",
f"""{tag('PLUS ONE PHYSICS · THERMODYNAMICS')}{num(4,WED_N)}
<div class="mid"><h2 style="margin-top:0">Final <span class="a1">answer</span> ✅</h2>
<div class="eq" style="font-size:58px;line-height:1.5">W = μRT <span class="ln">ln</span>(V<sub>2</sub>/V<sub>1</sub>)<br><span style="font-size:46px">= 2.303 μRT log<sub>10</sub>(V<sub>2</sub>/V<sub>1</sub>)</span></div>
<div class="card" style="font-family:Comic,AnekS;font-size:42px;line-height:1.5">Ideal gas, isothermal: ΔT = 0 → <span class="a1">ΔU = 0</span><br>First law: <span class="a2">ΔQ = ΔW</span></div>
<div class="card" style="font-family:Comic,AnekS;font-size:42px;line-height:1.5">Expansion (V<sub>2</sub> &gt; V<sub>1</sub>): <span class="a1">W positive</span><br>Compression (V<sub>2</sub> &lt; V<sub>1</sub>): <span class="a3">W negative</span></div>
<div class="sub" style="text-align:center;font-size:38px">μ = moles · R = 8.314 J mol<sup>−1</sup> K<sup>−1</sup></div></div>""",
f"""{tag('PLUS ONE PHYSICS · THERMODYNAMICS')}{num(5,WED_N)}
<div class="mid"><h1 style="margin-top:0;text-align:center;font-size:80px">Exam-ന് മുമ്പ് ഈ derivation ഒരു തവണ <span class="a1">എഴുതി നോക്കൂ</span> ✍️</h1>
<div style="display:flex;justify-content:center;gap:26px;margin-top:80px;font:52px Comic">
<div class="card" style="margin:0">Save 📌</div><div class="card" style="margin:0">Share 📤</div><div class="card" style="margin:0">Follow 🔔</div></div>
<div class="sub" style="text-align:center;margin-top:60px;font-size:46px">Friends-ന് share ചെയ്യൂ — <span class="a1">@jmk.space</span></div></div>""",
]

# =============== THU 24 · MISTAKES · FLUIDS (notebook) ===============
def capillary_svg(w=560):
    # beaker water level y=250; tube radii a (inner width 16) and 2a (inner width 32); rise h=160 and h/2=80
    s = f'<svg width="{w}" height="{int(w*330/560)}" viewBox="0 0 560 330">'
    s += '<rect x="40" y="140" width="420" height="170" fill="none" stroke="#18223f" stroke-width="5"/>'
    s += '<rect x="43" y="250" width="414" height="57" fill="#8ec5f5"/>'
    lvl = 250
    for (cx, iw, h, lab, hl) in ((170, 16, 160, "a", "h"), (330, 32, 80, "2a", "h/2")):
        top = lvl - h
        # water column inside tube
        s += f'<rect x="{cx-iw/2}" y="{top}" width="{iw}" height="{lvl-top+57}" fill="#8ec5f5"/>'
        # concave meniscus (water wets glass): edges higher than centre
        s += f'<path d="M{cx-iw/2} {top-6} Q{cx} {top+8} {cx+iw/2} {top-6} L{cx+iw/2} {top} L{cx-iw/2} {top} Z" fill="#8ec5f5"/>'
        s += f'<path d="M{cx-iw/2} {top-6} Q{cx} {top+8} {cx+iw/2} {top-6}" fill="none" stroke="#1f6fd1" stroke-width="3"/>'
        # glass walls
        s += f'<line x1="{cx-iw/2-3}" y1="30" x2="{cx-iw/2-3}" y2="290" stroke="#18223f" stroke-width="5"/><line x1="{cx+iw/2+3}" y1="30" x2="{cx+iw/2+3}" y2="290" stroke="#18223f" stroke-width="5"/>'
        s += f'<text x="{cx}" y="22" text-anchor="middle" font-family="Comic" font-size="26" fill="#d06a00">{lab}</text>'
        # height marker on the left of tube
        mx = cx - iw/2 - 34
        s += f'<line x1="{mx}" y1="{top}" x2="{mx}" y2="{lvl}" stroke="#d62c5b" stroke-width="3"/><line x1="{mx-8}" y1="{top}" x2="{mx+8}" y2="{top}" stroke="#d62c5b" stroke-width="3"/><line x1="{mx-8}" y1="{lvl}" x2="{mx+8}" y2="{lvl}" stroke="#d62c5b" stroke-width="3"/>'
        s += f'<text x="{mx-12}" y="{(top+lvl)/2+10}" text-anchor="end" font-family="Comic" font-size="28" fill="#d62c5b">{hl}</text>'
    s += '</svg>'
    return s

MS_CSS = """.mk{background:rgba(255,255,255,.95);border:3px solid #9db7d9;border-radius:24px;padding:16px 24px;margin-top:20px}
.w{font-family:Comic,AnekS;font-size:40px;line-height:1.4;color:#b3123f}.r{font-family:Comic,AnekS;font-size:40px;line-height:1.4;color:#137a3c;margin-top:8px}
.x{display:inline-block;width:52px;height:52px;border-radius:50%;background:#d62c5b;color:#fff;text-align:center;font:36px/52px Comic;margin-right:10px}
.v{display:inline-block;width:52px;height:52px;border-radius:50%;background:#1aa35a;color:#fff;text-align:center;font:36px/52px Comic;margin-right:10px}
.mh{font:32px Comic;color:#1f6fd1}"""
MARGIN = '<div style="position:absolute;left:44px;top:0;bottom:0;width:3px;background:#f08a9c;z-index:1"></div>'
THU_N = 3
THU = [
f"""{tag('PLUS ONE PHYSICS · MECHANICAL PROPERTIES OF FLUIDS',23)}{num(1,THU_N)}
<div class="mid"><h1 style="font-size:86px;margin-top:0">Students സ്ഥിരം ചെയ്യുന്ന <span class="a1">4 തെറ്റുകൾ</span></h1>
<div class="sub" style="font-size:46px;margin-top:30px">Viscosity · Hydraulic lift · Capillary rise · Soap bubble</div>
<div style="display:flex;justify-content:center;gap:60px;margin-top:70px;font:120px Comic"><span style="color:#d62c5b">✗</span><span style="color:#d06a00">→</span><span style="color:#1aa35a">✓</span></div></div>
<div class="sub" style="text-align:right;font-size:44px;color:#1f6fd1">ശരി അറിയാൻ swipe ചെയ്യൂ 👉</div>""",
f"""{tag('PLUS ONE PHYSICS · MECHANICAL PROPERTIES OF FLUIDS',23)}{num(2,THU_N)}<div class="mid">
<div class="mk" style="margin-top:0"><div class="mh">1 · Viscosity</div>
<div class="w"><span class="x">✗</span>Temperature കൂടുമ്പോൾ gas-ന്റെ viscosity കുറയും</div>
<div class="r"><span class="v">✓</span>Liquid: η കുറയും · <b>Gas: η കൂടും</b></div></div>
<div class="mk" style="margin-top:34px"><div class="mh">2 · Hydraulic lift</div>
<div class="w"><span class="x">✗</span>Hydraulic lift pressure കൂട്ടുന്നു</div>
<div class="r"><span class="v">✓</span>Pressure ഒന്നുതന്നെ (Pascal's law); <b>force</b> ആണ് കൂടുന്നത്</div>
<div style="font:46px Comic;color:#1f6fd1;text-align:center;margin-top:10px">F<sub>2</sub> = F<sub>1</sub> (A<sub>2</sub>/A<sub>1</sub>)</div></div></div>""",
f"""{tag('PLUS ONE PHYSICS · MECHANICAL PROPERTIES OF FLUIDS',23)}{num(3,THU_N)}<div class="mid">
<div class="mk" style="margin-top:0"><div class="mh">3 · Capillary rise</div>
<div class="w"><span class="x">✗</span>Tube-ന്റെ radius കുറഞ്ഞാൽ rise കുറയും</div>
<div class="r"><span class="v">✓</span>h = 2S cosθ/(ρga) → <b>h ∝ 1/a</b></div>
<div style="text-align:center;margin-top:6px">{capillary_svg(560)}</div></div>
<div class="mk"><div class="mh">4 · Soap bubble</div>
<div class="w"><span class="x">✗</span>Soap bubble-ൽ excess pressure = 2S/R</div>
<div class="r"><span class="v">✓</span>Soap bubble (2 surfaces): <b>4S/R</b> · Liquid drop: 2S/R</div></div></div>""",
]

# =============== FRI 25 · REAL LIFE · THERMAL PROPERTIES (teal blocks) ===============
DECOR_FRI = ('<div style="position:absolute;left:0;right:0;top:0;height:26px;background:#ff7a3d;z-index:0"></div>'
             '<div style="position:absolute;right:-150px;bottom:-200px;width:300px;height:300px;background:#ff7a3d;border-radius:40px;transform:rotate(20deg);z-index:0"></div>'
             '<div style="position:absolute;left:-150px;bottom:-170px;width:300px;height:300px;background:#ffd23f;border-radius:50%;opacity:.9;z-index:0"></div>')
def steam_vs_water_svg():
    s = '<svg width="820" height="330" viewBox="0 0 820 330">'
    # water drop left
    s += '<path d="M200 40 C200 40 110 160 110 215 C110 265 150 300 200 300 C250 300 290 265 290 215 C290 160 200 40 200 40 Z" fill="#7ff0e0" stroke="#fff" stroke-width="5"/>'
    s += '<text x="200" y="235" text-anchor="middle" font-family="Comic" font-size="44" fill="#0f3d4a">100 °C</text>'
    s += '<text x="200" y="325" text-anchor="middle" font-family="Comic" font-size="36" fill="#fff">water</text>'
    # steam cloud right
    s += '<g fill="#ffffff" stroke="#ffd23f" stroke-width="5">'
    s += '<path d="M520 240 C470 240 470 180 515 175 C515 120 590 110 605 150 C625 105 700 115 700 170 C750 170 755 240 705 240 Z"/></g>'
    s += '<text x="610" y="218" text-anchor="middle" font-family="Comic" font-size="44" fill="#0f3d4a">100 °C</text>'
    for i, x in enumerate((560, 610, 660)):
        s += f'<path d="M{x} 100 C{x-15} 80 {x+15} 60 {x} 40" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".85"/>'
    s += '<text x="610" y="325" text-anchor="middle" font-family="Comic" font-size="36" fill="#fff">steam</text>'
    s += '<text x="405" y="200" text-anchor="middle" font-family="Comic" font-size="70" fill="#ffd23f">vs</text>'
    s += '</svg>'
    return s

def bars_svg():
    w_j, s_j = 263.718, 2523.718
    H = 430; sc = H / s_j
    hw, hs = w_j * sc, s_j * sc
    base = 470
    s = '<svg width="760" height="520" viewBox="0 0 760 520">'
    s += f'<line x1="60" y1="{base}" x2="720" y2="{base}" stroke="#fff" stroke-width="4"/>'
    s += f'<rect x="150" y="{base-hw:.1f}" width="170" height="{hw:.1f}" fill="#7ff0e0" rx="10"/>'
    s += f'<text x="235" y="{base-hw-16:.1f}" text-anchor="middle" font-family="Comic" font-size="42" fill="#7ff0e0">264 J</text>'
    # steam bar split: latent (2260) + cooling (264)
    s += f'<rect x="420" y="{base-hs:.1f}" width="210" height="{hs:.1f}" fill="#ff7a3d" rx="10"/>'
    s += f'<rect x="420" y="{base-hw:.1f}" width="210" height="{hw:.1f}" fill="#7ff0e0" rx="10"/>'
    s += f'<text x="525" y="{base-hs-16:.1f}" text-anchor="middle" font-family="Comic" font-size="42" fill="#ff9f6e">2524 J</text>'
    s += f'<text x="525" y="{base-hs/2+10:.1f}" text-anchor="middle" font-family="Comic" font-size="30" fill="#0f3d4a">mL<tspan font-size="20" dy="6">v</tspan><tspan dy="-6"> = 2260 J</tspan></text>'
    s += f'<text x="235" y="{base+42}" text-anchor="middle" font-family="Comic" font-size="34" fill="#fff">water</text>'
    s += f'<text x="525" y="{base+42}" text-anchor="middle" font-family="Comic" font-size="34" fill="#fff">steam</text>'
    s += '</svg>'
    return s

FRI_N = 3
FRI = [
f"""{tag('PLUS ONE PHYSICS · THERMAL PROPERTIES OF MATTER',24)}{num(1,FRI_N)}
<h1 style="font-size:72px;margin-top:40px">100 °C വെള്ളമോ 100 °C <span class="a1">steam</span>-ഓ — ഏതാണ് കൂടുതൽ പൊള്ളിക്കുക? 🔥</h1>
<div style="align-self:center;margin-top:40px">{steam_vs_water_svg()}</div>
<div class="sub" style="margin-top:auto;text-align:right;font-size:46px;color:#ffd23f;margin-bottom:10px">ഉത്തരം അറിയാൻ swipe ചെയ്യൂ 👉</div>""",
f"""{tag('PLUS ONE PHYSICS · THERMAL PROPERTIES OF MATTER',24)}{num(2,FRI_N)}
<div class="mid"><h1 style="font-size:84px;margin-top:0">ഉത്തരം: <span class="a1">Steam!</span> ♨️</h1>
<h2 style="font-size:58px">കാരണം: <span class="a2">Latent heat of vaporisation</span></h2>
<div class="card" style="font-family:Comic,AnekS;font-size:44px;line-height:1.5">Steam തൊലിയിൽ തട്ടി <span class="a1">water ആയി മാറുമ്പോൾ</span> (condensation) വലിയൊരു അളവ് heat കൂടി പുറത്തുവിടുന്നു.</div>
<div class="eq" style="font-size:54px">L<sub>v</sub> = 22.6 × 10<sup>5</sup> J kg<sup>−1</sup></div>
<div class="sub" style="text-align:center;font-size:40px">അതായത് 1 g steam-ന് <span class="a1">2260 J</span> extra!</div></div>""",
f"""{tag('PLUS ONE PHYSICS · THERMAL PROPERTIES OF MATTER',24)}{num(3,FRI_N)}
<h2 style="font-size:56px;margin-top:24px">1 g, 100 °C → 37 °C (ശരീര താപനില) വരെ തരുന്ന heat</h2>
<div style="align-self:center;margin-top:10px">{bars_svg()}</div>
<div class="card" style="font:38px Comic;line-height:1.45;margin-top:8px">Water: mcΔT = 0.001 × 4186 × 63 ≈ <span class="a2">264 J</span><br>Steam: mL<sub>v</sub> + mcΔT = 2260 + 264 = <span class="a3">2524 J</span></div>
<div class="sub" style="text-align:center;font-size:44px;color:#ffd23f">ഏകദേശം 9.6 മടങ്ങ് കൂടുതൽ heat! ⚠️</div>""",
]

# =============== SAT 26 · SPACE FACT (deep) ===============
def blackhole_svg(w=560):
    s = f'<svg width="{w}" height="{w}" viewBox="0 0 560 560"><defs>'
    s += '<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="45%" stop-color="#000" stop-opacity="0"/><stop offset="58%" stop-color="#ff8c2a" stop-opacity=".95"/><stop offset="68%" stop-color="#ffcf6b" stop-opacity=".8"/><stop offset="85%" stop-color="#ff6f2a" stop-opacity=".25"/><stop offset="100%" stop-color="#000" stop-opacity="0"/></radialGradient>'
    s += '</defs><circle cx="280" cy="280" r="270" fill="url(#glow)"/><circle cx="280" cy="280" r="128" fill="#000"/>'
    s += '<text x="280" y="290" text-anchor="middle" font-family="Comic" font-size="34" fill="#d9d4ee">Sgr A*</text></svg>'
    return s

def scale_svg(w=560):
    R_merc = 5.79e10; R_s = 1.1815e10; R_sun = 6.96e8
    pr = 240; rs = pr * R_s / R_merc; rsun = max(3.5, pr * R_sun / R_merc)
    cx = cy = 270
    s = f'<svg width="{w}" height="{int(w*560/560)}" viewBox="0 0 560 560">'
    s += f'<circle cx="{cx}" cy="{cy}" r="{pr}" fill="none" stroke="#8fd3ff" stroke-width="3" stroke-dasharray="10 8"/>'
    s += f'<circle cx="{cx+pr}" cy="{cy}" r="9" fill="#b8b8c8"/>'
    s += f'<text x="{cx+pr-20}" y="{cy+9}" text-anchor="end" font-family="Comic" font-size="26" fill="#d9d4ee">Mercury</text>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{rs+6:.1f}" fill="none" stroke="#ffb347" stroke-width="5"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{rs:.1f}" fill="#000"/>'
    s += f'<text x="{cx}" y="{cy+rs+46:.1f}" text-anchor="middle" font-family="Comic" font-size="28" fill="#ffb347">event horizon ≈ 1.2 കോടി km</text>'
    s += f'<text x="{cx}" y="{cy-rs-40:.1f}" text-anchor="middle" font-family="Comic" font-size="26" fill="#8fd3ff">Mercury orbit ≈ 5.8 കോടി km</text>'
    s += '</svg>'
    return s

SAT_N = 2
SAT = [
f"""{tag('SPACE FACT · INTO THE SINGULARITY')}{num(1,SAT_N)}
<h1 style="font-size:70px;margin-top:28px">നമ്മുടെ <span class="a2">Milky Way</span>-യുടെ നടുവിൽ ഒരു <span class="a1">black hole</span>! 🕳️</h1>
<div style="align-self:center;margin-top:6px">{blackhole_svg(560)}</div>
<div class="card" style="font-family:Comic,AnekS;font-size:44px;line-height:1.45;text-align:center;margin-top:6px">Mass = Sun-ന്റെ <span class="a1">ഏകദേശം 40 ലക്ഷം</span> മടങ്ങ്!</div>
<div class="sub" style="text-align:center;font-size:30px;margin-top:10px">Illustration · swipe ചെയ്യൂ 👉</div>""",
f"""{tag('SPACE FACT · INTO THE SINGULARITY')}{num(2,SAT_N)}
<h2 style="font-size:54px;margin-top:22px">Sun-ന്റെ സ്ഥാനത്ത് <span class="a1">Sgr A*</span> വെച്ചാൽ? <span class="mu" style="font-size:34px">(to scale)</span></h2>
<div style="align-self:center;margin-top:4px">{scale_svg(540)}</div>
<div class="card" style="font-family:Comic,AnekS;font-size:38px;line-height:1.5;margin-top:4px">📍 ദൂരം: <span class="a2">26,000-ലധികം light years</span><br>📸 ആദ്യ image: Event Horizon Telescope, <span class="a1">12 May 2022</span><br>🍩 ഭൂമിയിൽ നിന്ന്: ചന്ദ്രനിലെ ഒരു doughnut-ന്റെ വലിപ്പം!</div>""",
]

# =============== SUN 27 · THIS-OR-THAT (purple tiles) ===============
SUN_CSS = """.t4{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:30px}
.tile{border-radius:30px;padding:22px 24px;color:#1b1030;min-height:300px;display:flex;flex-direction:column}
.tile b{font:66px Comic}.tile .n{font-family:Comic,AnekX;font-size:44px;line-height:1.2;margin-top:6px}.tile .c{font:32px Comic;margin-top:auto;opacity:.8}
.tile .e{font-size:56px;font-family:'Noto Color Emoji'}"""
SUN = f"""{tag('PLUS TWO PHYSICS · ALL CHAPTERS')}
<h1 style="font-size:66px;margin-top:24px">Plus Two Physics-ൽ നിങ്ങളെ ഏറ്റവും <span class="a1">പേടിപ്പിക്കുന്ന</span> part? 😰</h1>
<div class="t4">
<div class="tile" style="background:#ff7ab6"><div style="display:flex;justify-content:space-between"><b>A</b><span class="e">⚡</span></div><div class="n">Electrostatics &amp; Current</div><div class="c">Ch 1–3</div></div>
<div class="tile" style="background:#ffd23f"><div style="display:flex;justify-content:space-between"><b>B</b><span class="e">🧲</span></div><div class="n">Magnetism, EMI &amp; AC</div><div class="c">Ch 4–7</div></div>
<div class="tile" style="background:#7ff0e0"><div style="display:flex;justify-content:space-between"><b>C</b><span class="e">🔦</span></div><div class="n">EM Waves &amp; Optics</div><div class="c">Ch 8–10</div></div>
<div class="tile" style="background:#a8f07f"><div style="display:flex;justify-content:space-between"><b>D</b><span class="e">⚛️</span></div><div class="n">Modern Physics &amp; Electronics</div><div class="c">Ch 11–14</div></div>
</div>
<div class="sub" style="text-align:center;font-size:42px;margin-top:24px;color:#fff">Comment ചെയ്യൂ 👇 <span class="a1">A / B / C / D</span></div>"""

# =============== MON 28 · QUIZ · THERMAL PROPERTIES (notebook) ===============
def beaker_svg(w=420):
    s = f'<svg width="{w}" height="{int(w*300/420)}" viewBox="0 0 420 300">'
    s += '<path d="M90 40 L90 270 Q90 285 105 285 L285 285 Q300 285 300 270 L300 40" fill="none" stroke="#18223f" stroke-width="6"/>'
    s += '<rect x="96" y="120" width="198" height="159" fill="#8ec5f5"/>'
    s += '<line x1="96" y1="120" x2="294" y2="120" stroke="#1f6fd1" stroke-width="4"/>'
    for y in (160, 200, 240):
        s += f'<line x1="282" y1="{y}" x2="300" y2="{y}" stroke="#18223f" stroke-width="3"/>'
    # thermometer (no reading shown as a number)
    s += '<rect x="170" y="10" width="26" height="230" rx="13" fill="#ffffff" stroke="#18223f" stroke-width="4"/>'
    s += '<circle cx="183" cy="246" r="22" fill="#d62c5b" stroke="#18223f" stroke-width="4"/>'
    s += '<rect x="178" y="150" width="10" height="90" fill="#d62c5b"/>'
    s += '<text x="330" y="140" font-family="Comic" font-size="44" fill="#1f6fd1">?</text>'
    s += '</svg>'
    return s

Q_CSS = """.opts{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:24px}
.opt{background:#fff;border:4px solid #1f6fd1;border-radius:24px;padding:18px 24px;font:52px Comic;display:flex;align-items:center;gap:18px;color:#18223f}
.opt b{flex:none;width:66px;height:66px;border-radius:50%;background:#d62c5b;color:#fff;display:flex;align-items:center;justify-content:center;font:40px Comic}
.opt.ok{border-color:#1aa35a;background:#e3f7ea}.opt.ok b{background:#1aa35a}"""
MON = f"""{tag('PLUS ONE PHYSICS · THERMAL PROPERTIES OF MATTER',24)}
<div class="pill" style="background:#1f6fd1;color:#fff">PYQ · Plus One Improvement (Say) 2023</div>
<h1 style="font-size:70px;margin-top:22px"><span class="a2">Water</span>-ന് ഏറ്റവും കുറഞ്ഞ <span class="a1">volume</span> ഏത് temperature-ൽ? 💧</h1>
<div style="align-self:center;margin-top:10px">{beaker_svg(400)}</div>
<div class="opts"><div class="opt"><b>A</b>100 °C</div><div class="opt"><b>B</b>0 °C</div><div class="opt"><b>C</b>4 °C</div><div class="opt"><b>D</b>10 °C</div></div>
<div class="sub" style="text-align:center;font-size:38px;margin-top:20px;line-height:1.35">Comment ചെയ്യൂ 👇<br>ഉത്തരം നാളെ രാവിലെ <span class="a1">story</span>-യിൽ</div>"""

# =============== STORIES ===============
def preview_story(th, tg, postimg, line):
    return f"""{tg}
<h1 style="font-size:76px;margin-top:30px;text-align:center">ഇന്നലത്തെ post <span class="a1">miss</span> ചെയ്തോ? 👀</h1>
<img src="{postimg}" style="width:600px;height:750px;align-self:center;margin-top:26px;border-radius:24px;border:5px solid rgba(255,255,255,.7);box-shadow:0 10px 40px rgba(0,0,0,.5)">
<div class="sub" style="text-align:center;font-size:44px;margin-top:30px">{line}</div>"""

def water_vt_svg(w=820):
    # density of water: Thiesen-type empirical formula (g/cm3); volume of 1 g = 1/rho
    rho = lambda T: 1 - (T - 3.9863)**2 * (T + 288.9414) / (508929.2 * (T + 68.12963))
    Ts = [i * 0.1 for i in range(0, 101)]
    vs = [1 / rho(T) for T in Ts]
    vmin, vmax = min(vs), max(vs)
    X = lambda T: 110 + T * 66
    Y = lambda v: 400 - (v - vmin) / (vmax - vmin) * 300
    s = f'<svg width="{w}" height="{int(w*520/820)}" viewBox="0 0 820 520">'
    s += '<line x1="110" y1="420" x2="790" y2="420" stroke="#18223f" stroke-width="4"/><line x1="110" y1="420" x2="110" y2="40" stroke="#18223f" stroke-width="4"/>'
    s += '<polygon points="790,420 774,412 774,428" fill="#18223f"/><polygon points="110,40 102,56 118,56" fill="#18223f"/>'
    s += '<text x="128" y="44" font-family="Comic" font-size="30" fill="#18223f">Volume</text>'
    s += '<text x="450" y="505" text-anchor="middle" font-family="Comic" font-size="30" fill="#18223f">Temperature (°C)</text>'
    for T in (0, 2, 4, 6, 8, 10):
        s += f'<line x1="{X(T)}" y1="420" x2="{X(T)}" y2="430" stroke="#18223f" stroke-width="3"/><text x="{X(T)}" y="458" text-anchor="middle" font-family="Comic" font-size="28" fill="#18223f">{T}</text>'
    pts = " ".join(f"{X(T):.1f},{Y(v):.1f}" for T, v in zip(Ts, vs))
    s += f'<polyline points="{pts}" fill="none" stroke="#1f6fd1" stroke-width="6"/>'
    Tm = Ts[vs.index(vmin)]
    s += f'<line x1="{X(Tm):.1f}" y1="{Y(vmin):.1f}" x2="{X(Tm):.1f}" y2="420" stroke="#d62c5b" stroke-width="3" stroke-dasharray="8 6"/>'
    s += f'<circle cx="{X(Tm):.1f}" cy="{Y(vmin):.1f}" r="11" fill="#d62c5b"/>'
    s += f'<text x="{X(Tm):.1f}" y="{Y(vmin)-120:.1f}" text-anchor="middle" font-family="Comic" font-size="32" fill="#d62c5b">minimum volume</text>'
    s += f'<line x1="{X(Tm):.1f}" y1="{Y(vmin)-108:.1f}" x2="{X(Tm):.1f}" y2="{Y(vmin)-22:.1f}" stroke="#d62c5b" stroke-width="3"/><polygon points="{X(Tm):.1f},{Y(vmin)-14:.1f} {X(Tm)-8:.1f},{Y(vmin)-30:.1f} {X(Tm)+8:.1f},{Y(vmin)-30:.1f}" fill="#d62c5b"/>'
    s += '</svg>'
    return s, Tm

def jobs():
    J = []
    d = lambda day: os.path.join(ROOT, day)
    J.append((d("2026-12-22"), "post1", "chalk", TUE, 1350, FC_CSS, ""))
    for i, b in enumerate(WED, 1): J.append((d("2026-12-23"), f"post{i}", "space", b, 1350, "", ""))
    for i, b in enumerate(THU, 1): J.append((d("2026-12-24"), f"post{i}", "note", b, 1350, MS_CSS, MARGIN))
    for i, b in enumerate(FRI, 1): J.append((d("2026-12-25"), f"post{i}", "teal", b, 1350, "", DECOR_FRI))
    for i, b in enumerate(SAT, 1): J.append((d("2026-12-26"), f"post{i}", "deep", b, 1350, "", ""))
    J.append((d("2026-12-27"), "post1", "purple", SUN, 1350, SUN_CSS, ""))
    J.append((d("2026-12-28"), "post1", "note", MON, 1350, Q_CSS, MARGIN))
    # ---- Story B ----
    J.append((d("2026-12-22"), "storyB", "chalk", preview_story("chalk", tag('PLUS TWO PHYSICS · WAVE OPTICS'), "out/post1.png",
              'Wave Optics-ലെ എല്ലാ <span class="a1">formulas</span> — profile-ൽ ഉണ്ട്, Save ചെയ്യൂ 📌'), 1920, "", ""))
    J.append((d("2026-12-23"), "storyB", "space", f"""{tag('PLUS ONE PHYSICS · THERMODYNAMICS')}
<h1 style="font-size:70px;margin-top:30px">ഇന്നലത്തെ PYQ — <span class="a1">recap</span> ✅</h1>
<div style="align-self:center;margin-top:10px">{pv_svg(620)}</div>
<div class="card" style="font:44px Comic;line-height:1.55">dW = P dV<br>P = μRT / V<br>W = μRT ∫<sub>V1</sub><sup>V2</sup> dV / V</div>
<div class="eq" style="font-size:60px">W = μRT <span class="ln">ln</span>(V<sub>2</sub>/V<sub>1</sub>)</div>
<div class="sub" style="text-align:center;font-size:36px">Improvement (Say) 2020 · Say 2021 · Model 2025</div>""", 1920, "", ""))
    J.append((d("2026-12-24"), "storyB", "note", f"""{tag('PLUS ONE PHYSICS · MECHANICAL PROPERTIES OF FLUIDS',23)}
<h1 style="font-size:72px;margin-top:30px">ഇന്നലത്തെ 4 തെറ്റുകൾ — <span class="a1">ശരി</span> ഇതാണ് ✅</h1>
<div class="mk" style="margin-top:30px"><div class="r" style="margin:0"><span class="v">✓</span>Temperature കൂടുമ്പോൾ: liquid η കുറയും, <b>gas η കൂടും</b></div></div>
<div class="mk"><div class="r" style="margin:0"><span class="v">✓</span>Hydraulic lift: pressure ഒന്നുതന്നെ, <b>force</b> കൂടും</div></div>
<div class="mk"><div class="r" style="margin:0"><span class="v">✓</span>Capillary rise: <b>h ∝ 1/a</b> (radius കുറഞ്ഞാൽ കൂടുതൽ ഉയരും)</div></div>
<div class="mk"><div class="r" style="margin:0"><span class="v">✓</span>Soap bubble <b>4S/R</b> · Liquid drop 2S/R</div></div>
<div class="sub" style="text-align:center;font-size:42px;margin-top:30px;color:#1f6fd1">Screenshot എടുത്തു വെച്ചോ 📸</div>""", 1920, MS_CSS, MARGIN))
    J.append((d("2026-12-25"), "storyB", "teal", preview_story("teal", tag('PLUS ONE PHYSICS · THERMAL PROPERTIES OF MATTER',24), "out/post1.png",
              'Steam-ഓ water-ഓ? ഉത്തരം + calculation <span class="a1">post-ൽ</span> 🔥'), 1920, "", DECOR_FRI))
    J.append((d("2026-12-26"), "storyB", "deep", preview_story("deep", tag('SPACE FACT · INTO THE SINGULARITY'), "out/post1.png",
              'Milky Way-യുടെ നടുവിലെ <span class="a1">black hole</span> — full post profile-ൽ 🕳️'), 1920, "", ""))
    J.append((d("2026-12-27"), "storyB", "purple", f"""{tag('PLUS TWO PHYSICS · ALL CHAPTERS')}
<h1 style="font-size:64px;margin-top:26px">ഏത് part പേടിയായാലും — <span class="a1">ആദ്യം ഇത് പഠിക്കൂ</span> 📚</h1>
<div class="tile" style="background:#ff7ab6;min-height:0;margin-top:26px"><div class="n" style="font-size:40px">A · Gauss's law + applications, capacitor combinations, Kirchhoff's rules</div></div>
<div class="tile" style="background:#ffd23f;min-height:0;margin-top:20px"><div class="n" style="font-size:40px">B · Biot–Savart, Ampère's law, galvanometer → ammeter/voltmeter, transformer</div></div>
<div class="tile" style="background:#7ff0e0;min-height:0;margin-top:20px"><div class="n" style="font-size:40px">C · Lens maker's formula, prism, YDSE β = λD/d</div></div>
<div class="tile" style="background:#a8f07f;min-height:0;margin-top:20px"><div class="n" style="font-size:40px">D · Photoelectric equation, Bohr's postulates, binding energy, rectifiers</div></div>
<div class="sub" style="text-align:center;font-size:38px;margin-top:22px;color:#fff">Exam-ൽ സ്ഥിരം വരുന്ന topics 🎯</div>""", 1920, SUN_CSS, ""))
    vt, Tm = water_vt_svg(740)
    J.append((d("2026-12-28"), "storyB", "note", f"""{tag('PLUS ONE PHYSICS · THERMAL PROPERTIES OF MATTER',24)}
<h1 style="font-size:70px;margin-top:28px">ഇന്നലത്തെ quiz-ന്റെ <span class="a1">ഉത്തരം</span> ✅</h1>
<div class="opt ok" style="align-self:center;margin-top:24px;font-size:64px;padding:20px 46px"><b style="width:80px;height:80px;font-size:48px">C</b>4 °C</div>
<div style="align-self:center;margin-top:24px">{vt}</div>
<div class="card" style="font-family:Comic,AnekS;font-size:42px;line-height:1.5;border-color:#9db7d9;background:#fff">4 °C-ൽ water-ന് <span class="a1">volume ഏറ്റവും കുറവ്</span>, density ഏറ്റവും കൂടുതൽ — <span class="a2">anomalous expansion</span>. അതുകൊണ്ട് തടാകങ്ങൾ മുകളിൽ നിന്ന് ഉറയുന്നു.</div>
<div class="sub" style="text-align:center;font-size:34px">PYQ · Plus One Improvement (Say) 2023</div>""", 1920, Q_CSS, MARGIN))
    return J, Tm

async def main():
    J, Tm = jobs()
    print("water V min at T =", Tm)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        for D, name, th, body, h, extra, decor in J:
            os.makedirs(f"{D}/out", exist_ok=True)
            pg = await b.new_page(viewport={"width": 1080, "height": h})
            open(f"{D}/{name}.html", "w").write(page(th, body, h, extra, decor))
            await pg.goto(f"file://{D}/{name}.html"); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f"{D}/out/{name}.png"); await pg.close()
        await b.close()
    from PIL import Image
    for D, name, *_ in J:
        Image.open(f"{D}/out/{name}.png").convert("RGB").save(f"{D}/{name}.jpg", quality=92)
    print("done")
asyncio.run(main())
