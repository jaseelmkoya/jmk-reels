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

TAG = '<div class="tag">PLUS ONE PHYSICS · ROTATIONAL MOTION</div>'
PYQ = '<div class="pyq">PYQ · Plus One Christmas Exam 2019 · Q2 (1 mark)</div>'

def fr(n, d):
    return f'<span class="fr"><span class="nu">{n}</span><span class="de">{d}</span></span>'

def fig(cx, arms, spin=1, label=''):
    # stick dancer on a turntable, vertical dashed rotation axis
    s = f'<line x1="{cx}" y1="8" x2="{cx}" y2="372" stroke="#8a90b8" stroke-width="3" stroke-dasharray="10 8"/>'
    s += f'<ellipse cx="{cx}" cy="340" rx="95" ry="20" fill="rgba(79,209,255,.18)" stroke="#4fd1ff" stroke-width="4"/>'
    s += f'<circle cx="{cx}" cy="62" r="28" fill="none" stroke="#fff" stroke-width="7"/>'
    s += f'<line x1="{cx}" y1="90" x2="{cx}" y2="230" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
    s += f'<path d="M{cx} 230 L{cx-38} 325 M{cx} 230 L{cx+38} 325" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>'
    if arms == 'out':
        s += f'<line x1="{cx-150}" y1="120" x2="{cx+150}" y2="120" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
        s += f'<circle cx="{cx-150}" cy="120" r="9" fill="#fff"/><circle cx="{cx+150}" cy="120" r="9" fill="#fff"/>'
    else:
        s += f'<path d="M{cx} 118 L{cx-42} 160 L{cx} 178 M{cx} 118 L{cx+42} 160 L{cx} 178" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    # rotation arrow(s): front arc of an ellipse round the waist, left -> right
    for k in range(spin):
        y = 200 + 26*k
        s += f'<path d="M{cx-80} {y} A80 22 0 0 0 {cx+66} {y+12}" fill="none" stroke="#ffd166" stroke-width="6"/>'
        s += f'<path d="M{cx+80} {y+5} L{cx+56} {y+2} L{cx+68} {y+24} Z" fill="#ffd166"/>'
    if label:
        s += f'<text x="{cx}" y="410" text-anchor="middle" font-family="Comic" font-size="38" fill="#ffd166">{label}</text>'
    return s

CSS2 = """.pyq{align-self:flex-start;margin-top:18px;font:30px Comic;color:#090e26;background:#5be49b;border-radius:30px;padding:8px 24px}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:26px}
.opt{background:rgba(255,255,255,.07);border:3px solid rgba(79,209,255,.5);border-radius:24px;padding:18px 24px;font:46px Comic;display:flex;align-items:center;gap:18px}
.opt b{flex:none;width:58px;height:58px;border-radius:50%;background:#ffd166;color:#090e26;display:flex;align-items:center;justify-content:center;font:38px Comic}
.opt.ok{border-color:#5be49b;background:rgba(91,228,155,.18)}"""

CSS3 = """.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.05;margin:0 4px}
.fr .nu{border-bottom:4px solid currentColor;padding:0 8px 4px}.fr .de{padding:4px 8px 0}"""


def art_q(w=620):
    s = fig(300, 'out', 1)
    # pull-in arrows above each arm, pointing towards the body
    for x1, x2 in ((150, 230), (450, 370)):
        s += f'<line x1="{x1}" y1="88" x2="{x2}" y2="88" stroke="#ff6b9d" stroke-width="6"/>'
        d = 1 if x2 > x1 else -1
        s += f'<path d="M{x2+d*14} 88 L{x2-d*6} 76 L{x2-d*6} 100 Z" fill="#ff6b9d"/>'
    s += '<text x="300" y="410" text-anchor="middle" font-family="Comic" font-size="36" fill="#ff6b9d">കൈകൾ ശരീരത്തോട് ചേർക്കുന്നു</text>'
    return f'<svg width="{w}" height="{int(w*420/600)}" viewBox="0 0 600 420" style="align-self:center;flex:none;margin-top:14px">{s}</svg>'

def art_b(w=900):
    s = fig(215, 'out', 1, 'I വലുത് · ω കുറവ്')
    s += fig(645, 'in', 2, 'I ചെറുത് · ω കൂടുതൽ')
    s += '<path d="M395 190 L455 190" stroke="#5be49b" stroke-width="7"/><path d="M475 190 L450 176 L450 204 Z" fill="#5be49b"/>'
    return f'<svg width="{w}" height="{int(w*420/860)}" viewBox="0 0 860 420" style="align-self:center;flex:none;margin-top:16px">{s}</svg>'

S1 = f"""{TAG}{PYQ}
<h1 style="font-size:64px;margin-top:22px">Christmas exam-ൽ <span class="y">7-ൽ 5</span> തവണ വന്ന topic! 💃</h1>
<div class="sub" style="font-size:42px;margin-top:6px;color:#fff;line-height:1.35">Spin ചെയ്യുന്ന dancer കൈകൾ ശരീരത്തോട് ചേർത്താൽ <span class="c">angular speed (ω)</span>?</div>
{art_q(470)}
<div class="opts" style="margin-top:10px">
<div class="opt"><b>A</b>കുറയും</div><div class="opt"><b>B</b>കൂടും</div>
<div class="opt"><b>C</b>മാറില്ല</div><div class="opt"><b>D</b>പൂജ്യമാകും</div></div>
<div class="sub" style="text-align:center;margin-top:12px;font-size:38px;line-height:1.3">Comment ചെയ്യൂ 👇<br>ഉത്തരം നാളെ രാവിലെ <span class="y">story</span>-യിൽ</div>"""

STB = f"""{TAG}{PYQ}
<h1 style="margin-top:24px;font-size:72px">ഇന്നലത്തെ quiz-ന്റെ <span class="y">ഉത്തരം</span> ✅</h1>
<div class="opt ok" style="margin-top:20px;font-size:60px;align-self:center;padding:22px 44px"><b style="width:76px;height:76px;font-size:48px">B</b>ω കൂടും</div>
{art_b(900)}
<div class="eq" style="font-size:54px">L = Iω = constant → I₁ω₁ = I₂ω₂</div>
<div class="sub" style="text-align:center;font-size:44px;margin-top:22px">External torque ഇല്ല → <span class="c">angular momentum</span> conserve ചെയ്യും. കൈ ചേർക്കുമ്പോൾ <span class="g" style="white-space:nowrap">I കുറയും</span>, അതുകൊണ്ട് <span class="y">ω കൂടും</span>.</div>"""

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
