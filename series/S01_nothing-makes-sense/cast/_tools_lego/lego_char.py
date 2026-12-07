"""Pembuat tokoh LEGO minifigure (Blender/bpy 5.x) untuk seri "Nothing Makes Sense".
Pakai:  python lego_char.py -- <tokoh> <varian> <folder_keluaran> [--norender]
Hasil: <tokoh>_<varian>.blend (rig sederhana + kontrol ekspresi) + render depan/samping/belakang + wajah (latar transparan).
Kontrol ekspresi di Blender: pilih rig "<Nama>_rig" > Properties > Object > Custom Properties > expression (0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik)."""
import bpy, bmesh, math, sys, os, random
from mathutils import Vector, Matrix

A = sys.argv[sys.argv.index('--') + 1:]
CHAR, VAR, OUT = A[0], A[1], A[2]; NORENDER = '--norender' in A
os.makedirs(OUT, exist_ok=True)
rnd = random.Random(5)

def hx(h, a=1):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(((x+.055)/1.055)**2.4 if x > .04045 else x/12.92 for x in c) + (a,)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'CYCLES'; S.cycles.samples = 44; S.cycles.device = 'CPU'; S.cycles.use_denoising = True
S.render.film_transparent = True; S.view_settings.view_transform = 'Standard'
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
S.render.use_freestyle = True; S.render.line_thickness_mode = 'ABSOLUTE'; S.render.line_thickness = 2.4
vl = bpy.context.view_layer; vl.use_freestyle = True; fs = vl.freestyle_settings; fs.crease_angle = math.radians(115)
ls = fs.linesets.new('ink'); ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True
ls.linestyle.color = (.02, .02, .03); ls.linestyle.thickness = 2.4
_w = bpy.data.worlds.new('w'); S.world = _w; _w.use_nodes = True
_w.node_tree.nodes['Background'].inputs[0].default_value = hx('#2a3446'); _w.node_tree.nodes['Background'].inputs[1].default_value = 1.1

MATS = {}
def mat(col, rough=.16, metal=0):
    k = (col, rough, metal)
    if k not in MATS:
        m = bpy.data.materials.new(col); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = hx(col); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
        for n, v in (('Coat Weight', .5), ('Coat Roughness', .05)):
            try: b.inputs[n].default_value = v
            except Exception: pass
        MATS[k] = m
    return MATS[k]

PARTS = []        # (objek, tulang)
def reg(ob, bone, col, rough=.16, bevel=.025, metal=0):
    ob.data.materials.append(mat(col, rough, metal))
    if bevel:
        md = ob.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 2; md.limit_method = 'ANGLE'
    PARTS.append((ob, bone)); return ob
def box(sx, sy, sz, loc, bone, col, rot=(0, 0, 0), **kw):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(scale=True); return reg(o, bone, col, **kw)
def cyl(r, h, loc, bone, col, rot=(0, 0, 0), seg=40, sc=(1, 1, 1), **kw):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=seg); o = bpy.context.object
    o.scale = sc; bpy.ops.object.transform_apply(scale=True); bpy.ops.object.shade_smooth(); return reg(o, bone, col, **kw)
def sph(r, loc, bone, col, sc=(1, 1, 1), rot=(0, 0, 0), **kw):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, rotation=rot, segments=28, ring_count=16); o = bpy.context.object; o.scale = sc
    bpy.ops.object.transform_apply(scale=True); bpy.ops.object.shade_smooth(); return reg(o, bone, col, **kw)
def tor(R, r, loc, bone, col, rot=(0, 0, 0), sc=(1, 1, 1), **kw):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=36, minor_segments=12); o = bpy.context.object
    o.scale = sc; bpy.ops.object.transform_apply(scale=True); bpy.ops.object.shade_smooth(); return reg(o, bone, col, bevel=0, **kw)
def poly(pts, thick, bone, col, **kw):   # prisma dari poligon bidang XZ, tebal di sumbu Y
    me = bpy.data.meshes.new('poly'); bm = bmesh.new()
    a = [bm.verts.new((x, -thick/2, z)) for x, z in pts]; b = [bm.verts.new((x, thick/2, z)) for x, z in pts]
    bm.faces.new(a[::-1]); bm.faces.new(b)
    for i in range(len(pts)): bm.faces.new([a[i], a[(i+1) % len(pts)], b[(i+1) % len(pts)], b[i]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('poly', me); S.collection.objects.link(o); return reg(o, bone, col, **kw)
def shell(r, h, z, bone, col, front_only=True, thick=.06, ymax=.1, back=False, **kw):   # cangkang silinder (jenggot, rambut panjang)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=(0, 0, z), vertices=40); o = bpy.context.object
    bm = bmesh.new(); bm.from_mesh(o.data)
    if back:
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().y < .12 or abs(f.normal.z) > .5], context='FACES')
    elif front_only:
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().y > ymax or abs(f.normal.z) > .5], context='FACES')
    else:
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if abs(f.normal.z) > .5], context='FACES')
    bm.to_mesh(o.data); bm.free()
    md = o.modifiers.new('sol', 'SOLIDIFY'); md.thickness = thick; md.offset = 1
    bpy.ops.object.shade_smooth(); return reg(o, bone, col, bevel=0, **kw)

def claw(x, z, bone, col, side, R=.23, r=.095):
    """tangan capit C khas minifigure LEGO (cincin terbuka, sumbu depan-belakang)."""
    arc = math.radians(300); a0 = math.radians(-90 + 30 + (-20 if side < 0 else 20)) + (math.pi if False else 0)
    a0 = math.radians(-90) + arc/2*0 + math.radians(30)*(1 if side > 0 else -1)*0
    # celah di bagian bawah-dalam: mulai sesudah celah, putar 300 derajat
    gap_c = math.radians(-90 - 25*side)            # arah tengah celah
    start = gap_c + math.radians(30)
    bm = bmesh.new(); TS, RS = 30, 12; rows = []
    for i in range(TS+1):
        a = start + arc*i/TS; row = []
        for j in range(RS):
            b = j/RS*2*math.pi; rr = R + r*math.cos(b)
            row.append(bm.verts.new((rr*math.cos(a), r*math.sin(b), rr*math.sin(a))))
        rows.append(row)
    for i in range(TS):
        for j in range(RS): bm.faces.new([rows[i][j], rows[i+1][j], rows[i+1][(j+1) % RS], rows[i][(j+1) % RS]])
    bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('claw'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('claw', me); S.collection.objects.link(o)
    o.location = (x, 0, z); bpy.context.view_layer.objects.active = o; o.select_set(True)
    for p in me.polygons: p.use_smooth = True
    return reg(o, bone, col, bevel=0)
SKIN = '#d9a77c'
G = {}   # geometri tokoh
def body(L=1.1, T=1.4, W=2.0, D=1.04, AL=1.15, armR=.27, skin=SKIN, torsoC='#444', armC=None, hipC=None, legC=None, shoeC='#14151a',
         shoe_rough=.3, sleeve=1.0, belly=0, shoe_len=1.25, headR=.8, handC=None, vneck=True):
    armC = armC or torsoC; hipC = hipC or torsoC; legC = legC or hipC; handC = handC or skin
    zT0 = L + .46; zTop = zT0 + T; HC = zTop + .78; sz = zTop - .1
    G.update(L=L, T=T, W=W, D=D, AL=AL, zT0=zT0, zTop=zTop, HC=HC, sz=sz, FR=headR, ax=W/2+.2, skin=skin, armR=armR)
    lw = W/2 - .07
    for s, bn in ((-1, 'leg.L'), (1, 'leg.R')):
        x = s*(lw/2+.01)
        box(lw, D-.04, L, (x, 0, L/2), bn, legC)
        box(lw+.02, shoe_len, .26, (x, -(shoe_len-D)/2-.0, .13), bn, shoeC, rough=shoe_rough)
    box(W, D, .46, (0, 0, L+.23), 'hips', hipC)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, zT0+T/2)); t = bpy.context.object; t.scale = (W, D, T)
    bpy.ops.object.transform_apply(scale=True)
    for v in t.data.vertices:
        if v.co.z > zT0+T/2: v.co.x *= .86
    reg(t, 'torso', torsoC)
    if belly: sph(1, (0, -D/2+.1, zT0+T*.4), 'torso', torsoC, sc=(W*.4, belly, T*.42), bevel=0)
    for s, bn in ((-1, 'arm.L'), (1, 'arm.R')):
        x = s*(W/2+.2)
        if sleeve >= 1: cyl(armR, AL, (x, 0, sz-AL/2), bn, armC, bevel=.02)
        else:
            cyl(armR+.01, AL*sleeve, (x, 0, sz-AL*sleeve/2), bn, armC, bevel=.02); cyl(armR, AL*(1-sleeve), (x, 0, sz-AL*sleeve-AL*(1-sleeve)/2), bn, skin, bevel=.02)
        sph(armR+.03, (x, 0, sz), bn, armC, bevel=0)
        hb = bn.replace('arm', 'hand')
        cyl(.14, .26, (x, 0, sz-AL-.04), hb, handC, bevel=.02, seg=16)             # pasak pergelangan
        claw(x, sz-AL-.34, hb, handC, s)
    cyl(headR, 1.1, (0, 0, HC), 'head', skin, bevel=.075)
    cyl(.27, .17, (0, 0, HC+.63), 'head', skin, seg=24, bevel=.02)
    # leher pendek-lebar ala LEGO + kerah V
    cyl(.42, .5, (0, 0, zTop+.12), "torso", skin, seg=32, bevel=.02)
    if vneck:
        yy = -D/2-.014
        poly([(-.5, zTop+.03), (.5, zTop+.03), (0, zTop-.62)], .03, 'torso', skin, bevel=0, rough=.4).location.y = yy
        c = tuple(max(0, int(torsoC.lstrip('#')[i:i+2], 16)*.62) for i in (0, 2, 4)); ch = '#%02x%02x%02x' % tuple(int(v) for v in c)
        for sg in (-1, 1):
            poly([(sg*.5, zTop+.03), (sg*.64, zTop+.03), (sg*.1, zTop-.7), (0, zTop-.62)], .045, 'torso', ch, bevel=0, rough=.5).location.y = yy-.005

def fy(x, r=None): return -math.sqrt(max((r or G['FR'])**2 - x*x, 0)) + .012

# ---------- rambut (potongan bervolume ala LEGO) ----------
def fringe(col, n=6, size=.27, z=.44, rough=.2, ysh=.05):
    HC = G['HC']
    for i in range(n):
        x = -.66 + 1.32*i/(n-1)
        sph(size, (x, fy(x)-ysh, HC+z-.05*abs(x)+(.03 if i % 2 else 0)), 'head', col, sc=(1.2, .8, .62), rough=rough, bevel=0)
def hair_base(col, rough=.2, h=.5, r=.86):
    HC = G['HC']
    cyl(r, h, (0, .04, HC+.3+h/2), 'head', col, rough=rough, bevel=.07)
    sph(r, (0, .04, HC+.3+h), 'head', col, sc=(1, 1, .55), rough=rough, bevel=0)
def hair_slick(col):
    HC = G['HC']; hair_base(col, h=.46)
    sph(.5, (0, -.12, HC+1.0), 'head', col, sc=(1.25, 2.0, .45), rot=(.18, 0, 0), rough=.15, bevel=0)       # gelombang disisir ke belakang
    for s in (-1, 1):
        sph(.42, (s*.3, -.62, HC+.58), 'head', col, sc=(1.5, .7, .6), rot=(0, 0, s*.5), rough=.15, bevel=0)  # poni menyapu ke samping
        box(.1, .62, .34, (s*.83, .04, HC+.1), 'head', col, rough=.2, bevel=.04)                              # cambang
    box(.9, .5, .3, (0, .62, HC+.42), 'head', col, rough=.2, bevel=.08)
def hair_messy(col):
    HC = G['HC']; hair_base(col, .25); fringe(col, 5, .24, .46, .25)
    for (x, y, rz, rx) in ((-.45, -.35, .5, .5), (.1, -.55, -.2, .6), (.5, -.2, -.6, .4), (-.1, .3, 0, -.2), (.6, .25, -.9, -.1)):
        box(.28, .5, .32, (x, y, HC+1.0), 'head', col, rot=(rx, 0, rz), rough=.25, bevel=.05)
def hair_short(col, side=True, part=True):
    HC = G['HC']; hair_base(col, .25, h=.42); fringe(col, 6, .22, .47, .25)
    if side:
        for s in (-1, 1): box(.1, .6, .4, (s*.83, .06, HC+.08), 'head', col, rough=.25, bevel=.04)
def hair_long(col):
    HC = G['HC']; hair_base(col, .15, h=.46); fringe(col, 6, .36, .47, .15, .06)
    sph(.95, (0, .33, HC-.5), 'head', col, sc=(1.12, .8, 1.6), rough=.15, bevel=0)                 # massa rambut belakang
    for s in (-1, 1):
        for k, z in enumerate((.05, -.4, -.85)):
            sph(.34, (s*(.85+(.08 if k % 2 else 0)), .02+.1*k, HC+z), 'head', col, sc=(.55, 1, 1.15), rough=.15, bevel=0)   # gelombang samping
        sph(.3, (s*.72, .3, HC-1.3), 'head', col, sc=(1, .9, .8), rough=.15, bevel=0)          # ujung ikal
        sph(.26, (s*.45, .4, HC-1.45), 'head', col, sc=(1, .9, .8), rough=.15, bevel=0)
def hair_bob(col):
    HC = G['HC']; hair_base(col, .18, h=.46); fringe(col, 6, .27, .46, .18)
    sph(.92, (0, .25, HC-.25), 'head', col, sc=(1.05, .85, 1.0), rough=.18, bevel=0)
def hair_pigtails(col):
    HC = G['HC']; hair_base(col, .2, h=.46); fringe(col, 6, .25, .46, .2)
    for s in (-1, 1): sph(.28, (s*1.0, .1, HC+.1), 'head', col, sc=(1, 1, 1.5), rough=.2, bevel=0)
    for s in (-1, 1): sph(.15, (s*.8, .1, HC+.55), 'head', '#c84a6a', bevel=0)
def hair_buzz(col):
    HC = G['HC']; cyl(.83, .36, (0, .03, HC+.5), 'head', col, rough=.5, bevel=.03); sph(.83, (0, .03, HC+.68), 'head', col, sc=(1, 1, .3), rough=.5, bevel=0)
def cap(col, brim_col=None, brim_dir=-1, logo=None, police=False):
    HC = G['HC']
    cyl(.88, .46, (0, .02, HC+.62), 'head', col, rough=.35, bevel=.04); sph(.88, (0, .02, HC+.86), 'head', col, sc=(1, 1, .5), rough=.35, bevel=0)
    cyl(.82, .08, (0, brim_dir*.48, HC+.46), 'head', brim_col or col, sc=(1, 1.15, 1), rough=.25, bevel=.02)
    if logo: box(.28, .06, .26, (0, -.86, HC+.7), 'head', logo, bevel=.02, metal=.7 if police else 0, rough=.25)
def helmet(col, visor='#0c0f15'):   # helm setengah terbuka (wajah tetap terlihat)
    HC = G['HC']; sph(.92, (0, .04, HC+.62), 'head', col, sc=(1, 1.05, .75), rough=.1, bevel=0)
    cyl(.92, .3, (0, .04, HC+.52), 'head', col, rough=.1, bevel=.03, sc=(1, 1.05, 1))
    box(.9, .14, .1, (0, -.84, HC+.4), 'head', visor, rough=.05, bevel=.03)
def hardhat(col='#e8b21f'):
    HC = G['HC']; sph(.9, (0, .02, HC+.5), 'head', col, sc=(1, 1, .8), rough=.2, bevel=0); cyl(.95, .08, (0, -.1, HC+.38), 'head', col, sc=(1, 1.1, 1), rough=.2, bevel=.02)
    box(.18, .9, .08, (0, -.05, HC+1.05), 'head', col, rough=.2, bevel=.02)
def beard(col, full=True):   # jenggot menutup rahang bawah; mulut tetap digambar di atasnya
    HC = G['HC']; shell(.82, .42, HC-.4, 'head', col, front_only=True, thick=.04, ymax=-.12, rough=.55); G['FR'] = .9; G['lipC'] = '#150a0a'
def mustache(col, w=.55):
    HC = G['HC']; G['mus'] = (col, w)
def blood_head(side=-1, big=False):
    HC = G['HC']; s = 1.4 if big else 1
    sph(.1*s, (side*.52, fy(side*.52), HC+.28), 'head', BLOOD, sc=(1, .35, 1.6), bevel=0, rough=.5)
    sph(.07*s, (side*.55, fy(side*.55), HC+.05), 'head', BLOOD, sc=(1, .3, 1.6), bevel=0, rough=.5)
def bruise(x=.5, z=-.2, r=.12):
    HC = G['HC']; sph(r, (x, fy(x), HC+z), 'head', '#5a4b73', sc=(1, .3, .9), bevel=0, rough=.6)
def scar(x=-.4, z=.12, rot=.6):
    HC = G['HC']; box(.34, .03, .045, (x, fy(x)-.0, HC+z), 'head', '#9a5a50', rot=(0, rot, 0), bevel=0, rough=.5)
BLOOD = '#6b1018'

# ---------- ekspresi (cetakan wajah ala LEGO) ----------
EXPR = {}
def E(name): EXPR[name] = []; return lambda o: EXPR[name].append(o)
def eye(add, x, z, sc=(1, .25, 1.15), r=.088, white=False, shine=True):
    HC = G['HC']; add(sph(r, (x, fy(x)-.01, HC+z), 'head', '#0a0a0e', sc=sc, rough=.35, bevel=0))
    if white:
        add(sph(r*1.9, (x, fy(x)+.004, HC+z), 'head', '#f2efe8', sc=(1, .12, 1.05), rough=.4, bevel=0))
        add(sph(r*.95, (x, fy(x)-.012, HC+z), 'head', '#0a0a0e', sc=(1, .15, 1), rough=.4, bevel=0))
    elif shine:
        add(sph(.022, (x+.026, fy(x)-.03, HC+z+.03), 'head', '#ffffff', sc=(1, .4, 1), rough=.2, bevel=0))
    if G.get('lash'):
        add(box(.19, .03, .04, (x, fy(x)-.012, HC+z+.12), 'head', '#0a0a0e', rot=(0, -.3*(1 if x > 0 else -1), 0), bevel=0, rough=.4))
def eye_closed(add, x, z, up=True):
    HC = G['HC']; pts = []
    for i in range(13):
        a = math.pi*(.12 + .76*i/12); xx = x+math.cos(a)*.1; pts.append((xx, fy(xx)-.012, HC+z+math.sin(a)*.045*(1 if up else -1)))
    for p, q in zip(pts[:-1], pts[1:]):
        d = Vector(q)-Vector(p); m = (Vector(p)+Vector(q))/2
        add(box(.035, .03, d.length*1.1, tuple(m), 'head', '#0a0a0e', rot=(0, -math.atan2(d.x, d.z), 0), bevel=0, rough=.4))
def brow(add, x, z, ang, w=.3, th=.056):
    HC = G['HC']; add(box(w, .04, th, (x, fy(x)-.012, HC+z), 'head', G.get('browC', '#15151a'), rot=(0, ang, 0), bevel=.008, rough=.3))
def mline(add, z=-.33, w=.38, th=.05, x=0, rot=0):
    HC = G['HC']; add(box(w, .035, th, (x, fy(x)-.01, HC+z), 'head', G.get('lipC', '#2a1210'), rot=(0, rot, 0), bevel=.008, rough=.4))
def marc(add, z, up, R=.3, a0=.2, a1=.8, tilt=0.0, x0=0, th=.058):   # up=True: senyum (U), False: cemberut
    HC = G['HC']; pts = []
    for i in range(25):
        a = math.pi*(a0 + (a1-a0)*i/24); x = math.cos(a)*R + x0
        pts.append((x, fy(x)-.01, HC + z + math.sin(a)*R*.5*(-1 if up else 1) + tilt*x))
    for p, q in zip(pts[:-1], pts[1:]):
        d = Vector(q) - Vector(p); m = (Vector(p)+Vector(q))/2
        add(box(th, .035, d.length*1.08, tuple(m), 'head', G.get('lipC', '#2a1210'), rot=(0, -math.atan2(d.x, d.z), 0), bevel=0, rough=.4))
def dmouth(add, z, w=.3, h=.24, up=False, teeth=True, tongue=True, x=0):
    """mulut terbuka bentuk D (seperti cetakan LEGO): gigi putih + lidah merah muda."""
    HC = G['HC']; pts = []
    for i in range(0, 25):
        t = math.pi*i/24; pts.append((math.cos(t)*w, (1 if up else -1)*math.sin(t)*h))
    o = poly(pts, .045, 'head', '#4a0f16', bevel=0, rough=.35); o.location = (x, fy(0)-.015, HC+z); add(o)
    if teeth: add(box(w*1.5, .03, h*.3, (x, fy(0)-.045, HC+z+(-h*.16 if not up else h*.16)), 'head', '#f4f1ea', bevel=0, rough=.3))
    if tongue: add(sph(w*.5, (x, fy(0)-.045, HC+z+(-h*.72 if not up else h*.72)), 'head', '#d9566a', sc=(1, .14, .55), bevel=0, rough=.4))
def expressions(netral='cold', senyum='smug', panik=True):
    HC = G['HC']
    def base_neutral(a, closed=False):
        if netral == 'cold':
            ez, bz, bt, mz, mw, mk = .1, .24, .06, -.33, .32, 'line'
        elif netral == 'confused': ez, bz, bt, mz, mw, mk = .1, .25, -.27, -.3, .2, 'frown'
        elif netral == 'sweet': ez, bz, bt, mz, mw, mk = .1, .27, -.05, -.36, .22, 'smile'
        elif netral == 'stern': ez, bz, bt, mz, mw, mk = .08, .21, .2, -.34, .4, 'line'
        else: ez, bz, bt, mz, mw, mk = .1, .25, .03, -.34, .3, 'line'   # calm
        for sd in (-1, 1):
            (eye_closed(a, sd*.27, ez) if closed else eye(a, sd*.27, ez, sc=(1, .25, 1.35 if netral == 'sweet' else 1.15)))
            brow(a, sd*.27, bz, bt*(1 if sd < 0 else -1) if netral != 'confused' else (-.28 if sd < 0 else .28), w=.32)
        if mk == 'line': mline(a, mz, mw)
        elif mk == 'frown': marc(a, mz, False, R=mw)
        else: marc(a, mz, True, R=mw, a0=.2, a1=.8)
    a = E('netral'); base_neutral(a)
    a = E('marah')
    for sd in (-1, 1):
        eye(a, sd*.27, .06, sc=(1.1, .25, .8)); brow(a, sd*.26, .16, .55*(1 if sd < 0 else -1), w=.38, th=.065)
    a(box(.52, .04, .2, (0, fy(0)-.01, HC-.34), 'head', '#4a0f16', bevel=.01, rough=.4)); a(box(.46, .045, .075, (0, fy(0)-.025, HC-.28), 'head', '#f4f1ea', bevel=0, rough=.3)); a(box(.46, .045, .075, (0, fy(0)-.025, HC-.4), 'head', '#f4f1ea', bevel=0, rough=.3))
    a = E('menangis')
    for sd in (-1, 1):
        eye(a, sd*.27, .08, sc=(1, .25, 1.0)); brow(a, sd*.27, .23, -.4*(1 if sd < 0 else -1))
    dmouth(a, -.5, w=.24, h=.2, up=True, teeth=False)
    for s in (-1, 1):
        for k, (dz, rr) in enumerate(((0, .07), (-.22, .055), (-.42, .045))):
            a(sph(rr, (s*(.31+k*.02), fy(s*.31)-.02, HC-.04+dz), 'head', '#5aa8e8', sc=(1, .35, 1.4), bevel=0, rough=.05))
    a = E('senyum')
    if senyum == 'smug':
        eye(a, -.27, .08, sc=(1, .25, 1.0)); eye(a, .27, .08, sc=(1, .25, 1.0)); brow(a, -.27, .2, .12); brow(a, .27, .3, -.25)
        marc(a, -.4, True, R=.3, a0=.12, a1=.7, tilt=.12)
    elif senyum == 'warm':
        for sd in (-1, 1): eye(a, sd*.27, .1, sc=(1, .25, 1.3)); brow(a, sd*.27, .28, .12*(1 if sd < 0 else -1), w=.28)
        dmouth(a, -.28, w=.34, h=.27)
    else:   # public
        for sd in (-1, 1): eye(a, sd*.27, .1, sc=(1, .25, 1.2)); brow(a, sd*.27, .27, .05*(1 if sd < 0 else -1), w=.34)
        dmouth(a, -.3, w=.28, h=.2)
    a = E('panik')
    for sd in (-1, 1): eye(a, sd*.27, .1, r=.075, white=True); brow(a, sd*.27, .4, -.3*(1 if sd < 0 else -1))
    a(sph(.14, (0, fy(0)-.01, HC-.4), 'head', '#2a0a0e', sc=(1, .15, 1.25), bevel=0, rough=.4))
    a = E('kedip'); base_neutral(a, closed=True)

# ---------- rig + kontrol ekspresi ----------
ARM = None
def make_rig():
    global ARM
    L, zTop, HC, sz, AL, ax = G['L'], G['zTop'], G['HC'], G['sz'], G['AL'], G['ax']
    bpy.ops.object.armature_add(location=(0, 0, 0)); ARM = bpy.context.object; ARM.name = f'{CHAR.capitalize()}_rig'
    bpy.ops.object.mode_set(mode='EDIT'); eb = ARM.data.edit_bones; eb.remove(eb['Bone'])
    def bone(n, h, t, par=None):
        b = eb.new(n); b.head = h; b.tail = t
        if par: b.parent = eb[par]
    zT0 = G['zT0']; lx = (G['W']/2-.07)/2+.01
    bone('hips', (0, 0, L), (0, 0, zT0)); bone('torso', (0, 0, zT0), (0, 0, zTop), 'hips'); bone('head', (0, 0, zTop), (0, 0, HC+.8), 'torso')
    bone('arm.L', (-ax, 0, sz), (-ax, 0, sz-AL), 'torso'); bone('arm.R', (ax, 0, sz), (ax, 0, sz-AL), 'torso')
    bone('hand.L', (-ax, 0, sz-AL), (-ax, 0, sz-AL-.6), 'arm.L'); bone('hand.R', (ax, 0, sz-AL), (ax, 0, sz-AL-.6), 'arm.R')
    bone('leg.L', (-lx, 0, L), (-lx, 0, 0), 'hips'); bone('leg.R', (lx, 0, L), (lx, 0, 0), 'hips')
    bpy.ops.object.mode_set(mode='OBJECT')
    for ob, bn in PARTS:
        vg = ob.vertex_groups.new(name=bn); vg.add(list(range(len(ob.data.vertices))), 1.0, 'REPLACE')
        md = ob.modifiers.new('rig', 'ARMATURE'); md.object = ARM; ob.parent = ARM
    ARM['expression'] = 0
    ARM.id_properties_ui('expression').update(min=0, max=5, description='0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik, 5 kedip')
    for k, name in enumerate(EXPR):
        for ob in EXPR[name]:
            for prop in ('hide_render', 'hide_viewport'):
                d = ob.driver_add(prop).driver; d.type = 'SCRIPTED'; d.expression = f'e != {k}'
                v = d.variables.new(); v.name = 'e'; v.type = 'SINGLE_PROP'; v.targets[0].id = ARM; v.targets[0].data_path = '["expression"]'
def set_expr(k):
    ARM['expression'] = k; bpy.context.view_layer.update()
    for name_i, name in enumerate(EXPR):
        for ob in EXPR[name]: ob.hide_render = (name_i != k)
def pose(bone, rx=0, ry=0, rz=0):   # putar tulang di sekitar kepalanya (sumbu dunia)
    pb = ARM.pose.bones[bone]; h = pb.bone.head_local.copy()
    R = Matrix.Translation(h) @ (Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X')) @ Matrix.Translation(-h)
    pb.matrix = R @ pb.matrix; bpy.context.view_layer.update()

# ---------- aksesori umum ----------
def gold(): return '#d6a82e'
def lapel_suit(suitC, lapC, tieC, shirt='#ece9e2', pocket=True, vest=False):
    zTop, zT0, T = G['zTop'], G['zT0'], G['T']
    poly([(-.42, zTop-.01), (.42, zTop-.01), (0, zTop-.95)], .06, 'torso', shirt, bevel=0, rough=.5).location = (0, -G['D']/2-.02, 0)
    for s in (-1, 1): poly([(s*.38, zTop-.01), (s*.85, zTop-.01), (s*.78, zTop-.65), (s*.1, zTop-1.3)], .08, 'torso', lapC, bevel=0).location = (0, -G['D']/2-.04, 0)
    if tieC:
        box(.2, .1, .22, (0, -G['D']/2-.06, zTop-.11), 'torso', tieC, bevel=.02)
        poly([(-.14, zTop-.2), (.14, zTop-.2), (.2, zTop-1.05), (0, zTop-1.25), (-.2, zTop-1.05)], .09, 'torso', tieC, bevel=0, rough=.35).location = (0, -G['D']/2-.08, 0)
    if pocket: box(.26, .08, .13, (-.55, -G['D']/2-.03, zTop-.55), 'torso', '#f2efe8', bevel=.01, rough=.5)
def button(x, z, col='#c9a84a'):
    sph(.055, (x, -G['D']/2-.025, z), 'torso', col, sc=(1, .45, 1), bevel=0, metal=.5, rough=.3)
def pline(x, z, w, col, th=.03):   # garis cetak horizontal di torso
    box(w, .02, th, (x, -G['D']/2-.012, z), 'torso', col, bevel=0, rough=.5)
def zipper(z0, z1, col='#aeb4bd'):
    box(.05, .03, z1-z0, (0, -G['D']/2-.015, (z0+z1)/2), 'torso', col, bevel=0, metal=.6, rough=.3)
    sph(.07, (0, -G['D']/2-.03, z0+.05), 'torso', col, sc=(1, .4, 1.4), bevel=0, metal=.6, rough=.3)
def flap(x, z, w=.42, h=.28, col='#2e333d', btn='#c9a84a'):
    box(w, .03, h, (x, -G['D']/2-.02, z), 'torso', col, bevel=.008, rough=.3); pline(x, z+h/2, w+.04, '#0c0d10', .025)
    if btn: button(x, z-h*.25, btn)
def wristband():
    ax, sz, AL = G['ax'], G['sz'], G['AL']
    cyl(.31, .12, (ax, 0, sz-AL+.06), 'arm.R', '#f0f0ee', bevel=0, rough=.4)
    tor(.3, .05, (ax, 0, sz-AL-.08), 'arm.R', '#9aa3ad', metal=.9, rough=.25)
    tor(.17, .04, (ax+.25, 0, sz-AL-.27), 'arm.R', '#9aa3ad', rot=(1.2, 0, 0), metal=.9, rough=.25)
def rope_wrists():
    ax, sz, AL = G['ax'], G['sz'], G['AL']
    for s, bn in ((-1, 'arm.L'), (1, 'arm.R')):
        for k in range(3): tor(.31, .05, (s*ax, 0, sz-AL-.03+k*.09), bn, '#b79a6a', rough=.8)
def rope_torso():
    zT0, T, W, D = G['zT0'], G['T'], G['W'], G['D']
    for k in range(4): tor(1.0, .06, (0, 0, zT0+.2+k*.28), 'torso', '#b79a6a', rough=.8, sc=(W/2.0*1.03, D/2.0*1.2, 1))
def belt(col='#14151a', buckle='#d6a82e', hip=False):
    zT0, W, D = G['zT0'], G['W'], G['D']
    box(W+.04, D+.04, .16, (0, 0, zT0+.1), 'torso', col, bevel=.02, rough=.4); box(.24, .06, .18, (0, -D/2-.04, zT0+.1), 'torso', buckle, metal=.8, rough=.3, bevel=.01)
def holster():
    zT0, W, D = G['zT0'], G['W'], G['D']
    box(.3, .3, .62, (W/2+.0, -.1, zT0-.15), 'hips', '#101114', bevel=.03, rough=.4); box(.14, .1, .26, (W/2+.0, -.1, zT0+.28), 'hips', '#2b2d33', bevel=.02)
def epaulettes(col=None):
    ax, sz = G['ax'], G['sz']
    for s in (-1, 1): box(.55, .5, .09, (s*ax, 0, sz+.2), 'torso', col or gold(), bevel=.02, metal=.7, rough=.3)
def badge(x=.5, col='#d6a82e'):
    zTop, D = G['zTop'], G['D']; sph(.15, (x, -D/2-.03, zTop-.65), 'torso', col, sc=(1, .2, 1.15), metal=.8, rough=.3, bevel=0)
def chain(col='#d6a82e'):
    zTop, D = G['zTop'], G['D']; tor(.36, .045, (0, -.08, zTop-.02), 'torso', col, sc=(1, 1.05, 1), metal=.9, rough=.25)
    sph(.09, (0, -.46, zTop-.15), 'torso', col, bevel=0, metal=.9, rough=.25)
def tattoo_neck():
    zTop = G['zTop']
    for (x, z, sc) in ((-.14, .03, (.1, .02, .12)), (.1, .0, (.12, .02, .06)), (.0, -.05, (.07, .02, .1))): box(sc[0]*2, .02, sc[2]*2, (x, -.282, zTop+.05+z), 'torso', '#1c2a4a', bevel=0, rough=.6)
def tats_arms(col='#1c2a4a'):
    ax, sz, AL = G['ax'], G['sz'], G['AL']
    for s, bn in ((-1, 'arm.L'), (1, 'arm.R')):
        for k, z in enumerate((-.45, -.8)): cyl(G['armR']+.012, .08, (s*ax, 0, sz+z-0.1), bn, col, rough=.6, bevel=0, seg=24)
def skirt(col, rad_top=1.0, rad_bot=1.55, z0=None, h=1.0, rough=.2):   # rok kerucut
    L = G['L']; z0 = L+.2 if z0 is None else z0
    bpy.ops.mesh.primitive_cone_add(radius1=rad_bot, radius2=rad_top, depth=h, location=(0, 0, z0+h/2), vertices=44); o = bpy.context.object
    bpy.ops.object.shade_smooth(); reg(o, 'hips', col, rough=rough, bevel=0)
    return o
def bouquet(c1='#f2efe8', c2='#b8283a'):
    ax, sz, AL = G['ax'], G['sz'], G['AL']
    for i, (dx, dz, c) in enumerate(((0, 0, c1), (.16, .1, c2), (-.14, .08, c2), (.0, .2, c1), (.14, -.02, c1))): sph(.15, (-ax+.0+dx*1, -.5, sz-AL+.05+dz), 'arm.L', c, bevel=0, rough=.5)
    cyl(.05, .45, (-ax, -.3, sz-AL-.15), 'arm.L', '#3a7a4a', rot=(0, 0, 0), bevel=0, seg=10)
def veil():
    HC = G['HC']; sph(.9, (0, .3, HC-.1), 'head', '#f4f0e6', sc=(1, .3, 1.15), rough=.5, bevel=0)
def rose(x, z):
    sph(.09, (x, -G['D']/2-.05, z), 'torso', '#b8283a', bevel=0, rough=.4)

# ============================ DEFINISI TOKOH ============================
SUIT = '#23272f'; SUIT2 = '#2e333d'; WHITE = '#ece9e2'; TIE = '#7a1424'; HAIRB = '#0d0d12'
CASES = {}
def case(name):
    def deco(f): CASES[name] = f; return f
    return deco

# ---------- DAMIAN ----------
@case('damian:bos')
def _():
    body(torsoC=SUIT, shoeC='#14151a', shoe_rough=.1); hair_slick(HAIRB); lapel_suit(SUIT, SUIT2, TIE)
    for s, bn in ((-1, 'arm.L'), (1, 'arm.R')): cyl(.285, .16, (s*G['ax'], 0, G['sz']-G['AL']+.06), bn, WHITE, bevel=.01, rough=.5)
    button(0, G['zTop']-1.38, '#0c0d10'); button(0, G['zTop']-1.62, '#0c0d10'); flap(-.55, G['zT0']+.35, .45, .24, SUIT2, None); pline(0, G['zT0']+.12, 1.8, '#0c0d10')
    box(.5, .06, .3, (.55, -.53, G['zTop']-1.1), 'torso', SUIT2, bevel=.02); box(.15, .06, .15, (0, -.53, G['zTop']-1.4), 'torso', '#0c0d10', bevel=.02)
    expressions('cold', 'smug')
    return dict(title='DAMIAN — BOS MAFIA (JAS ARANG)', pose=lambda: (pose('arm.L', -.12, 0, .05), pose('arm.R', .1, 0, -.06), pose('leg.R', -.1), pose('leg.L', .08), pose('head', 0, 0, .12)))
@case('damian:hoodie')
def _():
    body(torsoC='#363c45', hipC='#3f4650', shoeC='#15161a'); hair_messy('#0d0d12'); blood_head(-1); bruise()
    tor(.58, .26, (0, .1, G['zTop']+.05), 'torso', '#363c45', sc=(1, 1, .6)); sph(.62, (0, .38, G['zTop']-.1), 'torso', '#363c45', sc=(1, .6, .75), bevel=0)
    box(1.1, .08, .5, (0, -.54, G['zT0']+.5), 'torso', '#2b3037', bevel=.03)
    for s in (-1, 1): cyl(.035, .6, (s*.2, -.55, G['zTop']-.4), 'torso', '#e6e3dc', bevel=0, seg=10)
    for s in (-1, 1): box(.34, .1, .4, (s*.98, 0, .85), 'leg.L' if s < 0 else 'leg.R', '#363d46', bevel=.03)
    sph(.13, (-.45, -.52, G['zTop']-.4), 'torso', BLOOD, sc=(1, .2, 1.2), bevel=0, rough=.5); sph(.07, (.3, -.52, G['zTop']-.75), 'torso', BLOOD, sc=(1, .2, 1.4), bevel=0, rough=.5)
    zipper(G['zT0']+.55, G['zTop']-.1); pline(0, G['zT0']+.5, 1.9, '#1d2127', .04); wristband(); expressions('confused', 'smug')
    return dict(title='DAMIAN — AMNESIA (HOODIE CURIAN)', pose=lambda: (pose('arm.L', .1, 0, .04), pose('arm.R', -.15, 0, -.05), pose('leg.R', .1), pose('leg.L', -.06), pose('head', .06, 0, .12)))
@case('damian:gown')
def _():
    body(torsoC='#bcd6e8', hipC='#bcd6e8', legC=SKIN, shoeC=SKIN, shoe_rough=.3, sleeve=.55); hair_messy('#0d0d12'); blood_head(-1); bruise()
    box(2.08, 1.12, .95, (0, 0, G['L']-.1), 'hips', '#bcd6e8', bevel=.05)
    for (x, z) in ((-.5, 2.7), (.2, 2.55), (.55, 2.8), (-.2, 2.3)): sph(.07, (x, -.53, z), 'torso', '#3a6ea5', sc=(1, .15, 1), bevel=0)
    sph(.13, (-.4, -.53, 2.35), 'torso', BLOOD, sc=(1, .2, 1.2), bevel=0, rough=.5)
    wristband(); expressions('confused', 'smug')
    return dict(title='DAMIAN — AMNESIA (BAJU PASIEN)', pose=lambda: (pose('arm.L', .08, 0, .04), pose('arm.R', -.1, 0, -.05), pose('head', .08, 0, .1)))
@case('damian:tertawan')
def _():
    body(torsoC='#2e333b', armC='#2e333b', hipC='#3a414b', shoeC='#15161a'); hair_messy('#0d0d12'); blood_head(-1, True); bruise(.5, -.2, .18); bruise(-.45, -.35, .12)
    mline_blood = sph(.06, (.1, fy(.1), G['HC']-.5), 'head', BLOOD, sc=(1, .2, 1.8), bevel=0, rough=.5)
    for s in (-1, 1): sph(.16, (s*.5, -.54, G['zTop']-.5), 'torso', '#1d2026', sc=(1, .15, 1.5), bevel=0)   # sobekan baju
    sph(.18, (-.2, -.53, G['zTop']-.6), 'torso', BLOOD, sc=(1, .2, 1.2), bevel=0, rough=.5)
    rope_torso(); rope_wrists(); expressions('confused', 'smug')
    return dict(title='DAMIAN — TERTAWAN (E11-E13)', pose=lambda: (pose('arm.L', -.55, 0, .1), pose('arm.R', -.55, 0, -.1), pose('head', .18, 0, .1), pose('torso', .0, 0, .0)))
@case('damian:pernikahan')
def _():
    IV = '#e8e3d4'
    body(torsoC=IV, hipC=IV, shoeC='#1a1b20', shoe_rough=.1); hair_slick(HAIRB)
    poly([(-.42, G['zTop']-.01), (.42, G['zTop']-.01), (0, G['zTop']-.95)], .06, 'torso', '#ffffff', bevel=0, rough=.5).location = (0, -G['D']/2-.02, 0)
    for s in (-1, 1): poly([(s*.38, G['zTop']-.01), (s*.85, G['zTop']-.01), (s*.78, G['zTop']-.65), (s*.1, G['zTop']-1.3)], .08, 'torso', '#d8d2c0', bevel=0).location = (0, -G['D']/2-.04, 0)
    box(.5, .1, .2, (0, -G['D']/2-.07, G['zTop']-.2), 'torso', '#14151a', bevel=.03)    # dasi kupu-kupu
    sph(.07, (0, -G['D']/2-.1, G['zTop']-.2), 'torso', '#14151a', bevel=0)
    rose(.5, G['zTop']-.6)
    for s, bn in ((-1, 'arm.L'), (1, 'arm.R')): cyl(.285, .16, (s*G['ax'], 0, G['sz']-G['AL']+.06), bn, '#ffffff', bevel=.01, rough=.5)
    expressions('sweet', 'warm')
    return dict(title='DAMIAN — PERNIKAHAN (KILAS BALIK)', pose=lambda: (pose('arm.L', -.1, 0, .05), pose('arm.R', .08, 0, -.05), pose('head', 0, 0, -.1)))

# ---------- CLARA ----------
@case('clara:kasual')
def _():
    body(torsoC='#e9d9d3', hipC='#e9d9d3', legC='#d9a77c', shoeC='#8a2a3a', shoe_rough=.2, W=1.85, sleeve=.55, armR=.25, shoe_len=1.1)
    G['lash'] = True; G['lipC'] = '#a8283c'; G['browC'] = '#2a1812'
    hair_long('#3a2218'); skirt('#7a2538', rad_top=.95, rad_bot=1.35, z0=G['L']-.15, h=.95)
    tor(.34, .035, (0, -.05, G['zTop']), 'torso', '#f2efe8', rough=.1, sc=(1, 1.1, 1))    # kalung mutiara
    for k in range(3): button(0, G['zTop']-.55-k*.22, '#7a2538')
    flap(-.4, G['zT0']+.45, .36, .22, '#e0cfc8', None)
    box(.9, .06, .1, (0, -G['D']/2-.02, G['zT0']+.12), 'torso', '#7a2538', bevel=.02)     # ikat pinggang
    expressions('sweet', 'warm')
    return dict(title='CLARA — KASUAL (FOTO / KILAS BALIK)', pose=lambda: (pose('arm.L', -.1, 0, .05), pose('arm.R', .12, 0, -.05), pose('head', 0, 0, .1)))
@case('clara:pernikahan')
def _():
    IV = '#f4f0e6'
    body(torsoC=IV, hipC=IV, legC=IV, shoeC=IV, W=1.85, sleeve=.0001, armR=.25, armC=IV, shoe_len=1.1)
    G['lash'] = True; G['lipC'] = '#b8283a'; G['browC'] = '#2a1812'
    hair_long('#3a2218'); skirt(IV, rad_top=.95, rad_bot=1.8, z0=0, h=1.4, rough=.35); veil()
    tor(.34, .035, (0, -.05, G['zTop']), 'torso', '#f2efe8', rough=.1, sc=(1, 1.1, 1))
    bouquet(); expressions('sweet', 'warm')
    return dict(title='CLARA — GAUN PERNIKAHAN', pose=lambda: (pose('arm.R', .1, 0, -.04), pose('head', 0, 0, .08)))

# ---------- VICTOR ----------
@case('victor:gembong')
def _():
    LEA = '#5a1a24'
    body(L=1.0, T=1.5, W=2.55, D=1.2, armR=.34, torsoC=LEA, hipC='#23252b', legC='#23252b', shoeC='#101114', belly=0, shoe_len=1.35)
    hair_short('#6a6a70'); beard('#74706c'); G['browC'] = '#3a3a3e'
    # kerah terbuka: kaus gelap V + kalung emas + tato leher
    poly([(-.5, G['zTop']-.01), (.5, G['zTop']-.01), (0, G['zTop']-.9)], .06, 'torso', '#1c1d22', bevel=0, rough=.5).location = (0, -G['D']/2-.02, 0)
    for s in (-1, 1): poly([(s*.45, G['zTop']-.01), (s*1.0, G['zTop']-.01), (s*.9, G['zTop']-.7), (s*.12, G['zTop']-1.35)], .1, 'torso', '#6e2230', bevel=0, rough=.25).location = (0, -G['D']/2-.05, 0)
    chain(); tattoo_neck(); belt('#101114'); tats_arms(); flap(-.75, G['zT0']+.5, .5, .3, '#4a1420', gold()); flap(.75, G['zT0']+.5, .5, .3, '#4a1420', gold()); zipper(G['zT0']+.3, G['zTop']-1.2, gold())
    for s, bn in ((-1, 'arm.L'), (1, 'arm.R')): tor(.3, .05, (s*G['ax'], 0, G['sz']-G['AL']-.1), bn, gold(), metal=.9, rough=.25)   # jam/gelang emas
    sph(.09, (G['ax']+.27, -.15, G['sz']-G['AL']-.1), 'arm.R', gold(), metal=.9, rough=.25, bevel=0)   # cincin
    expressions('stern', 'smug')
    return dict(title='VICTOR — "GEMBONG" MAFIA', pose=lambda: (pose('arm.L', -.1, 0, .08), pose('arm.R', .1, 0, -.1), pose('head', 0, 0, -.1), pose('leg.R', -.05), pose('leg.L', .05)))

# ---------- MARCUS ----------
NAVY = '#1b2a4a'
def marcus_common():
    body(L=1.1, T=1.45, W=2.3, D=1.15, armR=.3, torsoC=NAVY, hipC='#16213a', shoeC='#0e0f13', belly=.2, shoe_rough=.1)
    hair_short('#8a8a90', part=False); G['browC'] = '#6a6a70'
    poly([(-.38, G['zTop']-.01), (.38, G['zTop']-.01), (0, G['zTop']-.55)], .06, 'torso', '#e8e8ec', bevel=0, rough=.5).location = (0, -G['D']/2-.03, 0)
    box(.16, .08, .6, (0, -G['D']/2-.06, G['zTop']-.5), 'torso', '#101520', bevel=.01)   # dasi hitam
    epaulettes(); belt('#0e0f13'); holster(); badge(.55); badge(-.55, '#c8c8d0')
    for k in range(4): box(.34, .05, .08, (-.5+k*.0, -G['D']/2-.05, G['zTop']-.95-k*.11), 'torso', ['#d6a82e', '#c0392b', '#d6a82e', '#2a6fb0'][k], bevel=0, metal=.3)   # pita pangkat
    flap(-.62, G['zTop']-1.2, .5, .3, '#16213a'); flap(.62, G['zTop']-1.2, .5, .3, '#16213a')
    for k in range(3): button(0, G['zTop']-.7-k*.22)
    cuffC = '#d6a82e'
    for s, bn in ((-1, 'arm.L'), (1, 'arm.R')): cyl(.31, .1, (s*G['ax'], 0, G['sz']-G['AL']+.2), bn, cuffC, bevel=.01, metal=.6, rough=.3)
    mustache('#8a8a90')
    box(.55, .06, .1, (0, fy(0)-.04, G['HC']-.18), 'head', '#8a8a90', bevel=.02, rough=.5)     # kumis rapi (tetap, tampil di semua ekspresi)
@case('marcus:seragam')
def _():
    marcus_common(); expressions('calm', 'smug')
    return dict(title='MARCUS — KEPALA POLISI', pose=lambda: (pose('arm.L', -.08, 0, .06), pose('arm.R', .08, 0, -.06), pose('head', 0, 0, .08)))
@case('marcus:tv')
def _():
    marcus_common(); cap(NAVY, '#0e0f13', brim_dir=-1, logo=gold(), police=True); expressions('calm', 'public')
    return dict(title='MARCUS — KONFERENSI PERS (TV)', pose=lambda: (pose('arm.L', -.5, 0, .1), pose('arm.R', -.1, 0, -.06), pose('head', 0, 0, -.05)))

# ---------- JULIAN ----------
@case('julian:polisi')
def _():
    PB = '#34507a'
    body(L=1.4, T=1.5, W=1.8, D=.95, armR=.25, AL=1.25, torsoC=PB, hipC='#243a5c', shoeC='#08090c', shoe_rough=.04, shoe_len=1.2)
    hair_short('#2a1c14'); G['browC'] = '#2a1c14'
    poly([(-.34, G['zTop']-.01), (.34, G['zTop']-.01), (0, G['zTop']-.5)], .06, 'torso', '#e8e8ec', bevel=0, rough=.5).location = (0, -G['D']/2-.03, 0)
    box(.14, .08, .55, (0, -G['D']/2-.06, G['zTop']-.45), 'torso', '#101520', bevel=.01)
    belt('#101114', '#c0c4cc'); holster(); badge(.45, '#c0c4cc')
    for s in (-1, 1): box(.45, .5, .06, (s*G['ax'], 0, G['sz']+.18), 'torso', '#243a5c', bevel=.02)
    box(.3, .05, .1, (-.45, -G['D']/2-.04, G['zTop']-.7), 'torso', '#c0c4cc', metal=.6, bevel=0, rough=.3)
    flap(-.5, G['zTop']-1.1, .4, .28, '#243a5c', '#c0c4cc'); flap(.5, G['zTop']-1.1, .4, .28, '#243a5c', '#c0c4cc')
    for k in range(3): button(0, G['zTop']-.7-k*.2, '#c0c4cc')
    scar(-.45, -.05, .9)
    expressions('calm', 'smug')
    return dict(title='JULIAN — POLISI (RUMAH SAKIT)', pose=lambda: (pose('arm.L', -.05, 0, .05), pose('arm.R', .05, 0, -.05), pose('head', 0, 0, -.12), pose('leg.R', -.06)))

# ---------- ANAK BUAH ----------
@case('anakbuah:preman')
def _():
    body(torsoC='#1b1c20', armC=SKIN, sleeve=.0001, hipC='#3a4560', shoeC='#2a2a30', armR=.29)
    hair_buzz('#1c1812'); scar(.45, .05, -.7); tats_arms('#274a6a'); tattoo_neck()
    sph(.2, (G['ax']*0+.3, -G['D']/2-.02, G['zTop']-.5), 'torso', '#8a1c1c', sc=(1, .1, 1), bevel=0)   # logo wilayah
    box(2.1, .1, .3, (0, 0, G['zT0']+.3), 'hips', '#8a1c1c', bevel=0) if False else None
    cyl(.86, .22, (0, 0, G['HC']+.38), 'head', '#8a1c1c', bevel=.02, rough=.5)    # bandana merah
    expressions('stern', 'smug')
    return dict(title='ANAK BUAH — PREMAN JALANAN', pose=lambda: (pose('arm.L', -.15, 0, .1), pose('arm.R', .1, 0, -.12), pose('head', 0, 0, .1)))
@case('anakbuah:penjaga')
def _():
    body(torsoC='#2b2f38', hipC='#1f232b', shoeC='#101114', armR=.28)
    cap('#1a1c22', '#1a1c22'); G['browC'] = '#15151a'; hair_short('#15151a') if False else None
    box(.8, .06, .5, (0, -G['D']/2-.03, G['zT0']+.7), 'torso', '#3a3f4a', bevel=.02)   # rompi
    cyl(.045, .35, (.15, fy(.15)-.12, G['HC']-.34), 'head', '#e8e0d0', rot=(1.57, 0, 0), bevel=0, seg=10)   # rokok
    sph(.045, (.15, fy(.15)-.3, G['HC']-.34), 'head', '#e0602a', bevel=0, rough=.4)
    tats_arms('#5a2a2a'); belt('#14151a', '#7a7a80'); holster()
    expressions('stern', 'smug')
    return dict(title='ANAK BUAH — PENJAGA MARKAS', pose=lambda: (pose('arm.L', -.1, 0, .06), pose('arm.R', .06, 0, -.08), pose('head', 0, 0, -.1)))
@case('anakbuah:tangguh')
def _():
    body(L=1.0, T=1.55, W=2.6, D=1.25, armR=.36, torsoC='#22262c', hipC='#2a2f36', shoeC='#0b0c0e', belly=.3, shoe_len=1.4)
    hair_buzz('#2a2420'); scar(-.45, .0, .5); scar(.2, -.3, -.4); tats_arms('#1c2a4a'); tattoo_neck(); belt('#0b0c0e', '#7a7a80')
    box(1.6, .1, 1.0, (0, -G['D']/2-.05, G['zT0']+.8), 'torso', '#14161a', bevel=.04)     # rompi taktis
    for k in (-1, 1): box(.4, .12, .35, (k*.5, -G['D']/2-.12, G['zT0']+.7), 'torso', '#2a2e36', bevel=.03)
    for s, bn in ((-1, 'arm.L'), (1, 'arm.R')): cyl(.38, .35, (s*G['ax'], 0, G['sz']-G['AL']+.1), bn, '#14161a', bevel=.02)   # pelindung lengan
    expressions('stern', 'smug')
    return dict(title='ANAK BUAH — PENJAGA TANGGUH (E10)', pose=lambda: (pose('arm.L', -.2, 0, .1), pose('arm.R', -.15, 0, -.1), pose('leg.R', -.05), pose('leg.L', .05)))

# ---------- ANAK-ANAK ----------
def kid(torso, hip, shoe='#e8e8ec'):
    body(L=.72, T=1.05, W=1.65, D=.95, AL=.92, armR=.24, torsoC=torso, hipC=hip, legC=hip, shoeC=shoe, shoe_len=1.05, shoe_rough=.3)
@case('anak:bola')
def _():
    kid('#e8b82a', '#3a5a9a'); hair_short('#3a2418'); G['browC'] = '#3a2418'; cap('#b02a2a', '#b02a2a', logo='#f0f0f0'); expressions('sweet', 'warm')
    return dict(title='ANAK-ANAK — ANAK LAKI (KAOS KUNING)', pose=lambda: (pose('arm.L', -.5, 0, .3), pose('arm.R', -.1, 0, -.1), pose('leg.R', -.4), pose('head', 0, 0, .08)))
@case('anak:perempuan')
def _():
    kid('#e87aa0', '#4a6aa8'); hair_pigtails('#4a2a18'); G['lash'] = True; G['lipC'] = '#c84a5a'; expressions('sweet', 'warm')
    return dict(title='ANAK-ANAK — ANAK PEREMPUAN (PIGTAIL)', pose=lambda: (pose('arm.L', .1, 0, .1), pose('arm.R', -.5, 0, -.3), pose('head', 0, 0, -.1)))
@case('anak:hoodie')
def _():
    kid('#3f9a6a', '#444b58'); hair_messy('#1c1410'); G['browC'] = '#1c1410'; expressions('sweet', 'warm')
    return dict(title='ANAK-ANAK — ANAK HOODIE HIJAU', pose=lambda: (pose('arm.L', -.3, 0, .1), pose('arm.R', .2, 0, -.1), pose('leg.L', -.3), pose('head', 0, 0, .1)))
@case('anak:foto')
def _():
    kid('#f2efe8', '#c8d4e8', shoe='#8a5a3a'); hair_short('#5a3a20'); G['browC'] = '#5a3a20'; expressions('sweet', 'warm')
    return dict(title='ANAK KECIL DI FOTO CLARA (E5, SEKILAS)', pose=lambda: (pose('arm.L', -.1, 0, .1), pose('arm.R', -.1, 0, -.1), pose('head', 0, 0, .05)))

# ---------- FIGURAN ----------
@case('figuran:pengendara')
def _():
    body(torsoC='#a02a1a', hipC='#2a2f3a', shoeC='#15161a', armR=.28)
    helmet('#e8e8ec'); tats_arms('#8a8a90') if False else None
    for s in (-1, 1): box(.1, .06, .9, (s*.5, -G['D']/2-.03, G['zT0']+.6), 'torso', '#f0f0f0', bevel=0)   # strip reflektif
    expressions('calm', 'warm'); G['hide_face'] = True
    return dict(title='FIGURAN — PENGENDARA MOTOR (E4)', pose=lambda: (pose('arm.L', -.3, 0, .08), pose('arm.R', .1, 0, -.08)))
@case('figuran:wartawan')
def _():
    body(torsoC='#b8a67a', hipC='#4a4a52', shoeC='#2a2420', armR=.27); hair_short('#5a4430'); G['browC'] = '#3a2c1c'
    box(.7, .5, .5, (G['ax']+.1, -.55, G['sz']-G['AL']-.15), 'arm.R', '#16171b', bevel=.04); cyl(.18, .3, (G['ax']+.1, -.9, G['sz']-G['AL']-.15), 'arm.R', '#0c0c10', rot=(1.57, 0, 0), bevel=0)   # kamera
    sph(.12, (G['ax']+.1, -1.1, G['sz']-G['AL']-.15), 'arm.R', '#f7f7ff', sc=(1, .4, 1), bevel=0, rough=.1)
    box(.7, .05, .35, (-.4, -G['D']/2-.03, G['zTop']-.55), 'torso', '#f0f0f0', bevel=0)   # tanda PRESS
    expressions('calm', 'warm')
    return dict(title='FIGURAN — WARTAWAN (E3, DI TV)', pose=lambda: (pose('arm.L', -.1, 0, .06), pose('arm.R', -.7, 0, -.04)))
@case('figuran:korban')
def _():
    body(torsoC='#8a8478', hipC='#5a5a62', shoeC='#4a4036', armR=.26, sleeve=.5); hair_messy('#2a2018'); G['browC'] = '#2a2018'
    for (x, z) in ((.3, 2.5), (-.4, 1.9)): sph(.13, (x, -.53, z), 'torso', '#4a463e', sc=(1, .2, 1.2), bevel=0)   # noda kotor
    bruise(-.4, -.3, .1); expressions('confused', 'smug')
    return dict(title='FIGURAN — KORBAN KONTAINER (E12, KILAS BALIK)', pose=lambda: (pose('arm.L', -.5, 0, .35), pose('arm.R', -.5, 0, -.35), pose('head', .1, 0, .1)))
@case('figuran:pekerja')
def _():
    body(torsoC='#e8761f', hipC='#33465e', shoeC='#2a2420', armR=.28, armC='#8a8a90', sleeve=.9); hardhat('#e8b21f'); G['browC'] = '#2a2018'
    box(.9, .05, .12, (0, -G['D']/2-.03, G['zT0']+.8), 'torso', '#f0f0f0', bevel=0); expressions('calm', 'warm')
    return dict(title='FIGURAN — PEKERJA GUDANG / PELABUHAN (E12)', pose=lambda: (pose('arm.L', -.1, 0, .06), pose('arm.R', .1, 0, -.06)))

# ---------- bangun ----------
cfg = CASES[f'{CHAR}:{VAR}']()
make_rig()
cfg['pose']()
set_expr(0)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{CHAR}_{VAR}.blend'))
import json; json.dump({'title': cfg['title'], 'HC': G['HC']}, open(os.path.join(OUT, f'{CHAR}_{VAR}.json'), 'w'))
if NORENDER: sys.exit(0)

def area(loc, energy, col, size=5, tz=2.4):
    L = bpy.data.lights.new('a', 'AREA'); L.energy = energy; L.color = col; L.size = size
    o = bpy.data.objects.new('a', L); S.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector((0, 0, tz)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
Ht = G['HC'] + 1.0; tz = Ht/2 - .1
area((-5, -8, Ht+2.5), 900, (1, .95, .9), 6, tz); area((7, -4, Ht*.5), 450, (.55, .7, 1.0), 4, tz); area((0, 8, Ht+1.5), 600, (.7, .8, 1.0), 6, tz); area((2, -7, 0.5), 150, (1, 1, 1), 5, tz)
camd = bpy.data.cameras.new('c'); camd.sensor_fit = 'VERTICAL'; camd.sensor_height = 36
cam = bpy.data.objects.new('c', camd); S.collection.objects.link(cam); S.camera = cam
def shoot(name, loc, tgt, res, lens):
    camd.lens = lens; cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    S.render.resolution_x, S.render.resolution_y = res; S.render.filepath = os.path.join(OUT, f'{CHAR}_{VAR}_{name}.png'); bpy.ops.render.render(write_still=True)
d = max(10.5, 3.05*Ht)
shoot('depan', (0, -d, tz), (0, 0, tz), (700, 1000), 90)
shoot('samping', (d, 0, tz), (0, 0, tz), (700, 1000), 90)
shoot('belakang', (0, d, tz), (0, 0, tz), (700, 1000), 90)
for k, nm in enumerate(EXPR):
    set_expr(k); shoot('wajah_' + nm, (0, -5.6, G['HC']-.05), (0, 0, G['HC']-.05), (520, 520), 70)
