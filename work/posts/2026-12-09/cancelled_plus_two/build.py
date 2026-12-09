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
TAG = '<div class="tag">PLUS TWO PHYSICS · ELECTROMAGNETIC INDUCTION</div>'
PYQ = '<div class="pyq">PYQ · Plus Two Christmas Exam 2025 · Q26 (5 marks)</div>'
EPS = '<span class="gr">ε</span>'
PHI = '<span class="gr">Φ</span>'
L='<span class="vr">l</span>'; V='<span class="vr">v</span>'; X='<span class="vr">x</span>'; MI='<span class="mx">−</span>'; TI='<span class="mx">×</span>'

# ---------- NCERT Fig 6.10 style: closed end RS on the left, rod PQ moving LEFT ----------
def diagram(W=968, H=600, small=False):
    top, bot = 130, 450          # rails (y)
    xL, xR, xrod = 150, 860, 620 # closed end SR, rail ends, rod PQ
    s = ['<defs><marker id="av" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#ffd166"/></marker>'
         '<marker id="ad" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="#dfe3ff"/></marker></defs>']
    # B crosses (into the page), kept off lines
    for x in range(200, 860, 80):
        for y in range(185, 420, 66):
            if abs(x - xrod) < 40: continue
            s.append(f'<text x="{x}" y="{y+12}" text-anchor="middle" font-size="34" fill="#7f86b8" font-family="DejaVu Sans" font-weight="bold">×</text>')
    # rails + closed end
    s.append(f'<polyline points="{xR},{top} {xL},{top} {xL},{bot} {xR},{bot}" fill="none" stroke="#9aa0c8" stroke-width="8"/>')
    # rod PQ
    s.append(f'<line x1="{xrod}" y1="{top-22}" x2="{xrod}" y2="{bot+22}" stroke="#ff9f43" stroke-width="16" stroke-linecap="round"/>')
    F = 'font-family="Comic" font-weight="bold"'
    s.append(f'<text x="{xL-46}" y="{top+12}" font-size="40" fill="#fff" {F}>S</text>')
    s.append(f'<text x="{xL-46}" y="{bot+14}" font-size="40" fill="#fff" {F}>R</text>')
    s.append(f'<text x="{xrod+22}" y="{top-30}" font-size="40" fill="#ff9f43" {F}>P</text>')
    s.append(f'<text x="{xrod+22}" y="{bot+54}" font-size="40" fill="#ff9f43" {F}>Q</text>')
    # velocity arrow (to the left) above the top rail
    s.append(f'<line x1="{xrod-30}" y1="{top-62}" x2="{xrod-230}" y2="{top-62}" stroke="#ffd166" stroke-width="7" marker-end="url(#av)"/>')
    s.append(f'<text x="{xrod-130}" y="{top-80}" text-anchor="middle" font-size="44" fill="#ffd166" font-family="DejaVu Serif" font-style="italic" font-weight="bold">v</text>')
    # x dimension (R to Q) below bottom rail
    yd = bot + 70
    s.append(f'<line x1="{xL+6}" y1="{yd}" x2="{xrod-6}" y2="{yd}" stroke="#dfe3ff" stroke-width="3" marker-start="url(#ad)" marker-end="url(#ad)"/>')
    s.append(f'<text x="{(xL+xrod)/2}" y="{yd+44}" text-anchor="middle" font-size="40" fill="#dfe3ff" font-family="DejaVu Serif" font-style="italic" font-weight="bold">x</text>')
    # l dimension right of the rail ends
    xd = xR + 50
    s.append(f'<line x1="{xd}" y1="{top+6}" x2="{xd}" y2="{bot-6}" stroke="#dfe3ff" stroke-width="3" marker-start="url(#ad)" marker-end="url(#ad)"/>')
    s.append(f'<text x="{xd+16}" y="{(top+bot)/2+14}" font-size="42" fill="#dfe3ff" font-family="DejaVu Serif" font-style="italic" font-weight="bold">l</text>')
    # B legend
    s.append(f'<text x="{W-20}" y="44" text-anchor="end" font-size="32" fill="#4fd1ff" {F}><tspan font-family="DejaVu Sans">×</tspan> B — page-ന് ഉള്ളിലേക്ക്</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="margin-top:10px">' + "".join(s) + "</svg>"

P1 = f"""{TAG}
<h1 style="font-size:80px;margin-top:50px">Plus Two Christmas exam-ൽ <span class="y">7-ൽ 4</span> തവണ വന്ന derivation! 🔥</h1>
<h2 style="font-size:66px;margin-top:50px"><span class="c">Motional emf</span> — <span class="g">{EPS} = B{L}{V}</span></h2>
<div class="txt" style="margin-top:50px;font-size:40px">Plus Two Christmas Exam-ൽ വന്ന വർഷങ്ങൾ:</div>
<div class="chips"><span>2017</span><span>2018</span><span>2022</span><span>2025</span></div>
<div class="note" style="margin-top:60px;font-size:40px">✈️ 2025-ലെ twist: <span class="y">വിമാനത്തിന്റെ ചിറകുകൾക്കിടയിൽ emf ഉണ്ടാകുമോ?</span></div>
<div class="swipe">Swipe ചെയ്യൂ →</div>
"""

P2 = f"""{TAG}{PYQ}
<div class="txt" style="color:#fff;font-size:38px;margin-top:20px">What is <span class="y">motional emf</span>? Derive its expression with a diagram. Is an emf produced across the wings of a plane flying over the earth?</div>
{diagram()}
<div class="txt" style="font-size:32px;margin-top:10px">Conductor PQ, uniform <span class="c">B</span>-ൽ <span class="y">{V}</span> velocity-യിൽ നീങ്ങുമ്പോൾ അതിന്റെ അറ്റങ്ങൾക്കിടയിൽ ഉണ്ടാകുന്ന emf = <span class="g">motional emf</span></div>
"""

P3 = f"""{TAG}
<h2>Derivation · <span class="y">Flux</span> method</h2>
<div class="eq"><div class="k">Loop PQRS-ന്റെ area = {L}{X}</div><div class="f">{PHI}<sub>B</sub> = B{L}{X}</div></div>
<div class="eq"><div class="k">Faraday's law</div><div class="f">{EPS} = {MI}d{PHI}<sub>B</sub>/dt = {MI}B{L}(d{X}/dt)</div></div>
<div class="eq"><div class="k">Rod ഇടത്തോട്ട് നീങ്ങുന്നു → {X} കുറയുന്നു</div><div class="f">d{X}/dt = {MI}{V}</div></div>
<div class="box"><div class="f">{EPS} = B{L}{V}</div></div>
<div class="note" style="font-size:34px">💡 Lorentz force വഴിയും:<br>F = q{V}B → W = F {TI} {L} = q{V}B{L} → {EPS} = W/q = B{L}{V}</div>
"""

P4 = f"""{TAG}
<h2>✈️ Plane-ന്റെ ചിറകുകൾക്കിടയിൽ emf? <span class="g">ഉണ്ട്!</span></h2>
<div class="txt" style="font-size:37px">ചിറകുകൾ (conductor) Earth-ന്റെ magnetic field-ന്റെ <span class="y">vertical component B<sub>V</sub></span> cut ചെയ്യുന്നു:</div>
<div class="box"><div class="f">{EPS} = B<sub>V</sub>&thinsp;{L}{V}</div></div>
<div class="txt" style="font-size:34px">{L} = wing span, {V} = plane-ന്റെ speed</div>
<div class="eq"><div class="k">PYQ · Plus Two Christmas Exam 2017 · Q16 (4 marks)</div><div class="txt" style="font-size:33px;margin-top:4px;color:#fff">10 m horizontal wire, 5 m/s-ൽ താഴേക്ക് വീഴുന്നു → cut ചെയ്യുന്നത് B<sub>H</sub> = 0.30 {TI} 10<sup>−4</sup> T</div><div class="f">{EPS} = 0.30{TI}10<sup>−4</sup> {TI} 10 {TI} 5 = <span class="g">1.5 {TI} 10<sup>−3</sup> V</span></div></div>
<div class="note" style="font-size:34px">🧭 Magnetic equator-ൽ B<sub>V</sub> = 0 → അവിടെ നിരപ്പായി പറക്കുന്ന plane-ന്റെ wings-ൽ emf ഇല്ല!</div>
"""

P5 = f"""{TAG}
<h2>Exam-ൽ എഴുതേണ്ട <span class="y">key points</span> ⭐</h2>
<div class="eq"><div class="k">Motional emf</div><div class="f">{EPS} = B{L}{V}</div><div class="k" style="color:#dfe3ff">B, {L}, {V} പരസ്പരം perpendicular ആകുമ്പോൾ</div></div>
<div class="eq"><div class="k">Diagram-ൽ mark ചെയ്യുക</div><div class="txt" style="font-size:34px;margin-top:2px;color:#fff">B ({TI}), {V}, {L}, {X}, PQRS loop</div></div>
<div class="eq"><div class="k">Plane over Earth</div><div class="f" style="font-size:44px">{EPS} = B<sub>V</sub>&thinsp;{L}{V}</div></div>
<div class="save" style="margin-top:40px;font-size:48px">Save 📌 + Share 📤 + Follow 🔔</div>
<div class="save" style="font-size:38px;color:#dfe3ff;margin-top:12px">Christmas exam-ന് പഠിക്കുന്ന friends-ന് അയക്കൂ!</div>
"""

STB = f"""{TAG}
<h1 style="font-size:54px;margin-top:30px">ഇന്നലത്തെ PYQ — <span class="y">answer recap</span> ✅</h1>
<div class="pyq" style="font-size:32px">Plus Two Christmas Exam 2025 · Q26 (5 marks)</div>
<div class="txt" style="font-size:40px;margin-top:30px;color:#fff">Motional emf — derivation</div>
<div class="eq"><div class="f">{PHI}<sub>B</sub> = B{L}{X}</div><div class="f">{EPS} = {MI}d{PHI}<sub>B</sub>/dt = {MI}B{L}(d{X}/dt)</div><div class="f">d{X}/dt = {MI}{V}</div></div>
<div class="box" style="margin-top:30px"><div class="f">{EPS} = B{L}{V}</div></div>
<div class="eq" style="margin-top:30px"><div class="k">✈️ Plane over Earth: emf ഉണ്ട്</div><div class="f">{EPS} = B<sub>V</sub>&thinsp;{L}{V}</div></div>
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
