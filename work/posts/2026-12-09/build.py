import asyncio, os, math
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__))

CSS = """
@font-face{font-family:Anek;src:url(AnekMalayalam-Bold.ttf)}
@font-face{font-family:AnekX;src:url(AnekMalayalam-ExtraBold.ttf)}
@font-face{font-family:AnekS;src:url(AnekMalayalam-SemiBold.ttf)}
@font-face{font-family:Comic;src:url(comic-neue-latin-700-normal.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%dpx;background:linear-gradient(170deg,#05060f 0%%,#1a0f3a 100%%);
 color:#fff;font-family:Comic,Anek,sans-serif;position:relative;overflow:hidden}
.wrap{position:absolute;left:56px;right:56px;top:%dpx;bottom:%dpx;display:flex;flex-direction:column}
.tag{align-self:flex-start;font:26px Comic;letter-spacing:2px;color:#ffd166;border:3px solid #ffd166;border-radius:30px;padding:7px 22px}
.pyq{align-self:flex-start;font:30px Comic;color:#05060f;background:#5be49b;border-radius:16px;padding:8px 20px;margin-top:18px}
h1{font-family:Comic,AnekX;font-size:58px;line-height:1.22;margin-top:22px}
h2{font-family:Comic,AnekX;font-size:56px;line-height:1.25;margin-top:20px}
.gr{font-family:"DejaVu Serif",serif;font-style:italic;font-weight:bold}
.vr{font-family:"DejaVu Serif",serif;font-style:italic}
.mx{font-family:"DejaVu Sans",sans-serif}
.y{color:#ffd166}.c{color:#4fd1ff}.g{color:#5be49b}.o{color:#ff9f43}.p{color:#ff6b9d}
.txt{font-family:Comic,AnekS;font-size:38px;line-height:1.45;color:#dfe3ff;margin-top:14px}
.eq{background:rgba(255,255,255,.06);border:3px solid rgba(79,209,255,.4);border-radius:22px;padding:16px 26px;margin-top:24px}
.eq .k{font-family:Comic,AnekS;font-size:34px;color:#ff9f43;line-height:1.3}
.eq .f{font:50px Comic;color:#ffd166;line-height:1.45;margin-top:4px}
.box{margin-top:20px;border:5px solid #5be49b;border-radius:26px;padding:18px 20px;text-align:center;background:rgba(91,228,155,.10)}
.box .f{font:58px Comic;color:#fff}
.chips{display:flex;gap:14px;flex-wrap:wrap;margin-top:22px}
.chips span{font:46px Comic;color:#05060f;background:#ffd166;border-radius:16px;padding:6px 20px}
.note{margin-top:30px;background:rgba(91,228,155,.14);border:3px dashed #5be49b;border-radius:22px;padding:16px 24px;font-family:Comic,AnekS;font-size:36px;line-height:1.45}
.save{text-align:center;font-family:Comic,AnekX;font-size:40px;margin-top:16px}
.swipe{position:absolute;right:0;bottom:0;font-family:Comic,AnekX;font-size:36px;color:#4fd1ff}
.frac{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 6px}
.frac>span:first-child{border-bottom:3px solid currentColor;padding:0 6px}
.frac>span{padding:0 6px;line-height:1.15}
.rad{display:inline-flex;align-items:stretch;vertical-align:middle;position:relative;padding-left:44px}
.rad svg{position:absolute;left:0;top:0;width:46px;height:100%%}
.rad .in{border-top:4px solid currentColor;padding:6px 6px 0 8px;display:inline-flex;align-items:center}
.brand{position:absolute;left:0;right:0;bottom:%dpx;display:flex;justify-content:center;gap:30px}
.brand span{display:flex;align-items:center;border:3px solid;border-radius:30px;padding:8px 24px;font:32px Comic}
.ico{display:inline-block;width:34px;height:34px;background:currentColor;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;margin-right:12px}
.ig{color:#ff9fc4}.yt{color:#ff8a7a}
"""
FOOT = """<div class="brand"><span class="ig"><i class="ico" style="-webkit-mask-image:url(icons/instagram-white.png)"></i>@jmk.space</span>
<span class="yt"><i class="ico" style="-webkit-mask-image:url(icons/youtube-white.png)"></i>JMK Space</span></div>"""
TAG = '<div class="tag">PLUS ONE PHYSICS · MOTION IN A PLANE</div>'
PYQ = '<div class="pyq">PYQ · Plus One Christmas Exam 2024 · Q26 (5 marks)</div>'
TH = '<span class="gr">θ</span>'
def v(x): return f'<span class="vr">{x}</span>'
U, G, T_, H_, R_, t_ = v('u'), v('g'), v('T'), v('H'), v('R'), v('t')
MI = '<span class="mx">−</span>'; TI = '<span class="mx">×</span>'
SQ = '<sup>2</sup>'

SERIF = 'font-family="DejaVu Serif" font-style="italic" font-weight="bold"'
COMIC = 'font-family="Comic" font-weight="bold"'
def markers():
    out = []
    for col in ("#ffd166", "#5be49b", "#4fd1ff", "#ff9f43", "#dfe3ff", "#ff6b9d"):
        out.append(f'<marker id="a{col[1:]}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
    return "<defs>" + "".join(out) + "</defs>"
def arrow(x1, y1, x2, y2, col, w=6, both=False, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    st = f' marker-start="url(#a{col[1:]})"' if both else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{d}{st} marker-end="url(#a{col[1:]})"/>'

# ---------- projectile path from real kinematics (theta = 50 deg drawn) ----------
def path_svg(W=968, H=540):
    th = math.radians(50)
    x0, yg = 120, 450               # launch point / ground
    Rpx = 700                        # range in px
    Hpx = Rpx * math.tan(th) / 4     # H/R = tan(theta)/4  (from H = u^2 sin^2/2g, R = u^2 sin2/g)
    pts = []
    for i in range(101):
        s = i / 100
        pts.append((x0 + Rpx * s, yg - 4 * Hpx * s * (1 - s)))
    S = [markers()]
    S.append(f'<line x1="40" y1="{yg}" x2="{W-30}" y2="{yg}" stroke="#7f86b8" stroke-width="3"/>')
    S.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '" fill="none" stroke="#ff9f43" stroke-width="6"/>')
    # launch velocity u along theta (tangent at launch: slope 4H/R = tan theta)
    L = 190
    ux, uy = x0 + L*math.cos(th), yg - L*math.sin(th)
    S.append(arrow(x0, yg, ux, uy, "#ffd166", 7))
    S.append(f'<text x="{ux-58:.1f}" y="{uy-6:.1f}" font-size="44" fill="#ffd166" {SERIF}>u</text>')
    # components (dashed)
    S.append(arrow(x0, yg, x0, yg - L*math.sin(th), "#4fd1ff", 5, dash="12 8"))
    S.append(f'<text x="{x0-14}" y="{yg - L*math.sin(th) - 18:.1f}" text-anchor="middle" font-size="32" fill="#4fd1ff" {SERIF}>u sinθ</text>')
    S.append(arrow(x0, yg+34, x0 + L*math.cos(th), yg+34, "#5be49b", 5, dash="12 8"))
    S.append(f'<text x="{x0 + L*math.cos(th) + 14:.1f}" y="{yg+46}" font-size="32" fill="#5be49b" {SERIF}>u cosθ</text>')
    # theta arc between ground and u
    r = 70
    S.append(f'<path d="M{x0+r},{yg} A{r},{r} 0 0 0 {x0+r*math.cos(th):.1f},{yg-r*math.sin(th):.1f}" fill="none" stroke="#ffd166" stroke-width="4"/>')
    S.append(f'<text x="{x0+r+12}" y="{yg-16}" font-size="34" fill="#ffd166" {SERIF}>θ</text>')
    # top point: velocity horizontal = u cos theta, v_y = 0
    tx, ty = x0 + Rpx/2, yg - Hpx
    S.append(f'<circle cx="{tx}" cy="{ty:.1f}" r="9" fill="#fff"/>')
    S.append(arrow(tx, ty, tx + 140, ty, "#5be49b", 6))
    S.append(f'<text x="{tx+20}" y="{ty-22:.1f}" font-size="32" fill="#5be49b" {SERIF}>u cosθ</text>')
    S.append(f'<text x="{tx-30}" y="{ty-60:.1f}" text-anchor="middle" font-size="32" fill="#fff" {COMIC}>v<tspan font-size="22" dy="8">y</tspan><tspan dy="-8"> = 0</tspan></text>')
    # H dimension (dashed) from top to ground
    S.append(f'<line x1="{tx}" y1="{ty+14:.1f}" x2="{tx}" y2="{yg}" stroke="#dfe3ff" stroke-width="3" stroke-dasharray="10 8"/>')
    S.append(f'<text x="{tx-46}" y="{(ty+yg)/2+14:.1f}" font-size="44" fill="#dfe3ff" {SERIF}>H</text>')
    # R dimension below ground
    yr = yg + 80
    S.append(arrow(x0+6, yr, x0+Rpx-6, yr, "#dfe3ff", 3, both=True))
    S.append(f'<text x="{x0+Rpx/2}" y="{yr+54}" text-anchor="middle" font-size="44" fill="#dfe3ff" {SERIF}>R</text>')
    return f'<svg width="{W}" height="{H+110}" viewBox="0 0 {W} {H+110}" style="margin-top:0">' + "".join(S) + "</svg>"

# ---------- v_y – t graph: straight line, slope -g ----------
def vt_svg(W=968, H=380):
    ox, oy = 150, 190           # origin (t=0, v=0)
    tT = 640                     # px for T
    a = 130                      # px for u sin theta
    S = [markers()]
    S.append(arrow(ox, 360, ox, 18, "#dfe3ff", 3))
    S.append(arrow(ox, oy, ox + tT + 120, oy, "#dfe3ff", 3))
    S.append(f'<text x="{ox+16}" y="36" font-size="34" fill="#dfe3ff" {COMIC}>v<tspan font-size="24" dy="8">y</tspan></text>')
    S.append(f'<text x="{ox+tT+130}" y="{oy+12}" font-size="36" fill="#dfe3ff" {SERIF}>t</text>')
    S.append(f'<line x1="{ox}" y1="{oy-a}" x2="{ox+tT}" y2="{oy+a}" stroke="#ff9f43" stroke-width="7"/>')
    S.append(f'<text x="{ox-14}" y="{oy-a+12}" text-anchor="end" font-size="30" fill="#4fd1ff" {SERIF}>u sinθ</text>')
    S.append(f'<line x1="{ox}" y1="{oy+a}" x2="{ox+tT}" y2="{oy+a}" stroke="#7f86b8" stroke-width="2" stroke-dasharray="8 8"/>')
    S.append(f'<text x="{ox-14}" y="{oy+a+12}" text-anchor="end" font-size="30" fill="#4fd1ff" {SERIF}>−u sinθ</text>')
    S.append(f'<line x1="{ox+tT}" y1="{oy}" x2="{ox+tT}" y2="{oy+a}" stroke="#7f86b8" stroke-width="2" stroke-dasharray="8 8"/>')
    S.append(f'<text x="{ox+tT/2+4}" y="{oy-18}" font-size="32" fill="#ffd166" {SERIF}>T/2</text>')
    S.append(f'<text x="{ox+tT+12}" y="{oy-14}" font-size="32" fill="#ffd166" {SERIF}>T</text>')
    S.append(f'<text x="{ox+tT*0.62}" y="{oy-a+30}" font-size="32" fill="#ff9f43" {COMIC}>slope = −g</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(S) + "</svg>"

P1 = f"""{TAG}
<h1 style="font-size:78px;margin-top:46px">Plus One Christmas exam-ൽ <span class="y">7-ൽ 6</span> തവണ വന്ന derivation! 🔥</h1>
<h2 style="font-size:64px;margin-top:44px"><span class="c">Projectile</span> — <span class="g">{H_}, {T_}, {R_}</span></h2>
<div class="txt" style="margin-top:44px;font-size:40px">Plus One Christmas Exam-ൽ വന്ന വർഷങ്ങൾ:</div>
<div class="chips"><span>2017</span><span>2018</span><span>2019</span><span>2022</span><span>2024</span><span>2025</span></div>
<div class="note" style="margin-top:50px;font-size:39px">⭐ "28 m/s, 30°" numerical മാത്രം <span class="y">3 തവണ</span> (2017, 2022, 2023)!</div>
<div class="swipe">Swipe ചെയ്യൂ →</div>
"""

P2 = f"""{TAG}{PYQ}
<div class="txt" style="color:#fff;font-size:36px;margin-top:16px">What is the vertical velocity of a projectile at its maximum height? Derive the <span class="y">maximum height</span> and <span class="y">time of flight</span>. Draw the v–t graph of its vertical motion.</div>
{path_svg()}
<div class="txt" style="font-size:33px;margin-top:0">Highest point-ൽ velocity horizontal മാത്രം (<span class="g">u cos{TH}</span>) → <span class="y">v<sub>y</sub> = 0</span>. ഇതാണ് ആദ്യ ഭാഗത്തിന്റെ ഉത്തരം ✅</div>
"""

P3 = f"""{TAG}
<h2>Step 1 · <span class="y">Maximum height</span> {H_}</h2>
<div class="txt" style="font-size:34px">Highest point-ൽ <span class="g">vertical velocity v<sub>y</sub> = 0</span></div>
<div class="eq"><div class="k">Vertical: v<sup>2</sup> = u<sup>2</sup> − 2gs (acceleration = −g)</div><div class="f">0 = {U}{SQ} sin{SQ}{TH} {MI} 2{G}{H_}</div></div>
<div class="box" style="padding:8px 20px"><div class="f" style="font-size:50px">{H_} = <span class="frac"><span>{U}{SQ} sin{SQ}{TH}</span><span>2{G}</span></span></div></div>
<h2 style="margin-top:22px">Step 2 · <span class="y">Time of flight</span> {T_}</h2>
<div class="eq"><div class="k">Top-ൽ എത്താൻ: v = u − gt</div><div class="f">0 = {U} sin{TH} {MI} {G}{t_}<sub>m</sub> → {t_}<sub>m</sub> = {U} sin{TH} / {G}</div></div>
<div class="box" style="padding:8px 20px"><div class="f" style="font-size:50px">{T_} = 2{t_}<sub>m</sub> = <span class="frac"><span>2{U} sin{TH}</span><span>{G}</span></span></div></div>
"""

P4 = f"""{TAG}
<h2>Step 3 · <span class="y">Horizontal range</span> {R_}</h2>
<div class="eq"><div class="k">Horizontal velocity മാറുന്നില്ല (a<sub>x</sub> = 0)</div><div class="f">{R_} = ({U} cos{TH}) {TI} {T_} = <span class="frac"><span>2{U}{SQ} sin{TH} cos{TH}</span><span>{G}</span></span></div></div>
<div class="box" style="padding:8px 20px"><div class="f" style="font-size:50px">{R_} = <span class="frac"><span>{U}{SQ} sin 2{TH}</span><span>{G}</span></span></div><div class="f" style="font-size:38px;color:#ffd166">{TH} = 45° → {R_}<sub>max</sub> = {U}{SQ}/{G}</div></div>
<div class="txt" style="font-size:34px;margin-top:16px;color:#fff">v–t graph (vertical motion): <span class="o">slope = −g</span> ഉള്ള straight line</div>
{vt_svg()}
"""

P5 = f"""{TAG}
<h2>Exam numerical ✍️</h2>
<div class="pyq" style="font-size:28px">PYQ · Plus One Christmas Exam 2022 · Q20 (3 marks)</div>
<div class="txt" style="font-size:36px;color:#fff">Ball thrown at <span class="y">28 m/s</span>, <span class="y">30°</span> to the horizontal. Maximum height? Time of flight? (g = 9.8 m/s<sup>2</sup>)</div>
<div class="eq"><div class="f">{H_} = <span class="frac"><span>28<sup>2</sup> {TI} (0.5)<sup>2</sup></span><span>2 {TI} 9.8</span></span> = <span class="g">10 m</span></div></div>
<div class="eq"><div class="f">{T_} = <span class="frac"><span>2 {TI} 28 {TI} 0.5</span><span>9.8</span></span> ≈ <span class="g">2.86 s</span></div></div>
<div class="txt" style="font-size:31px">ഇതേ data: 2017 Q22, 2023 Q16-ലും വന്നു</div>
<div class="save" style="margin-top:30px;font-size:46px">Save 📌 + Share 📤 + Follow 🔔</div>
<div class="save" style="font-size:36px;color:#dfe3ff;margin-top:10px">നാളെ exam എഴുതുന്ന friends-ന് അയക്കൂ!</div>
"""

STB = f"""{TAG}
<h1 style="font-size:54px;margin-top:30px">Exam-ന് മുമ്പ് <span class="y">last revision</span> ✅</h1>
<div class="pyq" style="font-size:30px">Plus One Christmas Exam 2024 · Q26 (5 marks)</div>
<div class="txt" style="font-size:40px;margin-top:26px;color:#fff">Projectile — 3 formulas</div>
<div class="txt" style="font-size:34px">Highest point-ൽ v<sub>y</sub> = 0</div>
<div class="eq"><div class="f">{H_} = <span class="frac"><span>{U}{SQ} sin{SQ}{TH}</span><span>2{G}</span></span></div></div>
<div class="eq"><div class="f">{T_} = <span class="frac"><span>2{U} sin{TH}</span><span>{G}</span></span></div></div>
<div class="eq"><div class="f">{R_} = <span class="frac"><span>{U}{SQ} sin 2{TH}</span><span>{G}</span></span> · {R_}<sub>max</sub> at 45°</div></div>
<div class="save" style="font-size:42px;margin-top:34px">All the best! 💪 @jmk.space</div>
"""

def page(body, h, top, bot, fb):
    return f"<html><head><meta charset='utf-8'><style>{CSS % (h, top, bot, fb)}</style></head><body><div class='wrap'>{body}</div>{FOOT}</body></html>"

JOBS = [("post1", P1, 1350, 50, 120, 34), ("post2", P2, 1350, 44, 110, 34), ("post3", P3, 1350, 50, 120, 34),
        ("post4", P4, 1350, 50, 120, 34), ("post5", P5, 1350, 50, 120, 34), ("storyB", STB, 1920, 250, 300, 270)]

async def main():
    os.makedirs(f"{D}/out", exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        for name, body, h, top, bot, fb in JOBS:
            pg = await b.new_page(viewport={"width": 1080, "height": h})
            open(f"{D}/{name}.html", "w").write(page(body, h, top, bot, fb))
            await pg.goto(f"file://{D}/{name}.html"); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f"{D}/out/{name}.png"); await pg.close()
        await b.close()
asyncio.run(main())
