# RULEBOOK explained for agents

`RULEBOOK.md` (51 rules, sections A–I) is mandatory 100% of the time. This is a map, not a replacement; when in doubt read the original.

## Non-negotiables (violating any = redo)
- **Story, not explainer**: a specific person + trick/loophole + twist. Money lane (cons, gambling, heists, loopholes). Check YouTube for copycats first (A1–A4).
- **Characters**: locked style from `characters/rick.js`; NEW cast every video; show a design sheet and get an OK before building (D18–D19). Faces PURE WHITE, never lit/tinted (D20). ≥3 characters on screen in ≥25% of frames (D21).
- **Only characters are 2D.** Coins, smoke, paper, sweat, sparks, signs, "!" marks, confetti etc. are real 3D with ink outline (D22b). In Blender use `parts/c_fx.py`.
- **Motion every frame**: word-by-word action timeline; each shot stacks ≥4 of 7 layers (A story action, B face, C body, D reactors, E props/FX, F living environment, G parallax), always A or D plus F and G. No wiggle as a substitute for acting (E23–E27).
- **Camera**: one continuous flight, moving ≥83% of frames, new composition every ≤2.2 s via camera moves; ≤2 hard cuts, on a word onset. No body-part-only, hat-only, cropped-face, over-zoomed frames. Every camera key must stay inside set walls/ceiling (F28–F33, 51).
- **Look**: bright (≈0.64), ≥4 hue families per frame, 3–6 in-world signs, dense inked sets, softened backgrounds (G34–G37, 49). Sets are the main attraction (docs/08 is the bar).
- **Hook**: frame 0 is the hook happening with the camera already moving; second visual beat by 2.5 s. Ending = biggest spectacle, then reaction/sign, cut ~0.3 s after last word. No CTA (H39–H41, B6).
- **Voice/Audio**: ElevenLabs ONE take, state credit cost and WAIT for OK. Silence-only trimming, never clip a word. Real music/SFX files (new track every video, keep a music log), music ~20 dB under voice, SFX ~8 hits/10 s at ~-12 dB, master -14 LUFS / -2 dBTP (C12–C17, 50).
- **Captions**: 1–2 words, Lilita One, white with black outline, y≈1250–1350 of 1920 (G38).
- **Process**: render on the user's own PC (RENDER bat), cloud only for stills/previews (I42). Mid-shot still of EVERY shot checked (I43). `qa_motion.py` must PASS. Never overwrite a render (`_v2`, `_v3`). Never commit API keys (I44, I47).
- **Rule 48 gate**: before any RENDER .bat: whole-video low-res proxy passes QA, no motion quantised coarser than 0.02, every set detail-passed and compared with Ricks frames, every voice auditioned, checklist ticked. "Go"/"run it" does NOT skip this.

## Script formula (B5–B11)
Hook (8–20 words, ~3 s) → "You see," context → hero mocked in short quoted jokes → time-marker escalation → "Wait, …?" beat → twist → "You see," + everyday analogy → final physical image callback. 145–250 words, ~3.7 words/s, 40–65 s, present tense, "you", specific numbers, a joke every ~10 s, every clause actable. v3 audio tags ([excited], [whispers]).

## Titles
Patterns: "The [object/person] That [impossible thing]", "Why [perfect thing] Doesn't Work", "The [job/place/rule] Nobody [expected]", "Why [group] [odd thing]", "The [X] That Breaks [law]". Write 3, pick the most impossible-sounding.

## After each upload
Log stats in docs/06 (create if missing), add corrections to docs/05, update the rulebook if a rule changes.
