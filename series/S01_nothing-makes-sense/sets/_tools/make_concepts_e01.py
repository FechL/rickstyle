import bpy, bmesh, math, random, sys
from mathutils import Vector
which = sys.argv[sys.argv.index('--')+1]; out = sys.argv[sys.argv.index('--')+2]
rnd = random.Random(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 94
S.render.engine = 'CYCLES'; S.cycles.samples = 48; S.cycles.device = 'CPU'; S.cycles.use_denoising = True
S.view_settings.view_transform = 'Standard'
S.render.use_freestyle = True; S.render.line_thickness_mode = 'ABSOLUTE'; S.render.line_thickness = 3.2
vl = bpy.context.view_layer; vl.use_freestyle = True; fs = vl.freestyle_settings; fs.crease_angle = math.radians(120)
ls = fs.linesets.new('ink'); ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True; ls.select_by_visibility = True
ls.linestyle.color = (.03, .02, .03); ls.linestyle.thickness = 3.2

def hx(h, a=1):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(((x+0.055)/1.055)**2.4 if x > .04045 else x/12.92 for x in c)+(a,)
M = {}
def mat(col, rough=.7, emit=None, es=0):
    k = (col, rough, emit, es)
    if k not in M:
        m = bpy.data.materials.new(col); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = hx(col); b.inputs['Roughness'].default_value = rough
        if emit: b.inputs['Emission Color'].default_value = hx(emit); b.inputs['Emission Strength'].default_value = es
        M[k] = m
    return M[k]
INK = bpy.data.materials.new('ink'); INK.use_nodes = True; nt = INK.node_tree; nt.nodes.clear()
o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = hx('#0c0a0e'); e.inputs[1].default_value = 1
t = nt.nodes.new('ShaderNodeBsdfTransparent'); g = nt.nodes.new('ShaderNodeNewGeometry'); mx = nt.nodes.new('ShaderNodeMixShader')
nt.links.new(g.outputs['Backfacing'], mx.inputs[0]); nt.links.new(e.outputs[0], mx.inputs[1]); nt.links.new(t.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
INK.use_backface_culling = False

def fin(ob, m, ink):
    ob.data.materials.append(m); return ob
def box(sx, sy, sz, loc, col, rot=(0, 0, 0), ink=.03, rough=.7, emit=None, es=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); ob = bpy.context.object; ob.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(scale=True); return fin(ob, mat(col, rough, emit, es), ink)
def cyl(r, h, loc, col, rot=(0, 0, 0), ink=.025, seg=20, emit=None, es=0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=seg); ob = bpy.context.object
    return fin(ob, mat(col, .7, emit, es), ink)
def sph(r, loc, col, ink=.025, sc=(1, 1, 1), emit=None, es=0):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=20, ring_count=12); ob = bpy.context.object; ob.scale = sc
    bpy.ops.object.transform_apply(scale=True); bpy.ops.object.shade_smooth(); return fin(ob, mat(col, .7, emit, es), ink)
def sun(rot, energy, col):
    L = bpy.data.lights.new('s', 'SUN'); L.energy = energy; L.color = col[:3]; L.angle = .03
    ob = bpy.data.objects.new('s', L); S.collection.objects.link(ob); ob.rotation_euler = rot
def pt(loc, energy, col, r=.3):
    L = bpy.data.lights.new('p', 'POINT'); L.energy = energy; L.color = col; L.shadow_soft_size = r
    ob = bpy.data.objects.new('p', L); S.collection.objects.link(ob); ob.location = loc
def spot(loc, tgt, energy, col, size=1.0):
    L = bpy.data.lights.new('sp', 'SPOT'); L.energy = energy; L.color = col; L.spot_size = size; L.spot_blend = .5; L.shadow_soft_size = .2
    ob = bpy.data.objects.new('sp', L); S.collection.objects.link(ob); ob.location = loc
    d = Vector(tgt)-Vector(loc); ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
def cam(loc, tgt, lens=28):
    c = bpy.data.cameras.new('c'); c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_width = 36; c.sensor_height = 36
    ob = bpy.data.objects.new('c', c); S.collection.objects.link(ob); ob.location = loc
    ob.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.camera = ob
def world(col, s):
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = hx(col); b.inputs[1].default_value = s
def person(x, y, z, col, rot=0, lying=True, k=1.0):  # simple cartoon body (non-gory): white round head, pill body
    if lying:
        sph(.2, (x, y, z+.2), '#f2efe8', sc=(1, 1, 1)); cyl(.2, .8, (x+.55, y, z+.2), col, rot=(0, math.pi/2, rot), ink=.02)
        for s in (-1, 1): cyl(.07, .6, (x+1.1, y+s*.12, z+.1), '#4a3a30', rot=(0, math.pi/2, 0), ink=.015)
    else:
        sph(.18*k, (x, y, z+1.35*k), '#f2efe8'); cyl(.2*k, .8*k, (x, y, z+.8*k), col, ink=.02)
        for s in (-1, 1): cyl(.06*k, .55*k, (x+s*.1*k, y, z+.28*k), '#4a3a30', ink=.012)
        for s in (-1, 1): cyl(.045*k, .5*k, (x+s*.3*k, y, z+.85*k), col, rot=(0, s*.5, 0), ink=.01)
def knife(x, y, z, a):
    box(.45, .05, .02, (x, y, z+.02), '#aab4c0', rot=(0, 0, a), ink=.012); box(.18, .07, .035, (x-.3*math.cos(a), y-.3*math.sin(a), z+.03), '#3a2a24', rot=(0, 0, a), ink=.01)
def gun(x, y, z, a):
    box(.4, .06, .08, (x, y, z+.04), '#22252c', rot=(0, 0, a), ink=.012); box(.1, .06, .2, (x-.12, y, z+.1), '#22252c', rot=(0, .3, a), ink=.01)
def packet(x, y, z, a, col='#e8e4d8'):
    box(.28, .2, .09, (x, y, z+.05), col, rot=(0, 0, a), ink=.012)

if which == 'gudang':
    world('#243a66', .5)
    W, D, H = 9, 14, 6
    box(W, D, .2, (0, 0, -.1), '#2b3038', ink=0)
    box(W, .3, H, (0, D/2, H/2), '#232a36', ink=0); box(.3, D, H, (-W/2, 0, H/2), '#1f2530', ink=0); box(.3, D, H, (W/2, 0, H/2), '#1f2530', ink=0)
    # roof beams + hole in roof letting sunlight in
    for i in range(5): box(W, .25, .3, (0, -D/2+2+i*2.8, H-.2), '#14171d', ink=.02)
    # shelves with crates
    for s in (-1, 1):
        for i in range(4):
            y = 0.5 + i*2.4
            box(.5, 1.8, 3.2, (s*3.9, y, 1.6), '#3a3f4a', rot=(0, 0, s*rnd.uniform(-.08, .08)), ink=.03)
            box(.7, .8, .6, (s*3.3, y+rnd.uniform(-.5, .5), .3), '#4a3a2a', rot=(0, 0, rnd.uniform(-.5, .5)))
    # overturned crates, scattered
    for i in range(10):
        box(rnd.uniform(.6, 1.1), rnd.uniform(.6, 1), rnd.uniform(.5, .8), (rnd.uniform(-3, 3), rnd.uniform(-6, 5), .3), rnd.choice(['#4a3524', '#3b3028', '#33405a']), rot=(rnd.uniform(0, .5), rnd.uniform(0, .3), rnd.uniform(0, 3)))
    # bodies (cartoon, no blood detail) in dark clothes
    bodies = [(0.2, -3.2, 0, '#1f2d4f', .4), (-1.6, -1.5, 0, '#3a1a20', 2.4), (1.6, -.2, 0, '#26313f', 3.8), (-.6, 1.6, 0, '#2a2a36', 1.1), (1.2, 3, 0, '#3a1a20', 5.2), (-2.2, 3.8, 0, '#1f2d4f', 2.9)]
    for x, y, z, c, r in bodies: person(x, y, z, c, r)
    for i in range(18):
        x, y = rnd.uniform(-3.3, 3.3), rnd.uniform(-5.5, 5.5); a = rnd.uniform(0, 6.28)
        rnd.choice([knife, gun, packet, packet, packet])(x, y, 0, a)
    # the protagonist's spot: dark red stain on floor (flat red disc, stylised)
    cyl(1.0, .02, (0, -3.2, .01), '#4a0f16', ink=0, seg=40)
    # sun shaft through broken roof + door at back
    box(2.2, .2, 3.4, (0, D/2-.1, 1.7), '#5a6c8a', ink=.02, emit='#9fb8e0', es=.8)
    spot((0, 1, 5.6), (0, -2.5, 0), 9000, (.75, .85, 1.0), .7)
    spot((0, D/2-.5, 2.5), (0, -2, 0), 2500, (.85, .9, 1.0), 1.1)
    pt((-3, 3, 2.5), 400, (1, .1, .08), .5); pt((2.5, -2, 1.5), 250, (.5, .7, 1.0), .5)  # dark red accent
    cam((0, -6.4, 2.4), (0, 1.8, 1.0), 20)
elif which == 'jalan':
    world('#7a97bd', .4)
    box(40, 50, .2, (0, 8, -.1), '#34373f', ink=0)
    box(40, 6, .3, (0, 22, .03), '#8a8c93', ink=0)
    for i in range(12): box(.25, 1.6, .02, (0, -14+i*3.0, .12), '#e0dcc0', ink=0)
    # warehouse: big, corrugated, closed shutter + open dark door (the armory)
    box(18, 3, 13, (-4, 16, 6.5), '#566170', ink=0)
    box(2.4, .3, 3.8, (-3, 14.3, 1.9), '#06070b', ink=0); box(2.8, .2, .25, (-3, 14.2, 3.9), '#2a303a', ink=0)
    box(.6, .1, .5, (-6.5, 14.4, 3.6), '#a02a2a', ink=0)  # red sign plate
    for i in range(5): box(1.0, .1, .9, (-10+i*1.9, 14.45, 7.2), '#141a26', ink=0)
    for x, h, c in [(8, 24, '#4f4a52'), (14, 18, '#3f4a5e'), (-17, 22, '#46505f'), (-23, 16, '#5a4a4c')]:
        box(6, 6, h, (x, 20, h/2), c, ink=0)
    # street clutter: dumpster, drums, parked car, poles + wires
    box(2, 1.1, 1.0, (5, 10, .5), '#2f4d3c', ink=0); cyl(.35, .9, (3.4, 10.6, .45), '#7a2a22', ink=0)
    box(2.0, 4.3, .9, (7.5, 2, .5), '#6e1a20', ink=0); box(1.7, 2.1, .7, (7.5, 2.2, 1.2), '#222834', ink=0)
    for x in (-8, 6): cyl(.1, 7, (x, 8, 3.5), '#2a2024', ink=0)
    box(14, .05, .05, (-1, 8, 6.7), '#111111', ink=0); box(14, .05, .05, (-1, 8, 6.3), '#111111', ink=0)
    # kids playing: kicking a ball, skipping around, one pointing at us
    cols = ['#d9a52e', '#2f78c0', '#c24f3a', '#3fa874', '#9060c0', '#e0e0e0']
    spots = [(-2.6, -.2), (-1.2, -1.4), (.4, -.4), (-3.9, -1.6), (1.8, -1.9), (-.4, -2.6)]
    for i, (x, y) in enumerate(spots): person(x, y, 0, cols[i], lying=False, k=.62)
    sph(.14, (-.7, -.5, .14), '#f4eee0', ink=0)
    sun((math.radians(62), 0, math.radians(-38)), 16, (1, .93, .78))
    pt((-3, 13.0, 1.4), 600, (1, .15, .1), .8)
    cam((.8, -5.2, 1.0), (-2.0, 8, 3.4), 16)
elif which == 'kamar':
    world('#04060a', .05); S.view_settings.exposure = -.7
    W, D, H = 6, 7, 3.2
    box(W, D, .2, (0, 0, -.1), '#7c8590', ink=0)
    box(W, .2, H, (0, D/2, H/2), '#aab4bd', ink=0); box(.2, D, H, (-W/2, 0, H/2), '#9ca6b0', ink=0); box(.2, D, H, (W/2, 0, H/2), '#9ca6b0', ink=0)
    box(W, D, .2, (0, 0, H), '#e9edf0', ink=0)  # white ceiling
    for x in (-1.5, 1.5): box(.9, 1.4, .05, (x, 0, H-.12), '#e8f1ff', ink=.01, emit='#cfe6ff', es=1.0)   # ceiling light panels
    # bed w/ metal frame
    box(1.1, 2.2, .1, (0, 0, .7), '#d7dde2'); box(1.0, 2.1, .25, (0, 0, .9), '#dfe6eb', rough=.9)
    for sx in (-.55, .55):
        for sy in (-1.1, 1.1): cyl(.04, .7, (sx, sy, .35), '#9aa3ad', ink=.015)
    for sx in (-.55, .55): cyl(.025, 2.2, (sx, 0, 1.05), '#9aa3ad', rot=(math.pi/2, 0, 0), ink=.012)
    box(1.1, .06, .6, (0, 1.12, 1.0), '#9aa3ad', ink=.02)  # headboard
    # handcuff chain: ring on rail
    cyl(.07, .015, (.55, -.2, 1.05), '#c0c6cc', rot=(0, math.pi/2, 0), ink=.01, seg=14)
    # bedside table + cracked phone
    box(.5, .5, .75, (1.25, .6, .38), '#8a949e'); box(.18, .34, .03, (1.25, .6, .77), '#12151a', rot=(0, 0, .3), ink=.012, emit='#4a1118', es=.15)
    # monitor on stand, iv stand
    box(.35, .1, .3, (-1.1, 1.5, 1.6), '#13161c', emit='#3cff9a', es=2.5); cyl(.03, 1.6, (-1.1, 1.5, .8), '#8a949e', ink=.015)
    cyl(.025, 1.9, (-.9, -.9, .95), '#9aa3ad', ink=.012); box(.12, .05, .22, (-.9, -.9, 1.85), '#c9e0f0', ink=.012)
    # door slightly open w/ light strip
    box(.1, 1.0, 2.1, (W/2-.1, -1.8, 1.05), '#7a5a40', ink=.03); box(.04, .12, 2.0, (W/2-.2, -2.35, 1.0), '#ffd89a', ink=0, emit='#ffd89a', es=6)
    pt((2.4, -2.4, 1.2), 300, (1, .75, .4), .3)
    pt((0, 0, 2.9), 45, (.55, .75, 1.0), 1.0)
    pt((-2.2, 2.5, 1.0), 60, (.8, .1, .1), .5)
    cam((1.7, -3.0, 1.5), (-.1, 1.0, .85), 21)
S.render.filepath = out; bpy.ops.render.render(write_still=True)
