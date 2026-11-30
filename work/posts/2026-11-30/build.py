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

TAG = '<div class="tag">PLUS TWO PHYSICS · ELECTRIC CHARGES AND FIELDS</div>'
PYQ = '<div class="pyq">PYQ · Plus Two Christmas Exam 2025 · Q4 (1 mark)</div>'

def fr(n, d):
    return f'<span class="fr"><span class="nu">{n}</span><span class="de">{d}</span></span>'

def art(w=760):
    ch=[(250,150,'−q','#4fd1ff'),(470,95,'+2q','#ff6b9d'),(330,265,'−3q','#4fd1ff'),(590,225,'+5q','#ff6b9d')]
    s=''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/><text x="{x+26}" y="{y+14}" font-family="Comic" font-size="46" fill="{c}">{t}</text>' for x,y,t,c in ch)
    return f"""<svg width="{w}" height="{int(w*385/860)}" viewBox="0 0 860 385" style="align-self:center;flex:none;margin-top:10px">
<rect x="10" y="5" width="840" height="375" rx="36" fill="rgba(79,209,255,.16)" stroke="#4fd1ff" stroke-width="3"/>
<text x="40" y="52" font-family="Comic" font-size="34" fill="#4fd1ff">water (εᵣ = 80)</text>
<g transform="translate(64,52) scale(0.85)">
<path d="M150 180 C150 60 330 30 470 40 C640 50 760 110 740 200 C720 300 560 330 400 325 C240 320 150 290 150 180 Z" fill="none" stroke="#ffd166" stroke-width="7" stroke-dasharray="18 10"/>
{s}
</g>
<text x="825" y="362" text-anchor="end" font-family="Comic" font-size="30" fill="#ffd166">closed surface</text>
</svg>"""

CSS2 = """.pyq{align-self:flex-start;margin-top:18px;font:30px Comic;color:#090e26;background:#5be49b;border-radius:30px;padding:8px 24px}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:26px}
.opt{background:rgba(255,255,255,.07);border:3px solid rgba(79,209,255,.5);border-radius:24px;padding:18px 24px;font:46px Comic;display:flex;align-items:center;gap:18px}
.opt b{flex:none;width:58px;height:58px;border-radius:50%;background:#ffd166;color:#090e26;display:flex;align-items:center;justify-content:center;font:38px Comic}
.opt.ok{border-color:#5be49b;background:rgba(91,228,155,.18)}"""

CSS3 = """.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.05;margin:0 4px}
.fr .nu{border-bottom:4px solid currentColor;padding:0 8px 4px}.fr .de{padding:4px 8px 0}"""

S1 = f"""{TAG}{PYQ}
<h1 style="font-size:66px;margin-top:24px">Gauss's law: Christmas exam-ൽ <span class="y">7-ൽ 5</span> തവണ! ⚡</h1>
<div class="sub" style="font-size:42px;margin-top:12px;color:#fff;line-height:1.4">എല്ലാം <span class="c">water</span>-ൽ (εᵣ = 80) ആണ്. Closed surface-ലൂടെ ആകെ <span class="c">electric flux</span> എത്ര?</div>
{art(520)}
<div class="opts" style="margin-top:14px">
<div class="opt"><b>A</b>{fr('3q','ε₀')}</div><div class="opt"><b>B</b>{fr('11q','80ε₀')}</div>
<div class="opt"><b>C</b>{fr('3q','80ε₀')}</div><div class="opt"><b>D</b>{fr('240q','ε₀')}</div></div>
<div class="sub" style="text-align:center;margin-top:18px;font-size:40px;line-height:1.35">Comment ചെയ്യൂ 👇<br>ഉത്തരം നാളെ രാവിലെ <span class="y">story</span>-യിൽ</div>"""

STB = f"""{TAG}{PYQ}
<h1 style="margin-top:24px;font-size:72px">ഇന്നലത്തെ quiz-ന്റെ <span class="y">ഉത്തരം</span> ✅</h1>
<div class="opt ok" style="margin-top:20px;font-size:60px;align-self:center;padding:22px 44px"><b style="width:76px;height:76px;font-size:48px">C</b>{fr('3q','80ε₀')}</div>
{art(620)}
<div class="sub" style="text-align:center;font-size:46px">q<sub>enc</sub> = −q + 2q − 3q + 5q = <span class="g">3q</span></div>
<div class="eq">φ = {fr('q<sub>enc</sub>','ε₀ εᵣ')} = {fr('3q','80ε₀')}</div>
<div class="sub" style="text-align:center;font-size:42px;margin-top:20px">Charges sign-ഓടെ കൂട്ടണം. Surface മുഴുവൻ water-ൽ ആയതുകൊണ്ട് ε₀-ന് പകരം <span class="c">ε₀εᵣ</span>.</div>"""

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
