# Scenes, objects and text

## Scene

```python
dict(name="quiz", env="neon", envOpt={}, slices=1,
     cam=dict(pos=[0,5.2,20], look=[0,4.3,0], fov=36),
     objs=[dict(n="bohr", pos=[0,0,0], rot=[0,0,0], s=1, o=dict(at=3, to=2))])
```

- Floor or table top is y = 0, objects stand near z = 0, the camera looks towards −z. One unit is roughly 65 px.
- `fit` is filled in by `make()`: the lens zooms and shifts until the objects and their labels fill the free space. `fit=None` turns it off (used for the board formula card, where the object is a small extra). `zoomMin` / `zoomMax` limit it (.55 / 1.5).
- Object keys: `labels=False` hides its labels, `prop=1` marks decoration that must not steer the framing, `slot=i, px=500` places it on slide i of a panorama at that x.
- Extra labels: `labels=[[[x,y,z], "text", "#fff", 34, 1]]` on the scene. The last number: 0 = chip, 1 = plain with dark outline, 2 = plain.
- Panorama (`slices=3`): use a far camera with a narrow lens (`pos z 36, fov 20`), otherwise round objects at the sides look oval.
- A story (1920 high) needs its own scene entry, because its free space is different.

## Environments (`envOpt`)

| env | options |
|---|---|
| `board` | `w`, `h`, `cy` board size and height, `tray=False` |
| `lab` | `at=[[x, z, colour, size], …]` flasks, `props=False` |
| `studio` | `a` colour, or `a` and `b` for a two-colour split; `shapes`, `at=[[x,y,z,r], …]` floating shapes (`[]` = none) |
| `road` | `sunx`, `lane` |
| `space` | `planet=False`, `pr` radius, `py` height, `pc` planet colour, `ac` atmosphere colour, `neb` list of "r,g,b" |
| `neon` | `hz` horizon colour, `bg`, `c1` grid colour |
| `sea` | `sunx`, `y` sea level |

All take `seed`. Colours inside `envOpt` and `o` are numbers (`0x1f7ae0`), except those shown as strings (`hz`, `bg`, `pc`).

## Objects (`o`)

| n | shows | options |
|---|---|---|
| `pend` | simple pendulum on a stand | `th` degrees, `L`, `Lt` label text, `h` support height, `r` bob, `ghost=[angles]`, `forces=1` (T and mg at the extreme position, T = mg cosθ), `c` |
| `spring` | block on a smooth surface | `x` displacement of the block (negative = compressed), `c` |
| `string` | standing wave, n loops | `n`, `A`, `y`, `labels=False` |
| `lwave` | longitudinal wave with C and R | `y`, `c` |
| `gas` | molecules in a box | `v` in m/s (arrow length follows it), `n`, `c`, `seed` (same seed = same positions) |
| `tyre` | wheel on the ground | `hot=1` |
| `pipe` | Bernoulli pipe, A₂ = A₁/2 and v₂ = 2v₁ | `full=1` adds P₁A₁, P₂A₂, h₁, h₂, B, D for the proof |
| `engine` | heat engine with Q₁, W, Q₂ | – |
| `bohr` | orbits with radii 1 : 4 : 9 | `at` orbit of the electron, `to` transition, `a` angle, `y`, `tilt`, `labels=False` |
| `nucleus` | Z protons (red), N neutrons (blue-grey) | `Z`, `N`, `r`, `y`, `glow` |
| `pn` | junction at zero bias: ions, holes, electrons, E from n to p | `w` half-width of the depletion region |
| `blackhole` | shadow and disk, an illustration | `r`, `y` |
| `star` | glowing star | `r`, `y`, `c`, `glow` |
| `block` | 3D block with a letter | `t`, `c`, `tc`, `k` size |

### New object

Add a function to `kit/objects.js` that returns `{ g, L }`: a group, and labels as `[V(x,y,z), html, colour, px, kind]` in the object's own coordinates. Use the helpers in `base.js`: `mesh`, `rbox` (rounded box), `arrow(colour, from, direction, length, radius)`, `tube(points)`, `dash(points)`, `glass()`, `E()` glowing colour, `M()` solid material, `sign('+')`, `glow()`. Compute positions from the formula. Render it once alone and look at it before using it in a post.

## Post

```python
Post("quiz", "quiz", "neon", top="…html…", bottom="…html…", slice=0, show=True, page="1/3", swipe="ഉത്തരം 👉", h=1350)
```

Name, scene name, theme (same name as the environment), then html above and below the object. `show=False` hides the labels of that slide. `h=1920` for a story. `css` adds page-specific CSS. `scrim` (0–1) is the shade behind the hook.

Text classes: `tag` chapter pill · `h1` (74 px), `h2` (58 px) hook · `a1`, `a2` highlight colours · `nw` keeps words on one line · `card` panel · `eq` formula box · `grid` two columns · `f`, `l` formula and its caption · `opt` option with `<b>A</b>`, `opt ok` = correct answer in green · `cta` call to action.

Write subscripts as `<sub>`, powers as `<sup>`, minus as `−`. English and Malayalam fonts are paired automatically.
