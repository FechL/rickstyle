"""Pustaka dunia LEGO untuk seri "Nothing Makes Sense" (bpy 5.x).
1 satuan = 1 jarak stud. Brick tinggi 1.2, plate 0.4, stud r .3 tinggi .18. Minifigure ~ 5 satuan tinggi.
Dipakai: from brick import *  -> B() lalu b.brick(...), b.wall(...), b.build()."""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix

BH, PH = 1.2, 0.4
def hx(h, a=1):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(((x+.055)/1.055)**2.4 if x > .04045 else x/12.92 for x in c) + (a,)

def reset(res=(1080, 1920), samples=56, world='#0b0e14', ws=.6):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.samples = samples; S.cycles.device = 'CPU'; S.cycles.use_denoising = True
    S.render.resolution_x, S.render.resolution_y = res; S.render.resolution_percentage = 100
    S.view_settings.view_transform = 'Standard'; S.render.image_settings.file_format = 'PNG'
    S.cycles.max_bounces = 6; S.cycles.diffuse_bounces = 3; S.cycles.glossy_bounces = 3
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = hx(world); w.node_tree.nodes['Background'].inputs[1].default_value = ws
    return S

MATS = {}
def mat(col, rough=.14, emit=0, alpha=1):
    k = (col, rough, emit, alpha)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new(col); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hx(col); b.inputs['Roughness'].default_value = rough
    for n, v in (('Coat Weight', .45), ('Coat Roughness', .05)):
        try: b.inputs[n].default_value = v
        except Exception: pass
    if emit:
        b.inputs['Emission Color'].default_value = hx(col); b.inputs['Emission Strength'].default_value = emit
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha; b.inputs['Transmission Weight'].default_value = .0
    MATS[k] = m; return m

class B:
    def __init__(s, seed=3): s.g = {}; s.rnd = random.Random(seed)
    def _bm(s, col, rough, emit, alpha=1):
        k = (col, rough, emit, alpha)
        if k not in s.g: s.g[k] = bmesh.new()
        return s.g[k]
    def box(s, col, x0, y0, z0, x1, y1, z1, rough=.14, emit=0, alpha=1, inset=0):
        bm = s._bm(col, rough, emit, alpha); i = inset
        M = Matrix.Translation(((x0+x1)/2, (y0+y1)/2, (z0+z1)/2)) @ Matrix.Diagonal((x1-x0-2*i, y1-y0-2*i, z1-z0-2*i, 1))
        bmesh.ops.create_cube(bm, size=1.0, matrix=M)
    def cyl(s, col, x, y, z0, r, h, seg=14, rough=.14, emit=0, r2=None, alpha=1):
        bm = s._bm(col, rough, emit, alpha)
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h, matrix=Matrix.Translation((x, y, z0+h/2)))
    def studs(s, col, x0, y0, x1, y1, z, rough=.14):
        for i in range(int(round(x1-x0))):
            for j in range(int(round(y1-y0))): s.cyl(col, x0+i+.5, y0+j+.5, z, .3, .18, 12, rough)
    def brick(s, col, x, y, z, w, d, h=BH, studs=True, **k):
        s.box(col, x, y, z, x+w, y+d, z+h, inset=.012, **k)
        if studs: s.studs(col, x, y, x+w, y+d, z+h, k.get('rough', .14))
    def plate(s, col, x, y, z, w, d, studs=True, **k): s.brick(col, x, y, z, w, d, PH, studs, **k)
    def slope(s, col, x, y, z, w, d, rise=BH, dir='+y'):   # genteng/slope sederhana (prisma) sepanjang sumbu x
        bm = s._bm(col, k_r := .14, 0)
        if dir == '+y': pts = [(0, 0, 0), (0, d, 0), (0, 0, rise)]
        elif dir == '-y': pts = [(0, 0, 0), (0, d, 0), (0, d, rise)]
        vs = [bm.verts.new((x+u, y+a, z+c)) for u in (0, w) for (_, a, c) in pts]
        a0, a1, a2, b0, b1, b2 = vs
        for f in ([a0, a1, a2], [b2, b1, b0], [a0, b0, b1, a1], [a1, b1, b2, a2], [a2, b2, b0, a0]):
            try: bm.faces.new(f)
            except Exception: pass
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    def free(s, a0, a1, holes, z0, z1):
        iv = [(a0, a1)]
        for (h0, h1, hz0, hz1) in holes:
            if hz1 <= z0+1e-6 or hz0 >= z1-1e-6: continue
            n = []
            for (l, r) in iv:
                if h1 <= l or h0 >= r: n.append((l, r)); continue
                if h0 > l: n.append((l, h0))
                if h1 < r: n.append((h1, r))
            iv = n
        return iv
    def wall(s, col, axis, a0, a1, fixed, z0, courses, thick=1, holes=(), alt=None, altp=.15, top_studs=True, rough=.14):
        """axis 'x': dinding sepanjang x pada y=fixed (tebal ke +y). axis 'y': sepanjang y pada x=fixed."""
        for c in range(courses):
            z = z0+c*BH
            for (l, r) in s.free(a0, a1, holes, z, z+BH):
                p = l
                if c % 2 and r-l > 3: p2 = l+1; s._b(col, alt, altp, axis, p, p2, fixed, thick, z, c == courses-1 and top_studs, rough); p = p2
                while p < r-1e-6:
                    rem = r-p; Ln = rem if rem <= 1 else min(rem, s.rnd.choice((2, 3, 4, 4, 6, 8)))
                    if rem-Ln == 1: Ln = rem-2 if rem > 3 else rem
                    s._b(col, alt, altp, axis, p, p+Ln, fixed, thick, z, c == courses-1 and top_studs, rough); p += Ln
    def _b(s, col, alt, altp, axis, p0, p1, fixed, thick, z, st, rough):
        cc = alt if (alt and s.rnd.random() < altp) else col
        if axis == 'x': s.brick(cc, p0, fixed, z, p1-p0, thick, studs=st, rough=rough)
        else: s.brick(cc, fixed, p0, z, thick, p1-p0, studs=st, rough=rough)
    def build(s, bevel=.04):
        out = []
        for (col, rough, emit, alpha), bm in s.g.items():
            me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free()
            o = bpy.data.objects.new('lego_' + col.lstrip('#'), me); link(o)
            o.data.materials.append(mat(col, rough, emit, alpha))
            for p in me.polygons: p.use_smooth = False
            if bevel and not emit:
                md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 2; md.limit_method = 'ANGLE'; md.angle_limit = math.radians(40)
            out.append(o)
        s.g = {}; return out

def light(kind, loc, energy, col='#ffffff', size=4, target=None, spot=None):
    d = bpy.data.lights.new('l', kind); d.energy = energy; d.color = hx(col)[:3]
    if kind in ('AREA',): d.size = size
    if kind == 'POINT': d.shadow_soft_size = size
    if kind == 'SPOT': d.spot_size = math.radians(spot or 60); d.spot_blend = .5; d.shadow_soft_size = size
    o = bpy.data.objects.new('l', d); link(o); o.location = loc
    if target: aim(o, target)
    return o
def aim(o, t):
    o.rotation_euler = (Vector(t) - Vector(o.location)).to_track_quat('-Z', 'Y').to_euler()

def camera(loc, target, lens=40):
    cd = bpy.data.cameras.new('c'); cd.lens = lens; cd.clip_end = 400
    o = bpy.data.objects.new('cam', cd); bpy.context.scene.collection.objects.link(o); o.location = loc; aim(o, target)
    bpy.context.scene.camera = o; return o

MINI = '/tmp/lego/all3'
CAST = None; COLL = None
def link(o): (COLL or bpy.context.scene.collection).objects.link(o)
_DIR = {'anakbuah': 'anak-buah-mafia', 'anak': 'anak-anak'}
def figure(name, loc, rot=(0, 0, 0), expr=None, scale=1.0):
    """Tambah minifigure dari .blend tokoh (name='damian_bos'). Mengembalikan rig."""
    before = set(bpy.data.objects)
    pre = name.split('_')[0]
    path = f'{CAST}/{_DIR.get(pre, pre)}/lego/{name}.blend' if CAST else f'{MINI}/{name}.blend'
    with bpy.data.libraries.load(path) as (src, dst): dst.objects = list(src.objects)
    objs = [o for o in dst.objects if o]
    rig = [o for o in objs if o.type == 'ARMATURE'][0]
    keep = [o for o in objs if o is rig or o.parent is rig]
    for o in objs:
        if o in keep: link(o)
        else: bpy.data.objects.remove(o)
    rig.location = loc; rig.rotation_euler = rot; rig.scale = (scale,)*3
    if expr is not None: rig['expression'] = expr
    return rig

def render(path):
    S = bpy.context.scene; S.render.filepath = path; bpy.ops.render.render(write_still=True)
def save(path): bpy.ops.wm.save_as_mainfile(filepath=path, compress=True)
