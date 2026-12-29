"""Put text on a 3D picture, screenshot it, and refuse to pass a poster that has a layout or wording fault.
from poster import Post, make;  make(SCENES, POSTS, outdir)
1. lays out the text and measures the free space, 2. renders each 3D scene so its objects fill that space, 3. composes and checks every poster."""
import os, re, io, json, html as H
from dataclasses import dataclass, field
HERE = os.path.dirname(os.path.abspath(__file__))
BANNED = [r"jaseel", r"\breels?\b", r"\bvideos?\b", r"\bshorts?\b", r"6[:.]30", r"റീൽ", r"വീഡിയോ"]
# fg text, a1 highlight, a2 second colour, panel, panel border, scrim (rgb of the shade behind the hook)
THEMES = {
 "board": dict(fg="#fbfdf6", a1="#ffe27a", a2="#9fe3ff", panel="rgba(9,38,28,.80)", bd="rgba(255,255,255,.38)", scrim="8,30,22", chip="rgba(6,26,19,.85)"),
 "lab": dict(fg="#ffffff", a1="#ffc861", a2="#7fe6f2", panel="rgba(9,20,34,.80)", bd="rgba(127,230,242,.45)", scrim="7,14,26", chip="rgba(7,14,26,.82)"),
 "studio": dict(fg="#1b1436", a1="#c0134f", a2="#0f4fae", panel="rgba(255,255,255,.90)", bd="rgba(27,20,54,.85)", scrim="255,255,255", chip="rgba(27,20,54,.90)"),
 "road": dict(fg="#ffffff", a1="#ffdf6b", a2="#8ff0ff", panel="rgba(26,14,46,.82)", bd="rgba(255,223,107,.5)", scrim="22,12,46", chip="rgba(22,12,46,.85)"),
 "space": dict(fg="#ffffff", a1="#ffc04d", a2="#8fd3ff", panel="rgba(8,8,26,.80)", bd="rgba(143,211,255,.45)", scrim="3,3,14", chip="rgba(3,3,14,.80)"),
 "neon": dict(fg="#ffffff", a1="#ffd23f", a2="#62e6ff", panel="rgba(12,10,40,.82)", bd="rgba(98,230,255,.55)", scrim="8,6,30", chip="rgba(8,6,30,.82)"),
 "sea": dict(fg="#ffffff", a1="#ffe58a", a2="#a8f0ff", panel="rgba(16,22,66,.82)", bd="rgba(255,229,138,.5)", scrim="24,14,58", chip="rgba(16,20,60,.85)"),
}
@dataclass
class Post:
    name: str; scene: str; theme: str; top: str = ""; bottom: str = ""; slice: int = 0; show: bool = True; bg: str = ""   # html above / below the 3D object
    labels: list = field(default_factory=list); heroes: list = field(default_factory=list); h: int = 1350; page: str = ""; scrim: float = .72; scrim_h: float = 0; sw_y: float = 0; css: str = ""; swipe: str = ""
def _css(t, p):
    story = p.h == 1920; top, bot, fb = (250, 372, 272) if story else (50, 118, 34)
    F = lambda n, f: f"@font-face{{font-family:{n};src:url(file://{HERE}/fonts/{f})}}"
    return "".join([F("Anek", "AnekMalayalam-Bold.ttf"), F("AnekX", "AnekMalayalam-ExtraBold.ttf"), F("AnekS", "AnekMalayalam-SemiBold.ttf"), F("Comic", "comic-neue-latin-700-normal.ttf")]) + f"""
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;height:{p.h}px;position:relative;overflow:hidden;color:{t['fg']};font-family:Comic,Anek,'Noto Color Emoji'}}
.bg{{position:absolute;inset:0;width:1080px;height:{p.h}px;object-fit:cover}}
.sc{{position:absolute;left:0;right:0;top:0;height:{p.scrim_h or 46}%;background:linear-gradient(180deg,rgba({t['scrim']},{p.scrim}) 0%,rgba({t['scrim']},{p.scrim*.8:.2f}) 55%,rgba({t['scrim']},0) 100%)}}
.sb{{position:absolute;left:0;right:0;bottom:0;height:{560 if story else 270}px;background:linear-gradient(0deg,rgba({t['scrim']},{0 if p.theme=='studio' else .8}) 0%,rgba({t['scrim']},0) 100%)}}
.wrap{{position:absolute;left:58px;right:58px;top:{top}px;bottom:{bot}px;display:flex;flex-direction:column;justify-content:space-between;z-index:3}}
.top,.bot{{display:flex;flex-direction:column;gap:20px;align-items:stretch}}
.tag{{align-self:flex-start;font:25px Comic;letter-spacing:1.6px;color:{t['a1']};border:3px solid {t['a1']};border-radius:30px;padding:8px 22px;background:{t['chip'] if p.theme!='studio' else 'rgba(255,255,255,.9)'};max-width:840px}}
.pg{{position:absolute;right:58px;top:{top+4}px;font:28px Comic;z-index:4;padding:6px 18px;border-radius:24px;background:{t['panel']}}}
h1,h2{{text-wrap:balance}} .nw{{white-space:nowrap}} h1{{font-family:Comic,Anek,'Noto Color Emoji';font-size:74px;line-height:1.24;{'text-shadow:0 3px 18px rgba(0,0,0,.55)' if p.theme!='studio' else ''}}} h2{{font-family:Comic,Anek,'Noto Color Emoji';font-size:58px;line-height:1.26;{'text-shadow:0 3px 16px rgba(0,0,0,.55)' if p.theme!='studio' else ''}}}
.a1{{color:{t['a1']}}}.a2{{color:{t['a2']}}}
.card{{background:{t['panel']};border:3px solid {t['bd']};border-radius:28px;padding:20px 28px;font-family:Comic,AnekS,'Noto Color Emoji';font-size:38px;line-height:1.45}}
.eq{{align-self:center;background:{t['panel']};border:3px dashed {t['a1']};border-radius:24px;padding:14px 34px;font:54px Comic;color:{t['a1']};text-align:center;line-height:1.35}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:18px}} .f{{font:40px Comic;color:{t['a1']};line-height:1.3}} .l{{font-family:Comic,AnekS;font-size:27px;color:{t['a2']};line-height:1.35}}
.opt{{background:{t['panel']};border:3px solid {t['bd']};border-radius:26px;padding:16px 22px;font:46px Comic;display:flex;align-items:center;gap:18px}} .opt b{{flex:none;width:64px;height:64px;border-radius:50%;background:{t['a1']};color:{'#fff' if p.theme=='studio' else '#101026'};display:flex;align-items:center;justify-content:center;font:38px Comic}} .opt.ok{{border-color:#5be49b;background:rgba(12,82,52,.92);color:#fff}} .opt.ok b{{background:#5be49b;color:#06281a}}
.cta{{align-self:center;font-family:Comic,AnekS,'Noto Color Emoji';font-size:36px;line-height:1.4;text-align:center;text-wrap:balance;background:{t['panel']};border-radius:26px;padding:10px 28px}}
.sw{{position:absolute;right:0;top:{p.sw_y or p.h*.55:.0f}px;z-index:4;font-family:Comic,AnekS,'Noto Color Emoji';font-size:32px;padding:14px 20px 14px 24px;border-radius:34px 0 0 34px;background:{t['a1']};color:{'#fff' if p.theme=='studio' else '#14102a'}}}
.lb{{position:absolute;transform:translate(-50%,-50%);z-index:2;white-space:nowrap;line-height:1.1;font-family:Comic,AnekS}} .lb.c{{background:{t['chip']};border:2px solid currentColor;border-radius:16px;padding:4px 14px}} .lb.p{{text-shadow:0 0 7px #000,0 0 4px #000,0 0 2px #000}}
.brand{{position:absolute;left:0;right:0;bottom:{fb}px;display:flex;justify-content:center;gap:26px;z-index:4}} .brand span{{display:flex;align-items:center;border-radius:32px;padding:9px 26px;font:32px Comic;background:{t['chip']};color:#fff;border:2px solid rgba(255,255,255,.55)}} .ico{{display:inline-block;width:34px;height:34px;margin-right:12px;background:currentColor;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center}}
sub{{font-size:.62em;vertical-align:-.28em;line-height:0}} sup{{font-size:.62em;vertical-align:.55em;line-height:0}} .ln{{font-family:'DejaVu Serif',serif;font-size:.9em}}
""" + p.css
def _html(p):
    t = THEMES[p.theme]; lb = "".join(f"<div class='lb {['c','p','n'][l['k']]}' style='left:{l['x']:.0f}px;top:{l['y']:.0f}px;color:{l['c']};font-size:{l['z']}px'>{l['t']}</div>" for l in p.labels)
    ic = lambda n: f"<i class='ico' style='-webkit-mask-image:url(file://{HERE}/icons/{n}-white.png)'></i>"
    # "46px Comic" shorthands have no Malayalam glyphs, so every one gets the Malayalam + emoji fallback
    css = re.sub(r"(\d+px(?:/\d+px)? )Comic(?=[;\"}])", r"\1Comic,AnekS,'Noto Color Emoji'", _css(t, p)); body = lambda s: re.sub(r"(\d+px(?:/\d+px)? )Comic(?=[;\"'}])", r"\1Comic,AnekS,'Noto Color Emoji'", re.sub(r"-(?=[\u0D00-\u0D7F])", "-\u2060", s))  # keeps "quiz-ന്റെ" on one line
    return f"<html><head><meta charset='utf-8'><style>{css}</style></head><body><img class='bg' src='file://{os.path.abspath(p.bg)}'><div class='sc'></div><div class='sb'></div>{lb}<div class='wrap'><div class='top'>{body(p.top)}</div><div class='bot'>{body(p.bottom)}</div></div>{f'<div class=pg>{p.page}</div>' if p.page else ''}{f'<div class=sw>{p.swipe}</div>' if p.swipe else ''}<div class='brand'><span>{ic('instagram')}@jmk.space</span><span>{ic('youtube')}JMK Space</span></div></body></html>"
CHECK = """heroes=>{const o=[],q=s=>[...document.querySelectorAll(s)],W=innerWidth,HH=innerHeight,n=e=>(e.className||e.tagName)+':'+e.innerText.trim().slice(0,26).replace(/\\n/g,' ');
const hit=(a,b,m=0)=>a.left<b.right-m&&b.left<a.right-m&&a.top<b.bottom-m&&b.top<a.bottom-m,R=e=>e.getBoundingClientRect();
const blk=q('.top>*,.bot>*'),lb=q('.lb'),fx=q('.pg,.sw,.brand span');
for(const e of [...blk,...lb,...fx]){const r=R(e);if(r.left<0||r.right>W+.5||r.top<0||r.bottom>HH)o.push('outside the picture → '+n(e));if(HH==1920&&!lb.includes(e)&&(r.top<248||r.bottom>1652))o.push('outside story safe area → '+n(e))}
for(const e of q('.top *,.bot *'))if(e.scrollWidth>e.clientWidth+2&&e.clientWidth&&getComputedStyle(e).display!='inline')o.push('text wider than its box → '+n(e));
const T=R(q('.top')[0]),B=R(q('.bot')[0]);if(T.bottom>B.top)o.push('top and bottom text overlap');if(q('.bot>*').length&&B.bottom>R(q('.brand span')[0]).top-6)o.push('bottom text touches the footer');
for(const e of lb){for(const b of [...blk,...fx])if(hit(R(e),R(b),2))o.push('label '+n(e)+' overlaps '+n(b));for(const f of lb)if(f!==e&&lb.indexOf(f)>lb.indexOf(e)&&hit(R(e),R(f),3))o.push('labels overlap: '+n(e)+' / '+n(f))}
for(const e of fx)for(const b of blk)if(hit(R(e),R(b),2))o.push(n(e)+' overlaps '+n(b));
for(const h of heroes){const a=(h[2]-h[0])*(h[3]-h[1]);for(const b of [...blk,...q('.brand span')]){const r=R(b),x=Math.min(h[2],r.right)-Math.max(h[0],r.left),y=Math.min(h[3],r.bottom)-Math.max(h[1],r.top);if(x>0&&y>0&&x*y/a>.04)o.push(n(b)+' covers '+Math.round(100*x*y/a)+'% of a 3D object')}if((Math.min(h[2],W)-Math.max(h[0],0))/(h[2]-h[0])<.985)o.push('3D object cut at the picture edge')}
return {o,plain:q('h1,h2').filter(e=>!e.closest('.card')).map(e=>{const r=R(e);return [n(e),r.left,r.top,r.right,r.bottom,getComputedStyle(e).color]}),text:document.body.innerText,gap:[T.bottom,B.top]}}"""
def _lum(c):
    v = [x/255 for x in c]; v = [x/12.92 if x <= .03928 else ((x+.055)/1.055)**2.4 for x in v]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
def bad_words(text): return [m.group(0) for b in BANNED for m in [re.search(b, text, re.I)] if m]
def _gaps(posts):  # free space between the top and bottom text of each poster, before any 3D is rendered
    from playwright.sync_api import sync_playwright
    out = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--allow-file-access-from-files"]); import tempfile
        for p in posts:
            f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False); f.write(_html(p).replace("class='bg'", "class='bg' hidden")); f.close(); pg = b.new_page(viewport={"width": 1080, "height": p.h}); pg.goto("file://" + f.name); pg.evaluate("document.fonts.ready.then(()=>1)"); pg.wait_for_timeout(250)
            out[p.name] = pg.evaluate("()=>{const r=s=>document.querySelector(s).getBoundingClientRect();return [r('.top').bottom, document.querySelector('.bot>*')?r('.bot').top:r('.brand span').top]}"); pg.close(); os.unlink(f.name)
        b.close()
    return out
def make(scenes, posts, outdir, only=(), text_only=False, margin=22):
    """only = parts of poster names to rebuild; text_only = keep the 3D pictures already rendered."""
    from render3d import render
    pick = [p for p in posts if not only or any(k in p.name for k in only)]; js = os.path.join(outdir, "render.json"); R = json.load(open(js)) if os.path.exists(js) else {}
    g = _gaps(posts); todo = []
    for p in posts: p.scrim_h = p.scrim_h or (g[p.name][0] + 90) / p.h * 100; p.sw_y = p.sw_y or g[p.name][1] - 92
    if not text_only:
        for s in scenes:
            mine = [p for p in posts if p.scene == s["name"]]
            if not any(p in pick for p in mine): continue
            assert mine and len({p.h for p in mine}) == 1, f"scene {s['name']}: posters must share one height (a story needs its own scene)"
            slots = {o["slot"] for o in s.get("objs", []) if "slot" in o}; use = [p for p in mine if not slots or p.slice in slots]
            y0, y1 = max(g[p.name][0] for p in use) + margin, min(g[p.name][1] for p in use) - margin
            if y1 - y0 < 260 and s.get('fit', 1): print(f"WARN  {s['name']}: only {y1-y0:.0f}px free for the 3D object, shorten the text")
            todo.append({"h": mine[0].h, "fit": [56, y0, 1024, y1], **s})
        R.update(render(todo, outdir)); json.dump(R, open(js, "w"), ensure_ascii=False, indent=1)
    for p in pick: r = R[p.scene][p.slice]; p.bg, p.heroes, p.labels = r["png"], r["heroes"], (r["labels"] if p.show else [])
    return build(pick, outdir)
def build(posts, outdir, quality=93):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    os.makedirs(outdir, exist_ok=True); faults = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--allow-file-access-from-files"])
        for p in posts:
            f = os.path.join(outdir, p.name); open(f + ".html", "w").write(_html(p)); pg = b.new_page(viewport={"width": 1080, "height": p.h}); pg.goto("file://" + os.path.abspath(f + ".html")); pg.evaluate("document.fonts.ready.then(()=>1)"); pg.wait_for_timeout(350)
            r = pg.evaluate(CHECK, p.heroes); bad = list(r["o"]) + [f"banned word: {w}" for w in bad_words(r["text"])]
            im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); pg.add_style_tag(content=".wrap,.lb{visibility:hidden}"); em = Image.open(io.BytesIO(pg.screenshot())).convert("RGB")
            for n, x0, y0, x1, y1, col in r["plain"]:  # contrast of un-panelled text against the real picture behind it (worst tenth)
                px = sorted(_lum(c) for c in em.crop((int(x0), int(y0), int(x1), int(y1))).resize((60, 30)).getdata()); tl = _lum([int(v) for v in re.findall(r"\d+", col)[:3]]); w = px[int(len(px)*(.9 if tl > .5 else .1))]; cr = (max(tl, w)+.05)/(min(tl, w)+.05)
                if cr < 4.5: bad.append(f"weak contrast {cr:.1f} → {n}")
            im.save(f + ".jpg", quality=quality); pg.close(); print(("FAULT " if bad else "ok    ") + p.name, f"free middle y={r['gap'][0]:.0f}–{r['gap'][1]:.0f}", *("\n        " + x for x in bad)); faults += [(p.name, x) for x in bad]
        b.close()
    return faults
