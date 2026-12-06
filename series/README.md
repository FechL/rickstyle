# series/ — Series Mode

A series = one premise, one recurring cast, one set of places, many episodes (10+).
Rules: RULEBOOK.md section S (Series Mode). Full explanation: docs/14_SERIES_MODE.md.

```
series/
  _menu/menu.py, sheet.html     the logic behind MENU.bat (repo root)
  _template/EPISODE.md          copied into every new episode
  S01_<name>/
    SERI.md                     series bible: premise, world rules, episode list (read before every script)
    cast/cast.js  CAST.md  cast_sheet.png     recurring cast, written once
    sets/sets.py  SETS.md  <set>.jpg          recurring sets, written once
    episodes/F1_<fase>/README.md     (optional: episodes grouped by phase)
    episodes/E01_<slug>/   or   episodes/F1_<fase>/E01_<slug>/
      EPISODE.md  script.txt
      web/        engine copy, story.js, toon.js + cast_data.js (built by MENU option 6)
      audio/      voice_*.mp3, voice.mp3 (chosen), voice_tight.wav, mix.wav
      work/       words.json, captions.ass
      stills/     mid-shot stills, contact sheet, proxy
      out/        final mp4 (never overwrite: _v2, _v3)
```
Start: double-click `MENU.bat` in the repo root.

Series 1 = `S01_nothing-makes-sense` (14 episodes, 4 phases). Characters: `cast/README.md` (one folder + README per character).
