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
.wrap{position:absolute;left:56px;right:56px;top:%dpx;bottom:%dpx;display:flex;flex-direction:column}
.tag{align-self:flex-start;font:26px Comic;letter-spacing:2px;color:#ffd166;border:3px solid #ffd166;border-radius:30px;padding:10px 22px}
h1{font-family:Comic,AnekX;font-size:52px;line-height:1.2;margin-top:16px}
.gr{font-family:"DejaVu Serif","DejaVu Math TeX Gyre",serif;font-style:italic;font-weight:bold}
.sep{display:inline-block;width:3px;height:34px;background:rgba(79,209,255,.55);margin:0 22px;vertical-align:middle}
.y{color:#ffd166}.c{color:#4fd1ff}.g{color:#5be49b}.o{color:#ff9f43}.p{color:#ff6b9d}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:22px}
.card{background:rgba(255,255,255,.06);border:3px solid rgba(79,209,255,.4);border-radius:24px;padding:7px 22px}
.card.w{grid-column:1 / span 2}
.k{font-family:Comic,AnekS;font-size:28px;color:#ff9f43;line-height:1.25}
.f{font:36px Comic;color:#ffd166;margin-top:2px;line-height:1.25}
.n{font-family:Comic,AnekS;font-size:27px;color:#dfe3ff;line-height:1.35;margin-top:4px}
.fav{margin-top:22px;background:rgba(91,228,155,.14);border:3px dashed #5be49b;border-radius:22px;padding:8px 20px;font-family:Comic,AnekS;font-size:28px;line-height:1.4}
.save{text-align:center;font-family:Comic,AnekX;font-size:40px;margin-top:20px}
.brand{position:absolute;left:0;right:0;bottom:%dpx;display:flex;justify-content:center;gap:30px}
.brand span{display:flex;align-items:center;border:3px solid;border-radius:30px;padding:8px 24px;font:32px Comic}
.ico{display:inline-block;width:34px;height:34px;background:currentColor;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;margin-right:12px}
.ig{color:#ff9fc4}.yt{color:#ff8a7a}
"""
FOOT = """<div class="brand"><span class="ig"><i class="ico" style="-webkit-mask-image:url(icons/instagram-white.png)"></i>@jmk.space</span>
<span class="yt"><i class="ico" style="-webkit-mask-image:url(icons/youtube-white.png)"></i>JMK Space</span></div>"""

TAG = '<div class="tag">PLUS ONE PHYSICS · MOTION IN A STRAIGHT LINE</div>'

P1 = f"""{TAG}
<h1>എല്ലാ <span class="y">formulas</span> ഒറ്റ നോട്ടത്തിൽ 📌</h1>
<div class="grid">
<div class="card"><div class="k">Velocity</div><div class="f">v<sub>av</sub> = Δx/Δt<span class="sep"></span>v = dx/dt</div><div class="n">Average speed = path length / time</div></div>
<div class="card"><div class="k">Acceleration</div><div class="f">a = dv/dt</div><div class="n">SI unit: m s<sup>−2</sup></div></div>
<div class="card w"><div class="k">Graphs</div><div class="n" style="font-size:30px">x–t slope = <span class="c">velocity</span><span class="sep"></span>v–t slope = <span class="c">acceleration</span><br>v–t graph-ന് താഴെയുള്ള area = <span class="g">displacement</span></div></div>
<div class="card w"><div class="k">Equations of motion (uniform acceleration)</div><div class="f">v = u + at<span class="sep"></span>s = ut + ½at²<span class="sep"></span>v² = u² + 2as</div></div>
<div class="card"><div class="k">nth second-ലെ displacement</div><div class="f">s<sub>n</sub> = u + a(2n − 1)/2</div><div class="n">uniform acceleration-ൽ</div></div>
<div class="card"><div class="k">Stopping distance (retardation a)</div><div class="f">s = u²/2a</div><div class="n">u ഇരട്ടി → s <span style="white-space:nowrap">4 മടങ്ങ്</span></div></div>
<div class="card"><div class="k">Vertically up (speed u)</div><div class="f">H = u²/2g<span class="sep"></span>T = 2u/g</div><div class="n">H = max height, T = total time<br>Top-ൽ v = 0, പക്ഷേ a = g ⬇</div></div>
<div class="card"><div class="k">Relative velocity</div><div class="f">v<sub>AB</sub> = v<sub>A</sub> − v<sub>B</sub></div><div class="n"><span style="white-space:nowrap">B-യെ അപേക്ഷിച്ച്</span> <span style="white-space:nowrap">A-യുടെ velocity</span></div></div>
</div>
<div class="fav">⭐ v–t graph-ൽ നിന്ന് equations derive ചെയ്യൽ: Plus One Christmas Exam <span class="y">2017, 2018, 2022, 2023, 2024, 2025</span> — 7-ൽ 6 തവണ!</div>
<div class="save">Save ചെയ്തു വെച്ചോ 📌</div>
"""

STB = """<div class="tag">PLUS ONE PHYSICS · MOTION IN A STRAIGHT LINE</div>
<h1 style="font-size:78px;margin-top:30px">ഇന്നലത്തെ post <span class="y">miss</span> ചെയ്തോ? 👀</h1>
<img src="out/post1.png" style="width:560px;align-self:center;margin-top:30px;border-radius:26px;border:5px solid #ffd166;box-shadow:0 0 50px rgba(255,209,102,.35)">
<div class="save" style="font-size:52px;margin-top:34px"><span class="y">Full formula card</span> 📌</div>
<div class="save" style="font-size:42px;margin-top:14px;color:#dfe3ff">Profile-ൽ പോയി save ചെയ്യൂ!</div>"""

def page(body, h, top, bot, fb):
    return f"<html><head><meta charset='utf-8'><style>{CSS % (h, top, bot, fb)}</style></head><body><div class='wrap'>{body}</div>{FOOT}</body></html>"

JOBS = [("post1", P1, 1350, 44, 110, 34), ("storyB", STB, 1920, 250, 300, 270)]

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
