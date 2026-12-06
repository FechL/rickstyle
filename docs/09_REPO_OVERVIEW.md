# Repo overview

## What this is
A kit for producing YouTube Shorts in the "Ricks Clips" style (by @caesarscales, MIT-style free kit): 2D "bean-head" characters (flat canvas cut-out cards) acting in a detailed, inked 3D world, with one continuous camera flight, narration, 1–2 word captions, music/SFX. Stories/scripts/characters must be original; only the *style* is copied. Output: 1080x1920, 30 fps (or 16:9 with `--aspect 16:9`).

## Two render back-ends
1. **three.js in headless Chromium** (`engine/`, `tools/render_pc.mjs`, `tools/RENDER.bat`): the original path. Needs a browser (Edge/Brave) with GPU; ~1 s/frame.
2. **Blender** (`blender/`): the browser only *plans* each frame (camera, actors, pose cards) and exports `frames.json` + card images; Blender builds the 3D sets from primitives with toon materials + ink outline and renders. This is the path adapted for the owner's GPU laptop. See `11_BLENDER_AND_GPU_SETUP.md`.

Cloud rendering (`tools/render.mjs`, software GL) is **only for stills/previews** (Rulebook I42).

## Folder map
```
CLAUDE.md, RULEBOOK.md      mandatory rules (read first)
README.md                   overview, quick start
characters/rick.js          LOCKED character renderer (canvas). rick_ext.js = extra outfits/hats/props. sheets/ = roster images
engine/web/                 three.js world: toonbase.js (toon char lib), paint.js (procedural textures), roman.js, motion.js, main_template.js (world+story template), lib/three.module.js
tools/                      pipeline scripts (below). tools/study/ = measurement tools incl. qa_motion.py gate. fonts/LilitaOne.ttf
blender/                    Blender stage (below)
kit/                        the older "cartoon-short-kit" this grew from (example soldier story, finish.sh, setup.sh). Reference only; never use its default characters
reference/                  ricks-study (frames, data, transcripts), celyxi (set-quality refs), kit-reports (look-match reports), triple_hook_transcript.txt
docs/                       documentation (this folder)
projects/<slug>/            one-off videos, created by tools/new_project.py
series/S##_<name>/          Series Mode: recurring cast + sets + episodes/E##_<slug>/ (docs/14)
MENU.bat                    numbered launcher for series steps (series/_menu/menu.py)
```

## tools/ scripts
| Script | Purpose |
|---|---|
| new_project.py `<slug>` | Scaffold `projects/<slug>/` (web/ engine copy, main.js template, script.txt, `<slug>_cast.js`) |
| tts.py script out.mp3 --voice ID [--yes] | ElevenLabs eleven_v3 narration. Prints credit cost (~1 credit/char) and stops unless `--yes`. ONE take. Key from `ELEVEN_API_KEY` env or `.env` |
| tighten_voice.py in out.wav [--speed 1.1] | Silence-only trimming (-58 dB, 90 ms guards). Never clips words |
| timing.py voice script --out work | faster-whisper word timestamps → `work/words.json` |
| captions.py words.json captions.ass [--fix "a=b"] | 1-word ASS captions, Lilita One 104px, y≈1250 |
| build_toon.py projects/<slug> | Bundle toonbase + rick + rick_ext + cast into `web/toon.js`. Re-run after ANY character edit |
| render.mjs | Cloud stills (swiftshader) |
| render_pc.mjs + RENDER.bat | Browser-based GPU render on Windows (Edge d3d11, Brave fallback) then ffmpeg finish |
| sheet.py | Contact sheets from stills |
| study/*.py | Measurements on reference videos; `qa_motion.py` is the gate |

## blender/ files
| File | Purpose |
|---|---|
| parts/a_lib.py | Arg parsing, render engine setup (EEVEE / CYCLES+GPU detect / WORKBENCH), toon + emission + texture + fade materials, inverted-hull ink, geometry builders (box, cyl, sphere, torus…) |
| parts/b_props.py | Props: rooms, lamps, desks, shelves, books, rounded boxes, cartoon car |
| parts/c_fx.py | 3D FX pool: coins, bills, smoke, sweat, shock rings, sparks, fly |
| parts/d_sets_example.py | **Your sets** (`SETS`, `SET_X`, `SET_LOOK`). Example: street + study |
| parts/e_cards_cam.py | Lights, character cards (emission+alpha billboards), camera |
| parts/f_drive.py | Per-frame driver: loads `data/frames.json`, shows set, camera, cards, renders, dissolves, `--resume` |
| build.py | Concatenates `parts/*.py` (name order) into `scene.py`. **Never hand-edit scene.py; edit parts then run build.py** |
| export.mjs + web/ | Playwright export of story.js → `data/frames.json`, `data/cards/*.webp`, `data/tex/*.png` |
| RENDER_BLENDER.bat / render_blender.sh | Windows / Linux full render + ffmpeg finish |
| check_gpu.py | Prints which GPU backends Blender sees |
| demo/, demo_*.jpg | Sample output of the example sets |

## Coordinate conventions
Sets are built in three.js Y-up coordinates under `ROOT` (rotated +90° on X in Blender) so camera data from the browser applies directly. Each set sits at its own X offset (`SET_X`) so sets never overlap. Character card: 600x1000 design, soles at y=975, card height 2.25 m (`CM`), scaled by `CS=1.3` in Blender.
