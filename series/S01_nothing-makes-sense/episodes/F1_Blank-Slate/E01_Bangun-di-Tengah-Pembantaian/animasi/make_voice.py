"""Langkah 1: suara TTS gratis (Edge TTS) -> voice/<ID>.wav + timing.json.  Pakai: python make_voice.py"""
import asyncio, json, os, subprocess, sys
try: import edge_tts
except ImportError: sys.exit("Jalankan dulu: pip install edge-tts")
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(HERE+'/voice', exist_ok=True)
cfg = json.load(open(HERE+'/voice_lines.json', encoding='utf-8'))
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode().strip())
async def one(ln):
    v = cfg['voices'][ln['who']]; mp3 = f"{HERE}/voice/{ln['id']}.mp3"; wav = f"{HERE}/voice/{ln['id']}.wav"
    await edge_tts.Communicate(ln['text'], v['voice'], rate=v['rate'], pitch=v['pitch']).save(mp3)
    subprocess.check_call(['ffmpeg', '-y', '-v', 'error', '-i', mp3, '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=44100', '-ac', '1', wav])
    return ln['id'], dur(wav)
async def main():
    out = {}
    for ln in cfg['lines']:
        i, d = await one(ln); out[i] = {'dur': round(d, 3)}; print(i, ln['who'], round(d, 2), 's')
    json.dump(out, open(HERE+'/timing.json', 'w'), indent=1)
    print('timing.json siap. Dengarkan voice/*.wav; kalau mau ganti nada/kecepatan, ubah voice_lines.json lalu jalankan lagi.')
asyncio.run(main())
