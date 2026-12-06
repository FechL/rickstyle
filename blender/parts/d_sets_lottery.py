# Blender stage, part 4b: sets for the test video "Trik Hitungan yang Membobol Lotere Satu Negara Bagian".
# Four sets, each at its own X offset (must match SET in web/story.js): diner 120, shop 180, hall 240, studio 300.
# Textures (signs, napkin, checker...) come from web/textures.js through the exporter (data/tex/<name>.png).
def board(parent, name, w, h, loc, rot=(0, 0, 0), frame='#2a1d16'):
    g = grp('board_' + name, loc, rot, parent)
    obj('fr', g_box(w + 0.1, h + 0.1, 0.07), mat_toon(frame), (0, 0, 0), parent=g, ink=0.008)
    obj('pl', g_plane(w, h), mat_tex(name, unlit=True), (0, 0, 0.04), parent=g, ink=0); return g
def crate_stack(parent, x, z, cols, n=3):
    for i in range(n): obj('crate', g_rbox(0.7, 0.4, 0.5, 0.03, 2), mat_toon(cols[i % len(cols)]), (x + 0.04 * i, 0.2 + 0.4 * i, z), (0, 0.15 * i, 0), parent, ink=0.008)
def window(parent, x, y, z, w=1.6, h=1.2, sky='#6f8fd8', rot=(0, 0, 0)):
    g = grp('win', (x, y, z), rot, parent)
    obj('sky', g_plane(w, h), mat_toon(sky, 0.9, 0.0, sky, 0.9), (0, 0, 0.02), parent=g, ink=0)
    for dx, dy, sx, sy in ((0, h / 2, w + 0.12, 0.08), (0, -h / 2, w + 0.12, 0.08), (-w / 2, 0, 0.08, h), (w / 2, 0, 0.08, h), (0, 0, 0.05, h), (0, 0, w, 0.05)):
        obj('mull', g_box(sx, sy, 0.08), mat_toon('#f4efe4'), (dx, dy, 0.05), parent=g, ink=0.006)
    return g
CHK = mat_tex('checker', rep=(6, 5), rough=0.5)
TICK_COLS = ['#e8453c', '#f2b733', '#3f86c9', '#4fb06a', '#a45cd1', '#f08a3a']
LIFE = {}   # name -> things animate_sets moves

# ================= DINER (Stefan + napkin) =================
SET_X['diner'] = 120; DN = grp('set_diner', (120, 0, 0)); SETS['diner'] = DN
SET_LOOK['diner'] = ('#f6d9b0', 0.9, 1.7, (1.0, 0.9, 0.76))
room(DN, 11, 9, 3.6, mat_toon('#f0c8a0'), CHK, ceilcol='#f2e6d0', ink_trim='#d8363a')
board(DN, 'sign_diner', 3.2, 0.9, (-2.6, 2.6, -4.42)); board(DN, 'sign_tiket', 2.0, 1.2, (3.1, 2.1, -4.42))
board(DN, 'poster_odds', 1.4, 1.9, (5.42, 1.9, -1.2), (0, -P2, 0))
window(DN, 0.6, 1.9, -4.42, 2.2, 1.3); window(DN, -5.42, 1.8, 1.2, 2.0, 1.3, rot=(0, P2, 0))
obj('counter', g_rbox(5.0, 1.0, 0.8, 0.04, 2), mat_toon('#d8363a'), (-1.2, 0.5, -3.8), parent=DN, ink=0.012)
obj('ctop', g_box(5.2, 0.08, 1.0), mat_toon('#f4efe4'), (-1.2, 1.02, -3.8), parent=DN, ink=0.01)
for i in range(5): 
    st = grp('stool', (-3.0 + i * 1.1, 0, -2.9), parent=DN); obj('pole', g_cyl(0.04, 0.05, 0.75, 8), mat_toon('#c9d2dc', 0.2, 0.9), (0, 0.38, 0), parent=st, ink=0.006); obj('seat', g_cyl(0.24, 0.24, 0.1, 16), mat_toon('#3f86c9'), (0, 0.78, 0), parent=st, ink=0.01)
BOOTH = grp('booth', (1.6, 0, 0.6), parent=DN)
obj('table', g_rbox(2.0, 0.08, 1.1, 0.03, 2), mat_toon('#f4efe4'), (0, 0.78, 0), parent=BOOTH, ink=0.01); obj('tleg', g_cyl(0.07, 0.1, 0.76, 10), mat_toon('#7a8a9a'), (0, 0.38, 0), parent=BOOTH, ink=0.008)
for sz in (-1, 1): 
    obj('bench', g_rbox(2.2, 0.5, 0.55, 0.08, 3), mat_toon('#d8363a'), (0, 0.3, sz * 1.0), parent=BOOTH, ink=0.012)
    obj('back', g_rbox(2.2, 0.8, 0.14, 0.05, 3), mat_toon('#c0282e'), (0, 0.85, sz * 1.28), parent=BOOTH, ink=0.012)
obj('napkin', g_plane(0.62, 0.62), mat_tex('napkin', unlit=True), (0.1, 0.835, 0), (-P2, 0, 0.12), BOOTH, ink=0)
for dx, col in ((-0.7, '#f2b733'), (0.7, '#4fb06a')): obj('shake', g_cyl(0.05, 0.06, 0.18, 10), mat_toon(col), (dx, 0.9, -0.3), parent=BOOTH, ink=0.006)
obj('shake', g_cyl(0.1, 0.09, 0.24, 14), mat_toon('#f6c3d4'), (-0.5, 0.94, 0.3), parent=BOOTH, ink=0.008)
JUKE = grp('juke', (-5.0, 0, -3.2), parent=DN); obj('jb', g_rbox(1.0, 1.7, 0.7, 0.2, 4), mat_toon('#a45cd1', 0.3, 0.5), (0, 0.85, 0), parent=JUKE, ink=0.014)
obj('jg', g_box(0.7, 0.6, 0.05), mat_emit('#ffd84a', 2.0), (0, 1.2, 0.36), parent=JUKE, ink=0.004)
LIFE['pend'] = []
for x in (-2.5, 1.6, 4.2):
    p = grp('pend', (x, 3.6, -0.5), parent=DN); LIFE['pend'].append(p); obj('cord', g_cyl(0.015, 0.015, 1.1, 6), DARKW, (0, -0.55, 0), parent=p, ink=0)
    obj('shade', g_cone(0.35, 0.3, 16), mat_toon('#f2b733'), (0, -1.15, 0), parent=p, ink=0.01); obj('bulb', g_sphere(0.12, 10, 8), mat_emit('#fff1c4', 3), (0, -1.3, 0), parent=p, ink=0)
FAN = grp('fan', (-1.5, 3.3, -1.0), parent=DN); LIFE['fan'] = FAN
for i in range(4): obj('blade', g_box(1.3, 0.03, 0.22), mat_toon('#6a4428'), (0.65, 0, 0), (0, i * P2, 0), grp('bl', (0, 0, 0), (0, i * P2, 0), FAN), ink=0.006)
# ================= LOTTERY SHOP (clerk, printer, tickets) =================
SET_X['shop'] = 180; SH = grp('set_shop', (180, 0, 0)); SETS['shop'] = SH
SET_LOOK['shop'] = ('#ffe9b8', 0.9, 1.8, (1.0, 0.93, 0.8))
room(SH, 12, 10, 3.8, mat_toon('#7fc4b5'), mat_toon('#d9c9a0', 0.8), ceilcol='#f2e6d0', ink_trim='#f2b733')
board(SH, 'sign_lotere', 4.2, 1.1, (0, 3.0, -4.9)); board(SH, 'sign_jackpot', 2.6, 1.3, (-4.0, 2.2, -4.9)); board(SH, 'sign_pilih', 2.2, 1.3, (4.0, 2.2, -4.9))
board(SH, 'sign_buka', 1.2, 0.5, (-5.9, 2.0, 0.5), (0, P2, 0)); board(SH, 'sign_aturan', 1.6, 1.0, (5.9, 2.0, 1.5), (0, -P2, 0))
CNT = grp('counter', (0, 0, -2.6), parent=SH)
obj('cb', g_rbox(7.0, 1.05, 1.0, 0.04, 2), mat_toon('#b8282b'), (0, 0.52, 0), parent=CNT, ink=0.012); obj('ct', g_box(7.2, 0.08, 1.2), mat_toon('#f4efe4'), (0, 1.08, 0), parent=CNT, ink=0.01)
PRN = grp('printer', (-1.6, 1.12, 0), parent=CNT); LIFE['prn'] = PRN
obj('pbody', g_rbox(0.9, 0.55, 0.6, 0.06, 3), mat_toon('#3f86c9', 0.3, 0.5), (0, 0.28, 0), parent=PRN, ink=0.012); obj('scr', g_box(0.4, 0.25, 0.04), mat_emit('#7af0a0', 2.2), (0, 0.4, 0.31), parent=PRN, ink=0.004)
obj('slot', g_box(0.6, 0.04, 0.08), DARKW, (0, 0.12, 0.31), parent=PRN, ink=0)
LIFE['strip'] = obj('strip', g_box(0.5, 0.02, 1.0), mat_toon('#fffaf0'), (0, 0.12, 0.8), parent=PRN, ink=0.004)
LIFE['tix'] = []
for i in range(24):
    t = obj('tick', g_box(0.22, 0.01, 0.1), mat_toon(TICK_COLS[i % 6]), (0, 0, 0), parent=SH, ink=0.003); LIFE['tix'].append(t)
for i in range(6):
    obj('reg', g_rbox(0.6, 0.4, 0.5, 0.05, 2), mat_toon('#2a2f3d'), (1.4 + i * 0.0, 1.3, 0), parent=CNT, ink=0.01) if i == 0 else None
obj('regs', g_box(0.4, 0.2, 0.04), mat_emit('#ffd84a', 1.8), (1.4, 1.38, 0.27), parent=CNT, ink=0.004)
SHELF = grp('shelfwall', (2.4, 0, -4.7), parent=SH)
for r in range(4):
    obj('rb', g_box(4.4, 0.05, 0.3), mat_toon('#8a5a34'), (0, 0.6 + r * 0.6, 0), parent=SHELF, ink=0)
    for k in range(14): obj('box', g_box(0.22, 0.32, 0.2), mat_toon(TICK_COLS[(k + r) % 6]), (-2.0 + k * 0.3, 0.8 + r * 0.6, 0.02), parent=SHELF, ink=0.004)
LIFE['clock'] = grp('clock', (-2.4, 3.2, -4.92), parent=SH)
obj('face', g_cyl(0.4, 0.4, 0.06, 24), mat_toon('#f4efe4'), (0, 0, 0), (P2, 0, 0), LIFE['clock'], ink=0.01)
LIFE['hand'] = grp('hand', (0, 0, 0.05), parent=LIFE['clock']); obj('h', g_box(0.04, 0.3, 0.02), mat_toon('#2a1d16'), (0, 0.15, 0), parent=LIFE['hand'], ink=0)
LIFE['neon'] = obj('neon', g_torus(0.55, 0.05, 30, 8), mat_emit('#ff4f9a', 3.0), (-4.0, 3.3, -4.85), parent=SH, ink=0)
crate_stack(SH, -5.0, -3.4, TICK_COLS); crate_stack(SH, 5.1, -3.0, TICK_COLS, 4)
for x in (-4.5, 4.5): obj('plant', g_sphere(0.5, 12, 8), mat_toon('#3f9a55'), (x, 0.9, 3.4), parent=SH, ink=0.012, smooth=True); obj('pot', g_cyl(0.25, 0.2, 0.4, 10), mat_toon('#c9683a'), (x, 0.2, 3.4), parent=SH, ink=0.01)
window(SH, -5.95, 1.9, -2.0, 2.0, 1.3, '#3a4fa0', rot=(0, P2, 0))
# ================= HALL (the team fills coupons) =================
SET_X['hall'] = 240; HL = grp('set_hall', (240, 0, 0)); SETS['hall'] = HL
SET_LOOK['hall'] = ('#cfe0f5', 0.9, 1.6, (1.0, 0.96, 0.9))
room(HL, 16, 11, 4.4, mat_toon('#c9b8e8'), mat_toon('#9aa6a0', 0.85), ceilcol='#e8e8ee', ink_trim='#3f86c9')
board(HL, 'sign_angka', 3.4, 1.4, (0, 3.0, -5.42)); board(HL, 'sign_tim', 2.4, 0.9, (-5.5, 2.6, -5.42)); board(HL, 'sign_kupon', 2.4, 0.9, (5.5, 2.6, -5.42))
for ry, x in ((0, 3.8), (-1.0, 3.8)):
    pass
for row, z in enumerate((-3.4, -1.0, 1.4)):
    for k in range(3):
        d = desk(HL, -5 + k * 5.0, z, '#c98a3a', 3.4, 1.0, 0.76)
        for j in range(8): obj('slip', g_box(0.3, 0.012, 0.2), mat_toon(TICK_COLS[(j + k + row) % 6]), (-1.2 + j * 0.3, 0.8 + (j % 3) * 0.01, 0.1 * ((j + k) % 3 - 1)), (0, 0.3 * j, 0), d, ink=0.002)
        for j in range(3): obj('pile', g_box(0.4, 0.14 * (j + 1), 0.3), mat_toon('#fffaf0'), (1.0 - j * 0.4, 0.82 + 0.07 * (j + 1), -0.1), (0, 0.2 * j, 0), d, ink=0.006)
LIFE['hlamps'] = []
for x in (-5, 0, 5):
    for z in (-3, 1):
        p = grp('hl', (x, 4.4, z), parent=HL); LIFE['hlamps'].append(p); obj('cord', g_cyl(0.015, 0.015, 1.2, 6), DARKW, (0, -0.6, 0), parent=p, ink=0)
        obj('sh', g_cone(0.5, 0.35, 18), mat_toon('#f2f2ee'), (0, -1.3, 0), parent=p, ink=0.01); obj('bu', g_sphere(0.14, 10, 8), mat_emit('#fff1c4', 3), (0, -1.45, 0), parent=p, ink=0)
for x in (-7.2, 7.2): obj('cab', g_rbox(1.0, 2.4, 0.6, 0.05, 2), mat_toon('#6a7a8a'), (x, 1.2, -4.9), parent=HL, ink=0.012)
window(HL, -7.95, 2.4, 0, 3.0, 1.6, '#6fb0e8', rot=(0, P2, 0)); window(HL, 7.95, 2.4, 0, 3.0, 1.6, '#f2b878', rot=(0, -P2, 0))
LIFE['paper'] = [obj('pp', g_plane(0.3, 0.2), mat_toon(TICK_COLS[i % 6]), (0, 0, 0), parent=HL, ink=0) for i in range(18)]
LIFE['hclock'] = grp('hclock', (7.3, 3.4, -5.38), parent=HL); obj('face', g_cyl(0.5, 0.5, 0.06, 24), mat_toon('#f4efe4'), (0, 0, 0), (P2, 0, 0), LIFE['hclock'], ink=0.01)
LIFE['hhand'] = grp('hhand', (0, 0, 0.05), parent=LIFE['hclock']); obj('h', g_box(0.05, 0.38, 0.02), mat_toon('#2a1d16'), (0, 0.19, 0), parent=LIFE['hhand'], ink=0)
# ================= STUDIO (the draw, winning ticket) =================
SET_X['studio'] = 300; ST2 = grp('set_studio', (300, 0, 0)); SETS['studio'] = ST2
SET_LOOK['studio'] = ('#9ab0ff', 1.0, 1.9, (0.95, 0.9, 1.0))
room(ST2, 14, 10, 5.6, mat_toon('#4a3a9a'), mat_toon('#2a2a4a', 0.4), ceilcol='#20204a', ink_trim='#ffd84a')
obj('stage', g_rbox(10, 0.3, 4.2, 0.06, 2), mat_toon('#f2b733', 0.3, 0.5), (0, 0.15, -2.4), parent=ST2, ink=0.012)
obj('tvb', g_rbox(6.4, 3.0, 0.3, 0.1, 3), mat_toon('#1c1830'), (0, 2.5, -4.7), parent=ST2, ink=0.014); board(ST2, 'screen_draw', 5.8, 2.5, (0, 2.5, -4.5), frame='#ffd84a')
obj('podium', g_rbox(1.4, 1.1, 0.8, 0.06, 2), mat_toon('#d8363a'), (-3.6, 0.85, -2.0), parent=ST2, ink=0.012)
LIFE['drum'] = grp('drum', (3.4, 1.9, -2.4), parent=ST2); obj('cage', g_sphere(1.0, 20, 14), mat_toon('#d8f0ff', 0.1, 0.8), (0, 0, 0), parent=LIFE['drum'], ink=0.01, smooth=True)
obj('stand', g_box(0.3, 1.5, 0.3), mat_toon('#7a8a9a'), (3.4, 0.9, -2.4), parent=ST2, ink=0.008)
LIFE['balls'] = [obj('ball', g_sphere(0.17, 12, 8), mat_toon(TICK_COLS[i % 6], 0.3, 0.6), (0, 0, 0), parent=LIFE['drum'], ink=0.006, smooth=True) for i in range(12)]
LIFE['lights'] = []
for i in range(7):
    g = grp('spot', (-6 + i * 2, 5.3, -1.0), parent=ST2); LIFE['lights'].append(g)
    obj('cone', g_cone(0.4, 0.5, 14), mat_toon(TICK_COLS[i % 6], 0.3, 0.2, TICK_COLS[i % 6], 1.5), (0, 0, 0), (math.pi, 0, 0), g, ink=0.008)
for sx in (-1, 1): obj('curt', g_box(1.6, 5.4, 0.3), mat_toon('#d8363a'), (sx * 6.4, 2.7, -4.3), parent=ST2, ink=0.01)
LIFE['rain'] = [obj('bl', g_plane(0.34, 0.16), mat_toon('#8fbf6a'), (0, 0, 0), parent=ST2, ink=0.002) for i in range(40)]
LIFE['coinr'] = [obj('cn', g_cyl(0.08, 0.08, 0.016, 16), mat_toon('#f2b733', 0.3, 0.6), (0, 0, 0), parent=ST2, ink=0.003) for i in range(30)]
for i in range(8): obj('seat', g_rbox(0.8, 0.6, 0.7, 0.08, 2), mat_toon(TICK_COLS[i % 6]), (-5 + i * 1.4, 0.3, 3.4), parent=ST2, ink=0.01)

_ani_prev = animate_sets
def animate_sets(f, setname):
    _ani_prev(f, setname)
    t = f / 30.0
    if setname == 'diner':
        for i, p in enumerate(LIFE['pend']): p.rotation_euler = (0.06 * math.sin(t * 1.6 + i), 0, 0.08 * math.sin(t * 1.3 + i * 2))
        LIFE['fan'].rotation_euler = (0, f * 0.35, 0)
    elif setname == 'shop':
        LIFE['hand'].rotation_euler = (0, 0, -t * 1.2)
        s = 1.0 + 0.5 * (0.5 + 0.5 * math.sin(t * 6)); LIFE['neon'].scale = (s * 0.8 + 0.4, s * 0.8 + 0.4, 1)
        k = 1.0 + 0.6 * (0.5 + 0.5 * math.sin(t * 9)); LIFE['strip'].scale = (1, 1, k); LIFE['strip'].location = (0, 0.12, 0.45 + 0.5 * k)
        for i, tk in enumerate(LIFE['tix']):   # tickets pouring out of the printer, fluttering onto the floor
            u = ((t * 0.9 + i / len(LIFE['tix'])) % 1.0)
            tk.location = (-1.6 + (i % 5 - 2) * 0.12 + 0.9 * u * (1 if i % 2 else -1), 1.15 - 1.1 * u * u, -1.9 + 3.2 * u + 0.1 * math.sin(i)); tk.rotation_euler = (u * 4 + i, u * 6, u * 3)
    elif setname == 'hall':
        for i, p in enumerate(LIFE['hlamps']): p.rotation_euler = (0.05 * math.sin(t * 1.4 + i), 0, 0.06 * math.sin(t * 1.1 + i * 1.7))
        LIFE['hhand'].rotation_euler = (0, 0, -t * 1.5)
        for i, p in enumerate(LIFE['paper']):
            u = (t * 0.25 + i / len(LIFE['paper'])) % 1.0
            p.location = (-6 + (i * 37 % 120) / 10 + 0.8 * math.sin(t * 2 + i), 4.0 - 3.6 * u, -3 + (i * 53 % 70) / 10); p.rotation_euler = (u * 5 + i, u * 4, i)
    elif setname == 'studio':
        LIFE['drum'].rotation_euler = (t * 2.2, t * 1.4, 0)
        for i, b in enumerate(LIFE['balls']): b.location = (0.55 * math.sin(t * 3 + i * 1.3), 0.55 * math.cos(t * 2.6 + i * 2.1), 0.5 * math.sin(t * 2.2 + i))
        for i, g in enumerate(LIFE['lights']): g.rotation_euler = (0.5 * math.sin(t * 1.5 + i), 0, 0.5 * math.cos(t * 1.2 + i * 0.8))
        for i, b in enumerate(LIFE['rain']):
            u = (t * 0.55 + i / len(LIFE['rain'])) % 1.0; b.location = (-5.5 + (i * 29 % 110) / 10 + 0.5 * math.sin(t * 3 + i), 5.2 - 5.0 * u, -3 + (i * 47 % 80) / 10); b.rotation_euler = (u * 7 + i, u * 5, i)
        for i, c in enumerate(LIFE['coinr']):
            u = (t * 0.7 + i / len(LIFE['coinr'])) % 1.0; c.location = (-5 + (i * 41 % 100) / 10, 5.2 - 5.0 * u, -2.5 + (i * 31 % 70) / 10); c.rotation_euler = (u * 9, 0, u * 3)
