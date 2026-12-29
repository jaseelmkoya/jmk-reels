"""Worked example: one post per environment. Copy this file into work/posts/<date>/build.py and change the content.
python3 build.py            -> 3D pictures (slow part) + posters
python3 build.py text       -> only the posters, using the 3D pictures already rendered
python3 build.py quiz       -> only the posters (and their scenes) whose name contains "quiz" """
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ.get("KIT", os.path.dirname(HERE)))
from poster import Post, make
OUT = os.environ.get("OUT", os.path.join(HERE, "out")); cam = lambda pos, look, fov=36: dict(pos=pos, look=look, fov=fov)
WAVE = dict(env="sea", cam=cam([0, 5, 20], [0, 5.2, 0]), objs=[dict(n="string", o=dict(n=3))])
SCENES = [
 # swipe panorama: one room across 3 slides (slot = slide the object belongs to); length L on slide 1, 4L on slide 2, same scale
 dict(name="pend", env="lab", slices=3, cam=cam([0, 5.6, 36], [0, 5.6, 0], 20), envOpt=dict(at=[[-14.6, -5, 0x38d0e0, 1.1], [5.4, -5, 0xff8a4a, 1.25], [13, -4, 0x9be36a, 1.5]]),
      objs=[dict(n="pend", slot=0, px=470, o=dict(L=1.3, r=.3, h=6.3, th=20, ghost=[-20, 0])), dict(n="pend", slot=1, px=500, o=dict(L=5.2, r=.3, Lt="4L", h=6.3, th=20, ghost=[-20, -10, 0, 10]))]),
 dict(name="quiz", env="neon", cam=cam([0, 5.2, 20], [0, 4.3, 0]), objs=[dict(n="bohr", o=dict(at=3, to=2, a=205, y=4.2))]),
 dict(name="quizB", env="neon", cam=cam([0, 5.2, 20], [0, 4.3, 0]), objs=[dict(n="bohr", o=dict(at=2, a=205, y=4.2))]),
 dict(name="formula", env="board", fit=None, cam=cam([0, 6.2, 21], [0, 6.0, 0]), objs=[dict(n="nucleus", pos=[3.2, 0, 1.6], s=.55, o=dict(Z=6, N=6, r=.62, y=2.5, glow="0,0,0"))]),
 dict(name="tyre", env="road", cam=cam([0, 3.4, 20], [0, 5.6, 0]), objs=[dict(n="tyre", rot=[0, -.55, 0], pos=[.4, 0, 1])]),
 dict(name="choice", env="studio", envOpt=dict(a=0x6fb2ff, b=0xff8fb0, at=[]), cam=cam([0, 5.4, 21], [0, 5.0, 0], 34), objs=[dict(n="pend", s=.66, pos=[-2.3, 0, 0], labels=False, o=dict(ghost=[-24, 0])), dict(n="spring", s=.47, pos=[2.85, 0, 0], labels=False), dict(n="block", pos=[-3.3, 0, 5.2], s=.62, o=dict(t="A", c=0x0f4fae)), dict(n="block", pos=[2.35, 0, 5.2], s=.62, o=dict(t="B", c=0xc0134f))]),
 dict(name="space", env="space", cam=cam([0, 4.5, 20], [0, 5.4, 0]), objs=[dict(n="blackhole", pos=[0, .3, 0])]),
 dict(name="wave", **WAVE),
]
OS, WV, AT = [f"<div class='tag'>{x}</div>" for x in ("PLUS ONE PHYSICS · OSCILLATIONS", "PLUS ONE PHYSICS · WAVES", "PLUS TWO PHYSICS · ATOMS")]
OPT = lambda cols, *o: f"<div class='grid' style='grid-template-columns:repeat({cols},1fr)'>" + "".join(f"<div class='opt'><b>{'ABCD'[i]}</b>{x}</div>" for i, x in enumerate(o)) + "</div>"
POSTS = [
 Post("pend1", "pend", "lab", slice=0, page="1/3", swipe="Swipe 👉", top=f"{OS}<h1>String-ന്റെ length <span class='a1 nw'>4 മടങ്ങ്</span> ആക്കിയാൽ time period എത്ര മടങ്ങാകും? 🤔</h1>",
      bottom=OPT(3, 2, 4, 16) + "<div class='cta'>ആദ്യം ഉത്തരം പറയൂ, എന്നിട്ട് swipe ചെയ്യൂ</div>"),
 Post("pend2", "pend", "lab", slice=1, page="2/3", swipe="കാരണം 👉", top=f"{OS}<h1>Length 4L ആയാൽ time period <span class='a1 nw'>2 മടങ്ങ്</span> ✅</h1>", bottom="<div class='eq'>T = 2π√(L/g) &nbsp;⇒&nbsp; T ∝ √L</div>"),
 Post("pend3", "pend", "lab", slice=2, page="3/3", top=f"{OS}<h2>എന്തുകൊണ്ട് 4 അല്ല, <span class='a1'>2</span>?</h2><div class='card'>T<sub>1</sub> = 2π√(L/g)<br>T<sub>2</sub> = 2π√(4L/g) = 2 × 2π√(L/g)<br><span class='a1'>T<sub>2</sub> = 2T<sub>1</sub></span></div><div class='card'>⚠️ ഈ formula <span class='a2'>small angle</span>-ൽ മാത്രം. Bob-ന്റെ mass T-യെ ബാധിക്കില്ല.</div>",
      bottom="<div class='cta'>നിങ്ങൾ പറഞ്ഞത് A ആയിരുന്നോ? Comment ചെയ്യൂ 👇<br>Save 📌 · Share 📤 · Follow 🔔</div>"),
 Post("wave1", "wave", "sea", show=False, page="1/2", swipe="എണ്ണിയോ? 👉", top=f"{WV}<h1>ഈ string-ൽ എത്ര <span class='a1'>node</span>, എത്ര <span class='a1'>antinode</span>? 👀</h1>", bottom=OPT(3, "3, 3", "4, 3", "3, 4")),
 Post("wave2", "wave", "sea", page="2/2", top=f"{WV}<h1><span class='a1'>4 nodes</span>, <span class='a1'>3 antinodes</span> ✅</h1>", bottom="<div class='eq'>L = 3 × λ/2</div>"),
 Post("quiz", "quiz", "neon", top=f"{AT}<h1 style='font-size:62px'>Hydrogen-ൽ electron <span class='a1 nw'>n = 3 → n = 2</span> ചാടുമ്പോൾ photon energy എത്ര? ⚛️</h1>",
      bottom=OPT(2, "1.51 eV", "1.89 eV", "3.40 eV", "10.2 eV") + "<div class='cta'>Comment ചെയ്യൂ 👇 ഉത്തരം നാളെ രാവിലെ story-യിൽ</div>"),
 Post("quiz_storyB", "quizB", "neon", h=1920, top=f"{AT}<h1>ഇന്നലത്തെ quiz-ന്റെ <span class='a1'>ഉത്തരം</span> ✅</h1><div class='opt ok' style='align-self:center;font-size:60px;padding:18px 44px'><b>B</b>1.89 eV</div>",
      bottom="<div class='card'>E<sub>n</sub> = −13.6/n² eV<br>E<sub>3</sub> = −1.51 eV · E<sub>2</sub> = −3.40 eV<br><span class='a1'>Photon energy = E<sub>3</sub> − E<sub>2</sub> = 1.89 eV</span></div>"),
 Post("formula", "formula", "board", scrim=0, css=".wrap{left:86px;right:86px;top:76px}.fc{background:rgba(6,30,21,.5);border:3px dashed rgba(255,255,255,.4);border-radius:20px;padding:16px 24px}.f{font-size:52px}.l{font-size:32px}", top="<div class='tag'>PLUS TWO PHYSICS · NUCLEI</div><h2>Nuclei: പ്രധാന <span class='a1'>formulas</span> 📌</h2><div class='grid'><div class='fc'><div class='l'>Nuclear radius</div><div class='f'>R = R<sub>0</sub>A<sup>1/3</sup></div><div class='l'>R<sub>0</sub> = 1.2 × 10<sup>−15</sup> m</div></div><div class='fc'><div class='l'>Nuclear density</div><div class='f'>≈ 2.3 × 10<sup>17</sup></div><div class='l'>kg/m³ · A-യെ ആശ്രയിക്കില്ല</div></div><div class='fc' style='grid-column:1/3'><div class='l'>Mass defect</div><div class='f'>ΔM = [Zm<sub>p</sub> + (A − Z)m<sub>n</sub>] − M</div></div><div class='fc'><div class='l'>Binding energy</div><div class='f'>E<sub>b</sub> = ΔM c²</div></div><div class='fc'><div class='l'>Binding energy per nucleon</div><div class='f'>E<sub>bn</sub> = E<sub>b</sub>/A</div></div></div>",
      bottom="<div class='card' style='align-self:flex-start;width:540px'>1 u = 931.5 MeV/c²<br><span class='a1'>Save ചെയ്തു വെച്ചോ 📌</span></div>"),
 Post("tyre", "tyre", "road", page="1/3", swipe="ഉത്തരം 👉", top="<div class='tag'>PLUS ONE PHYSICS · KINETIC THEORY</div><h1>Long drive കഴിഞ്ഞാൽ <span class='a1 nw'>tyre pressure</span> കൂടുന്നത് എന്തുകൊണ്ട്? 🚗</h1>"),
 Post("choice", "choice", "studio", scrim=.35, top=f"{OS}<h1>ഏത് <span class='a1'>derivation</span> ആണ് നിങ്ങൾക്ക് എളുപ്പം? 🤔</h1><div class='grid'><div class='card' style='text-align:center'><span class='a2'>Simple pendulum</span><br>T = 2π√(L/g)</div><div class='card' style='text-align:center'><span class='a1'>Spring–mass</span><br>T = 2π√(m/k)</div></div>", bottom="<div class='cta' style='font-size:42px'>A or B? Comment ചെയ്യൂ 👇</div>"),
 Post("space", "space", "space", page="1/3", swipe="എങ്ങനെ? 👉", top="<div class='tag'>SPACE FACT · PLUS ONE PHYSICS · WAVES</div><h1>Space-ൽ sound ഇല്ല… പക്ഷേ ഒരു <span class='a1 nw'>black hole</span> 'പാടുന്നു'! 🎵</h1>", bottom="<div class='cta' style='font-size:28px'>Illustration</div>"),
]
if __name__ == "__main__":
    a = sys.argv[1:]; t = a[:1] == ["text"]; sys.exit(1 if make(SCENES, POSTS, OUT, only=a[1:] if t else a, text_only=t) else 0)
