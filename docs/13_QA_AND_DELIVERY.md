# QA and delivery

## QA gate
`python3 tools/study/qa_motion.py preview.mp4` (needs numpy, ffmpeg; uses tools/study/motion.py). Thresholds (≈ what 75% of Ricks videos reach): ≥95% frames moving, ≥91% local (non-camera) motion, ≤4.5% dead frames, longest dead run ≤0.7 s, moving area ≥30%, composition change ≤2.2 s, ≤2 hard cuts. If it fails: add story actions, reactors, background life, parallax, faster composition changes. Do NOT just add camera wiggle. Fix and re-run until PASS.

## Pre-delivery checklist (from RULEBOOK, tick each)
- Story with person/trick/twist; title passes test; hook passes triple hook (docs/03)
- Every clause has action + camera move; every shot ≥4 layers (A/D + F + G)
- New cast approved; faces pure white; extras in ≥25% frames
- Only characters 2D; no feet/legs/body-only frames
- ≥4 hue families, bright, 3–6 in-world signs
- Mid-shot stills of EVERY shot checked
- QA PASS
- Audio rules met; ending spectacle + reaction, cut ~0.3 s after last word
- Output name doesn't overwrite an older render

## Agent behaviour rules
- Report outcomes honestly; say if something was not run/verified (e.g. GPU rendering on the owner's laptop is untested until they run the demo).
- Ask before spending ElevenLabs credits (state cost first). Ask before outward actions.
- Never use old characters; never use the kit's default characters; never commit keys.
- Edit `blender/parts/*.py`, then run `python build.py`; don't hand-edit `scene.py`.
- Heavy renders happen on the owner's PC, not in the cloud.
- Talk to the owner in Indonesian, simply.
