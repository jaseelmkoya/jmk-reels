import asyncio, os
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__))
# 3 Dec 2026 · MISTAKES · Current Electricity. Rebuild: copy tools/fonts (AnekMalayalam Bold/ExtraBold/SemiBold, comic-neue-latin-700) next to this file, run it (renders to out/).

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
h1{font-family:Comic,AnekX;font-size:76px;line-height:1.28;margin-top:30px}
h2{font-family:Comic,AnekX;font-size:60px;line-height:1.3;margin-top:26px}
.y{color:#ffd166}.c{color:#4fd1ff}.g{color:#5be49b}.o{color:#ff9f43}.p{color:#ff6b9d}
.sub{font-family:Comic,AnekS;font-size:42px;line-height:1.5;color:#dfe3ff;margin-top:20px}
.mno{align-self:flex-start;margin-top:26px;font:34px Comic;color:#090e26;background:#ffd166;border-radius:30px;padding:8px 26px}
.bad,.good{display:flex;gap:22px;align-items:flex-start;border-radius:26px;padding:24px 28px;margin-top:22px}
.bad{background:rgba(255,92,92,.12);border:3px solid #ff5c5c}
.good{background:rgba(91,228,155,.12);border:3px solid #5be49b}
.mk{flex:none;width:70px;height:70px;border-radius:50%%;font:48px Comic;display:flex;align-items:center;justify-content:center;color:#090e26}
.bad .mk{background:#ff5c5c}.good .mk{background:#5be49b}
.t{font-family:Comic,AnekS;font-size:46px;line-height:1.42}
.bad .t{color:#ffc9c9}
.eq{font:52px Comic;color:#ffd166;background:rgba(255,209,102,.1);border:3px dashed #ffd166;border-radius:22px;padding:12px 30px;margin-top:22px;align-self:center}
.main{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:16px}
.brand{position:absolute;left:0;right:0;bottom:%dpx;display:flex;justify-content:center;gap:30px}
.brand span{display:flex;align-items:center;border:3px solid;border-radius:30px;padding:8px 24px;font:32px Comic}
.ico{display:inline-block;width:34px;height:34px;background:currentColor;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;margin-right:12px}
.ig{color:#ff9fc4}.yt{color:#ff8a7a}
.rl{display:flex;gap:20px;align-items:flex-start;margin-top:30px}
.rl .mk{width:62px;height:62px;font-size:40px;background:#5be49b}
"""
FOOT = """<div class="brand"><span class="ig"><i class="ico" style="-webkit-mask-image:url(icons/instagram-white.png)"></i>@jmk.space</span>
<span class="yt"><i class="ico" style="-webkit-mask-image:url(icons/youtube-white.png)"></i>JMK Space</span></div>"""

TAG = '<div class="tag">PLUS TWO PHYSICS · CURRENT ELECTRICITY</div>'

CSS += ".chip{align-self:flex-start;margin-top:24px;font:30px Comic;color:#4fd1ff;border:3px solid #4fd1ff;border-radius:24px;padding:6px 20px}"

S1 = f"""{TAG}<div class="num">1/4</div>
<h1>Current Electricity: students സ്ഥിരം ചെയ്യുന്ന <span class="y">4 തെറ്റുകൾ</span> ⚠️</h1>
<div class="main"><div class="mno">തെറ്റ് #1</div>
<div class="bad"><div class="mk">✗</div><div class="t">Wire-ന്റെ നീളം കൂട്ടിയാൽ <span class="p">resistivity</span> കൂടും</div></div>
<div class="good"><div class="mk">✓</div><div class="t">നീളം കൂടിയാൽ <span class="o">resistance R</span> കൂടും. <span class="c">Resistivity ρ</span> <span style="white-space:nowrap">material-ഉം</span> <span style="white-space:nowrap">temperature-ഉം</span> അനുസരിച്ച് മാത്രം മാറും</div></div>
<div class="eq">R = ρl / A</div></div>"""

S2 = f"""{TAG}<div class="num">2/4</div>
<h2>Switch ഇട്ടാൽ bulb ഉടൻ കത്തുന്നത് എന്തുകൊണ്ട്? 💡</h2>
<div class="main"><div class="mno">തെറ്റ് #2</div>
<div class="bad"><div class="mk">✗</div><div class="t">Electrons വളരെ വേഗത്തിൽ (drift velocity വലുത്) ഓടുന്നതുകൊണ്ട്</div></div>
<div class="good"><div class="mk">✓</div><div class="t"><span class="c">Drift velocity</span> വളരെ ചെറുത് <span style="white-space:nowrap">(≈ 1 mm/s)</span>. <span class="g">Electric field</span> wire മുഴുവൻ ഉടൻ എത്തുന്നു → എല്ലാ <span style="white-space:nowrap">electrons-ഉം</span> ഒരുമിച്ച് drift തുടങ്ങും</div></div>
<div class="eq">I = neAv<sub>d</sub></div></div>"""

S3 = f"""{TAG}<div class="num">3/4</div>
<h2>Temperature കൂടിയാൽ resistivity <span class="y">എപ്പോഴും</span> കൂടുമോ? 🌡️</h2>
<div class="main"><div class="mno">തെറ്റ് #3</div>
<div class="bad"><div class="mk">✗</div><div class="t">എല്ലാ materials-ന്റെയും resistivity കൂടും</div></div>
<div class="good"><div class="mk">✓</div><div class="t"><span class="c">Metals</span>: ρ കൂടും (α positive).<br><span class="o">Semiconductors</span>: ρ കുറയും (α negative)</div></div>
<div class="eq" style="font-size:46px">ρ<sub>T</sub> = ρ<sub>0</sub>[1 + α(T − T<sub>0</sub>)]</div>
<div class="chip" style="align-self:center">PYQ · Plus Two Christmas Exam 2025 · Q6 (1 mark)</div></div>"""

S4 = f"""{TAG}<div class="num">4/4</div>
<h2 style="font-size:56px">Terminal voltage = <span class="y">emf</span> <span style="white-space:nowrap">ആണോ? 🔋</span></h2>
<div class="main"><div class="mno">തെറ്റ് #4</div>
<div class="bad"><div class="mk">✗</div><div class="t">Terminal voltage എപ്പോഴും emf-ന് തുല്യം</div></div>
<div class="good"><div class="mk">✓</div><div class="t">Current ഒഴുകുമ്പോൾ <span class="g">V = ε − Ir</span>. Open circuit-ൽ മാത്രം V = ε</div></div>
<div class="sub">ഉദാ: ε = 12 V, r = 0.5 Ω, I = 2 A → <span class="y">V = 11 V</span></div>
<div class="eq" style="margin-top:34px;font-size:50px">📌 Save &nbsp; 📤 Share &nbsp; 🔔 Follow</div>
<div class="sub" style="text-align:center;margin-top:12px">ഏത് തെറ്റ് നിങ്ങൾ ചെയ്തിട്ടുണ്ട്? Comment ചെയ്യൂ 👇</div></div>"""

STB = f"""{TAG}
<h1 style="font-size:72px">ഇന്നലത്തെ <span class="y">4 തെറ്റുകൾ</span> — ശരി ഇതാ ✅</h1>
<div class="main" style="justify-content:flex-start;margin-top:70px">
<div class="rl"><div class="mk">✓</div><div class="t">Resistivity ρ: material + temperature മാത്രം (R = ρl/A)</div></div>
<div class="rl"><div class="mk">✓</div><div class="t">Drift velocity വളരെ ചെറുത് (≈ 1 mm/s)</div></div>
<div class="rl"><div class="mk">✓</div><div class="t">Temperature ↑ → metals ρ ↑, semiconductors ρ ↓</div></div>
<div class="rl"><div class="mk">✓</div><div class="t">Terminal voltage V = ε − Ir</div></div>
<div class="sub" style="text-align:center;margin-top:50px">Full post — profile-ൽ 📌</div></div>"""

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
asyncio.run(main())
