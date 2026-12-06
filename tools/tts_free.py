"""FREE narration with Microsoft Edge neural voices (no API key, no credits, needs internet). Good Indonesian voices.

Usage:
  pip install edge-tts
  python tools/tts_free.py script.txt voice.mp3 [--voice id-ID-ArdiNeural] [--rate +8%] [--pitch +0Hz]
  python tools/tts_free.py --list            # show Indonesian voices
Voices (Indonesian): id-ID-ArdiNeural (male, default), id-ID-GadisNeural (female).  English: en-US-GuyNeural, en-US-AriaNeural.
[audio tags] like [excited] are ElevenLabs-only: they are stripped here. Use "..." and punctuation for pauses.
Free, so you can audition several voices/rates (the ONE-take rule is only about paid credits). Pick one voice and keep it for the video.
Next: python tools/tighten_voice.py voice.mp3 voice_tight.wav ; python tools/timing.py voice_tight.wav script.txt --out work --lang id
"""
import asyncio, re, sys
try: import edge_tts
except ImportError: sys.exit("Run: pip install edge-tts")
def opt(k, d): return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
async def main():
    if "--list" in sys.argv:
        for v in await edge_tts.list_voices():
            if v["Locale"].startswith("id-"): print(v["ShortName"], v["Gender"])
        return
    args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and not sys.argv[i - 1].startswith("--")]
    if len(args) < 2: sys.exit(__doc__)
    text = re.sub(r"\[[^\]]*\]", "", open(args[0], encoding="utf-8").read()); text = re.sub(r"\s+", " ", text).strip()
    await edge_tts.Communicate(text, opt("--voice", "id-ID-ArdiNeural"), rate=opt("--rate", "+8%"), pitch=opt("--pitch", "+0Hz")).save(args[1])
    print("saved", args[1])
asyncio.run(main())
