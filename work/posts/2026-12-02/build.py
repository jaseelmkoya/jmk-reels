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
TAG = '<div class="tag">PLUS ONE PHYSICS · LAWS OF MOTION</div>'
PYQ = '<div class="pyq">PYQ · Plus One Christmas Exam 2025 · Q27 (5 marks)</div>'
TH = '<span class="gr">θ</span>'
MU = '<span class="gr">μ</span><sub>s</sub>'

# ---------- force diagram: true geometry (theta = 20 deg drawn) ----------
def diagram(W=968, H=640):
    t = math.radians(20)
    u = (math.cos(t), -math.sin(t))          # up the incline (svg coords, y down)
    n = (-math.sin(t), -math.cos(t))         # normal to road, away from road (up-left)
    A = (70, 590); L = 860
    C = (A[0] + L*u[0], A[1] + L*u[1])
    P = (A[0] + 500*u[0], A[1] + 500*u[1])   # contact point (car centre on road)
    hw, hh = 95, 70                            # car half width, height
    def pt(s, h):  # point at s along incline from P, h along normal
        return (P[0] + s*u[0] + h*n[0], P[1] + s*u[1] + h*n[1])
    car = [pt(-hw, 14), pt(hw, 14), pt(hw, 14+hh), pt(-hw, 14+hh)]
    G = pt(0, 14+hh/2)
    def arrow(p, d, ln, col, w=7):
        e = (p[0] + d[0]*ln, p[1] + d[1]*ln)
        return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{e[0]:.1f}" y2="{e[1]:.1f}" stroke="{col}" stroke-width="{w}" marker-end="url(#a{col[1:]})"/>', e)
    out = []
    for col in ("#5be49b", "#ff6b9d", "#4fd1ff", "#ffd166"):
        out.append(f'<marker id="a{col[1:]}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
    defs = "<defs>" + "".join(out) + "</defs>"
    s = [defs]
    s.append(f'<polygon points="{A[0]},{A[1]} {C[0]:.1f},{C[1]:.1f} {C[0]:.1f},{A[1]}" fill="#3a3550" stroke="#9aa0c8" stroke-width="4"/>')
    s.append(f'<line x1="20" y1="{A[1]}" x2="{W-20}" y2="{A[1]}" stroke="#9aa0c8" stroke-width="3"/>')
    # base angle theta
    r = 120
    s.append(f'<path d="M{A[0]+r},{A[1]} A{r},{r} 0 0 0 {A[0]+r*u[0]:.1f},{A[1]+r*u[1]:.1f}" fill="none" stroke="#ffd166" stroke-width="4"/>')
    s.append(f'<text x="{A[0]+r+18}" y="{A[1]-14}" font-size="40" fill="#ffd166" font-family="DejaVu Serif" font-style="italic" font-weight="bold">θ</text>')
    # car
    s.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in car) + '" fill="#6c5ce7" stroke="#fff" stroke-width="3" rx="10"/>')
    for sw in (-55, 55):
        w0 = pt(sw, 14)
        s.append(f'<circle cx="{w0[0]:.1f}" cy="{w0[1]:.1f}" r="14" fill="#111" stroke="#fff" stroke-width="3"/>')
    # dashed vertical through G (upwards) for angle between N and vertical
    s.append(f'<line x1="{G[0]:.1f}" y1="{G[1]:.1f}" x2="{G[0]:.1f}" y2="{G[1]-230:.1f}" stroke="#ffffff" stroke-opacity=".6" stroke-width="3" stroke-dasharray="10 8"/>')
    a, eN = arrow(G, n, 220, "#5be49b"); s.append(a)
    a, eW = arrow(G, (0, 1), 190, "#ff6b9d"); s.append(a)
    a, eF = arrow(G, (-u[0], -u[1]), 230, "#4fd1ff"); s.append(a)
    # angle between vertical (up) and N
    r2 = 110
    v1 = (G[0], G[1]-r2); v2 = (G[0] + r2*n[0], G[1] + r2*n[1])
    s.append(f'<path d="M{v1[0]:.1f},{v1[1]:.1f} A{r2},{r2} 0 0 0 {v2[0]:.1f},{v2[1]:.1f}" fill="none" stroke="#ffd166" stroke-width="4"/>')
    bis = math.radians(10); rl = 150
    s.append(f'<text x="{G[0]-rl*math.sin(bis)+2:.1f}" y="{G[1]-rl*math.cos(bis)+12:.1f}" text-anchor="middle" font-size="34" fill="#ffd166" font-family="DejaVu Serif" font-style="italic" font-weight="bold">θ</text>')
    # labels (offset away from lines)
    s.append(f'<text x="{eN[0]-62:.1f}" y="{eN[1]+10:.1f}" font-size="48" fill="#5be49b" font-family="DejaVu Serif" font-style="italic" font-weight="bold">N</text>')
    s.append(f'<text x="{eW[0]+18:.1f}" y="{eW[1]-10:.1f}" font-size="44" fill="#ff6b9d" font-family="Comic" font-weight="bold">mg</text>')
    s.append(f'<text x="{eF[0]-58:.1f}" y="{eF[1]+12:.1f}" font-size="48" fill="#4fd1ff" font-family="DejaVu Serif" font-style="italic" font-weight="bold">f</text>')
    # direction to centre of the curve
    s.append(f'<line x1="330" y1="150" x2="40" y2="150" stroke="#ffd166" stroke-width="6" marker-end="url(#affd166)"/>')
    s.append('<text x="40" y="205" font-size="32" fill="#ffd166" font-family="Comic" font-weight="bold">Centre of curve</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="margin-top:10px">' + "".join(s) + "</svg>"

SQRT_BIG = f"""<span class="rad"><svg viewBox="0 0 46 100" preserveAspectRatio="none"><polyline points="2,58 12,52 24,96 44,1.5" fill="none" stroke="currentColor" stroke-width="4" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg><span class="in">Rg&nbsp;<span class="frac"><span>({MU} + tan {TH})</span><span>(1 − {MU} tan {TH})</span></span></span></span>"""

P1 = f"""{TAG}
<h1 style="font-size:84px;margin-top:50px">Christmas exam-ൽ <span class="y">7-ൽ 5</span> തവണ വന്ന derivation! 🔥</h1>
<h2 style="font-size:64px;margin-top:50px"><span class="c">Banked road</span>-ലെ <span class="g">maximum safe speed</span></h2>
<div class="txt" style="margin-top:50px;font-size:40px">Plus One Christmas Exam-ൽ വന്ന വർഷങ്ങൾ:</div>
<div class="chips"><span>2017</span><span>2018</span><span>2022</span><span>2024</span><span>2025</span></div>
<div class="note" style="margin-top:60px;font-size:40px">⭐ Level road കൂടി ചേർത്താൽ (2019, 2023) — <span class="y">curved road speed 7-ൽ 7 വർഷവും!</span></div>
<div class="swipe">Swipe ചെയ്യൂ →</div>
"""

P2 = f"""{TAG}{PYQ}
<div class="txt" style="color:#fff;font-size:36px;margin-top:18px">A car moves on a road banked at angle {TH}. Mark the normal force <span class="g">N</span> and friction <span class="c">f</span>. Derive the <span class="y">maximum safe speed</span>.</div>
{diagram()}
<div class="txt" style="font-size:30px;margin-top:4px"><span class="g">N</span> — road-ന് perpendicular &nbsp;|&nbsp; <span class="p">mg</span> — താഴേക്ക്<br><span class="c">f</span> — incline-ലൂടെ താഴേക്ക് (max speed-ൽ car പുറത്തേക്ക് തെന്നാൻ നോക്കും)</div>
"""

P3 = f"""{TAG}
<h2>Step 1 · Forces <span class="y">resolve</span> ചെയ്യാം</h2>
<div class="eq"><div class="k">Vertical — net force = 0</div><div class="f">N cos {TH} = mg + f sin {TH} &nbsp;&nbsp;…(1)</div></div>
<div class="eq"><div class="k">Horizontal — centre-ലേക്ക് = centripetal force</div><div class="f">N sin {TH} + f cos {TH} = mv²/R &nbsp;&nbsp;…(2)</div></div>
<div class="eq"><div class="k">Maximum speed-ൽ friction = limiting friction</div><div class="f">f = {MU} N</div></div>
<div class="note">💡 N-ന്റെയും f-ന്റെയും horizontal components ചേർന്നാണ് centripetal force തരുന്നത്.</div>
"""

P4 = f"""{TAG}
<h2>Step 2 · <span class="y">(2) ÷ (1)</span></h2>
<div class="eq"><div class="f">mg = N (cos {TH} − {MU} sin {TH})</div><div class="f">mv²/R = N (sin {TH} + {MU} cos {TH})</div></div>
<div class="eq"><div class="f">v²/(Rg) = <span class="frac"><span>sin {TH} + {MU} cos {TH}</span><span>cos {TH} − {MU} sin {TH}</span></span></div></div>
<div class="txt" style="font-size:31px">മുകളിലും താഴെയും cos {TH} കൊണ്ട് divide ചെയ്താൽ:</div>
<div class="box"><div class="f">v<sub>max</sub> = {SQRT_BIG}</div></div>
"""

P5 = f"""{TAG}
<h2>Special cases <span class="y">⭐</span></h2>
<div class="eq"><div class="k">Friction ഇല്ലെങ്കിൽ ({MU} = 0) — optimum speed</div><div class="f">v<sub>o</sub> = √(Rg tan {TH})</div><div class="k" style="color:#dfe3ff">tyre wear ഏറ്റവും കുറവ്</div></div>
<div class="eq"><div class="k">Level road ({TH} = 0)</div><div class="f">v<sub>max</sub> = √({MU} R g)</div></div>
<div class="eq"><div class="k">Example: R = 300 m, {TH} = 15°, {MU} = 0.2</div><div class="f">v<sub>o</sub> ≈ 28.1 m/s &nbsp;|&nbsp; v<sub>max</sub> ≈ 38.1 m/s</div></div>
<div class="save" style="margin-top:44px;font-size:48px">Save 📌 + Share 📤 + Follow 🔔</div>
<div class="save" style="font-size:38px;color:#dfe3ff;margin-top:12px">Christmas exam-ന് പഠിക്കുന്ന friends-ന് അയക്കൂ!</div>
"""

STB = f"""{TAG}
<h1 style="font-size:54px;margin-top:30px">ഇന്നലത്തെ PYQ — <span class="y">answer recap</span> ✅</h1>
<div class="pyq" style="font-size:32px">Plus One Christmas Exam 2025 · Q27 (5 marks)</div>
<div class="txt" style="font-size:40px;margin-top:30px;color:#fff">Banked road — maximum safe speed</div>
<div class="eq"><div class="f">N cos {TH} = mg + f sin {TH}</div><div class="f">N sin {TH} + f cos {TH} = mv²/R</div><div class="f">f = {MU} N</div></div>
<div class="box" style="margin-top:30px"><div class="f">v<sub>max</sub> = {SQRT_BIG}</div></div>
<div class="eq" style="margin-top:30px"><div class="f">{MU} = 0 → v<sub>o</sub> = √(Rg tan {TH})</div></div>
<div class="save" style="font-size:44px;margin-top:40px">Exam-ന് മുമ്പ് ഒന്നുകൂടി നോക്കൂ 📌</div>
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
