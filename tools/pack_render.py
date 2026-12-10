"""Make a self-contained render package (zip) for a Windows laptop that only has Blender + ffmpeg.

Usage:
  python3 tools/pack_render.py projects/<slug>                      full video (needs mix.wav)
  python3 tools/pack_render.py projects/<slug> --seconds 5 --voice-only      short test package
Options:
  --seconds N     only the first N seconds (test package)
  --voice-only    use the narration wav as the sound track when there is no mix.wav
  --samples N     EEVEE samples (default 16)

Output: <video>/packages/<name>_v<N>.zip. Never overwrites. On the laptop: extract, double-click RENDER_PAKET.bat.
"""
import argparse, glob, json, os, re, subprocess, sys, zipfile

TOOLS = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(TOOLS, 'paket')
FPS = 30


class PackError(Exception):
    pass


def first(*paths):
    return next((p for p in paths if p and os.path.isfile(p)), None)


def newest(*patterns):
    found = [p for pat in patterns for p in glob.glob(pat)]
    return max(found, key=os.path.getmtime) if found else None


def locate(video):
    """Paths of everything a render needs, for projects/<slug>/ and series episodes. Missing ones are None."""
    video = os.path.abspath(video)
    blender = os.path.join(video, 'blender')
    j = lambda *a: os.path.join(video, *a)
    return {
        'video': video,
        'blender': blender,
        'frames': first(j('blender', 'data', 'frames.json')),
        'build': first(j('blender', 'build.py')),
        'mix': first(j('mix.wav'), j('audio', 'mix.wav'), j('blender', 'mix.wav')),
        'voice': newest(j('voice*_tight.wav'), j('audio', 'voice*_tight.wav')),
        'captions': first(j('captions.ass'), j('work', 'captions.ass'), j('blender', 'captions.ass')),
        'font': first(os.path.join(TOOLS, 'fonts', 'LilitaOne.ttf')),
    }


def next_name(out_dir, base):
    used = [int(m.group(1)) for f in glob.glob(os.path.join(out_dir, base + '_v*.zip'))
            if (m := re.search(r'_v(\d+)\.zip$', f))]
    return f'{base}_v{max(used, default=0) + 1}'


def pack(video, seconds=None, voice_only=False, samples=16, log=print):
    p = locate(video)
    if not p['frames']:
        raise PackError('blender/data/frames.json belum ada. Ekspor dulu: cd blender && node export.mjs data')
    audio = p['mix'] or (p['voice'] if voice_only else None)
    if not audio:
        raise PackError('mix.wav belum ada' + ('' if voice_only else ' (untuk uji tanpa musik pakai --voice-only)'))
    if not p['captions']:
        raise PackError('captions.ass belum ada')
    if not p['font']:
        raise PackError('tools/fonts/LilitaOne.ttf tidak ditemukan')
    if p['build']:
        r = subprocess.run([sys.executable, p['build']], cwd=p['blender'], capture_output=True, text=True)
        if r.returncode:
            raise PackError('build.py gagal:\n' + r.stderr[-1500:])
        log(r.stdout.strip())
    scene = first(os.path.join(p['blender'], 'scene.py'))
    if not scene:
        raise PackError('blender/scene.py belum ada')

    with open(p['frames'], encoding='utf-8') as fh:
        frames = json.load(fh)
    total = len(frames)
    if [fr['f'] for fr in frames] != list(range(total)):
        raise PackError('frames.json tidak berurutan dari 0. Ekspor ulang seluruh video.')
    count = min(total, max(1, round(seconds * FPS))) if seconds else total
    frames = frames[:count]

    data = os.path.dirname(p['frames'])
    ids = {a['id'] for fr in frames for st in (fr, fr.get('blend') or {}) for a in st.get('actors', [])}
    cards = [os.path.join(data, 'cards', f'c{i}.webp') for i in sorted(ids)]
    missing = [c for c in cards if not os.path.isfile(c)]
    if missing:
        raise PackError(f'{len(missing)} kartu tokoh hilang, mis. {os.path.basename(missing[0])}. Ekspor ulang.')

    slug = os.path.basename(p['video'])
    base = slug if count == total else f'{slug}_uji{round(count / FPS)}d'
    out_dir = os.path.join(p['video'], 'packages')
    os.makedirs(out_dir, exist_ok=True)
    name = next_name(out_dir, base)
    config = {'name': name, 'slug': slug, 'last': count - 1, 'fps': FPS, 'samples': samples,
              'test': count != total, 'voice_only': audio != p['mix']}

    zpath = os.path.join(out_dir, name + '.zip')
    tmp = zpath + '.part'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        def add(src, arc):
            stored = arc.endswith(('.webp', '.png', '.jpg', '.ttf'))
            z.write(src, f'{name}/{arc}', zipfile.ZIP_STORED if stored else zipfile.ZIP_DEFLATED)

        add(scene, 'scene.py')
        z.writestr(f'{name}/data/frames.json', json.dumps(frames))
        for c in cards:
            add(c, 'data/cards/' + os.path.basename(c))
        for t in sorted(glob.glob(os.path.join(data, 'tex', '*.png'))):
            add(t, 'data/tex/' + os.path.basename(t))
        add(audio, 'mix.wav')
        add(p['captions'], 'captions.ass')
        add(p['font'], 'fonts/LilitaOne.ttf')
        add(os.path.join(KIT, 'render_paket.py'), 'render_paket.py')
        with open(os.path.join(KIT, 'RENDER_PAKET.bat'), encoding='ascii') as fh:
            bat = fh.read().replace('\r\n', '\n').replace('\n', '\r\n')      # cmd.exe needs CRLF
        z.writestr(f'{name}/RENDER_PAKET.bat', bat.encode('ascii'))
        z.writestr(f'{name}/paket.json', json.dumps(config, indent=2))
    os.replace(tmp, zpath)
    log(f'{zpath}  ({os.path.getsize(zpath) / 1e6:.1f} MB, {count} frame, {len(cards)} kartu)')
    return zpath


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('video')
    ap.add_argument('--seconds', type=float)
    ap.add_argument('--voice-only', action='store_true')
    ap.add_argument('--samples', type=int, default=16)
    a = ap.parse_args()
    try:
        pack(a.video, a.seconds, a.voice_only, a.samples)
    except PackError as e:
        sys.exit(f'GAGAL: {e}')
