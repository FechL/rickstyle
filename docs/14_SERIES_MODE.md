# Series Mode (series / episodes / MENU.bat)

Added 2026-12-05 at the owner's request. The owner wants multi-episode series (10+ episodes per series) where the
**characters and places stay the same in every episode**, plus one launcher where they press a number to run a step.
Rules: RULEBOOK.md section S. Folder layout: `series/README.md`.

## Concepts
- **Series** `series/S##_<name>/`: one premise, one recurring cast, one set of places. New series = new cast + new sets.
- **Series bible** `SERI.md`: premise, format, world rules, episode list. Read it (and the previous `EPISODE.md`) before writing any script.
- **Recurring cast** `cast/cast.js`: `export const CAST = { key: { name, role, o: <rick() options>, p: <default pose> } }`.
  Optional `OUTFIT.x/HATS.x/PROPS.x` additions go above the CAST line (they are bundled into toon.js). `CAST.md` is the human list.
- **Recurring sets** `sets/sets.py`: `SERIES_SETS = { key: {'x': offset, 'desc': ...} }` plus the Blender builders (same helpers as `blender/parts/`).
  Every episode's story.js must use the same set keys and X offsets.
- **Episode** `episodes/E##_<slug>/`: `EPISODE.md` (title, links to previous episode, `**Tokoh:**` and `**Tempat:**` lines with keys), `script.txt`,
  `web/` (engine copy + story.js), `audio/`, `work/`, `stills/`, `out/`.

## Characters are code, not images
Characters are drawn by `characters/rick.js` from the option objects in the cast file. There are no character image assets to manage.
`cast_sheet.png` is only a preview for approval. In story.js, use the series cast instead of a local CASTO:
```js
import { CAST } from './cast_data.js';           // written by MENU option 6 from the series cast.js
T_.rick(g, CAST[who].o, opts);
```

## MENU.bat (repo root) -> series/_menu/menu.py
| # | Action | Does |
|---|---|---|
| 1 | List | every series/episode with step status and the next step |
| 2 | New episode | next E## number, folders, engine copy, EPISODE.md from `series/_template/`, adds a row to SERI.md |
| 3 | Info | prints the script, characters used (EPISODE.md `Tokoh:` + keys found in story.js) checked against the series cast, places checked against sets.py, every file path with [ada]/[belum] |
| 4 | Voice | free Edge TTS (Ardi + Gadis, owner picks one and renames to audio/voice.mp3) or ElevenLabs cost only (never generates paid audio) |
| 5 | Timing | tools/tighten_voice.py -> tools/timing.py --lang id -> tools/captions.py into work/ |
| 6 | Cast bundle | toonbase + rick + rick_ext + series cast -> web/toon.js, CAST export -> web/cast_data.js, generic web/sheet.html |
| 7, 8 | Render | **not wired yet** (see below) |
Non-interactive use for agents: `python series/_menu/menu.py 1` (option number as argument; options that ask questions read stdin).

## Not done yet (pending)
- **Per-episode Blender render.** `blender/build.py` concatenates every `blender/parts/*.py`, and `blender/data` + `blender/frames` are shared,
  so episodes would mix. Plan: build `scene.py` from the shared parts a/b/c/e/f + the series `sets/sets.py` only, with data/frames/out inside
  the episode folder. Deferred until the test-lottery render on the owner's laptop finishes (blender/ must not change while it runs).
- **Migrating `projects/test-lottery`** into a series: only after that render finishes and the owner agrees. It stays a standalone test video until then.
- `projects/` + `tools/new_project.py` remain for one-off videos outside a series.

## Phase folders (added 2026-12-06)
Episodes may be grouped by phase: `episodes/F1_<phase>/E01_<slug>/`. `menu.py` finds both layouts. Series 1 is `S01_nothing-makes-sense` (renamed from `S01_seri-1`).
