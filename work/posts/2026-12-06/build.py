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
EXTRA = """<style>
.opt{border-radius:26px;padding:20px 26px;display:flex;align-items:center;gap:24px;margin-top:20px;border:3px solid}
.opt .L{font:46px Comic;width:96px;height:96px;border-radius:48px;display:flex;align-items:center;justify-content:center;color:#090e26;flex:none}
.opt .nm{font:46px Comic;line-height:1.2}
.cta{align-self:center;margin-top:30px;font-family:Comic,AnekX;font-size:46px;color:#090e26;background:#5be49b;border-radius:40px;padding:14px 36px}
.swipe{align-self:center;margin-top:18px;font-family:Comic,AnekS;font-size:36px;color:#8a90b8}
.row{display:flex;gap:16px;align-items:flex-start;margin-top:10px;border-radius:18px;padding:8px 16px;background:rgba(255,255,255,.06)}
.row .L{font:34px Comic;color:#090e26;border-radius:14px;padding:4px 12px;flex:none;margin-top:4px}
.row .t{font-family:Comic,AnekS;font-size:32px;line-height:1.25}
.row .n{font-family:Comic,AnekS;font-size:28px;color:#ffd166}
.hd{font:34px Comic;margin-top:14px;letter-spacing:2px}
</style>"""
COL = ["#4fd1ff", "#ff9f43", "#5be49b", "#ff6b9d"]
def opts(prefix, names):
    out = ""
    for i, nm in enumerate(names):
        c = COL[i]
        out += f'<div class="opt" style="border-color:{c};background:{c}1f"><div class="L" style="background:{c}">{prefix}{"ABCD"[i]}</div><div class="nm">{nm}</div></div>'
    return out

S1 = f"""{EXTRA}<div class="tag">PLUS ONE PHYSICS · CHRISTMAS EXAM</div>
<h1 style="font-size:76px;margin-top:26px">ഏറ്റവും <span class="p">പേടിയുള്ള</span> chapter ഏത്? 😱</h1>
<div class="main">
{opts("1", ["Motion in a Plane", "Laws of Motion", "System of Particles and Rotational Motion", "Gravitation"])}
<div class="cta">Comment ചെയ്യൂ: 1A / 1B / 1C / 1D 👇</div>
<div class="swipe">Plus Two ആണോ? Swipe ചെയ്യൂ ➡️</div></div>"""

S2 = f"""{EXTRA}<div class="tag">PLUS TWO PHYSICS · CHRISTMAS EXAM</div>
<h1 style="font-size:76px;margin-top:26px">Plus Two: <span class="p">പേടിയുള്ള</span> chapter ഏത്? 😱</h1>
<div class="main">
{opts("2", ["Electrostatic Potential and Capacitance", "Moving Charges and Magnetism", "Alternating Current", "Ray Optics and Optical Instruments"])}
<div class="cta">Comment ചെയ്യൂ: 2A / 2B / 2C / 2D 👇</div></div>"""

def row(lab, c, t, n):
    return f'<div class="row"><div class="L" style="background:{c}">{lab}</div><div><div class="t">{t}</div><div class="n">{n}</div></div></div>'

STB = f"""{EXTRA}<div class="tag">PLUS ONE &amp; PLUS TWO PHYSICS · CHRISTMAS EXAM</div>
<h1 style="font-size:52px;margin-top:16px">പേടിയുള്ള chapter-ൽ നിന്ന് <span class="y">ഉറപ്പായും പഠിക്കേണ്ടത്</span> 👇</h1>
<div class="hd c">PLUS ONE</div>
{row("1A", COL[0], "Motion in a Plane → Projectile: H, T, R derivation", "Christmas exam-ൽ 7-ൽ 6 തവണ")}
{row("1B", COL[1], "Laws of Motion → Banked road: max safe speed", "Christmas exam-ൽ 7-ൽ 5 തവണ")}
{row("1C", COL[2], "Rotational Motion → τ = dL/dt derivation", "Christmas exam 2024-ലും 2025-ലും")}
{row("1D", COL[3], "Gravitation → Escape velocity derivation", "Christmas exam-ൽ 7-ൽ 4 തവണ")}
<div class="hd o">PLUS TWO</div>
{row("2A", COL[0], "Capacitance → Capacitors series / parallel numerical", "Christmas exam-ൽ 7-ൽ 4 തവണ")}
{row("2B", COL[1], "Moving Charges → Force between parallel conductors", "Christmas exam 2023-ലും 2025-ലും")}
{row("2C", COL[2], "Alternating Current → LCR impedance (phasor)", "Christmas exam-ൽ 7-ൽ 4 തവണ")}
{row("2D", COL[3], "Ray Optics → Prism refractive index", "Christmas exam-ൽ 7-ൽ 6 തവണ")}
<div class="sub" style="font-size:28px;text-align:center;margin-top:14px;color:#8a90b8">Plus One / Plus Two Christmas Exam 2017–2025 (7 papers)</div>"""

def page(body, h, top, bot, fb):
    return f"<html><head><meta charset='utf-8'><style>{CSS % (h, top, bot, fb)}</style></head><body><div class='wrap'>{body}</div>{FOOT}</body></html>"

F = (1350, 60, 130, 45)
JOBS = [("post1", S1, *F), ("post2", S2, *F),
        ("storyB", STB, 1920, 250, 330, 270)]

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
