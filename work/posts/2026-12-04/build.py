import asyncio, os, shutil
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__))
# Rebuild: run this file (copies fonts from tools/fonts, renders to out/, saves JPEGs).
FONTS = os.path.join(D, "../../../tools/fonts")
for f in ["AnekMalayalam-Bold.ttf", "AnekMalayalam-ExtraBold.ttf", "AnekMalayalam-SemiBold.ttf", "comic-neue-latin-700-normal.ttf"]:
    if not os.path.exists(f"{D}/{f}"): shutil.copy(f"{FONTS}/{f}", D)
YDAY = os.path.join(D, "../2026-12-03/post1.jpg")
shutil.copy(YDAY, f"{D}/yday.jpg")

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
h1{font-family:Comic,AnekX;font-size:78px;line-height:1.28;margin-top:30px}
h2{font-family:Comic,AnekX;font-size:62px;line-height:1.3;margin-top:26px}
.y{color:#ffd166}.c{color:#4fd1ff}.g{color:#5be49b}.o{color:#ff9f43}.p{color:#ff6b9d}.r{color:#ff6b6b}
.sub{font-family:Comic,AnekS;font-size:42px;line-height:1.45;color:#dfe3ff;margin-top:18px}
.main{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:16px}
.card{border-radius:26px;padding:22px 30px;margin-top:22px;display:flex;align-items:center;gap:26px}
.card .em{font-size:70px;flex:none}
.card .t{font-family:Comic,AnekS;font-size:44px;line-height:1.4}
.cold{background:rgba(79,209,255,.12);border:3px solid #4fd1ff}
.hot{background:rgba(255,159,67,.14);border:3px solid #ff9f43}
.bad{background:rgba(255,107,107,.13);border:3px solid #ff6b6b}
.good{background:rgba(91,228,155,.12);border:3px solid #5be49b}
.eq{font-family:Comic,AnekS;font-size:44px;color:#ffd166;background:rgba(255,209,102,.1);border:3px dashed #ffd166;border-radius:22px;padding:14px 30px;margin-top:26px;align-self:center;text-align:center;line-height:1.45}
.exam{align-self:center;margin-top:22px;font:30px Comic;color:#090e26;background:#ffd166;border-radius:30px;padding:10px 26px}
.brand{position:absolute;left:0;right:0;bottom:%dpx;display:flex;justify-content:center;gap:30px}
.brand span{display:flex;align-items:center;border:3px solid;border-radius:30px;padding:8px 24px;font:32px Comic}
.ico{display:inline-block;width:34px;height:34px;background:currentColor;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;margin-right:12px}
.ig{color:#ff9fc4}.yt{color:#ff8a7a}
"""
FOOT = """<div class="brand"><span class="ig"><i class="ico" style="-webkit-mask-image:url(icons/instagram-white.png)"></i>@jmk.space</span>
<span class="yt"><i class="ico" style="-webkit-mask-image:url(icons/youtube-white.png)"></i>JMK Space</span></div>"""
TAG = '<div class="tag">PLUS TWO PHYSICS · ELECTRIC CHARGES AND FIELDS</div>'

def car():
    """Schematic side view of a hard-topped car. Lightning hits the roof; the discharge
    path (glow, no arrowheads) runs along the OUTER metal body to the bottom edge and jumps
    the gap to the ground. Cabin (cavity) is marked E = 0. Labels kept off the lines."""
    W, H = 900, 520
    body = "M120,360 L120,300 Q125,270 170,265 L300,255 L370,170 Q380,160 400,160 L610,160 Q630,160 645,175 L720,255 L790,262 Q830,268 835,300 L835,360 Z"
    s = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="align-self:center">',
         '<defs><filter id="gl"><feGaussianBlur stdDeviation="7"/></filter></defs>',
         # ground
         '<line x1="30" y1="440" x2="870" y2="440" stroke="#5be49b" stroke-width="5"/>',
         '<text x="60" y="490" font-family="Comic" font-size="32" fill="#5be49b">Ground</text>',
         # car metal body
         f'<path d="{body}" fill="#2a2f5a" stroke="#ffd166" stroke-width="8" stroke-linejoin="round"/>',
         # windows (cabin)
         '<path d="M318,255 L380,182 L495,182 L495,255 Z" fill="#141838" stroke="#8a90b8" stroke-width="4"/>',
         '<path d="M515,182 L605,182 Q618,182 628,194 L680,255 L515,255 Z" fill="#141838" stroke="#8a90b8" stroke-width="4"/>',
         # E = 0 inside cabin
         '<text x="500" y="320" text-anchor="middle" font-family="Comic" font-size="46" fill="#5be49b">E = 0</text>',
         # wheels (tyres)
         '<circle cx="250" cy="380" r="55" fill="#111" stroke="#555a80" stroke-width="10"/>',
         '<circle cx="700" cy="380" r="55" fill="#111" stroke="#555a80" stroke-width="10"/>',
         '<circle cx="250" cy="380" r="18" fill="#555a80"/><circle cx="700" cy="380" r="18" fill="#555a80"/>',
         ]
    # lightning bolt from top to roof point (500,160)
    bolt = "M560,0 L520,70 L548,72 L500,160"
    path = "M500,160 L610,160 Q630,160 645,175 L720,255 L790,262 Q830,268 835,300 L835,360 L820,440"
    for d, col, w in [(bolt, "#fff6a0", 9), (path, "#4fd1ff", 9)]:
        s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w*2.4}" opacity=".55" filter="url(#gl)" stroke-linejoin="round"/>')
        s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    s.append('<text x="590" y="60" font-family="Comic" font-size="34" fill="#fff6a0">Lightning ⚡</text>')
    s.append('<text x="860" y="205" text-anchor="end" font-family="Comic" font-size="32" fill="#4fd1ff">Metal body</text>')
    s.append('</svg>')
    return "".join(s)

S1 = f"""{TAG}<div class="num">1/4</div>
<h1>ഇടിമിന്നൽ ⚡ സമയത്ത് <span class="y">car-നുള്ളിൽ</span> ഇരിക്കുന്നത് safe ആണോ?</h1>
<div class="main">
<div class="card hot"><div class="em">🌳</div><div class="t">മരത്തിന്റെ ചുവട്ടിൽ <span class="o">നിൽക്കണോ?</span></div></div>
<div class="card cold"><div class="em">🚗</div><div class="t">അതോ <span class="c">car-നുള്ളിൽ</span> ഇരിക്കണോ?</div></div>
<div class="sub" style="text-align:center;margin-top:40px">ഉത്തരം: <span class="y">Physics</span> 👉 Swipe ചെയ്യൂ</div></div>"""

S2 = f"""{TAG}<div class="num">2/4</div>
<h2><span class="g">Car-നുള്ളിൽ safe!</span> കാരണം: <span class="y">Electrostatic shielding</span></h2>
<div class="main">{car()}
<div class="sub" style="font-size:40px;margin-top:6px">Current car-ന്റെ <span class="c">metal body</span> വഴി ground-ലേക്ക് പോകും. Conductor-ന്റെ ഉള്ളിലെ cavity-യിൽ <span class="g" style="white-space:nowrap">E = 0</span></div></div>"""

S3 = f"""{TAG}<div class="num">3/4</div>
<h2>Rubber tyre ആണോ <span class="y">രക്ഷിക്കുന്നത്?</span> 🤔</h2>
<div class="main">
<div class="card bad"><div class="em">✗</div><div class="t"><span class="r">Rubber tyre</span> കാരണം safe</div></div>
<div class="card good"><div class="em">✓</div><div class="t"><span class="g">Metal roof + body</span> ആണ് രക്ഷ</div></div>
<div class="card hot"><div class="em">⚠️</div><div class="t" style="font-size:40px">Bike, cycle, open vehicle, fibreglass body: <span class="o">protection ഇല്ല</span></div></div>
<div class="sub" style="font-size:38px;text-align:center">Windows അടയ്ക്കൂ · Door-ൽ ചാരി ഇരിക്കരുത്</div></div>"""

S4 = f"""{TAG}<div class="num">4/4</div>
<h2>Exam point 📝 <span class="y">Charged shell</span></h2>
<div class="main">
<div class="card good" style="display:block"><div class="t">Inside (r &lt; R): <span class="g">E = 0</span></div>
<div class="t" style="margin-top:12px">Surface (r = R): <span class="c">E = q / 4πε₀R²</span></div>
<div class="t" style="margin-top:12px">Outside (r &gt; R): <span class="o">E = q / 4πε₀r²</span></div></div>
<div class="exam">Plus Two Christmas Exam 2023 · Q15 (3 marks)</div>
<div class="eq" style="margin-top:30px;font:52px Comic">📌 Save &nbsp; 📤 Share &nbsp; 🔔 Follow</div></div>"""

STB = f"""<div class="tag">PLUS TWO PHYSICS · CURRENT ELECTRICITY</div>
<h1 style="font-size:78px;margin-top:30px">ഇന്നലത്തെ post <span class="y">miss</span> ചെയ്തോ? 👀</h1>
<img src="yday.jpg" style="width:560px;align-self:center;margin-top:30px;border-radius:26px;border:5px solid #ffd166;box-shadow:0 0 50px rgba(255,209,102,.35)">
<div class="sub" style="font-size:50px;text-align:center;margin-top:34px">Current Electricity: <span class="y">4 തെറ്റുകൾ</span> ⚠️</div>
<div class="sub" style="font-size:42px;text-align:center;margin-top:10px">Profile-ൽ പോയി save ചെയ്യൂ 📌</div>"""

def page(body, h, top, bot, fb):
    return f"<html><head><meta charset='utf-8'><style>{CSS % (h, top, bot, fb)}</style></head><body><div class='wrap'>{body}</div>{FOOT}</body></html>"

F = (1350, 60, 130, 45)
JOBS = [("post1", S1, *F), ("post2", S2, *F), ("post3", S3, *F), ("post4", S4, *F),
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
