"""Jadwal cue Episode 1 (dipakai e01.py dan make_mix.py)."""
import json, os
FPS = 30
LINES = {'N1': 2.3, 'N2': 8.0, 'N3': 7.0, 'D1': 2.0, 'N4': 4.6, 'N5': 6.4, 'K1': 2.4, 'N6': 6.0, 'N7': 4.4, 'D2': 2.0, 'N8': 5.0, 'J1': 2.2}
CUES = [('c1', 'N1', 4.2), ('c2', 'N2', 8.5), ('c3', 'N3', 7.0), ('c4', 'D1', 2.6), ('c5', 'N4', 5.6), ('c6', 'N5', 7.8), ('c7', 'K1', 3.4),
        ('c8', 'N6', 7.0), ('c9', 'N7', 4.6), ('c10', 'D2', 2.8), ('c11', 'N8', 6.0), ('c12', 'J1', 3.4), ('c13', None, 3.4)]
LEAD, PAD = .3, .6
def compute(timing_path=None):
    lines = dict(LINES)
    if timing_path and os.path.exists(timing_path):
        for k, v in json.load(open(timing_path)).items(): lines[k] = v if isinstance(v, (int, float)) else v['dur']
    cue = {}; t = 0.0
    for cid, line, mn in CUES:
        d = max(mn, (lines[line]+LEAD+PAD) if line else mn); cue[cid] = (t, d, line); t += d
    return lines, cue, t, int(round(t*FPS))
