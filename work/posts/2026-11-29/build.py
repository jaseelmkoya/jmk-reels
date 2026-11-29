import asyncio, os, math, shutil
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__))
# Rebuild: run this file (copies fonts from tools/fonts, renders to out/).
FONTS = os.path.join(D, "../../../tools/fonts")
for f in ["AnekMalayalam-Bold.ttf", "AnekMalayalam-ExtraBold.ttf", "AnekMalayalam-SemiBold.ttf", "comic-neue-latin-700-normal.ttf"]:
    if not os.path.exists(f"{D}/{f}"): shutil.copy(f"{FONTS}/{f}", D)

CSS = """
@font-face{font-family:Anek;src:url(AnekMalayalam-Bold.ttf)}
@font-face{font-family:AnekX;src:url(AnekMalayalam-ExtraBold.ttf)}
@font-face{font-family:AnekS;src:url(AnekMalayalam-SemiBold.ttf)}
@font-face{font-family:Comic;src:url(comic-neue-latin-700-normal.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%dpx;background:linear-gradient(170deg,#05060f 0%%,#1a0f3a 100%%);
 color:#fff;font-family:Comic,Anek,sans-serif;position:relative;overflow:hidden}
.wrap{position:absolute;left:70px;right:70px;top:%dpx;bottom:%dpx;display:flex;flex-direction:column}
.tag{align-self:flex-start;font:28px Comic;letter-spacing:2px;color:#ffd166;border:3px solid #ffd166;border-radius:30px;padding:8px 24px}
.num{position:absolute;right:0;top:12px;font:30px Comic;color:#8a90b8}
h1{font-family:Comic,AnekX;font-size:80px;line-height:1.28;margin-top:30px}
h2{font-family:Comic,AnekX;font-size:62px;line-height:1.3;margin-top:26px}
.y{color:#ffd166}.c{color:#4fd1ff}.g{color:#5be49b}.o{color:#ff9f43}.p{color:#ff6b9d}
.sub{font-family:Comic,AnekS;font-size:44px;line-height:1.5;color:#dfe3ff;margin-top:20px}
.main{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:16px}
.card{border-radius:26px;padding:24px 30px;margin-top:24px;display:flex;align-items:center;gap:26px}
.card .em{font-size:76px;flex:none}
.card .t{font-family:Comic,AnekS;font-size:44px;line-height:1.4}
.card .big{font:58px Comic}
.cold{background:rgba(79,209,255,.12);border:3px solid #4fd1ff}
.hot{background:rgba(255,159,67,.14);border:3px solid #ff9f43}
.eq{font-family:Comic,AnekS;font-size:46px;color:#ffd166;background:rgba(255,209,102,.1);border:3px dashed #ffd166;border-radius:22px;padding:14px 30px;margin-top:30px;align-self:center;text-align:center;line-height:1.4}
.ans{background:rgba(91,228,155,.12);border:3px solid #5be49b;border-radius:26px;padding:26px 30px;margin-top:26px;font-family:Comic,AnekS;font-size:44px;line-height:1.45}
.exam{align-self:center;margin-top:26px;font:30px Comic;color:#090e26;background:#ffd166;border-radius:30px;padding:10px 26px}
.brand{position:absolute;left:0;right:0;bottom:%dpx;display:flex;justify-content:center;gap:30px}
.brand span{display:flex;align-items:center;border:3px solid;border-radius:30px;padding:8px 24px;font:32px Comic}
.ico{display:inline-block;width:34px;height:34px;background:currentColor;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;margin-right:12px}
sup{font-size:.6em;vertical-align:.7em;line-height:0}
.ig{color:#ff9fc4}.yt{color:#ff8a7a}
"""
FOOT = """<div class="brand"><span class="ig"><i class="ico" style="-webkit-mask-image:url(icons/instagram-white.png)"></i>@jmk.space</span>
<span class="yt"><i class="ico" style="-webkit-mask-image:url(icons/youtube-white.png)"></i>JMK Space</span></div>"""
TAG = '<div class="tag">PLUS ONE &amp; PLUS TWO PHYSICS · CHRISTMAS EXAM</div>'
EXTRA = """<style>
.opt{border-radius:30px;padding:30px 34px;display:flex;align-items:center;gap:30px}
.opt .L{font:96px Comic;width:120px;height:120px;border-radius:60px;display:flex;align-items:center;justify-content:center;color:#090e26;flex:none}
.opt .nm{font:68px Comic}
.opt .ds{font-family:Comic,AnekS;font-size:42px;color:#dfe3ff;margin-top:6px}
.vs{align-self:center;font:64px Comic;color:#ff6b9d;margin:18px 0}
.cta{align-self:center;margin-top:34px;font-family:Comic,AnekX;font-size:50px;color:#090e26;background:#5be49b;border-radius:40px;padding:16px 40px}
</style>"""

S1 = f"""{EXTRA}{TAG}
<h1 style="font-size:84px">Christmas exam-ന് ഏതാണ് <span class="y">എളുപ്പം?</span> 🤔</h1>
<div class="main">
<div class="opt cold"><div class="L" style="background:#4fd1ff">A</div><div><div class="nm c">🧠 Derivation</div><div class="ds">Steps + diagram</div></div></div>
<div class="vs">VS</div>
<div class="opt hot"><div class="L" style="background:#ff9f43">B</div><div><div class="nm o">🧮 Numerical</div><div class="ds">Formula + units</div></div></div>
<div class="cta">Comment ചെയ്യൂ: A or B 👇</div></div>"""

STB = f"""{EXTRA}{TAG}
<h1 style="font-size:74px;margin-top:30px">ഇന്നലെ ചോദിച്ചു: <span class="c">Derivation</span> or <span class="o">Numerical?</span> 🤔</h1>
<div class="sub" style="font-size:48px;margin-top:40px;color:#ffd166">രണ്ടിനും ഒരു tip 👇</div>
<div class="ans" style="background:rgba(79,209,255,.12);border-color:#4fd1ff;margin-top:30px"><span class="c" style="font:52px Comic">🧠 Derivation</span><br>Diagram വരച്ച്, ഓരോ step-ഉം എഴുതി പഠിക്കൂ ✍️</div>
<div class="ans" style="background:rgba(255,159,67,.14);border-color:#ff9f43;margin-top:30px"><span class="o" style="font:52px Comic">🧮 Numerical</span><br>Values SI unit-ലേക്ക് മാറ്റി, unit സഹിതം substitute ചെയ്യൂ ✅</div>
<div class="sub" style="font-size:44px;text-align:center;margin-top:44px">നിങ്ങളുടെ vote ഇനിയും<br>comment ചെയ്യാം 👇</div>"""

def page(body, h, top, bot, fb):
    return f"<html><head><meta charset='utf-8'><style>{CSS % (h, top, bot, fb)}</style></head><body><div class='wrap'>{body}</div>{FOOT}</body></html>"

F = (1350, 60, 130, 45)
JOBS = [("post1", S1, *F),
        ("storyB", STB, 1920, 250, 300, 270)]

async def main():
    os.makedirs(f"{D}/out", exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        for name, body, h, top, bot, fb in JOBS:
            pg = await b.new_page(viewport={"width": 1080, "height": h})
            open(f"{D}/{name}.html", "w").write(page(body, h, top, bot, fb))
            await pg.goto(f"file://{D}/{name}.html"); await pg.wait_for_timeout(800)
            await pg.screenshot(path=f"{D}/out/{name}.png"); await pg.close()
        await b.close()
    from PIL import Image
    for name, *_ in JOBS:
        Image.open(f"{D}/out/{name}.png").convert("RGB").save(f"{D}/{name}.jpg", quality=92)
asyncio.run(main())
