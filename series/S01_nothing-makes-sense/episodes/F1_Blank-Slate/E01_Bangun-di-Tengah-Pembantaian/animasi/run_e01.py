"""Episode 1 - jalankan semua: suara gratis -> mix + caption -> render Blender (GPU) -> video.
  python run_e01.py              # semua langkah, kualitas penuh 1080x1920
  python run_e01.py --proxy      # uji cepat (resolusi kecil, sampel rendah) + cek gerak
  python run_e01.py --skip-voice # pakai voice/ & timing.json yang sudah ada
  python run_e01.py --engine EEVEE   # lebih cepat, tampilan sedikit beda
Boleh dihentikan lalu dijalankan lagi: frame yang sudah jadi dilewati."""
import os, subprocess, sys, glob, shutil, json
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
A = sys.argv[1:]
def opt(k, d=None): return A[A.index(k)+1] if k in A else d
CAST = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', 'cast')); FONTS = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', '..', '..', 'tools', 'fonts'))
PROXY = '--proxy' in A; ENGINE = opt('--engine', 'CYCLES'); SAMPLES = opt('--samples', '6' if PROXY else '24'); SCALE = opt('--scale', '0.35' if PROXY else '1')
OUT = 'frames_proxy' if PROXY else 'frames'
def find_blender():
    c = [os.environ.get('BLENDER_EXE', '')]
    for base in (os.environ.get('ProgramFiles', r'C:\Program Files'), os.environ.get('ProgramFiles(x86)', r'C:\Program Files (x86)')):
        c += sorted(glob.glob(os.path.join(base, 'Blender Foundation', '*', 'blender.exe')), reverse=True)
    c += [r'C:\Blender\blender.exe', shutil.which('blender') or '']
    for p in c:
        if p and os.path.exists(p): return p
    sys.exit('Blender tidak ketemu. Isi variabel BLENDER_EXE (path blender.exe) lalu jalankan lagi.')
def run(cmd): print('>>', ' '.join(cmd)); subprocess.check_call(cmd)
if '--skip-voice' not in A and not os.path.exists('timing.json') or '--redo-voice' in A:
    run([sys.executable, 'make_voice.py'])
run([sys.executable, 'make_mix.py'])
import cues
_, CUE, total_s, total_f = cues.compute('timing.json')
BL = find_blender(); print('Blender:', BL, '| total frame', total_f)
if not os.environ.get('SKIP_RENDER'):
    run([BL, '-b', '--python-exit-code', '1', '-P', 'e01.py', '--', '--cast', CAST, '--out', OUT, '--timing', 'timing.json', '--frames', f'0-{total_f-1}',
         '--engine', ENGINE, '--samples', SAMPLES, '--scale', SCALE, '--resume'])
miss = [i for i in range(total_f) if not os.path.exists(f'{OUT}/f{i:04d}.jpg')]
if miss: sys.exit(f'{len(miss)} frame belum jadi (mulai f{miss[0]:04d}). Jalankan lagi, akan lanjut dari situ.')
os.makedirs('Rendered', exist_ok=True)
n = 1; name = 'E01_proxy' if PROXY else 'E01_Bangun-di-Tengah-Pembantaian'
outp = f'Rendered/{name}.mp4'
while os.path.exists(outp): n += 1; outp = f'Rendered/{name}_v{n}.mp4'
vf = 'format=yuv420p,ass=captions.ass' + (':fontsdir=' + os.path.relpath(FONTS, HERE).replace(os.sep, '/') if os.path.isdir(FONTS) else '')
if PROXY: vf = 'scale=540:960,' + vf
run(['ffmpeg', '-y', '-v', 'warning', '-framerate', '30', '-i', f'{OUT}/f%04d.jpg', '-i', 'mix.wav', '-vf', vf, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', outp])
print('SELESAI:', os.path.abspath(outp))
