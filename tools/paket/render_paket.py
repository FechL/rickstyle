"""Render driver inside a package. Runs in Blender's own Python, so the laptop needs no Python install:
    blender -b --factory-startup --python-exit-code 1 -P render_paket.py
Step 1 renders the frames (resumable), step 2 adds glow, captions and sound with ffmpeg.
Everything is also written to render_log.txt. Env overrides for testing: RENDER_SCALE (1), RENDER_SAMPLES.
"""
import json, os, shutil, subprocess, sys, time

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
with open('paket.json', encoding='utf-8') as fh:
    CFG = json.load(fh)
LOG = open('render_log.txt', 'a', encoding='utf-8')


def say(msg):
    print(msg, flush=True)
    LOG.write(msg + '\n')
    LOG.flush()


def stop(msg):
    say('\nGAGAL: ' + msg)
    say('Kirim file render_log.txt ke pemilik video. Menjalankan ulang akan melanjutkan.')
    sys.exit(1)


def run(cmd):
    """Run a command, echo its output to the screen and the log."""
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
    for line in p.stdout:
        line = line.rstrip()
        if 'Saved:' not in line and not line.startswith(' Time:'):      # two lines per frame, too noisy
            say(line)
    return p.wait()


def find_ffmpeg():
    exe = shutil.which('ffmpeg')
    if exe:
        return exe
    guess = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Microsoft', 'WinGet', 'Links', 'ffmpeg.exe')
    return guess if os.path.isfile(guess) else None


def complete(i):
    """A frame counts only if the JPEG was written to the end (a power cut leaves half files)."""
    path = os.path.join('frames', f'f{i:04d}.jpg')
    try:
        with open(path, 'rb') as f:
            f.seek(-2, os.SEEK_END)
            return f.read() == b'\xff\xd9'
    except OSError:
        return False


say(f"\n===== {CFG['name']} - {time.strftime('%Y-%m-%d %H:%M')} - Blender {bpy.app.version_string} =====")
if bpy.app.version < (5, 0, 0):
    stop('Butuh Blender 5.x (disarankan 5.3).')
FFMPEG = find_ffmpeg()
if not FFMPEG:
    stop('ffmpeg belum terpasang. Di Command Prompt jalankan: winget install ffmpeg')
if shutil.which('nvidia-smi'):
    run(['nvidia-smi', '--query-gpu=name,memory.total,driver_version', '--format=csv'])

last, fps = CFG['last'], CFG['fps']
scale = float(os.environ.get('RENDER_SCALE', '1'))
samples = os.environ.get('RENDER_SAMPLES', str(CFG['samples']))
os.makedirs('frames', exist_ok=True)
for i in range(last + 1):
    path = os.path.join('frames', f'f{i:04d}.jpg')
    if os.path.exists(path) and not complete(i):
        os.remove(path)
todo = [i for i in range(last + 1) if not complete(i)]
say(f'Langkah 1/2: render {len(todo)} frame (sudah ada: {last + 1 - len(todo)})')
started = time.time()
if todo:
    code = run([bpy.app.binary_path, '-b', '--python-exit-code', '1', '-P', os.path.join(HERE, 'scene.py'), '--',
                '--data', os.path.join(HERE, 'data'), '--out', os.path.join(HERE, 'frames'),
                '--frames', f'0-{last}', '--engine', 'EEVEE', '--samples', samples, '--scale', str(scale), '--resume'])
    if code:
        stop(f'Blender berhenti (kode {code}).')
bad = [i for i in range(last + 1) if not complete(i)]
if bad:
    stop(f'{len(bad)} frame belum jadi, mulai dari frame {bad[0]}.')
render_minutes = (time.time() - started) / 60

os.makedirs('Rendered', exist_ok=True)
out, n = f"Rendered/{CFG['name']}.mp4", 1
while os.path.exists(out):
    n += 1
    out = f"Rendered/{CFG['name']}_v{n}.mp4"
say(f'Langkah 2/2: glow, caption, suara -> {out}')
glow = ("[0:v]format=gbrp,split[a][b];[b]curves=all='0/0 0.5/0 1/1',"
        f"gblur=sigma={20 * scale:g}[g];[a][g]blend=all_mode=screen:all_opacity=0.4,"
        "format=yuv420p,ass=captions.ass:fontsdir=fonts[v]")
code = run([FFMPEG, '-v', 'warning', '-n', '-framerate', str(fps), '-i', 'frames/f%04d.jpg', '-i', 'mix.wav',
            '-filter_complex', glow, '-map', '[v]', '-map', '1:a', '-frames:v', str(last + 1),
            '-t', f'{(last + 1) / fps:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
            '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-movflags', '+faststart', out])
if code or not os.path.isfile(out):
    stop('ffmpeg gagal.')
say(f'\nSELESAI: {os.path.join(HERE, out)}')
say(f'Render {len(todo)} frame dalam {render_minutes:.1f} menit.')
say('Kirim balik file mp4 di folder Rendered beserta render_log.txt.')
