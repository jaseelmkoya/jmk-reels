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
TAG = '<div class="tag">PLUS ONE PHYSICS · GRAVITATION</div>'

def orbit():
    # Earth centre (cx,cy), Earth radius 150, orbit radius 230 (not to scale). ISS at top of orbit.
    W, H = 900, 620
    cx, cy, Re, Ro = 450, 345, 135, 260
    ix, iy = cx, cy - Ro            # ISS position (450,100)
    s = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="align-self:center">',
         '<defs><marker id="ag" markerUnits="userSpaceOnUse" markerWidth="26" markerHeight="26" refX="20" refY="13" orient="auto"><path d="M0,0 L26,13 L0,26 z" fill="#ff9f43"/></marker><marker id="x1"><path d="M0,0 L10,5 L0,10 z" fill="#ff9f43"/></marker>',
         '<marker id="ac" markerUnits="userSpaceOnUse" markerWidth="26" markerHeight="26" refX="20" refY="13" orient="auto"><path d="M0,0 L26,13 L0,26 z" fill="#4fd1ff"/></marker><marker id="x2"><path d="M0,0 L10,5 L0,10 z" fill="#4fd1ff"/></marker>',
         '<radialGradient id="e" cx=".4" cy=".35"><stop offset="0" stop-color="#5aa9ff"/><stop offset="1" stop-color="#1d4ed8"/></radialGradient></defs>',
         f'<circle cx="{cx}" cy="{cy}" r="{Ro}" fill="none" stroke="#8a90b8" stroke-width="3" stroke-dasharray="12 10"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{Re}" fill="url(#e)"/>',
         f'<path d="M{cx-70},{cy-60} q40,-30 80,0 q-10,40 -50,40 z M{cx+20},{cy+30} q40,0 60,40 q-40,20 -60,-10 z" fill="#5be49b" opacity=".85"/>',
         f'<text x="{cx}" y="{cy+8}" text-anchor="middle" font-family="Comic" font-size="34" fill="#fff">Earth</text>',
         # ISS body
         f'<rect x="{ix-14}" y="{iy-10}" width="28" height="20" rx="4" fill="#e5e7eb"/>',
         f'<rect x="{ix-58}" y="{iy-7}" width="38" height="14" fill="#ffd166"/><rect x="{ix+20}" y="{iy-7}" width="38" height="14" fill="#ffd166"/>',
         f'<text x="{ix-80}" y="{iy-24}" text-anchor="middle" font-family="Comic" font-size="32" fill="#ffd166">ISS</text>',
         # velocity: tangent (perpendicular to radius) -> to the right
         f'<line x1="{ix+66}" y1="{iy}" x2="{ix+200}" y2="{iy}" stroke="#4fd1ff" stroke-width="7" marker-end="url(#ac)"/>',
         f'<text x="{ix+140}" y="{iy-20}" text-anchor="middle" font-family="Comic" font-size="34" fill="#4fd1ff">v</text>',
         # gravity: towards centre
         f'<line x1="{ix}" y1="{iy+16}" x2="{ix}" y2="{iy+105}" stroke="#ff9f43" stroke-width="7" marker-end="url(#ag)"/>',
         f'<text x="{ix+26}" y="{iy+72}" font-family="Comic" font-size="34" fill="#ff9f43">mg′</text>',
         f'<text x="{W-10}" y="{H-12}" text-anchor="end" font-family="Comic" font-size="24" fill="#8a90b8">(not to scale)</text>',
         '</svg>']
    return "".join(s)

S1 = f"""{TAG}<div class="num">1/3</div>
<h1>Space Station-ൽ <span class="y">gravity ഇല്ലേ?</span> 🤔</h1>
<h2 style="margin-top:14px">ഉണ്ട്! ഭൂമിയിലെ <span class="o">ഏകദേശം 89%</span> 😲</h2>
<div class="main">
<div class="card cold" style="margin-top:10px"><div class="em">🛰️</div><div class="t">ISS ഭൂമിക്ക് <span class="c">≈ 400 km</span> മുകളിൽ<br>R = 6400 km, R + h = 6800 km</div></div>
<div class="eq">g′ = GM/(R + h)<sup>2</sup> = g × (R/(R + h))<sup>2</sup><br>= 9.8 × (6400/6800)<sup>2</sup> ≈ <span class="g">8.7 m/s<sup>2</sup></span></div>
<div class="sub" style="text-align:center;margin-top:24px">പിന്നെ astronauts എന്തിനാ float ചെയ്യുന്നത്? 👉</div></div>"""

S2 = f"""{TAG}<div class="num">2/3</div>
<h2>കാരണം: അവർ <span class="y">എപ്പോഴും വീണുകൊണ്ടിരിക്കുന്നു!</span> 🪂</h2>
<div class="main">{orbit()}
<div class="ans" style="margin-top:0;font-size:38px;padding:20px 28px">ISS-ഉം astronaut-ഉം ഒരേ acceleration-ൽ Earth-ലേക്ക് <span class="g">free fall</span> ചെയ്യുന്നു → floor തള്ളുന്നില്ല (normal reaction N = 0) → <span class="y">weightlessness</span></div></div>"""

S3 = f"""{TAG}<div class="num">3/3</div>
<h2>വീഴുന്നു, പക്ഷേ <span class="c">ഭൂമിയിൽ എത്തുന്നില്ല</span> — കാരണം ഈ speed 🚀</h2>
<div class="main">
<div class="eq" style="margin-top:10px">v = √(GM/r) = √(gR<sup>2</sup>/r),  r = R + h<br>≈ <span class="g">7.7 km/s ≈ 27,700 km/h</span></div>
<div class="card hot"><div class="em">⏱️</div><div class="t">ഒരു round: T = 2πr/v<br><span class="big o">≈ 93 min</span></div></div>
<div class="card cold"><div class="em">🌅</div><div class="t">അതുകൊണ്ട് astronauts ഒരു ദിവസം<br><span class="big c">≈ 16 sunrise</span> കാണുന്നു!</div></div>
<div class="sub" style="text-align:center;margin-top:22px">Save ചെയ്യൂ 📌 · Share ചെയ്യൂ · Follow 🔔</div></div>"""

STB = f"""{TAG}
<h1 style="font-size:78px;margin-top:30px">ഇന്നലത്തെ post <span class="y">miss</span> ചെയ്തോ? 👀</h1>
<img src="out/post1.png" style="width:560px;align-self:center;margin-top:30px;border-radius:26px;border:5px solid #ffd166;box-shadow:0 0 50px rgba(255,209,102,.35)">
<div class="sub" style="font-size:50px;text-align:center;margin-top:34px">Space Station-ൽ <span class="y">gravity ≈ 89%</span> 🛰️</div>
<div class="sub" style="font-size:42px;text-align:center;margin-top:10px">Profile-ൽ പോയി save ചെയ്യൂ 📌</div>"""

def page(body, h, top, bot, fb):
    return f"<html><head><meta charset='utf-8'><style>{CSS % (h, top, bot, fb)}</style></head><body><div class='wrap'>{body}</div>{FOOT}</body></html>"

F = (1350, 60, 130, 45)
JOBS = [("post1", S1, *F), ("post2", S2, *F), ("post3", S3, *F),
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
