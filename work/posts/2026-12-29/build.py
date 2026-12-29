"""Weekly image posts 29 Dec 2026 - 4 Jan 2027 (JMK Space). Builds every day's feed slides + Story B.
Run: python3 build.py (fonts + icons copied into each day folder)."""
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
 "sunny": dict(bg="linear-gradient(160deg,#fff1c9 0%,#ffd27a 100%)", frame="", fg="#2a1a05", acc="#c2185b", acc2="#1565c0",
               acc3="#d84315", muted="#4a3a20", card="rgba(255,255,255,.78)", bd="#2a1a05", ig="#c13584", yt="#d92b2b", tag="#c2185b", dark="#2a1a05"),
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
.brand span{{display:flex;align-items:center;border:3px solid;border-radius:30px;padding:8px 24px;font:32px Comic;background:{'rgba(255,255,255,.85)' if th in ('note','sunny') else 'transparent'}}}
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

DAYS = ["2026-12-29", "2026-12-30", "2026-12-31", "2027-01-01", "2027-01-02", "2027-01-03", "2027-01-04"]
def arrowhead(x1, y1, x2, y2, col, L=20):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - L*math.cos(a-0.45), y2 - L*math.sin(a-0.45)); p2 = (x2 - L*math.cos(a+0.45), y2 - L*math.sin(a+0.45))
    return f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>'
def arr(x1, y1, x2, y2, col, w=5, L=20):
    a = math.atan2(y2 - y1, x2 - x1)
    xe, ye = x2 - 0.8*L*math.cos(a), y2 - 0.8*L*math.sin(a)
    return f'<line x1="{x1}" y1="{y1}" x2="{xe:.1f}" y2="{ye:.1f}" stroke="{col}" stroke-width="{w}"/>' + arrowhead(x1, y1, x2, y2, col, L)
def txt(x, y, s, col, size=30, anchor="middle", fam="Comic"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" fill="{col}">{s}</text>'
def sb(base, s, col=None):  # SVG subscript
    return f'{base}<tspan font-size="0.65em" dy="7">{s}</tspan><tspan dy="-7"> </tspan>'

# =============== TUE 29 DEC · FORMULA CARD · THERMODYNAMICS (chalk, 2 slides) ===============
def engine_svg(w=440):
    c, y, b, o = "#f4f6ef", "#ffe27a", "#9fe3ff", "#ffb27a"
    s = f'<svg width="{w}" height="{int(w*470/440)}" viewBox="0 0 440 470">'
    s += f'<rect x="70" y="10" width="300" height="84" rx="18" fill="#7a2f2a" stroke="{o}" stroke-width="4"/>' + txt(220, 50, "Hot reservoir", c, 30) + txt(220, 84, f'T<tspan font-size="20" dy="6">1</tspan>', o, 32)
    s += arr(220, 96, 220, 178, o, 6, 24) + txt(250, 150, f'Q<tspan font-size="20" dy="6">1</tspan>', o, 34, "start")
    s += f'<circle cx="220" cy="232" r="52" fill="#21473a" stroke="{c}" stroke-width="4"/>' + txt(220, 242, "Engine", c, 28)
    s += arr(274, 232, 420, 232, y, 6, 24) + txt(350, 218, "W", y, 36)
    s += arr(220, 286, 220, 370, b, 6, 24) + txt(250, 340, f'Q<tspan font-size="20" dy="6">2</tspan>', b, 34, "start")
    s += f'<rect x="70" y="374" width="300" height="84" rx="18" fill="#1f3f5a" stroke="{b}" stroke-width="4"/>' + txt(220, 412, "Cold reservoir", c, 30) + txt(220, 446, f'T<tspan font-size="20" dy="6">2</tspan>', b, 32)
    s += '</svg>'
    return s

TUE_CSS = """.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:20px}
.fc{border:3px dashed rgba(255,255,255,.45);border-radius:20px;padding:12px 18px;display:flex;flex-direction:column;justify-content:center}
.fc .l{font-size:26px;color:#9fe3ff;font-family:Comic,AnekS}.fc .f{font:38px Comic;color:#ffe27a;margin-top:4px;line-height:1.25}
.fc .m{font-size:25px;color:#cfe0d4;font-family:Comic,AnekS;margin-top:2px}.fc.w{grid-column:1 / span 2}"""
TAG_TD = tag('PLUS ONE PHYSICS · THERMODYNAMICS')
TUE = [
f"""{TAG_TD}{num(1,2)}
<h2 style="font-size:58px;margin-top:18px">Thermodynamics — എല്ലാ <span class="a1">formulas</span> 📌 <span class="mu" style="font-size:36px">(1/2)</span></h2>
<div class="grid">
<div class="fc w"><div class="l">First law of thermodynamics</div><div class="f" style="font-size:46px">ΔQ = ΔU + ΔW &nbsp;<span style="font-size:34px;color:#cfe0d4">· ΔW = PΔV</span></div><div class="m">ΔW = system ചെയ്യുന്ന work</div></div>
<div class="fc"><div class="l">Isothermal (T constant)</div><div class="f">PV = constant<br>ΔU = 0</div><div class="f" style="font-size:33px">W = μRT <span class="ln">ln</span>(V<sub>2</sub>/V<sub>1</sub>)</div></div>
<div class="fc"><div class="l">Adiabatic (ΔQ = 0)</div><div class="f">PV<sup>γ</sup> = constant</div><div class="f" style="font-size:33px">W = μR(T<sub>1</sub> − T<sub>2</sub>)/(γ − 1)</div></div>
<div class="fc"><div class="l">Isochoric (V constant)</div><div class="f">W = 0<br>ΔQ = ΔU</div></div>
<div class="fc"><div class="l">Isobaric (P constant)</div><div class="f" style="font-size:34px">W = P(V<sub>2</sub> − V<sub>1</sub>)<br>= μR(T<sub>2</sub> − T<sub>1</sub>)</div></div>
<div class="fc"><div class="l">Cyclic process</div><div class="f">ΔU = 0<br>Q = W</div></div>
<div class="fc"><div class="l">Mayer's relation</div><div class="f">C<sub>p</sub> − C<sub>v</sub> = R<br>γ = C<sub>p</sub>/C<sub>v</sub></div></div>
</div>
<div class="sub" style="text-align:right;margin-top:auto;font-size:40px;color:#ffe27a">Heat engine formulas 👉</div>""",
f"""{TAG_TD}{num(2,2)}
<h2 style="font-size:58px;margin-top:18px">Heat engine · Refrigerator · <span class="a1">Carnot</span> 📌 <span class="mu" style="font-size:36px">(2/2)</span></h2>
<div style="display:flex;gap:22px;margin-top:20px;align-items:center">
<div style="flex:none"><img src="../3d/engine.png" style="width:430px;display:block;"></div>
<div style="display:flex;flex-direction:column;gap:14px;flex:1">
<div class="fc"><div class="l">Heat engine</div><div class="f" style="font-size:34px">W = Q<sub>1</sub> − Q<sub>2</sub><br>η = W/Q<sub>1</sub> = 1 − Q<sub>2</sub>/Q<sub>1</sub></div></div>
<div class="fc"><div class="l">Refrigerator · COP</div><div class="f">α = Q<sub>2</sub>/W</div></div>
<div class="fc"><div class="l">Carnot engine</div><div class="f">η = 1 − T<sub>2</sub>/T<sub>1</sub></div><div class="m">T kelvin-ൽ മാത്രം!</div></div>
</div></div>
<div class="card" style="font-family:Comic,AnekS;font-size:34px;line-height:1.45;margin-top:18px"><span class="a1">Kelvin–Planck:</span> ഒരു engine-ഉം heat മുഴുവൻ work ആക്കില്ല (η &lt; 100%)<br><span class="a2">Clausius:</span> heat തനിയെ തണുത്തതിൽ നിന്ന് ചൂടുള്ളതിലേക്ക് പോകില്ല</div>
<div class="sub" style="text-align:center;margin-top:14px;font-size:40px;color:#ffe27a">Save ചെയ്തു വെച്ചോ 📌</div>""",
]

# =============== WED 30 DEC · PYQ CAROUSEL · BERNOULLI (teal, 5 slides) ===============
DECOR_TEAL = ('<div style="position:absolute;left:0;right:0;top:0;height:26px;background:#ff7a3d;z-index:0"></div>'
              '<div style="position:absolute;right:-160px;bottom:-210px;width:320px;height:320px;background:#ffd23f;border-radius:50%;opacity:.9;z-index:0"></div>')
def pipe_svg(w=900):
    W_, f, o, y, c = "#ffffff", "#7ff0e0", "#ff7a3d", "#ffd23f", "#d7f1ee"
    s = f'<svg width="{w}" height="{int(w*470/990)}" viewBox="-50 0 990 470">'
    # pipe walls: wide low section (x 40-300, y 260-400) -> narrow high section (x 600-900, y 115-185)
    s += '<path d="M40 260 L300 260 L600 115 L900 115 L900 185 L600 185 L300 400 L40 400 Z" fill="rgba(127,240,224,.22)"/>'
    s += f'<path d="M40 260 L300 260 L600 115 L900 115" fill="none" stroke="{W_}" stroke-width="6"/><path d="M40 400 L300 400 L600 185 L900 185" fill="none" stroke="{W_}" stroke-width="6"/>'
    # reference line
    s += f'<line x1="10" y1="440" x2="930" y2="440" stroke="{c}" stroke-width="3" stroke-dasharray="10 8"/>'
    # sections B and D
    s += f'<line x1="150" y1="260" x2="150" y2="400" stroke="{y}" stroke-width="4" stroke-dasharray="8 6"/><line x1="740" y1="115" x2="740" y2="185" stroke="{y}" stroke-width="4" stroke-dasharray="8 6"/>'
    s += txt(150, 245, f'A<tspan font-size="20" dy="6">1</tspan>', y, 32) + txt(740, 100, f'A<tspan font-size="20" dy="6">2</tspan>', y, 32)
    # pressure forces: P1A1 pushes right at B, P2A2 pushes left at D
    s += arr(56, 300, 146, 300, o, 6, 22) + txt(96, 288, f'P<tspan font-size="18" dy="6">1</tspan><tspan dy="-6">A</tspan><tspan font-size="18" dy="6">1</tspan>', o, 28)
    s += arr(860, 136, 746, 136, o, 6, 22)
    s += txt(820, 60, f'P<tspan font-size="18" dy="6">2</tspan><tspan dy="-6">A</tspan><tspan font-size="18" dy="6">2</tspan>', o, 28)
    s += f'<line x1="820" y1="68" x2="815" y2="128" stroke="{o}" stroke-width="2"/>'
    # velocities: v2 = 2 v1 (narrow part faster)
    s += arr(160, 360, 230, 360, f, 6, 22) + txt(196, 390, f'v<tspan font-size="20" dy="6">1</tspan>', f, 32)
    s += arr(752, 168, 892, 168, f, 6, 22) + txt(855, 218, f'v<tspan font-size="20" dy="6">2</tspan>', f, 32)
    # heights to centre of each section
    s += f'<line x1="24" y1="330" x2="24" y2="440" stroke="{c}" stroke-width="3"/>' + arrowhead(24, 380, 24, 330, c, 16) + txt(12, 398, f'h<tspan font-size="18" dy="6">1</tspan>', c, 28, "end")
    s += f'<line x1="740" y1="150" x2="740" y2="440" stroke="{c}" stroke-width="2" stroke-dasharray="3 6"/>'
    s += f'<line x1="700" y1="150" x2="700" y2="440" stroke="{c}" stroke-width="3"/>' + arrowhead(700, 200, 700, 150, c, 16) + txt(690, 330, f'h<tspan font-size="18" dy="6">2</tspan>', c, 28, "end")
    s += txt(470, 240, "flow →", W_, 30)
    s += txt(150, 432, "B", y, 30) + txt(745, 218, "D", y, 30)
    s += '</svg>'
    return s

TAG_FL = tag('PLUS ONE PHYSICS · MECHANICAL PROPERTIES OF FLUIDS', 23)
STEP = 'class="card" style="font-family:Comic,AnekS;font-size:40px;line-height:1.45;margin-top:18px'
WED = [
f"""{TAG_FL}{num(1,5)}
<div class="mid"><h1 style="font-size:84px;margin-top:0">ഈ ചോദ്യം exam-ൽ <span class="a1">9 തവണ</span> വന്നു! 🔥</h1>
<div class="card" style="margin-top:30px;display:grid;grid-template-columns:1fr 1fr;gap:6px 20px;font:34px Comic;line-height:1.45;color:#7ff0e0">
<div>• March 2019</div><div>• March 2021</div><div>• Model 2021</div><div>• Model 2022</div><div>• Model 2023</div><div>• Model 2024</div>
<div>• Improvement (Say) 2015</div><div>• Improvement (Say) 2021</div><div style="grid-column:1 / span 2">• Improvement (Say) 2022 &nbsp;<span class="mu" style="font-size:28px">(എല്ലാം Plus One)</span></div></div>
<h2 style="margin-top:40px;font-size:66px">State and prove <span class="a1">Bernoulli's principle</span></h2></div>
<div class="sub" style="text-align:right;font-size:44px;color:#ffd23f">Swipe ചെയ്യൂ 👉</div>""",
f"""{TAG_FL}{num(2,5)}
<div class="pill">PYQ · Plus One Model Exam 2024</div>
<div class="card" style="font:42px Comic;line-height:1.4;margin-top:18px"><span class="a1">Statement:</span> As we move along a streamline, the sum of the pressure (P), the kinetic energy per unit volume (ρv²/2) and the potential energy per unit volume (ρgh) remains a constant.</div>
<div style="align-self:center;margin-top:14px"><img src="../3d/pipe.png" style="width:940px;display:block;"></div>
<div class="sub" style="text-align:center;margin-top:0;font-size:34px">Incompressible, non-viscous fluid · streamline flow</div>""",
f"""{TAG_FL}{num(3,5)}
<div class="mid"><h2 style="margin-top:0">Proof — <span class="a1">steps</span> ✍️ <span class="mu" style="font-size:36px">(1/2)</span></h2>
<div {STEP}"><span class="a2">1.</span> Δt സമയത്ത് B-യിലെ fluid v<sub>1</sub>Δt-ഉം D-യിലേത് v<sub>2</sub>Δt-ഉം നീങ്ങുന്നു.<br>Equation of continuity: <span class="a1">A<sub>1</sub>v<sub>1</sub>Δt = A<sub>2</sub>v<sub>2</sub>Δt = ΔV</span></div>
<div {STEP}"><span class="a2">2.</span> B-യിൽ fluid-ന് മേൽ ചെയ്ത work:<br><span class="a1">W<sub>1</sub> = P<sub>1</sub>A<sub>1</sub>(v<sub>1</sub>Δt) = P<sub>1</sub>ΔV</span></div>
<div {STEP}"><span class="a2">3.</span> D-യിൽ fluid ചെയ്ത work (pressure-ന് എതിരെ):<br><span class="a1">W<sub>2</sub> = P<sub>2</sub>ΔV</span></div>
<div {STEP};border-color:#ffd23f"><span class="a2">4.</span> Pressure ചെയ്ത net work:<br><span class="a1" style="font-size:48px">W = (P<sub>1</sub> − P<sub>2</sub>)ΔV</span></div></div>""",
f"""{TAG_FL}{num(4,5)}
<div class="mid"><h2 style="margin-top:0">Proof — <span class="a1">steps</span> ✍️ <span class="mu" style="font-size:36px">(2/2)</span></h2>
<div {STEP}"><span class="a2">5.</span> Mass Δm = ρΔV:<br>ΔK = ½ρΔV(v<sub>2</sub>² − v<sub>1</sub>²)<br>ΔU = ρgΔV(h<sub>2</sub> − h<sub>1</sub>)</div>
<div {STEP}"><span class="a2">6.</span> Work–energy theorem: W = ΔK + ΔU<br><span style="font-size:36px">(P<sub>1</sub> − P<sub>2</sub>)ΔV = ½ρΔV(v<sub>2</sub>² − v<sub>1</sub>²) + ρgΔV(h<sub>2</sub> − h<sub>1</sub>)</span></div>
<div {STEP}"><span class="a2">7.</span> ΔV കൊണ്ട് ഹരിച്ച് terms മാറ്റിയാൽ:</div>
<div class="eq" style="font-size:44px;line-height:1.5">P<sub>1</sub> + ½ρv<sub>1</sub>² + ρgh<sub>1</sub> = P<sub>2</sub> + ½ρv<sub>2</sub>² + ρgh<sub>2</sub><br><span style="font-size:50px">P + ½ρv² + ρgh = constant ✅</span></div></div>""",
f"""{TAG_FL}{num(5,5)}
<div class="mid"><h1 style="margin-top:0;text-align:center;font-size:78px">March exam-ന് മുമ്പ് ഈ proof ഒരു തവണ <span class="a1">എഴുതി നോക്കൂ</span> ✍️</h1>
<div style="display:flex;justify-content:center;gap:26px;margin-top:80px;font:52px Comic">
<div class="card" style="margin:0">Save 📌</div><div class="card" style="margin:0">Share 📤</div><div class="card" style="margin:0">Follow 🔔</div></div>
<div class="sub" style="text-align:center;margin-top:60px;font-size:46px">Friends-ന് share ചെയ്യൂ — <span class="a1">@jmk.space</span></div></div>""",
]

# =============== THU 31 DEC · MISTAKES · THERMAL PROPERTIES (notebook, 3 slides) ===============
MS_CSS = """.mk{background:rgba(255,255,255,.95);border:3px solid #9db7d9;border-radius:24px;padding:14px 24px;margin-top:18px}
.w{font-family:Comic,AnekS;font-size:38px;line-height:1.38;color:#b3123f}.r{font-family:Comic,AnekS;font-size:38px;line-height:1.38;color:#137a3c;margin-top:8px}
.x{display:inline-block;width:50px;height:50px;border-radius:50%;background:#d62c5b;color:#fff;text-align:center;font:34px/50px Comic;margin-right:10px}
.v{display:inline-block;width:50px;height:50px;border-radius:50%;background:#1aa35a;color:#fff;text-align:center;font:34px/50px Comic;margin-right:10px}
.mh{font:32px Comic;color:#1f6fd1}"""
MARGIN = '<div style="position:absolute;left:44px;top:0;bottom:0;width:3px;background:#f08a9c;z-index:1"></div>'
def planck_svg(w=820):
    h, c, k = 6.626e-34, 2.998e8, 1.381e-23
    B = lambda lam, T: 2*h*c*c/lam**5/(math.exp(h*c/(lam*k*T)) - 1)
    lams = [100e-9 + i*5e-9 for i in range(281)]  # 100-1500 nm
    T1, T2 = 6000, 4000
    top = max(B(l, T1) for l in lams)
    X = lambda l: 90 + (l*1e9 - 100) * (700/1400)
    Y = lambda v: 330 - v/top*290
    s = f'<svg width="{w}" height="{int(w*410/820)}" viewBox="0 0 820 410"><defs><linearGradient id="vis" x1="0" x2="1">'
    for off, col in ((0, "#8b00ff"), (.2, "#0050ff"), (.4, "#00b050"), (.6, "#ffe000"), (.8, "#ff8000"), (1, "#ff0000")):
        s += f'<stop offset="{off}" stop-color="{col}"/>'
    s += '</linearGradient></defs>'
    s += f'<rect x="{X(400e-9):.1f}" y="44" width="{X(700e-9)-X(400e-9):.1f}" height="286" fill="url(#vis)" opacity=".22"/>'
    s += '<line x1="90" y1="330" x2="800" y2="330" stroke="#18223f" stroke-width="4"/><line x1="90" y1="330" x2="90" y2="30" stroke="#18223f" stroke-width="4"/>'
    s += arrowhead(90, 330, 806, 330, "#18223f", 16) + arrowhead(90, 330, 90, 24, "#18223f", 16)
    s += txt(100, 24, "Intensity", "#18223f", 28, "start") + txt(760, 395, "λ (nm)", "#18223f", 28)
    for nm in (500, 1000, 1500):
        s += f'<line x1="{X(nm*1e-9):.1f}" y1="330" x2="{X(nm*1e-9):.1f}" y2="340" stroke="#18223f" stroke-width="3"/>' + txt(f"{X(nm*1e-9):.1f}", 368, nm, "#18223f", 26)
    pk = {}
    for T, col in ((T1, "#1f6fd1"), (T2, "#d62c5b")):
        pts = " ".join(f"{X(l):.1f},{Y(B(l, T)):.1f}" for l in lams)
        s += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="5"/>'
        lm = 2.898e-3 / T; pk[T] = lm
        s += f'<line x1="{X(lm):.1f}" y1="{Y(B(lm, T)):.1f}" x2="{X(lm):.1f}" y2="330" stroke="{col}" stroke-width="3" stroke-dasharray="7 6"/>'
    s += txt(100, 104, "6000 K", "#1f6fd1", 30, "start")
    s += txt(f"{X(pk[T2])+30:.1f}", f"{Y(B(pk[T2], T2))-12:.1f}", "4000 K", "#d62c5b", 30, "start")
    s += txt(f"{X(550e-9):.1f}", 34, "visible", "#3b4566", 24)
    s += '</svg>'
    return s, pk

TAG_TH = tag('PLUS ONE PHYSICS · THERMAL PROPERTIES OF MATTER', 24)
THU = [
f"""{TAG_TH}{num(1,3)}
<div class="mid"><h1 style="font-size:84px;margin-top:0">Thermal Properties-ൽ students സ്ഥിരം ചെയ്യുന്ന <span class="a1">4 തെറ്റുകൾ</span></h1>
<div class="sub" style="font-size:44px;margin-top:30px">Conduction · Wien's law · Stefan's law · Thermal expansion</div>
<div style="align-self:center;margin-top:34px;border-radius:30px;overflow:hidden;background:#0b1030;box-shadow:0 10px 30px rgba(0,0,0,.25)"><img src="../3d/stars.png" style="width:900px;display:block;"></div>
<div class="sub" style="text-align:center;font-size:36px;margin-top:10px;color:#3b4566">ഏത് നക്ഷത്രത്തിനാണ് കൂടുതൽ ചൂട്? 🤔</div></div>
<div class="sub" style="text-align:right;font-size:44px;color:#1f6fd1">ശരി അറിയാൻ swipe ചെയ്യൂ 👉</div>""",
None,  # slide 2 filled in jobs() (needs planck svg)
f"""{TAG_TH}{num(3,3)}<div class="mid">
<div class="mk" style="margin-top:0"><div class="mh">3 · Stefan–Boltzmann law (H = σAT⁴)</div>
<div class="w"><span class="x">✗</span>27 °C → 327 °C: temperature 12 മടങ്ങ്, അതിനാൽ H = 12⁴ മടങ്ങ്</div>
<div class="r"><span class="v">✓</span>T എപ്പോഴും <b>kelvin</b>-ൽ: 300 K → 600 K<br>H = 2⁴ = <b>16 മടങ്ങ്</b></div></div>
<div class="mk" style="margin-top:30px"><div class="mh">4 · Thermal expansion</div>
<div class="w"><span class="x">✗</span>Volume expansion coefficient = α<sub>l</sub> തന്നെ</div>
<div class="r"><span class="v">✓</span><b>α<sub>a</sub> = 2α<sub>l</sub> · α<sub>v</sub> = 3α<sub>l</sub></b></div>
<div style="font:40px Comic;color:#1f6fd1;text-align:center;margin-top:10px">Δl = α<sub>l</sub> l ΔT · ΔV = α<sub>v</sub> V ΔT</div></div>
<div class="sub" style="text-align:center;font-size:40px;margin-top:30px;color:#d62c5b">Save ചെയ്യൂ 📌 Friends-ന് share ചെയ്യൂ 📤</div></div>""",
]
def thu_slide2():
    sv, pk = planck_svg(800)
    return f"""{TAG_TH}{num(2,3)}<div class="mid">
<div class="mk" style="margin-top:0"><div class="mh">1 · Conduction</div>
<div class="w"><span class="x">✗</span>Metal spoon-ന് wooden spoon-നെക്കാൾ temperature കുറവാണ്</div>
<div class="r"><span class="v">✓</span>രണ്ടിനും ഒരേ room temperature. Metal-ന്റെ <b>thermal conductivity (K)</b> കൂടുതൽ → കൈയിലെ heat വേഗം എടുക്കുന്നു → തണുപ്പ് തോന്നുന്നു</div></div>
<div class="mk" style="margin-top:26px"><div class="mh">2 · Wien's displacement law</div>
<div class="w"><span class="x">✗</span>ചുവന്ന നക്ഷത്രമാണ് ഏറ്റവും ചൂട്</div>
<div class="r"><span class="v">✓</span><b>λ<sub>m</sub>T = 2.9 × 10<sup>−3</sup> m K</b>: T കൂടുമ്പോൾ λ<sub>m</sub> കുറയും → <b>നീല നക്ഷത്രം കൂടുതൽ ചൂട്</b></div>
<div style="text-align:center;margin-top:4px">{sv}</div></div></div>""", pk

# =============== FRI 1 JAN · REAL LIFE · KINETIC THEORY (purple, 3 slides) ===============
def tyre_svg(w=520):
    s = f'<svg width="{w}" height="{int(w*420/520)}" viewBox="0 0 520 420">'
    s += '<circle cx="230" cy="220" r="180" fill="#1b1b22" stroke="#ffd23f" stroke-width="5"/>'
    for i in range(24):
        a = i * math.pi / 12
        x1, y1 = 230 + 165*math.cos(a), 220 + 165*math.sin(a); x2, y2 = 230 + 180*math.cos(a), 220 + 180*math.sin(a)
        s += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#555" stroke-width="10"/>'
    s += '<circle cx="230" cy="220" r="100" fill="#c9c9d6" stroke="#8a8aa0" stroke-width="6"/><circle cx="230" cy="220" r="26" fill="#6a6a80"/>'
    for i in range(5):
        a = i * 2*math.pi/5 - math.pi/2
        s += f'<circle cx="{230+60*math.cos(a):.1f}" cy="{220+60*math.sin(a):.1f}" r="9" fill="#6a6a80"/>'
    # thermometer
    s += '<rect x="440" y="60" width="30" height="240" rx="15" fill="#fff" stroke="#24104a" stroke-width="4"/><circle cx="455" cy="320" r="30" fill="#ff5a5a" stroke="#24104a" stroke-width="4"/>'
    s += '<rect x="449" y="110" width="12" height="200" fill="#ff5a5a"/>'
    s += '</svg>'
    return s

def gasbox_svg(T, vr, col, seed, w=440):
    rnd = random.Random(seed)
    s = f'<svg width="{w}" height="{int(w*400/440)}" viewBox="0 0 440 400">'
    s += f'<rect x="10" y="10" width="420" height="300" rx="20" fill="rgba(255,255,255,.06)" stroke="{col}" stroke-width="5"/>'
    L = vr / 517 * 46  # arrow length proportional to v_rms
    for i in range(12):
        x, y = 50 + (i % 4) * 100 + rnd.uniform(-18, 18), 60 + (i // 4) * 95 + rnd.uniform(-14, 14)
        a = rnd.uniform(0, 2*math.pi)
        ex, ey = x + (14+L)*math.cos(a), y + (14+L)*math.sin(a)
        if not (26 < ex < 414 and 26 < ey < 294): a += math.pi  # keep arrows inside the box
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="{col}"/>' + arr(round(x + 14*math.cos(a), 1), round(y + 14*math.sin(a), 1), round(x + (14+L)*math.cos(a), 1), round(y + (14+L)*math.sin(a), 1), "#ffffff", 4, 14)
    s += txt(220, 350, f"{T}", col, 38) + txt(220, 392, f'v<tspan font-size="20" dy="6">rms</tspan><tspan dy="-6"> ≈ {vr} m/s</tspan>', "#e6dcff", 30)
    s += '</svg>'
    return s

TAG_KT = tag('PLUS ONE PHYSICS · KINETIC THEORY')
FRI = [
f"""{TAG_KT}{num(1,3)}
<h1 style="font-size:70px;margin-top:30px">Long drive കഴിഞ്ഞാൽ <span class="a1">tyre pressure</span> കൂടുന്നത് എന്തുകൊണ്ട്? 🚗</h1>
<div style="align-self:center;margin-top:30px"><img src="../3d/tyre.png" style="width:760px;display:block;"></div>
<div class="sub" style="margin-top:auto;text-align:right;font-size:46px;color:#ffd23f;margin-bottom:10px">ഉത്തരം അറിയാൻ swipe ചെയ്യൂ 👉</div>""",
None,  # slide 2 in jobs()
f"""{TAG_KT}{num(3,3)}
<div class="mid"><h2 style="margin-top:0;font-size:60px">എത്ര <span class="a1">കൂടും?</span> 🔢</h2>
<div class="card" style="font:42px Comic;line-height:1.55">Volume ഏകദേശം മാറാതെ: <span class="a1">P ∝ T</span> (kelvin)<br>27 °C = 300 K → 47 °C = 320 K<br>P<sub>2</sub>/P<sub>1</sub> = 320/300 ≈ <span class="a2">1.07</span></div>
<div class="eq" style="font-size:50px">Absolute pressure ≈ 7% കൂടും</div>
<div class="card" style="font-family:Comic,AnekS;font-size:40px;line-height:1.5;border-color:#ffd23f">💡 Tip: tyre pressure check ചെയ്യേണ്ടത് <span class="a1">tyre തണുത്തിരിക്കുമ്പോൾ</span> — ഓടിക്കഴിഞ്ഞ ഉടനെ അല്ല.</div>
<div class="sub" style="text-align:center;font-size:40px">Friends-ന് share ചെയ്യൂ 📤 · Follow 🔔</div></div>""",
]
def fri_slide2(v1, v2):
    return f"""{TAG_KT}{num(2,3)}
<h2 style="font-size:56px;margin-top:20px">കാരണം: ചൂട് കൂടുമ്പോൾ <span class="a1">molecules</span> വേഗം കൂടുന്നു</h2>
<div style="display:flex;justify-content:space-between;margin-top:14px;text-align:center">
<div><img src="../3d/gas_cold.png" style="width:450px;display:block;"><div style="font:36px Comic;color:#7ff0e0">27 °C (300 K)</div><div style="font:30px Comic;color:#e6dcff">v<sub>rms</sub> ≈ {v1} m/s</div></div>
<div><img src="../3d/gas_hot.png" style="width:450px;display:block;"><div style="font:36px Comic;color:#ff7ab6">47 °C (320 K)</div><div style="font:30px Comic;color:#e6dcff">v<sub>rms</sub> ≈ {v2} m/s</div></div></div>
<div class="card" style="font-family:Comic,AnekS;font-size:38px;line-height:1.5;margin-top:10px">Average KE per molecule = <span class="a1">(3/2)k<sub>B</sub>T</span> → v<sub>rms</sub> = √(3RT/M) കൂടുന്നു<br>Molecules tyre-ന്റെ ഭിത്തിയിൽ <span class="a2">കൂടുതൽ ശക്തിയിലും കൂടുതൽ തവണയും</span> ഇടിക്കുന്നു</div>
<div class="eq" style="font-size:48px;margin-top:16px">P = ⅓ n m v<sub>rms</sub>² &nbsp;→ &nbsp;P കൂടുന്നു</div>"""

# =============== SAT 2 JAN · SPACE FACT · WAVES (deep, 3 slides) ===============
def singing_bh_svg(w=600):
    s = f'<svg width="{w}" height="{w}" viewBox="0 0 600 600"><defs>'
    s += '<radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#ff8c2a" stop-opacity=".0"/><stop offset="20%" stop-color="#ffcf6b" stop-opacity=".9"/><stop offset="35%" stop-color="#ff6f2a" stop-opacity=".35"/><stop offset="100%" stop-color="#000" stop-opacity="0"/></radialGradient></defs>'
    for i, r in enumerate((290, 240, 190, 145)):
        s += f'<circle cx="300" cy="300" r="{r}" fill="none" stroke="#8fd3ff" stroke-width="{3+i}" opacity="{.25+.15*i:.2f}"/>'
    s += '<circle cx="300" cy="300" r="160" fill="url(#g)"/><circle cx="300" cy="300" r="62" fill="#000" stroke="#ffb347" stroke-width="4"/>'
    s += txt(470, 110, "♪", "#ffb347", 70) + txt(120, 500, "♫", "#ffb347", 60) + txt(500, 470, "♪", "#8fd3ff", 50)
    s += '</svg>'
    return s

def longwave_svg(w=900):
    # longitudinal wave: particle at rest position x0 displaced by s = A sin(k x0); spacing smallest = compression
    A, lam = 16, 300
    x0s = [30 + i*14 for i in range(60)]
    xs = [x + A*math.sin(2*math.pi*x/lam) for x in x0s]
    s = f'<svg width="{w}" height="{int(w*230/900)}" viewBox="0 0 900 230">'
    for x in xs:
        s += f'<line x1="{x:.1f}" y1="40" x2="{x:.1f}" y2="150" stroke="#8fd3ff" stroke-width="4"/>'
    gaps = [(xs[i+1]-xs[i], (xs[i]+xs[i+1])/2) for i in range(len(xs)-1)]
    # local minima / maxima of spacing
    comp = [g[1] for i, g in enumerate(gaps[1:-1], 1) if g[0] <= gaps[i-1][0] and g[0] <= gaps[i+1][0]]
    rare = [g[1] for i, g in enumerate(gaps[1:-1], 1) if g[0] >= gaps[i-1][0] and g[0] >= gaps[i+1][0]]
    for x in comp: s += txt(f"{x:.1f}", 190, "C", "#ffb347", 34)
    for x in rare: s += txt(f"{x:.1f}", 190, "R", "#ff6f61", 34)
    s += arr(330, 222, 570, 222, "#d9d4ee", 4, 16)
    s += '</svg>'
    return s, comp, rare

TAG_SP = tag('SPACE FACT · PLUS ONE PHYSICS · WAVES', 24)
def sat_slides():
    lw, comp, rare = longwave_svg(900)
    return [
f"""{TAG_SP}{num(1,3)}
<h1 style="font-size:68px;margin-top:26px">Space-ൽ sound ഇല്ല… പക്ഷേ ഒരു <span class="a1">black hole</span> 'പാടുന്നു'! 🎵</h1>
<div style="align-self:center;margin-top:0"><img src="../3d/bh.png" style="width:880px;display:block;"></div>
<div class="sub" style="text-align:center;font-size:32px;margin-top:0">Illustration · swipe ചെയ്യൂ 👉</div>""",
f"""{TAG_SP}{num(2,3)}
<h2 style="font-size:56px;margin-top:22px">Sound ഒരു <span class="a1">mechanical wave</span> ആണ് — medium വേണം</h2>
<div style="align-self:center;margin-top:16px"><img src="../3d/lwave.png" style="width:940px;display:block;"></div>
<div class="sub" style="text-align:center;font-size:30px;margin-top:0">Longitudinal wave · C = compression · R = rarefaction</div>
<div class="card" style="font-family:Comic,AnekS;font-size:38px;line-height:1.5;margin-top:22px">Space ഏകദേശം <span class="a2">vacuum</span> → sound സഞ്ചരിക്കില്ല.<br>പക്ഷേ <span class="a1">Perseus galaxy cluster</span>-ൽ നിറയെ hot gas ഉണ്ട്. അതിന്റെ നടുവിലെ black hole അയക്കുന്ന <span class="a1">pressure waves</span> ആ gas-ൽ ripples ഉണ്ടാക്കുന്നു.</div>
<div class="sub" style="text-align:center;font-size:30px">NASA Chandra X-ray Observatory · 2003</div>""",
f"""{TAG_SP}{num(3,3)}
<div class="mid"><h2 style="margin-top:0;font-size:62px">ഏത് <span class="a1">note</span> ആണ് ആ പാട്ട്? 🎼</h2>
<div class="eq" style="font-size:64px;margin-top:30px">B♭ (B flat)</div>
<div class="card" style="font-family:Comic,AnekS;font-size:40px;line-height:1.55;margin-top:30px">🎹 Middle C-യെക്കാൾ <span class="a1">57 octaves</span> താഴെ!<br>1 octave താഴുമ്പോൾ frequency <span class="a2">പകുതി</span> → 2<sup>57</sup> ≈ 1.4 × 10<sup>17</sup> മടങ്ങ് കുറവ്<br>👂 മനുഷ്യർക്ക് ഒരിക്കലും കേൾക്കാനാവില്ല</div>
<div class="card" style="font-family:Comic,AnekS;font-size:38px;line-height:1.5">📍 ദൂരം: <span class="a2">25 കോടി (250 million) light years</span></div>
<div class="sub" style="text-align:center;font-size:40px;margin-top:24px">Save 📌 · Share 📤 · Follow 🔔</div></div>""",
], comp, rare

# =============== SUN 3 JAN · THIS-OR-THAT · OSCILLATIONS (sunny split) ===============
def pendulum_svg(w=400, th_deg=24):
    L = 280; th = math.radians(th_deg); px, py = 200, 30
    bx, by = px + L*math.sin(th), py + L*math.cos(th)
    s = f'<svg width="{w}" height="{int(w*400/400)}" viewBox="0 0 400 400">'
    s += '<rect x="110" y="16" width="180" height="14" fill="#2a1a05"/>'
    s += f'<line x1="{px}" y1="{py}" x2="{px}" y2="{py+L+30}" stroke="#4a3a20" stroke-width="3" stroke-dasharray="8 7"/>'
    s += f'<line x1="{px}" y1="{py}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#2a1a05" stroke-width="4"/>'
    # arc for theta between vertical and string, radius 70
    r = 70
    s += f'<path d="M{px} {py+r} A{r} {r} 0 0 0 {px + r*math.sin(th):.1f} {py + r*math.cos(th):.1f}" fill="none" stroke="#c2185b" stroke-width="3"/>'
    s += txt(f"{px + 98*math.sin(th/2)+4:.1f}", f"{py + 98*math.cos(th/2)+10:.1f}", "θ", "#c2185b", 32)
    s += txt(f"{px + 150*math.sin(th)+26:.1f}", f"{py + 150*math.cos(th):.1f}", "L", "#1565c0", 32, "start")
    s += f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="26" fill="#1565c0"/>' + txt(f"{bx:.1f}", f"{by+10:.1f}", "m", "#fff", 28)
    s += '</svg>'
    return s, (bx, by)

def spring_svg(w=420):
    s = f'<svg width="{w}" height="{int(w*400/420)}" viewBox="0 0 420 400">'
    s += '<rect x="14" y="120" width="22" height="200" fill="#2a1a05"/><line x1="14" y1="320" x2="410" y2="320" stroke="#2a1a05" stroke-width="5"/>'
    pts = [(36, 250)]
    n = 10
    for i in range(1, 2*n):
        pts.append((36 + 14 + i*(220-50)/(2*n), 250 + (26 if i % 2 else -26)))
    pts.append((240, 250))
    s += '<polyline points="' + " ".join(f"{x:.1f},{y}" for x, y in pts) + '" fill="none" stroke="#2a1a05" stroke-width="4"/>'
    s += '<rect x="240" y="190" width="110" height="128" rx="10" fill="#c2185b"/>' + txt(295, 268, "m", "#fff", 40)
    # mean position dashed (block left face at x=200 at mean), displaced right by x
    s += '<line x1="200" y1="150" x2="200" y2="330" stroke="#4a3a20" stroke-width="3" stroke-dasharray="8 7"/>'
    s += arr(200, 160, 240, 160, "#1565c0", 4, 14) + txt(220, 145, "x", "#1565c0", 30)
    s += arr(330, 378, 230, 378, "#d84315", 5, 18) + txt(285, 356, "F = −kx", "#d84315", 30)
    s += txt(120, 205, "k", "#1565c0", 32)
    s += '</svg>'
    return s

SUN_CSS = """.split{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:24px}
.half{border-radius:30px;padding:20px 20px 24px;display:flex;flex-direction:column;align-items:center;background:rgba(255,255,255,.78);border:4px solid #2a1a05}
.half b{font:64px Comic;align-self:flex-start;margin-left:6px}.half .n{font-family:Comic,AnekX;font-size:42px;line-height:1.2;text-align:center}
.half .f{font:40px Comic;margin-top:8px;color:#1565c0}"""
TAG_OS = tag('PLUS ONE PHYSICS · OSCILLATIONS')
def sun_post():
    pend, _ = pendulum_svg(380)
    return f"""{TAG_OS}
<h1 style="font-size:64px;margin-top:22px">ഏത് <span class="a1">derivation</span> ആണ് നിങ്ങൾക്ക് എളുപ്പം? 🤔</h1>
<div class="split">
<div class="half" style="background:#e3f0ff"><b style="color:#1565c0">A</b><img src="../3d/pend.png" style="width:400px;display:block;"><div class="n">Simple pendulum</div><div class="f">T = 2π√(L/g)</div></div>
<div class="half" style="background:#ffe3ee"><b style="color:#c2185b">B</b><img src="../3d/spring.png" style="width:420px;display:block;"><div class="n">Spring–mass</div><div class="f">T = 2π√(m/k)</div></div>
</div>
<div class="sub" style="text-align:center;font-size:42px;margin-top:22px;color:#2a1a05">Comment ചെയ്യൂ 👇 <span class="a1">A</span> or <span class="a2">B</span></div>"""

# =============== MON 4 JAN · QUIZ · ATOMS (space, Plus Two) ===============
def bohr_svg(w=440):
    s = f'<svg width="{w}" height="{w}" viewBox="0 0 520 520">'
    for n, r in ((1, 25), (2, 100), (3, 225)):  # r ∝ n²
        s += f'<circle cx="260" cy="260" r="{r}" fill="none" stroke="#4fd1ff" stroke-width="3" stroke-dasharray="{"" if n==2 else "8 7"}"/>'
        s += txt(260 + r*0.707 + 14, 260 - r*0.707 - 6, f"n={n}", "#dfe3ff", 26, "start")
    s += '<circle cx="260" cy="260" r="13" fill="#ff9f43"/>' + txt(260, 268, "+", "#090e26", 24)
    s += '<circle cx="160" cy="260" r="14" fill="#ffd166"/>' + txt(160, 267, "e", "#090e26", 22)
    s += '</svg>'
    return s
Q_CSS = """.opts{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:22px}
.opt{background:rgba(255,255,255,.08);border:4px solid #4fd1ff;border-radius:24px;padding:18px 24px;font:50px Comic;display:flex;align-items:center;gap:18px;color:#fff}
.opt b{flex:none;width:66px;height:66px;border-radius:50%;background:#ffd166;color:#090e26;display:flex;align-items:center;justify-content:center;font:40px Comic}
.opt.ok{border-color:#5be49b;background:rgba(91,228,155,.18)}.opt.ok b{background:#5be49b}"""
TAG_AT = tag('PLUS TWO PHYSICS · ATOMS')
MON = f"""{TAG_AT}
<h1 style="font-size:64px;margin-top:22px">Hydrogen atom: ground state energy <span class="a1">−13.6 eV</span>. n = 2 orbit-ലെ energy എത്ര? ⚛️</h1>
<div style="align-self:center;margin-top:0"><img src="../3d/bohr.png" style="width:640px;display:block;"></div>
<div class="opts"><div class="opt"><b>A</b>−27.2 eV</div><div class="opt"><b>B</b>−6.8 eV</div><div class="opt"><b>C</b>−3.4 eV</div><div class="opt"><b>D</b>−1.51 eV</div></div>
<div class="sub" style="text-align:center;font-size:38px;margin-top:20px;line-height:1.35">Comment ചെയ്യൂ 👇<br>ഉത്തരം നാളെ രാവിലെ <span class="a1">story</span>-യിൽ</div>"""

def levels_svg(w=800):
    E = [(1, -13.6), (2, -3.4), (3, 13.6/-9), (4, 13.6/-16)]
    Y = lambda e: 70 + (-e) * 50
    s = f'<svg width="{w}" height="{int(w*800/800)}" viewBox="0 0 800 800">'
    s += f'<line x1="200" y1="{Y(0)}" x2="600" y2="{Y(0)}" stroke="#dfe3ff" stroke-width="3" stroke-dasharray="8 6"/>' + txt(180, Y(0)+10, "n = ∞", "#dfe3ff", 28, "end") + txt(620, Y(0)+10, "0 eV", "#dfe3ff", 28, "start")
    for n, e in E:
        col = "#5be49b" if n == 2 else "#4fd1ff"
        s += f'<line x1="200" y1="{Y(e):.1f}" x2="600" y2="{Y(e):.1f}" stroke="{col}" stroke-width="{7 if n==2 else 4}"/>'
        s += txt(180, f"{Y(e)+10:.1f}", f"n = {n}", col, 30, "end") + txt(620, f"{Y(e)+10:.1f}", f"{e:.2f} eV".replace("-", "−").replace("−13.60", "−13.6").replace("−3.40", "−3.4"), col, 30, "start")
    s += '</svg>'
    return s

# =============== STORIES ===============
def preview_story(tg, postimg, line):
    return f"""{tg}
<h1 style="font-size:76px;margin-top:30px;text-align:center">ഇന്നലത്തെ post <span class="a1">miss</span> ചെയ്തോ? 👀</h1>
<img src="{postimg}" style="width:600px;height:750px;align-self:center;margin-top:26px;border-radius:24px;border:5px solid rgba(255,255,255,.7);box-shadow:0 10px 40px rgba(0,0,0,.5)">
<div class="sub" style="text-align:center;font-size:44px;margin-top:30px">{line}</div>"""

def jobs():
    J = []
    d = lambda day: os.path.join(ROOT, day)
    for i, b in enumerate(TUE, 1): J.append((d(DAYS[0]), f"post{i}", "chalk", b, 1350, TUE_CSS, ""))
    for i, b in enumerate(WED, 1): J.append((d(DAYS[1]), f"post{i}", "teal", b, 1350, "", DECOR_TEAL))
    s2, pk = thu_slide2(); THU[1] = s2
    for i, b in enumerate(THU, 1): J.append((d(DAYS[2]), f"post{i}", "note", b, 1350, MS_CSS, MARGIN))
    v1 = round(math.sqrt(3*8.314*300.15/0.028)); v2 = round(math.sqrt(3*8.314*320.15/0.028))
    FRI[1] = fri_slide2(v1, v2)
    for i, b in enumerate(FRI, 1): J.append((d(DAYS[3]), f"post{i}", "purple", b, 1350, "", ""))
    SAT, comp, rare = sat_slides()
    for i, b in enumerate(SAT, 1): J.append((d(DAYS[4]), f"post{i}", "deep", b, 1350, "", ""))
    J.append((d(DAYS[5]), "post1", "sunny", sun_post(), 1350, SUN_CSS, ""))
    J.append((d(DAYS[6]), "post1", "space", MON, 1350, Q_CSS, ""))
    # ---- Story B ----
    J.append((d(DAYS[0]), "storyB", "chalk", preview_story(TAG_TD, "out/post1.png",
              'Thermodynamics-ലെ എല്ലാ <span class="a1">formulas</span> — 2 slides, profile-ൽ ഉണ്ട് 📌'), 1920, TUE_CSS, ""))
    J.append((d(DAYS[1]), "storyB", "teal", f"""{TAG_FL}
<h1 style="font-size:68px;margin-top:30px">ഇന്നലത്തെ PYQ — <span class="a1">recap</span> ✅</h1>
<div style="align-self:center;margin-top:20px"><img src="../3d/pipe.png" style="width:940px;display:block;"></div>
<div class="card" style="font:40px Comic;line-height:1.55">W = (P<sub>1</sub> − P<sub>2</sub>)ΔV<br>W = ΔK + ΔU (work–energy theorem)</div>
<div class="eq" style="font-size:52px">P + ½ρv² + ρgh = constant</div>
<div class="sub" style="text-align:center;font-size:34px">Plus One March 2019, 2021 · Model 2021–2024 · Say 2015, 2021, 2022</div>""", 1920, "", DECOR_TEAL))
    J.append((d(DAYS[2]), "storyB", "note", f"""{TAG_TH}
<h1 style="font-size:72px;margin-top:30px">ഇന്നലത്തെ 4 തെറ്റുകൾ — <span class="a1">ശരി</span> ഇതാണ് ✅</h1>
<div class="mk" style="margin-top:30px"><div class="r" style="margin:0"><span class="v">✓</span>Metal തണുത്തതായി തോന്നുന്നത് <b>thermal conductivity</b> കൂടുതലായതിനാൽ</div></div>
<div class="mk"><div class="r" style="margin:0"><span class="v">✓</span><b>λ<sub>m</sub>T = constant</b>: നീല നക്ഷത്രം ചുവന്നതിനെക്കാൾ ചൂട്</div></div>
<div class="mk"><div class="r" style="margin:0"><span class="v">✓</span>H = σAT⁴-ൽ <b>T kelvin-ൽ</b> (300 K → 600 K = 16 മടങ്ങ്)</div></div>
<div class="mk"><div class="r" style="margin:0"><span class="v">✓</span><b>α<sub>a</sub> = 2α<sub>l</sub>, α<sub>v</sub> = 3α<sub>l</sub></b></div></div>
<div class="sub" style="text-align:center;font-size:42px;margin-top:30px;color:#1f6fd1">Screenshot എടുത്തു വെച്ചോ 📸</div>""", 1920, MS_CSS, MARGIN))
    J.append((d(DAYS[3]), "storyB", "purple", preview_story(TAG_KT, "out/post1.png",
              'Tyre pressure കൂടുന്നതിന്റെ <span class="a1">physics</span> — post-ൽ 🚗'), 1920, "", ""))
    J.append((d(DAYS[4]), "storyB", "deep", preview_story(TAG_SP, "out/post1.png",
              '\'പാടുന്ന\' <span class="a1">black hole</span> — full post profile-ൽ 🎵'), 1920, "", ""))
    pend, _ = pendulum_svg(300)
    J.append((d(DAYS[5]), "storyB", "sunny", f"""{TAG_OS}
<h1 style="font-size:64px;margin-top:26px">A ആയാലും B ആയാലും — <span class="a1">ഈ steps</span> മതി ✍️</h1>
<div class="half" style="background:#e3f0ff;margin-top:26px;align-items:flex-start;font-family:Comic,AnekS;font-size:38px;line-height:1.5"><div><span class="a2">A · Simple pendulum</span><br>F = −mg sinθ ≈ −mgθ = −(mg/L)x<br>a = −(g/L)x → ω² = g/L<br><span class="a1">T = 2π√(L/g)</span> — bob-ന്റെ mass-നെ ആശ്രയിക്കില്ല</div></div>
<div class="half" style="background:#ffe3ee;margin-top:22px;align-items:flex-start;font-family:Comic,AnekS;font-size:38px;line-height:1.5"><div><span class="a1">B · Spring–mass</span><br>F = −kx → ma = −kx<br>a = −(k/m)x → ω² = k/m<br><span class="a2">T = 2π√(m/k)</span> — g-യെ ആശ്രയിക്കില്ല</div></div>
<div class="sub" style="text-align:center;font-size:34px;margin-top:22px">Exam-ൽ: Plus One March 2021 (pendulum) · Plus One Improvement (Say) 2023 (loaded spring)</div>""", 1920, SUN_CSS, ""))
    J.append((d(DAYS[6]), "storyB", "space", f"""{TAG_AT}
<h1 style="font-size:68px;margin-top:28px">ഇന്നലത്തെ quiz-ന്റെ <span class="a1">ഉത്തരം</span> ✅</h1>
<div class="opt ok" style="align-self:center;margin-top:24px;font-size:64px;padding:20px 46px"><b style="width:80px;height:80px;font-size:48px">C</b>−3.4 eV</div>
<div style="align-self:center;margin-top:10px">{levels_svg(760)}</div>
<div class="card" style="font-family:Comic,AnekS;font-size:42px;line-height:1.5">E<sub>n</sub> = −13.6/n² eV → E<sub>2</sub> = −13.6/4 = <span class="a1">−3.4 eV</span></div>""", 1920, Q_CSS, ""))
    return J, dict(pk=pk, v=(v1, v2), comp=comp, rare=rare)

async def main():
    J, info = jobs()
    print(info)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        for D, name, th, body, h, extra, decor in J:
            os.makedirs(f"{D}/out", exist_ok=True)
            pg = await b.new_page(viewport={"width": 1080, "height": h})
            import re
            html = re.sub(r"(\d+px(?:/\d+px)? )Comic(?=[;\"}])", r"\1Comic,AnekS,'Noto Color Emoji'", page(th, body, h, extra, decor))
            open(f"{D}/{name}.html", "w").write(html)
            await pg.goto(f"file://{D}/{name}.html"); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f"{D}/out/{name}.png"); await pg.close()
        await b.close()
    from PIL import Image
    for D, name, *_ in J:
        Image.open(f"{D}/out/{name}.png").convert("RGB").save(f"{D}/{name}.jpg", quality=92)
    print("done")
asyncio.run(main())
