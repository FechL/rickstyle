"""Episode 1 'Bangun di Tengah Pembantaian' - animasi LEGO penuh (Blender 5.x / bpy).
Pakai:  blender -b -P e01.py -- --cast <folder cast> --out <folder keluaran> [--timing timing.json] [--frames 0-99 | --stills] [--samples 32] [--scale 1] [--engine CYCLES|EEVEE]"""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
A = sys.argv[sys.argv.index('--')+1:]
def opt(k, d=None): return A[A.index(k)+1] if k in A else d
import brick
from brick import *
import props
from props import *
CAST = opt('--cast'); OUTD = os.path.abspath(opt('--out', './out')); SCALE = float(opt('--scale', 1)); SAMPLES = int(opt('--samples', 32))
ENGINE = opt('--engine', 'CYCLES'); brick.CAST = CAST; os.makedirs(OUTD, exist_ok=True)
import cues as _cues
FPS = _cues.FPS; LEAD = _cues.LEAD
LINES, CUE, TOTAL_S, TOTAL = _cues.compute(opt('--timing'))
def F(cid, off=0.0): return int(round((CUE[cid][0]+off)*FPS))
def FE(cid, off=0.0): return int(round((CUE[cid][0]+CUE[cid][1]-off)*FPS))
json.dump({'total_frames': TOTAL, 'fps': FPS, 'cues': {k: {'start': v[0], 'dur': v[1], 'line': v[2], 'voice_start': v[0]+LEAD} for k, v in CUE.items()}}, open(f'{OUTD}/cues.json', 'w'), indent=1)

# ---------------- scene ----------------
S = reset((int(1080*SCALE), int(1920*SCALE)), SAMPLES, '#0c1220', .9)
S.frame_start = 0; S.frame_end = TOTAL-1; S.render.fps = FPS
if ENGINE == 'CYCLES' and os.environ.get('RICKS_GPU_BACKEND', '').upper() != 'NONE':
    try:
        pr = bpy.context.preferences.addons['cycles'].preferences
        for be in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI', 'METAL'):
            try:
                pr.compute_device_type = be; pr.get_devices()
                gp = [d for d in pr.devices if d.type != 'CPU']
                if gp:
                    for d in pr.devices: d.use = d.type != 'CPU'
                    S.cycles.device = 'GPU'; print('[GPU]', be, [d.name for d in gp]); break
            except Exception: pass
    except Exception as e: print('gpu setup', e)
if ENGINE == 'CYCLES':
    _pr = bpy.context.preferences.addons['cycles'].preferences
    print('[DEVICE]', S.cycles.device, _pr.compute_device_type, [(d.name, d.type) for d in _pr.devices if d.use], flush=True)
else:
    for eid in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try: S.render.engine = eid; break
        except Exception: pass
S.view_settings.view_transform = 'Standard'; S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 94
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'BEZIER'
def interp(it): bpy.context.preferences.edit.keyframe_new_interpolation_type = it
def K(tgt, path, f, val=None, it='BEZIER', idx=-1):
    interp(it)
    if val is not None:
        if path.startswith('['): tgt[path[2:-2]] = val
        else: setattr(tgt, path, val)
    tgt.keyframe_insert(path, frame=f)

def newcoll(name):
    c = bpy.data.collections.new(name); S.collection.children.link(c); brick.COLL = c; return c
C_G = newcoll('SET_gudang'); exec(open(HERE+'/gudang_body.py').read(), dict(globals(), HERE=HERE))
bodies = [('anakbuah_preman', (-3.5, 6, 0.9), .4), ('anakbuah_penjaga', (3.5, 7.5, 0.9), -.8), ('anakbuah_tangguh', (-1, 10, 0.9), 1.5),
          ('anakbuah_preman', (5.5, 4.4, 0.9), 2.2), ('anakbuah_penjaga', (-5, 3, 0.9), -1.3), ('anakbuah_tangguh', (2, 11, 0.9), 3.0)]
for (n, p, rz) in bodies: figure(n, (p[0], p[1], PH+.73), (-math.pi/2, 0, rz), expr=2)
C_J = newcoll('SET_jalan'); exec(open(HERE+'/jalan_body.py').read(), dict(globals(), HERE=HERE))
C_K = newcoll('SET_kamar'); exec(open(HERE+'/kamar_body.py').read(), dict(globals(), HERE=HERE))
FZ = PH

class Fig:
    def __init__(s, coll, name, loc, rot=(0, 0, 0), expr=0):
        brick.COLL = coll; s.rig = figure(name, loc, rot, expr=expr); s.name = name
        for pb in s.rig.pose.bones: pb.rotation_mode = 'XYZ'
    def at(s, f, loc=None, rot=None, it='BEZIER'):
        if loc is not None: K(s.rig, 'location', f, tuple(loc), it)
        if rot is not None: K(s.rig, 'rotation_euler', f, tuple(rot), it)
    def ex(s, f, v): K(s.rig, '["expression"]', f, v, 'CONSTANT')
    def pose(s, f, it='BEZIER', **b):
        for bn, r in b.items():
            pb = s.rig.pose.bones[bn.replace('_', '.')]; pb.rotation_euler = r; pb.keyframe_insert('rotation_euler', frame=f)
    def reset_pose(s, f, it='BEZIER'):
        interp(it)
        for bn in ('head', 'torso', 'hips', 'arm.L', 'arm.R', 'leg.L', 'leg.R'):
            pb = s.rig.pose.bones[bn]; pb.rotation_euler = (0, 0, 0); pb.keyframe_insert('rotation_euler', frame=f)

def walk(fg, f0, f1, p0, p1, z, rz, period=16, amp=.55, bob=.07, limp=0.0, arms=True):
    """jalan lurus p0->p1 (x,y) dari frame f0 ke f1 dengan ayunan kaki."""
    interp('LINEAR'); fg.at(f0, (p0[0], p0[1], z), (0, 0, rz), 'LINEAR'); fg.at(f1, (p1[0], p1[1], z), (0, 0, rz), 'LINEAR')
    f = f0; k = 0
    while f <= f1:
        sgn = 1 if k % 2 == 0 else -1
        fg.pose(f, 'LINEAR', leg_L=(amp*sgn, 0, 0), leg_R=(-amp*sgn, 0, 0), arm_L=((-amp*.8*sgn) if arms else 0, 0, 0), arm_R=((amp*.8*sgn) if arms else 0, 0, 0),
                torso=(0, 0, limp*sgn), hips=(0, 0, 0))
        K(fg.rig, 'location', f, (p0[0]+(p1[0]-p0[0])*(f-f0)/max(1, f1-f0), p0[1]+(p1[1]-p0[1])*(f-f0)/max(1, f1-f0), z+(bob if k % 2 else 0)), 'LINEAR')
        f += period//2; k += 1

# ---------------- kamera, fade, dunia ----------------
brick.COLL = S.collection
camd = bpy.data.cameras.new('cam'); camd.lens = 35; camd.clip_end = 400; cam = bpy.data.objects.new('cam', camd); S.collection.objects.link(cam); S.camera = cam
aim = bpy.data.objects.new('aim', None); S.collection.objects.link(aim)
tc = cam.constraints.new('TRACK_TO'); tc.target = aim; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
camd.dof.use_dof = True; camd.dof.focus_object = aim; camd.dof.aperture_fstop = 6
def shot(c0, c1, a0, a1, f0, f1, lens0=35, lens1=None, fstop=5.6, fs0=None, ease='BEZIER'):
    lens1 = lens1 or lens0
    K(cam, 'location', f0, c0, ease); K(aim, 'location', f0, a0, ease); K(camd, 'lens', f0, lens0, ease)
    K(camd.dof, 'aperture_fstop', f0, fs0 if fs0 else fstop, ease)
    f1 -= 1
    K(cam, 'location', f1, c1, 'CONSTANT'); K(aim, 'location', f1, a1, 'CONSTANT'); K(camd, 'lens', f1, lens1, 'CONSTANT'); K(camd.dof, 'aperture_fstop', f1, fstop, 'CONSTANT')
def fader(color, emit=0):
    bpy.ops.mesh.primitive_plane_add(size=1); p = bpy.context.object; p.scale = (7, 12, 1); p.parent = cam; p.location = (0, 0, -1.2)
    for a in ('visible_shadow', 'visible_glossy', 'visible_diffuse', 'visible_transmission'): setattr(p, a, False)
    m = bpy.data.materials.new('fade'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hx(color); b.inputs['Emission Color'].default_value = hx(color); b.inputs['Emission Strength'].default_value = emit
    b.inputs['Alpha'].default_value = 0; p.data.materials.append(m)
    S.collection.objects.unlink(p) if p.name in S.collection.objects else None
    S.collection.objects.link(p) if p.name not in S.collection.objects else None
    return b.inputs['Alpha']
BLK = fader('#000000'); WHT = fader('#ffffff', 6)
def alpha(sock, keys):
    for (f, v) in keys:
        interp('LINEAR' if True else 'BEZIER'); sock.default_value = v; sock.keyframe_insert('default_value', frame=f)
world_bg = S.world.node_tree.nodes['Background']
def set_world(f, col, st):
    interp('CONSTANT'); world_bg.inputs[0].default_value = hx(col); world_bg.inputs[1].default_value = st
    world_bg.inputs[0].keyframe_insert('default_value', frame=f); world_bg.inputs[1].keyframe_insert('default_value', frame=f)
def WINL(): return [(C_G, F('c1'), F('c6')), (C_J, F('c6'), F('c7')), (C_K, F('c8'), TOTAL+5), (C_CE, F('c8'), F('c9'))]
def _vis(scn, *a):
    f = scn.frame_current
    for (c, a0, b0) in WINL(): c.hide_render = not (a0 <= f < b0)
bpy.app.handlers.frame_change_pre.append(_vis)
set_world(0, '#0c1220', .9); set_world(F('c6'), '#8fa4c0', 1.3); set_world(F('c7'), '#05070b', .2); set_world(F('c8'), '#070b12', .5)

# ---------------- tokoh ----------------
Dg = Fig(C_G, 'damian_tertawan', (0, 2.5, PH+.75), (-math.pi/2, 0, 0), expr=5)
Dj = Fig(C_J, 'damian_tertawan', (0.3, 14.2, PH+.18), (0, 0, 0), expr=4)
kid_defs = [('anak_bola', (-6.0, 8.0), .5), ('anak_perempuan', (6.2, 8.2), -.6), ('anak_hoodie', (-3.4, 6.2), .2), ('anak_foto', (3.6, 6.0), -.2), ('anak_bola', (-8.2, 5.0), .8), ('anak_perempuan', (8.4, 5.2), -.9)]
kids = [Fig(C_J, n, (p[0], p[1], PH+.18), (0, 0, rz), expr=3) for (n, p, rz) in kid_defs]
Dk = Fig(C_K, 'damian_gown', (-1.5, 5.6, FZ+2.4+PH+BH+.78), (-math.pi/2, 0, 0), expr=5)
C_CE = newcoll('SET_plafon')
bb0 = B(2); zc = FZ+11*BH+PH+.3
for (x0, y0, x1, y1) in ((-9, -1, 9, 4.5), (-9, 8.5, 9, 15.5), (-9, 4.5, -4.4, 8.5), (4.4, 4.5, 9, 8.5)): bb0.box('#d8dde3', x0, y0, zc, x1, y1, zc+.4, inset=0)
bb0.box('#f3f8ff', -4.4, 4.5, zc+.05, 4.4, 8.5, zc+.2, emit=7, inset=0)
bb0.build(bevel=0)
Ju = Fig(C_K, 'julian_polisi', (12.5, 10.2, FZ+.18), (0, 0, -math.pi/2), expr=0)
brick.COLL = C_J; bb = B(1); sphere(bb, '#f2f2f0', 0, 0, 0, .65, seg=14); sphere(bb, '#d93a3a', 0, 0, .0, .66, sc=(1, 1, .12), seg=14); ballo = bb.build(bevel=0)
for o in ballo: o.parent = None
# pintu kamar (engsel di y=12.5)
brick.COLL = C_K
me = bpy.data.meshes.new('door'); import bmesh as _bm
bm = _bm.new(); _bm.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((0, -2.25, 4.4)) @ Matrix.Diagonal((.5, 4.5, 8.8, 1))); bm.to_mesh(me); bm.free()
door = bpy.data.objects.new('pintu', me); C_K.objects.link(door); door.location = (8.4, 12.5, FZ); door.data.materials.append(mat('#9aa3ad', .3))
hdl = bpy.data.objects.new('hdl', bpy.data.meshes.new('hdl')); bm = _bm.new(); _bm.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((-.45, -3.7, 4.3)) @ Matrix.Diagonal((.3, .8, .25, 1))); bm.to_mesh(hdl.data); bm.free()
C_K.objects.link(hdl); hdl.parent = door; hdl.data.materials.append(mat('#d8b24a', .2, ))

brick.COLL = C_K
def torus(loc, rot, R, r, col='#c8ccd2'):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=24, minor_segments=10); o = bpy.context.object
    for c in o.users_collection: c.objects.unlink(o)
    C_K.objects.link(o); bpy.ops.object.shade_smooth(); m = mat(col, .12); o.data.materials.append(m)
    b_ = m.node_tree.nodes['Principled BSDF']; b_.inputs['Metallic'].default_value = .9
torus((-3.95, 8.1, 5.18), (0, math.pi/2, 0), .36, .08); torus((-4.52, 8.25, 5.22), (math.pi/2, 0, 0), .2, .05); torus((-4.62, 8.5, 5.32), (0, math.pi/2, 0.3), .2, .05)
EX = dict(netral=0, marah=1, menangis=2, senyum=3, panik=4, kedip=5)
# ======== C1: gelap, dengung, fokus perlahan (Damian terbaring) ========
alpha(BLK, [(0, 1.0), (F('c1', 1.2), .92), (F('c1', 3.6), 0.0)])
shot((0.5, 2.6, 3.6), (0.3, 3.0, 3.3), (0, 6.2, 1.7), (0, 6.2, 1.8), F('c1'), FE('c1'), 42, 42, 5.6, fs0=.9)
Dg.ex(0, 5); Dg.ex(F('c1', 2.4), 0); Dg.ex(F('c1', 3.0), 5); Dg.ex(F('c1', 3.25), 0)
# ======== C2: tarik mundur, tampak gudang ========
shot((0.8, 4.4, 2.9), (-1.0, -8.5, 8.8), (0, 6.3, 1.8), (0, 5.2, 2.0), F('c2'), FE('c2'), 42, 28)
Dg.ex(F('c2', LINES['N2']*.62), 4)
# ======== C3: bangun duduk/berdiri, menoleh ========
t3 = F('c3', .9); t3b = F('c3', 2.3)
Dg.at(F('c2'), (0, 2.5, PH+.75), (-math.pi/2, 0, 0)); Dg.at(t3, (0, 2.5, PH+.75), (-math.pi/2, 0, 0)); Dg.at(F('c3', 1.6), (0, 2.5, PH+.55), (-math.pi/4, 0, math.pi*.8))
Dg.at(t3b, (0, 2.5, PH+.18), (0, 0, math.pi))
Dg.pose(F('c2'), head=(0, 0, 0)); Dg.pose(t3b, head=(0, 0, 0)); Dg.pose(F('c3', 3.2), head=(0, .9, 0)); Dg.pose(F('c3', 4.6), head=(0, -.9, 0)); Dg.pose(F('c3', 5.6), head=(0, .2, .1))
Dg.pose(F('c3', 1.0), arm_L=(0, 0, 0), arm_R=(0, 0, 0)); Dg.pose(t3b, arm_L=(-.6, 0, .3), arm_R=(-.6, 0, -.3)); Dg.pose(F('c3', 5.0), arm_L=(-.6, 0, .3), arm_R=(-.6, 0, -.3))
Dg.ex(F('c3', 2.2), 4)
shot((1.8, -3.4, 5.4), (-1.6, -3.6, 5.0), (0, 9, 3.4), (0, 8.5, 3.4), F('c3'), FE('c3'), 30, 30)
# ======== C4: panik close-up (Damian menghadap +y, kamera di depan wajah) ========
Dg.at(F('c4'), (0, 2.5, PH+.18), (0, 0, math.pi)); Dg.at(FE('c4'), (0, 2.5, PH+.18), (0, 0, math.pi))
for k in range(0, int(CUE['c4'][1]*FPS), 3):
    jx = (random.Random(k).random()-.5)*.14; Dg.at(F('c4')+k, (jx, 2.5, PH+.18), (0, 0, math.pi), 'LINEAR')
Dg.pose(F('c4'), arm_L=(-1.2, 0, .5), arm_R=(-1.2, 0, -.5), head=(0, 0, 0)); Dg.pose(FE('c4'), arm_L=(-1.4, 0, .4), arm_R=(-1.4, 0, -.4), head=(0, 0, 0))
Dg.ex(F('c4'), 4)
shot((0, 7.2, 4.5), (0, 6.2, 4.5), (0, 2.5, 4.4), (0, 2.5, 4.4), F('c4'), FE('c4'), 45, 55)
# ======== C5: lari menerobos pintu ========
fr0 = F('c5', .4); fr1 = FE('c5', 1.0)
walk(Dg, fr0, fr1, (0, 2.5), (0, 13.6), PH+.18, math.pi, period=12, amp=.7, bob=.12, limp=.12)
Dg.ex(F('c5'), 4)
shot((1.5, -3.6, 6.4), (0.4, 9.0, 5.6), (0, 8, 4.0), (0, 14, 4.4), F('c5'), FE('c5'), 28, 26)
alpha(WHT, [(0, 0), (FE('c5', 1.2), 0), (FE('c5', .35), 1.0), (FE('c5', .05), 1.0)])
# ======== C6: jalan, anak-anak berhenti, Damian roboh ========
cut_a = F('c6'); tD = F('c6', 1.4); tCol = F('c6', 4.8)
alpha(WHT, [(F('c6'), 1.0), (F('c6', .6), 0)])
for i, kd in enumerate(kids):
    kd.ex(cut_a, 3)
    kd.at(cut_a, (kd_defs := kid_defs)[i][1] + (PH+.18,), (0, 0, kid_defs[i][2])) if False else None
# bola memantul antara kid0 dan kid1 sampai tD
ball = ballo[0]; K(ball, 'location', cut_a, (-6.0, 8.0, PH+1.2))
step = 12; x = 0
for f in range(cut_a, tD, step):
    u = (f-cut_a)/max(1, tD-cut_a)*3.0; ph = (u % 1.0); dirn = 1 if int(u) % 2 == 0 else -1
    xx = -5.0+10*ph if dirn == 1 else 5.0-10*ph
    K(ball, 'location', f, (xx, 8.0, PH+.7+3.2*4*ph*(1-ph)), 'LINEAR')
K(ball, 'location', tD+6, (-2.0, 8.0, PH+.7), 'LINEAR'); K(ball, 'location', tD+30, (-2.6, 8.0, PH+.7), 'BEZIER')
for i, kd in enumerate(kids):
    px, py = kid_defs[i][1]; face_door = math.atan2(0-px, -(14-py))   # rz agar hadap ke (0,14)
    kd.at(cut_a, (px, py, PH+.18), (0, 0, kid_defs[i][2])); kd.at(tD, (px, py, PH+.18), (0, 0, kid_defs[i][2]))
    kd.at(tD+10, (px, py, PH+.18), (0, 0, math.atan2(-(0-px), (14-py))*-1 + math.pi)) if False else None
    kd.at(tD+14, (px, py, PH+.18), (0, 0, kid_defs[i][2]+ (face_door-kid_defs[i][2])*0.0))
    for kk in range(0, 120, 4): K(kd.rig, 'location', tD+14+kk, (px+(random.Random(kk+i).random()-.5)*.12, py, PH+.18+(.05 if kk % 8 == 0 else 0)), 'LINEAR')
    kd.pose(tD, arm_L=(0, 0, 0), arm_R=(0, 0, 0), head=(0, 0, 0)); kd.pose(tD+12, arm_L=(-2.8, 0, .4), arm_R=(-2.8, 0, -.4), head=(0, 0, 0))
    kd.ex(tD+3, 4)
# Damian keluar pintu, terhuyung, ambruk
walk(Dj, F('c6', .8), tCol-8, (0.3, 14.0), (0.3, 11.6), PH+.18, 0, period=14, amp=.6, bob=.1, limp=.2)
Dj.at(tCol-8, (0.3, 11.6, PH+.18), (0, 0, 0)); Dj.at(tCol+10, (0.3, 11.4, PH+.5), (math.pi/4, 0, 0)); Dj.at(tCol+22, (0.3, 11.2, PH+.93), (math.pi/2, 0, 0))
Dj.pose(tCol-8, arm_L=(0, 0, 0), arm_R=(0, 0, 0)); Dj.pose(tCol+14, arm_L=(-1.6, 0, .3), arm_R=(-1.6, 0, -.3))
Dj.ex(F('c6'), 4); Dj.ex(tCol+8, 5)
shot((0, -22, 5.2), (0, -15, 5.6), (0, 10, 5.0), (0, 10, 4.6), F('c6'), tD+10, 22, 26)
shot((0, -9, 3.0), (0.4, -4.0, 3.4), (0, 7.2, 3.6), (0, 7.2, 3.4), tD+11, tCol, 38, 50)
shot((1.4, 2.0, 3.2), (1.0, 2.6, 2.8), (0.3, 10.8, 1.2), (0.3, 11.0, .9), tCol+1, FE('c6'), 28, 34)
alpha(BLK, [(FE('c6', 2.0), 0), (FE('c6', .15), 1.0)])
# ======== C7: layar gelap, teriakan anak-anak (audio) ========
shot((0, -20, 5), (0, -20, 5), (0, 8, 4), (0, 8, 4), F('c7'), FE('c7'), 30, 30)
alpha(BLK, [(F('c7'), 1.0), (FE('c7', .0)-1, 1.0)])
# ======== C8: kamar RS: langit-langit -> tangan terborgol ========
alpha(BLK, [(F('c8'), 1.0), (F('c8', 1.0), 0.0)])
Dk.ex(F('c8'), 5); Dk.ex(F('c8', 1.4), 0)
Dk.pose(F('c8'), arm_L=(0, 0, 1.25), arm_R=(0, 0, 0)); Dk.pose(FE('c8'), arm_L=(0, 0, 1.25), arm_R=(0, 0, 0))
shot((-1.5, 2.0, 2.5), (-1.8, 3.0, 3.0), (-1.6, 6.5, 13.6), (-1.6, 6.6, 13.6), F('c8'), F('c8', 3.2), 24, 26)
shot((-6.6, 2.4, 6.4), (-5.9, 4.4, 6.0), (-4.0, 8.4, 5.2), (-4.0, 8.4, 5.2), F('c8', 3.2), FE('c8'), 32, 42)
# ======== C9: close-up ponsel retak ========
shot((2.0, 4.6, 5.4), (3.2, 5.9, 4.4), (3.9, 8.0, 3.2), (3.9, 8.0, 3.25), F('c9'), FE('c9'), 40, 55, 4.0)
# ======== C10: wajah Damian bingung ========
Dk.ex(F('c10'), 4); Dk.ex(F('c10', 1.6), 0)
shot((-1.5, 6.0, 8.6), (-1.5, 6.6, 8.0), (-1.5, 9.6, 5.6), (-1.5, 9.6, 5.6), F('c10'), FE('c10'), 44, 56, 4.0)
# ======== C11: Julian masuk ========
t_open = F('c11', .1); t_in = F('c11', 1.0); t_dn = F('c11', 1.0+1.5); t_end = F('c11', 1.0+1.5+2.6)
K(door, 'rotation_euler', 0, (0, 0, 0), 'CONSTANT'); K(door, 'rotation_euler', F('c11', -.05), (0, 0, 0), 'CONSTANT')
K(door, 'rotation_euler', t_open, (0, 0, 0), 'BEZIER'); K(door, 'rotation_euler', t_open+22, (0, 0, math.radians(100)), 'CONSTANT')
t_cl = t_dn+4; K(door, 'rotation_euler', t_cl, (0, 0, math.radians(100)), 'BEZIER'); K(door, 'rotation_euler', t_cl+14, (0, 0, 0), 'CONSTANT')
Ju.at(0, (12.5, 10.2, FZ+.18), (0, 0, -math.pi/2)); Ju.at(t_in-1, (12.5, 10.2, FZ+.18), (0, 0, -math.pi/2))
walk(Ju, t_in, t_dn, (12.5, 10.2), (6.9, 10.2), FZ+.18, -math.pi/2, period=14, amp=.5, bob=.06)
Ju.at(t_dn+1, (6.9, 10.2, FZ+.18), (0, 0, -math.pi/4)); 
walk(Ju, t_dn+6, t_end, (6.9, 10.2), (6.9, 1.4), FZ+.18, 0, period=14, amp=.5, bob=.06)
Ju.pose(t_end+1, 'BEZIER', leg_L=(0, 0, 0), leg_R=(0, 0, 0), arm_L=(0, 0, 0), arm_R=(0, 0, 0), torso=(0, 0, 0))
Ju.at(t_end+1, (6.9, 1.4, FZ+.18), (0, 0, 0)); Ju.at(t_end+10, (6.9, 1.4, FZ+.18), (0, 0, -math.pi/2))
walk(Ju, t_end+12, F('c12', 0), (6.9, 1.4), (2.4, 1.4), FZ+.18, -math.pi/2, period=14, amp=.45, bob=.05)
Ju.at(F('c12', .3), (2.4, 1.4, FZ+.18), (0, 0, -math.pi/2)); Ju.at(F('c12', 1.0), (2.4, 1.4, FZ+.18), (0, 0, 0))
Ju.pose(F('c12', .1), 'BEZIER', leg_L=(0, 0, 0), leg_R=(0, 0, 0), arm_L=(0, 0, 0), arm_R=(0, 0, 0))
Ju.ex(F('c12', 1.2), 3)
shot((-6.5, -4.5, 9.0), (-3.0, -4.5, 8.0), (6, 8, 4.0), (3.5, 3.5, 3.6), F('c11'), FE('c11'), 22, 26)
# ======== C12-13: Julian tersenyum, Damian membelalak ========
shot((0.6, -7.0, 3.4), (1.4, -4.6, 3.9), (2.4, 1.4, 4.5), (2.4, 1.4, 4.5), F('c12'), FE('c13', 1.6), 45, 72, 4.0)
Dk.ex(F('c13', .0), 0)
tw = FE('c13', 1.5); Dk.ex(tw, 4)
shot((-1.5, 6.4, 8.2), (-1.5, 6.9, 7.8), (-1.5, 9.6, 5.5), (-1.5, 9.6, 5.5), tw, FE('c13', .0), 46, 56, 4.0)
alpha(BLK, [(FE('c13', .5), 0), (FE('c13', .0)-1, 1.0)])
brick.COLL = S.collection

# ---------------- render ----------------
if '--dbg' in A:
    S.frame_set(F('c8',4)); bpy.context.view_layer.update(); pb=Dk.rig.pose.bones['hand.L']; print('HAND', tuple(round(v,2) for v in (Dk.rig.matrix_world@pb.head)), tuple(round(v,2) for v in (Dk.rig.matrix_world@pb.tail)))
    for f in [int(x) for x in opt('--dbg').split(',')]:
        S.frame_set(f); bpy.context.view_layer.update(); print('DBG', f, 'Ju', tuple(round(v,2) for v in Ju.rig.matrix_world.translation), 'Dk', tuple(round(v,2) for v in Dk.rig.matrix_world.translation), 'cam', tuple(round(v,2) for v in cam.matrix_world.translation), 'aim', tuple(round(v,2) for v in aim.matrix_world.translation), 'lens', round(camd.lens,1), 'blk', round(BLK.default_value,2))

fr = opt('--frames')
if opt('--frs'):
    for f in [int(x) for x in opt('--frs').split(',')]:
        S.frame_set(f); S.render.filepath = f'{OUTD}/still_f{f}.jpg'; bpy.ops.render.render(write_still=True); print('still f', f)
elif '--stills' in A:
    mids = {}
    for cid, line, mn in CUES:
        s0, d, _ = CUE[cid]; mids[cid] = int((s0+d*.5)*FPS)
    extra = {'c1b': F('c1', 3.8), 'c6b': F('c6', 2.0), 'c6c': F('c6', 5.7), 'c12b': F('c12', 2.4), 'c13b': FE('c13', 1.3)}
    mids.update(extra)
    sel = [x for x in (opt('--only', '') or '').split(',') if x]
    for k, f in mids.items():
        if sel and k not in sel: continue
        S.frame_set(f); S.render.filepath = f'{OUTD}/still_{k}_{f}.jpg'; bpy.ops.render.render(write_still=True); print('still', k, f)
elif fr:
    a, b_ = [int(x) for x in fr.split('-')]
    resume = '--resume' in A
    for f in range(a, b_+1):
        p = f'{OUTD}/f{f:04d}.jpg'
        if resume and os.path.exists(p): continue
        S.frame_set(f); S.render.filepath = p; bpy.ops.render.render(write_still=True)
if '--save' in A: save(f'{OUTD}/E01.blend')
