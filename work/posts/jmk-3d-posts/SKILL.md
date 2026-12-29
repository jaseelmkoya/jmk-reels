---
name: jmk-3d-posts
description: Make JMK's Instagram image posts and stories (@jmk.space) as full 3D Three.js scenes with a real 3D background (classroom board, lab, Kerala road, space, neon grid, sunset sea, colour studio) and "take part" layouts such as guess-then-swipe, swipe panoramas and count-it slides. Use for every feed image, carousel, quiz, formula card, PYQ carousel, this-or-that post or Story B, including the weekly batch of image posts, and whenever JMK says posts look plain or flat, or asks for 3D, a better background or more interactive posts. For videos and reels use the reel skills instead.
---

# JMK 3D posts

JMK (29 Dec 2026) found the posts plain: a diagram pasted on a flat gradient. He wants 3D diagrams, a proper set background, and posts that make the student *do* something. So the diagram now stands inside a 3D place, with real light and shadow, and every post asks for an action.

This skill covers how a post looks and is built. The weekly task's own rules on topics, accuracy, PYQ labels, times, captions and scheduling stay in force. JMK does not see posts before they go live, so a doubtful poster is fixed or dropped.

## Build

1. Copy `kit/` out of the skill folder once per run (the skill folder may be read-only), for example to `work/posts/kit3d/`.
2. Copy `kit/example/build.py` to the day's or week's folder and replace `SCENES` and `POSTS`. It is a working set of seven posts, one per environment. Run it with `KIT=<path to kit> OUT=<output folder> python3 build.py`.
3. `make()` lays out the text, measures the space left, renders each scene so its objects fill exactly that space, composes, and checks. Rebuild part of it with `build.py <name part>`; if only wording changed, `build.py text <name part>` keeps the rendered 3D.
4. Every line of the report must say `ok`. It catches text or labels that overlap, text over the 3D object, objects cut at the edge, weak contrast, the story safe area, and banned words (JMK's full name, reel, video, Short, 6:30). Run `bad_words(text)` from `poster.py` on captions and YouTube texts too.
5. The report cannot judge physics or Malayalam. Open every JPG with Read and look at it as a teacher marking an answer.

Needs Python Playwright with Chromium. Three.js, fonts and icons are in the kit. About 5 seconds per scene.

`references/scenes.md` lists every environment, 3D object, option and text class. Read it before writing `SCENES`.

## Choose the background

Match the place to the topic and do not use the same one twice in a row.

| Environment | Good for |
|---|---|
| `board` | formula cards, derivations, PYQ steps |
| `lab` | pendulum, spring, fluids, experiments |
| `road` | physics in real life |
| `space` | space facts, gravitation, nuclei |
| `neon` | atoms, nuclei, semiconductors, quizzes |
| `sea` | waves, sound, oscillations |
| `studio` | this-or-that (two colours), simple quizzes |

Change `seed`, colours and camera between weeks so that the same environment does not look identical. Add a new environment or object to the kit when a topic needs one, instead of forcing a wrong one.

## Make the student take part

A still image cannot move, but a swipe can. Pick one pattern per post.

- **Guess, then swipe.** Slide 1 has the question and options, slide 2 the answer. Never let a label, arrow or formula on slide 1 give the answer away: use `show=False` to hide labels.
- **Same camera, one change.** Two or three slides use the same scene and camera and only one thing changes (labels appear, the string gets longer, the gas gets hotter). Swiping then feels like the picture moves.
- **Swipe panorama.** One wide room runs across all slides (`slices=3`), so the scene continues past the edge and pulls the swipe. Give each object a `slot`.
- **Count it / find it.** "How many nodes?", "Which arrow is wrong?". If a slide shows something wrong on purpose, say so on that slide, because slides get screenshotted alone.
- **Pick a side.** Two-colour studio with A and B blocks, asking for a comment.

The `swipe` pill names what comes next ("ഉത്തരം 👉", "കാരണം 👉"), which works better than a bare "Swipe".

## Keep it readable

- One hook at the top, one object in the middle, one action at the bottom. If `make()` warns that little space is left for the object, cut words or add a slide.
- Long steps go on `card` panels over the same background. Do not put plain text over a busy picture.
- Graphs (Planck curve, I–V curve, energy levels, V–T) stay 2D: compute the curve and put the SVG inside a `card`. Perspective would distort the values.
- Footer and names are built in: `@jmk.space` and `JMK Space`.

## Physics in 3D

Perspective can make a correct model look wrong, so check the picture, not only the numbers.

- Take sizes from the relation: orbit radii 1 : 4 : 9, pipe areas from A₁v₁ = A₂v₂, arrow lengths proportional to the quantity. The kit objects already do this; keep it when you change them.
- Attach labels to points of the model (the `L` list), never to pixel positions.
- Lengths being compared must stand at the same depth (`z`), otherwise the nearer one looks longer.
- Mark artist's impressions such as a black hole "Illustration".
- In STATUS.md write, for each scene, what you checked.
