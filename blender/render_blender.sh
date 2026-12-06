#!/usr/bin/env bash
# Linux version of RENDER_BLENDER.bat: frames on your GPU, then glow + captions + sound.
#   ./render_blender.sh [name]          -> Rendered/<name>.mp4 (then _v2, _v3, ...; never overwrites)
# Needs in this folder: web/story.js, web/toon.js (or an existing data/), mix.wav, captions.ass.
# Safe to stop and re-run: it resumes. After changing the story or sets, delete frames/ (and data/ if the
# story or cast changed), otherwise the old ones are reused.
# Optional env: LAST (last frame, default: all), SAMPLES (16), ENGINE (EEVEE), BLENDER (path to blender).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
die() { echo "ERROR: $*" >&2; exit 1; }

NAME="${1:-my_short}"
SAMPLES="${SAMPLES:-16}"
ENGINE="${ENGINE:-EEVEE}"   # EEVEE (GPU, fast) or CYCLES (auto OptiX/CUDA/HIP/Metal, CPU fallback)
BLENDER="${BLENDER:-blender}"

for cmd in ffmpeg python3 "$BLENDER"; do command -v "$cmd" >/dev/null || die "$cmd is missing."; done
# check these before rendering, not after hours of frames
for f in mix.wav captions.ass; do [[ -f $f ]] || die "$f is missing from $PWD"; done
FONTS=fonts; [[ -d $FONTS ]] || FONTS=../tools/fonts

python3 build.py
if [[ ! -f data/frames.json ]]; then
  command -v node >/dev/null || die "Node.js is missing."
  node -e "require.resolve('playwright')" 2>/dev/null || die "Playwright is missing. In the repo root run: npm install --prefix . --no-save --no-package-lock playwright && npx playwright install chromium"
  [[ -f web/story.js && -f web/toon.js ]] || die "Put your story.js and the built toon.js in $PWD/web/ first."
  echo "Exporting characters and cameras..."
  # export to a temporary folder so a failed export never leaves a half-filled data/ behind
  rm -rf data.partial
  node export.mjs data.partial
  rm -rf data
  mv data.partial data
fi

TOTAL=$(python3 -c "import json; print(len(json.load(open('data/frames.json'))))")
LAST="${LAST:-$((TOTAL - 1))}"

echo "Step 1/2: rendering frames 0-$LAST."
"$BLENDER" -b --python-exit-code 1 -P scene.py -- --data data --out frames --frames "0-$LAST" --engine "$ENGINE" --samples "$SAMPLES" --resume \
  || die "Blender stopped early (see above). Re-running resumes."
for ((i = 0; i <= LAST; i++)); do
  printf -v f 'frames/f%04d.jpg' "$i"
  [[ -s $f ]] || die "$f was not rendered. Re-running resumes."
done

mkdir -p Rendered
OUT="Rendered/$NAME.mp4"
N=1
while [[ -e $OUT ]]; do N=$((N + 1)); OUT="Rendered/${NAME}_v$N.mp4"; done

echo "Step 2/2: glow, captions and sound -> $OUT"
ffmpeg -v warning -stats -n -framerate 30 -i frames/f%04d.jpg -i mix.wav -filter_complex "[0:v]format=gbrp,split[a][b];[b]curves=all='0/0 0.5/0 1/1',gblur=sigma=20[g];[a][g]blend=all_mode=screen:all_opacity=0.4,format=yuv420p,ass=captions.ass:fontsdir=$FONTS[v]" \
  -map "[v]" -map 1:a -frames:v "$((LAST + 1))" -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
echo "Done: $PWD/$OUT"
