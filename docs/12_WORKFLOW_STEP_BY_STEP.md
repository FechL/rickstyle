# Workflow, step by step (one video)

Folders per video on the owner's PC: `<Projects>\<Project>\{Raw,Claude,Rendered}`, voiceovers also saved in a `Voiceovers` folder, music/SFX in a local `SFX` folder.

| # | Step | Command / action | Output | Gate |
|---|---|---|---|---|
| 0 | Idea + title | Rulebook A; search YouTube for copycats | 3 titles, pick one | Title test |
| 1 | Script | docs/02, docs/03; 145–250 words | `projects/<slug>/script.txt` | Owner approves script BEFORE any voice |
| 2 | Voice | `python3 tools/tts.py projects/<slug>/script.txt voice.mp3 --voice ID` (prints cost) | cost message | **Wait for owner OK**, then add `--yes` (ONE take); copy to Voiceovers |
| 3 | Tighten | `python3 tools/tighten_voice.py voice.mp3 voice_tight.wav --speed 1.1` | voice_tight.wav | No clipped words; audition and approve voice |
| 4 | Timing | `python3 tools/timing.py voice_tight.wav script.txt --out work` | `work/words.json` | Paste word frames into BEATS in story.js |
| 5 | Captions | `python3 tools/captions.py work/words.json captions.ass --fix "x=y"` | captions.ass | Read every word back |
| 6 | Scaffold | `python3 tools/new_project.py <slug>` | projects/<slug>/ | |
| 7 | Cast | Write NEW cast in `<slug>_cast.js`; render a design sheet | sheet image | Owner OK; then `python3 tools/build_toon.py projects/<slug>` |
| 8 | Story + sets | Write `web/story.js` (TOTAL, SHOTS{id,a,b,set}, XF, shotAt, camAt, dofAt, actorsAt); pattern in `kit/example/soldier/story.js`. Blender sets in `blender/parts/d_sets_example.py` | | Action timeline per clause; ≥4 layers/shot |
| 9 | Stills | Cloud or demo render of the MIDDLE frame of EVERY shot, contact sheet via `tools/sheet.py` | stills | No empty/cropped/hat-only/over-zoomed; compare with `reference/celyxi` |
| 10 | Proxy + QA | Low-res moving proxy of whole video (`--engine WORKBENCH --scale 0.4` or EEVEE low samples) | preview.mp4 | `python3 tools/study/qa_motion.py preview.mp4` must PASS |
| 11 | Mix | Real music (new each video, log it) + SFX cue table → `mix.wav` | mix.wav | -14 LUFS, music ~20 dB under voice |
| 12 | Render | Blender: `RENDER_BLENDER.bat`; browser path: `tools/RENDER.bat` (set LAST, NAME) | `Rendered/<name>.mp4` | Rule 48 gate done first |
| 13 | After upload | Log stats in docs/06, corrections in docs/05 | | |

Setup needs: Python 3 (+ numpy for QA, faster-whisper for timing), ffmpeg, Node.js, Blender, Playwright (installed by the .bat). Secrets: `ELEVEN_API_KEY` in a local `.env`, never committed.

Frame math: total frames = duration × 30; `LAST = TOTAL − 1`. The `frames.json` exported from story.js is the source of truth for length (`render_blender.sh` reads it).

## Free / Indonesian variant (used for the owner's test video)
- Voice: `pip install edge-tts`, then `python tools/tts_free.py script.txt voice.mp3 [--voice id-ID-ArdiNeural|id-ID-GadisNeural] [--rate +8%]`. Free, no credits, so auditioning several voices is fine (ElevenLabs one-take rule applies only to paid credits).
- Timing: `python tools/timing.py voice_tight.wav script.txt --out work --lang id` (multilingual Whisper "small"; set env `WHISPER_MODEL=medium` for better accuracy). Always read back words.json.
- Captions: `tools/captions.py` is language-agnostic; fix mishearings with `--fix`. Lilita One covers Latin letters, so Indonesian is fine.
- Indonesian pace is ~3 words/s, so 150–185 words ≈ 50–60 s. "You see," becomes "Jadi begini,".
