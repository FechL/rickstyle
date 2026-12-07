"""Langkah 2: mix suara + efek buatan sendiri (gratis) -> mix.wav, dan caption -> captions.ass. Pakai: python make_mix.py"""
import json, os, re, subprocess
import cues
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(HERE+'/sfx', exist_ok=True)
lines, CUE, total_s, total_f = cues.compute(HERE+'/timing.json')
cfg = json.load(open(HERE+'/voice_lines.json', encoding='utf-8'))
def ff(*a): subprocess.check_call(['ffmpeg', '-y', '-v', 'error', *a])
def sfx(name, src, af, d):
    p = f'{HERE}/sfx/{name}.wav'
    ff('-f', 'lavfi', '-i', src, '-af', af, '-t', str(d), '-ac', '1', '-ar', '44100', p); return p
S = {}
S['tin'] = sfx('tin', 'sine=f=7800:d=6', 'volume=0.5,afade=t=in:d=1.2,afade=t=out:st=3.5:d=2.5', 6)
S['breath'] = sfx('breath', 'anoisesrc=d=1.4:c=pink:a=0.5', 'lowpass=f=1100,highpass=f=150,afade=t=in:d=0.5,afade=t=out:st=0.7:d=0.7', 1.4)
S['beep'] = sfx('beep', 'sine=f=1000:d=0.14', 'afade=t=out:st=0.08:d=0.06,volume=0.7', .14)
S['step'] = sfx('step', 'anoisesrc=d=0.14:c=brown:a=1', 'lowpass=f=420,afade=t=out:d=0.14,volume=2', .14)
S['bounce'] = sfx('bounce', 'sine=f=190:d=0.22', 'afade=t=out:d=0.22,volume=0.9', .22)
S['creak'] = sfx('creak', 'anoisesrc=d=1.0:c=pink:a=0.4', 'bandpass=f=700:w=250,tremolo=f=14:d=0.6,afade=t=in:d=0.2,afade=t=out:st=0.6:d=0.4', 1.0)
S['click'] = sfx('click', 'anoisesrc=d=0.07:c=white:a=0.8', 'highpass=f=900,afade=t=out:d=0.07', .07)
S['whoosh'] = sfx('whoosh', 'anoisesrc=d=1.2:c=white:a=0.6', 'bandpass=f=1800:w=1500,afade=t=in:d=0.8,afade=t=out:st=0.9:d=0.3', 1.2)
S['drone'] = sfx('drone', f'sine=f=55:d={total_s+2}', 'volume=0.5', total_s+2)
ff('-f', 'lavfi', '-i', f'sine=f=82.4:d={total_s+2}', '-f', 'lavfi', '-i', f'sine=f=110.7:d={total_s+2}', '-filter_complex', '[0:a][1:a]amix=inputs=2,tremolo=f=0.15:d=0.5,volume=0.8', '-ac', '1', f'{HERE}/sfx/drone2.wav')
ev = []   # (file, t, gain_db)
def at(cid, off=0): return CUE[cid][0]+off
for ln in cfg['lines']:
    cid = next(k for k, v in CUE.items() if v[2] == ln['id'])
    ev.append((f"{HERE}/voice/{ln['id']}.wav", at(cid, cues.LEAD), cfg['voices'][ln['who']].get('gain', 1.0) and 0))
ev += [(S['tin'], at('c1'), -14), (S['breath'], at('c1', 1.0), -12), (S['breath'], at('c1', 2.8), -12), (S['breath'], at('c2', 5.5), -14), (S['breath'], at('c4', .4), -10)]
t = at('c5', .4)
while t < at('c5', 4.2): ev.append((S['step'], t, -8)); t += .4
for k in range(6): ev.append((S['bounce'], at('c6', .3+k*.8), -14))
ev += [(S['whoosh'], at('c5', CUE['c5'][1]-1.2), -12)]
t = at('c6', .8)
while t < at('c6', 4.6): ev.append((S['step'], t, -14)); t += .46
t = at('c8', .8)
while t < at('c11', 0): ev.append((S['beep'], t, -10)); t += 1.1
ev += [(S['creak'], at('c11', .1), -12), (S['click'], at('c11', 3.05), -8)]
t = at('c11', 1.0)
while t < at('c11', 1.0+1.5): ev.append((S['step'], t, -12)); t += .42
t = at('c11', 2.5+.3)
while t < at('c11', 5.2): ev.append((S['step'], t, -11)); t += .42
ev += [(f'{HERE}/sfx/drone2.wav', 0, -24)]
ins = []; flt = []
for i, (p, t, g) in enumerate(ev):
    ins += ['-i', p]; ms = int(t*1000)
    flt.append(f'[{i}:a]aformat=sample_rates=44100:channel_layouts=mono,adelay={ms}:all=1,volume={g}dB[a{i}]')
mixs = ''.join(f'[a{i}]' for i in range(len(ev)))
fc = ';'.join(flt)+f';{mixs}amix=inputs={len(ev)}:normalize=0:duration=longest,loudnorm=I=-15:TP=-1.5,apad=whole_dur={total_s+.5},atrim=0:{total_s+.5}[out]'
ff(*ins, '-filter_complex', fc, '-map', '[out]', '-ac', '2', '-ar', '44100', f'{HERE}/mix.wav')
# caption (kata per kata, durasi dibagi menurut panjang kata)
col = {'narator': '&H00FFFFFF', 'damian': '&H0033D6FF', 'julian': '&H004040FF', 'anak': '&H00C080FF'}
hdr = open(HERE+'/captions_head.ass', encoding='utf-8').read()
def tc(s): h = int(s//3600); m = int(s % 3600//60); return f'{h}:{m:02d}:{s%60:05.2f}'
ev2 = []
for ln in cfg['lines']:
    cid = next(k for k, v in CUE.items() if v[2] == ln['id']); st = at(cid, cues.LEAD); d = lines[ln['id']]
    words = re.findall(r"\S+", ln['text']); wl = [max(2, len(re.sub(r'\W', '', w))) for w in words]; tot = sum(wl); x = st
    for w, l in zip(words, wl):
        dd = d*l/tot; ev2.append(f"Dialogue: 0,{tc(x)},{tc(x+dd)},W,,0,0,0,,{{\\pos(540,1350)\\1c{col[ln['who']]}&\\fscx88\\fscy88\\t(0,70,\\fscx100\\fscy100)}}{w.replace('...', '…').strip(',')}"); x += dd
open(HERE+'/captions.ass', 'w', encoding='utf-8').write(hdr+'\n'.join(ev2)+'\n')
print('mix.wav dan captions.ass siap. Total', round(total_s, 1), 'detik =', total_f, 'frame')
