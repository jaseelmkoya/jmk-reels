import asyncio, os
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
.ml{font-family:Comic,Anek}
.wrap{position:absolute;left:70px;right:70px;top:%dpx;bottom:%dpx;display:flex;flex-direction:column}
.tag{align-self:flex-start;font:28px Comic;letter-spacing:2px;color:#ffd166;border:3px solid #ffd166;border-radius:30px;padding:8px 24px}
.num{position:absolute;right:70px;font:30px Comic;color:#8a90b8}
h1{font-family:Comic,AnekX;font-size:84px;line-height:1.28;margin-top:36px}
h2{font-family:Comic,AnekX;font-size:72px;line-height:1.3;margin-top:30px}
.y{color:#ffd166}.c{color:#4fd1ff}.g{color:#5be49b}.o{color:#ff9f43}.p{color:#ff6b9d}
.sub{font-family:Comic,AnekS;font-size:44px;line-height:1.5;color:#dfe3ff;margin-top:24px}
.step{display:flex;gap:26px;align-items:flex-start;margin-top:44px}
.main{flex:1;display:flex;flex-direction:column;justify-content:center}
.dot{flex:none;width:72px;height:72px;border-radius:50%%;background:#4fd1ff;color:#090e26;font:44px Comic;display:flex;align-items:center;justify-content:center}
.st{font-family:Comic,AnekS;font-size:50px;line-height:1.45}
.eq{font:60px Comic;color:#ffd166;background:rgba(255,209,102,.1);border:3px dashed #ffd166;border-radius:22px;padding:16px 30px;margin-top:30px;align-self:center}
.card{background:rgba(255,255,255,.06);border:3px solid rgba(79,209,255,.45);border-radius:28px;padding:26px 32px;margin-top:30px}
.q{font-family:Comic,AnekX;font-size:52px;color:#ff9f43;line-height:1.35}
.a{font-family:Comic,AnekS;font-size:47px;line-height:1.45;margin-top:10px}
.brand{position:absolute;left:0;right:0;bottom:%dpx;display:flex;justify-content:center;gap:30px}
.brand span{display:flex;align-items:center;border:3px solid;border-radius:30px;padding:8px 24px;font:32px Comic}
.ico{display:inline-block;width:34px;height:34px;background:currentColor;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;margin-right:12px}
.ig{color:#ff9fc4}.yt{color:#ff8a7a}
"""
FOOT = """<div class="brand"><span class="ig"><i class="ico" style="-webkit-mask-image:url(icons/instagram-white.png)"></i>@jmk.space</span>
<span class="yt"><i class="ico" style="-webkit-mask-image:url(icons/youtube-white.png)"></i>JMK Space</span></div>"""

CSS2 = """.pyq{align-self:flex-start;margin-top:18px;font:30px Comic;color:#090e26;background:#5be49b;border-radius:30px;padding:8px 24px}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:26px}
.opt{background:rgba(255,255,255,.07);border:3px solid rgba(79,209,255,.5);border-radius:24px;padding:18px 24px;font:46px Comic;display:flex;align-items:center;gap:18px}
.opt b{flex:none;width:58px;height:58px;border-radius:50%;background:#ffd166;color:#090e26;display:flex;align-items:center;justify-content:center;font:38px Comic}
.opt.ok{border-color:#5be49b;background:rgba(91,228,155,.18)}"""

CSS3 = "sub{font-size:.6em;vertical-align:-0.25em;line-height:0}"

TAG = '<div class="tag" style="font-size:26px">PLUS TWO PHYSICS · DUAL NATURE OF RADIATION AND MATTER</div>'

def art_q(w=560):
    s = ''
    # lamp (top-left)
    s += '<circle cx="90" cy="80" r="46" fill="#ffe9a8" stroke="#ffd166" stroke-width="6"/>'
    s += '<rect x="72" y="126" width="36" height="26" rx="5" fill="#8a90b8"/>'
    # wavy light rays to the plate
    import math
    for (x1,y1,x2,y2) in ((150,100,300,250),(140,140,250,262),(160,60,350,236)):
        L = math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L,(y2-y1)/L; nx,ny=-uy,ux
        pts=[]; n=60
        for k in range(n+1):
            t=k/n*(L-22); a=10*math.sin(t/12)
            pts.append(f"{x1+ux*t+nx*a:.1f} {y1+uy*t+ny*a:.1f}")
        s += f'<path d="M{" L".join(pts)}" fill="none" stroke="#ffd166" stroke-width="5"/>'
        tx,ty=x1+ux*L,y1+uy*L
        s += f'<path d="M{tx:.1f} {ty:.1f} L{tx-ux*22+nx*11:.1f} {ty-uy*22+ny*11:.1f} L{tx-ux*22-nx*11:.1f} {ty-uy*22-ny*11:.1f} Z" fill="#ffd166"/>'
    # metal plate
    s += '<rect x="200" y="270" width="300" height="26" rx="4" fill="#b8c0d8"/>'
    s += '<text x="350" y="338" text-anchor="middle" font-family="Comic" font-size="30" fill="#dfe3ff">metal plate</text>'
    # emitted electrons going up-right
    for (sx0,ex,ey) in ((350,395,170),(380,455,200),(430,510,238)):
        s += f'<line x1="{sx0}" y1="268" x2="{ex}" y2="{ey}" stroke="#5be49b" stroke-width="4" stroke-dasharray="8 6"/>'
        s += f'<circle cx="{ex}" cy="{ey}" r="22" fill="#5be49b"/>'
        s += f'<text x="{ex}" y="{ey+9}" text-anchor="middle" font-family="Comic" font-size="24" fill="#090e26">e⁻</text>'
    return f'<svg width="{w}" height="{int(w*350/560)}" viewBox="0 0 560 350" style="align-self:center;flex:none;margin-top:10px">{s}</svg>'

S1 = f"""{TAG}
<h1 style="font-size:70px;margin-top:22px">Light-ന്റെ <span class="y">intensity</span> ഇരട്ടിയാക്കിയാൽ? 💡</h1>
<div class="sub" style="font-size:42px;margin-top:6px;color:#fff;line-height:1.35">Frequency മാറ്റാതെ intensity 2 മടങ്ങാക്കിയാൽ <span class="c">stopping potential (V<sub>0</sub>)</span> എന്താകും?</div>
{art_q(580)}
<div class="opts" style="margin-top:6px">
<div class="opt"><b>A</b>ഇരട്ടിയാകും</div><div class="opt"><b>B</b>പകുതിയാകും</div>
<div class="opt"><b>C</b>മാറില്ല</div><div class="opt"><b>D</b>പൂജ്യമാകും</div></div>
<div class="sub" style="text-align:center;margin-top:12px;font-size:38px;line-height:1.3">Comment ചെയ്യൂ 👇<br>ഉത്തരം നാളെ രാവിലെ <span class="y">story</span>-യിൽ</div>"""

GRAPH = open(os.path.join(D,'graph.svg')).read()
STB = f"""{TAG}
<h1 style="margin-top:24px;font-size:72px">ഇന്നലത്തെ quiz-ന്റെ <span class="y">ഉത്തരം</span> ✅</h1>
<div class="opt ok" style="margin-top:20px;font-size:60px;align-self:center;padding:22px 44px"><b style="width:76px;height:76px;font-size:48px">C</b><span>V<sub>0</sub> മാറില്ല</span></div>
{GRAPH}
<div class="eq" style="font-size:56px">eV<sub>0</sub> = hν − φ<sub>0</sub></div>
<div class="sub" style="text-align:center;font-size:42px;margin-top:22px">V<sub>0</sub> depend ചെയ്യുന്നത് <span class="y">frequency (ν)</span>-യിൽ മാത്രം. Intensity കൂടിയാൽ <span class="o">photocurrent</span> മാത്രം കൂടും.</div>"""

JOBS = [("post1", S1, 1350, 60, 130, 45), ("storyB", STB, 1920, 250, 300, 270)]

def page(body, h, top, bot, fb):
    return f"<html><head><meta charset='utf-8'><style>{CSS % (h, top, bot, fb)}{CSS2}{CSS3}</style></head><body><div class='wrap'>{body}</div>{FOOT}</body></html>"

JOBS = [("post1", S1, 1350, 60, 130, 45), ("storyB", STB, 1920, 250, 300, 270)]

async def main():
    os.makedirs(f"{D}/out", exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        for name, body, h, top, bot, fb in JOBS:
            pg = await b.new_page(viewport={"width": 1080, "height": h})
            open(f"{D}/{name}.html", "w").write(page(body, h, top, bot, fb))
            await pg.goto(f"file://{D}/{name}.html"); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f"{D}/out/{name}.png"); await pg.close()
        await b.close()
asyncio.run(main())
