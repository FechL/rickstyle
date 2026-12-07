"""Prop LEGO berdetail (pakai dengan B dari brick.py)."""
from brick import *
import bmesh
from mathutils import Matrix

def sphere(b, col, x, y, z, r, sc=(1, 1, 1), rough=.14, emit=0, seg=14):
    bm = b._bm(col, rough, emit); M = Matrix.Translation((x, y, z)) @ Matrix.Diagonal((sc[0], sc[1], sc[2], 1))
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(6, seg//2), radius=r, matrix=M)
def tube(b, col, axis, a0, a1, p, q, r, rough=.2, seg=12):
    """silinder rebah sepanjang sumbu 'x' (p=y,q=z) atau 'y' (p=x,q=z)."""
    bm = b._bm(col, rough, 0); L = a1-a0; m = (a0+a1)/2
    if axis == 'x': M = Matrix.Translation((m, p, q)) @ Matrix.Rotation(math.pi/2, 4, 'Y')
    else: M = Matrix.Translation((p, m, q)) @ Matrix.Rotation(math.pi/2, 4, 'X')
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=r, depth=L, matrix=M)
def barrel(b, x, y, z, col='#a0192a', h=2.4):
    b.cyl(col, x, y, z, .95, h, 18, .2)
    for k in (.35, h-.5): b.cyl('#2b2f36', x, y, z+k, 1.0, .16, 18, .3)
    b.cyl('#1c1f25', x, y, z+h, .75, .12, 18, .3); b.cyl('#1c1f25', x+.35, y, z+h+.12, .12, .1, 8)
def crate(b, x, y, z, w=2, d=2, h=BH*1.5, col='#a97a3c', band='#6b4a22'):
    b.brick(col, x, y, z, w, d, h, studs=True)
    b.box(band, x-.02, y-.02, z+h*.5-.12, x+w+.02, y+d+.02, z+h*.5+.12, inset=0)
    b.box(band, x+w/2-.12, y-.02, z, x+w/2+.12, y+d+.02, z+h, inset=0)
def pallet(b, x, y, z, w=4, d=4, col='#b88a4f'):
    for i in range(3): b.plate(col, x+i*(w-1)/2, y, z, 1, d, studs=False)
    b.plate(col, x, y, z+PH, w, d, studs=True) if False else None
    b.box(col, x, y, z+PH, x+w, y+d, z+PH+.3, inset=.01)
def hazard(b, x0, y0, x1, y1, z, n=10, axis='x'):
    L = (x1-x0) if axis == 'x' else (y1-y0); w = L/n
    for i in range(n):
        c = '#e0b81c' if i % 2 == 0 else '#16181d'
        if axis == 'x': b.box(c, x0+i*w, y0, z, x0+(i+1)*w, y1, z+.1, inset=0, rough=.3)
        else: b.box(c, x0, y0+i*w, z, x1, y0+(i+1)*w, z+.1, inset=0, rough=.3)
def hang_lamp(b, x, y, z_top, z_len=3, col='#ffe9a8'):
    b.box('#15161a', x-.06, y-.06, z_top-z_len, x+.06, y+.06, z_top, inset=0)
    b.cyl('#2b2f36', x, y, z_top-z_len-.5, .9, .55, 16, .3, r2=.35)
    sphere(b, col, x, y, z_top-z_len-.5, .38, emit=14, seg=10)
def pipe_run(b, axis, a0, a1, p, q, col='#6b737e', r=.35):
    tube(b, col, axis, a0, a1, p, q, r)
    n = int((a1-a0)//5)
    for i in range(n+1):
        t = a0+i*5
        if axis == 'x': b.box('#2b2f36', t-.15, p-r-.1, q-r-.1, t+.15, p+r+.1, q+r+.1, inset=0)
        else: b.box('#2b2f36', p-r-.1, t-.15, q-r-.1, p+r+.1, t+.15, q+r+.1, inset=0)
def cable(b, axis, a0, a1, p, q, sag=.8, col='#15161a', n=12):
    for i in range(n):
        t0 = a0+(a1-a0)*i/n; t1 = a0+(a1-a0)*(i+1)/n; u = (i+.5)/n
        z = q - sag*4*u*(1-u)
        if axis == 'x': b.box(col, t0, p-.07, z-.07, t1, p+.07, z+.07, inset=0)
        else: b.box(col, p-.07, t0, z-.07, p+.07, t1, z+.07, inset=0)
def tree(b, x, y, z=PH, h=5, crown='#2e8b3a'):
    for k in range(int(h//BH)+1): b.brick('#6b4a2a', x, y, z+k*BH, 1, 1, BH, studs=False)
    top = z+h
    for i, (dx, dy, dz, r) in enumerate(((0, 0, 1.4, 2.4), (-1.3, .5, .6, 1.8), (1.4, -.4, .4, 1.8), (.2, 1.0, 2.4, 1.6))):
        sphere(b, crown if i % 2 == 0 else '#37a047', x+.5+dx, y+.5+dy, top+dz, r, rough=.35, seg=12)
def bush(b, x, y, z=PH, col='#2e8b3a'):
    for dx, dz, r in ((0, .7, 1.0), (1.1, .5, .8), (-1.0, .5, .8)): sphere(b, col, x+dx, y, z+dz, r, rough=.35, seg=10)
def flowers(b, x, y, z=PH, n=6, rnd=None, spread=1.5):
    rnd = rnd or random.Random(2)
    for i in range(n):
        fx, fy = x+rnd.uniform(-spread, spread), y+rnd.uniform(-spread*.7, spread*.7)
        b.cyl('#3a7a3a', fx, fy, z, .08, .7, 6); sphere(b, rnd.choice(('#e84a8a', '#f4d13a', '#ffffff', '#e8613a')), fx, fy, z+.8, .26, seg=8)
def cloud(b, x, y, z, s=1.0):
    for dx, dz, r in ((0, 0, 2.0), (2.2, .4, 2.4), (4.6, 0, 1.9), (1.6, 1.4, 1.6), (3.4, 1.5, 1.7)):
        sphere(b, '#ffffff', x+dx*s, y, z+dz*s, r*s, sc=(1, .6, .8), rough=.5, seg=12)
def cone(b, x, y, z=PH):
    b.box('#d65a16', x-.6, y-.6, z, x+.6, y+.6, z+.12, inset=0); b.cyl('#e8601a', x, y, z+.12, .5, 1.4, 12, .3, r2=.15)
    b.cyl('#ffffff', x, y, z+.55, .38, .22, 12, .3, r2=.33)
def hydrant(b, x, y, z=PH):
    b.cyl('#c0262d', x, y, z, .45, 1.3, 12, .2); sphere(b, '#c0262d', x, y, z+1.35, .45, seg=10); b.cyl('#c0262d', x, y, z+.7, .22, 1.0, 8).__class__
    tube(b, '#c0262d', 'x', x-.7, x+.7, y, z+.8, .2, seg=8)
def bench(b, x, y, z=PH, w=4, col='#a97a3c'):
    b.plate(col, x, y, z+1.0, w, 1.4, studs=True); b.plate(col, x, y+1.0, z+1.4, w, .4, studs=False)
    b.brick('#2b2f36', x+.3, y+.2, z, .6, 1, 1.0, studs=False); b.brick('#2b2f36', x+w-.9, y+.2, z, .6, 1, 1.0, studs=False)
def sign(b, x, y, z, text_col='#2a6fb0', w=3, h=2, post=True):
    if post: b.brick('#6b737e', x+w/2-.2, y, z, .4, .4, 2.6, studs=False)
    b.box('#f2f2f0', x, y-.1, z+2.6, x+w, y+.2, z+2.6+h, inset=0); b.box(text_col, x+.3, y-.15, z+2.9, x+w-.3, y+.25, z+2.6+h-.3, inset=0)
def car(b, x, y, z, col='#a8342e', w=7, d=3.6, heading='x'):
    b.brick(col, x, y, z+.5, w, d, BH*.9, studs=False)
    b.brick(col, x+1.4, y+.2, z+.5+BH*.9, w-3.0, d-.4, BH, studs=False)
    b.box('#a9d0e8', x+1.5, y+.15, z+.5+BH*.9+.15, x+w-1.6, y+d-.15, z+.5+BH*1.9-.1, emit=.2, rough=.02, inset=0)
    for wx in (x+1.3, x+w-1.3):
        for wy in (y-.1, y+d+.1): b.cyl('#15161a', wx, wy, z+.0, .85, .5, 16, .3); tube(b, '#15161a', 'y', wy-.25, wy+.25, wx, z+.85, .85, rough=.3, seg=16) if False else None
    b.box('#fff3b0', x+w-.05, y+.3, z+.8, x+w+.1, y+.9, z+1.2, emit=4, inset=0); b.box('#fff3b0', x+w-.05, y+d-.9, z+.8, x+w+.1, y+d-.3, z+1.2, emit=4, inset=0)
    b.box('#c0262d', x-.1, y+.3, z+.8, x+.05, y+.9, z+1.2, emit=1.5, inset=0); b.box('#c0262d', x-.1, y+d-.9, z+.8, x+.05, y+d-.3, z+1.2, emit=1.5, inset=0)
def window(b, x0, x1, y, z0, z1, frame='#d8dde3', glass='#a9d0e8', emit=.3, cross=True):
    b.box(glass, x0, y+.25, z0, x1, y+.75, z1, emit=emit, rough=.02, inset=0)
    for (a0, a1, c0, c1) in ((x0-.15, x1+.15, z0-.15, z0+.12), (x0-.15, x1+.15, z1-.12, z1+.15), (x0-.15, x0+.12, z0, z1), (x1-.12, x1+.15, z0, z1)):
        b.box(frame, a0, y+.1, c0, a1, y+.9, c1, inset=0)
    if cross: b.box(frame, (x0+x1)/2-.06, y+.1, z0, (x0+x1)/2+.06, y+.9, z1, inset=0); b.box(frame, x0, y+.1, (z0+z1)/2-.06, x1, y+.9, (z0+z1)/2+.06, inset=0)
def awning(b, x0, x1, y, z, d=2.2, cols=('#d93a3a', '#f4f4f0')):
    n = int(x1-x0)
    for i in range(n): b.box(cols[i % 2], x0+i, y-d, z, x0+i+1, y, z+.25, inset=.01, rough=.3)
def chair(b, x, y, z=PH, col='#4a8ad0'):
    b.plate(col, x, y, z+1.4, 1.6, 1.6, studs=True)
    for dx in (0, 1.3):
        for dy in (0, 1.3): b.box('#7b8490', x+dx, y+dy, z, x+dx+.3, y+dy+.3, z+1.4, inset=0)
    b.plate(col, x, y+1.3, z+1.8, 1.6, .3, studs=False); b.box(col, x, y+1.3, z+1.8, x+1.6, y+1.6, z+3.0, inset=0)
def wheelchair(b, x, y, z=PH):
    b.plate('#3a5a8a', x, y, z+1.6, 2, 2, studs=True); b.box('#3a5a8a', x, y+1.7, z+1.8, x+2, y+2, z+3.8, inset=0)
    for sx in (x-.3, x+2.3): b.cyl('#15161a', sx, y+1.3, z, 1.4, .3, 18, .3, r2=1.4) if False else None
    for sx in (x-.2, x+2.2): sphere(b, '#15161a', sx, y+1.3, z+1.4, 1.2, sc=(.18, 1, 1), seg=14)
def trolley(b, x, y, z=PH):
    b.plate('#c8ccd2', x, y, z+2.4, 3, 2, studs=True); b.plate('#c8ccd2', x, y, z+1.0, 3, 2, studs=False)
    for dx in (0, 2.7):
        for dy in (0, 1.7): b.box('#9aa3ad', x+dx, y+dy, z, x+dx+.3, y+dy+.3, z+2.4, inset=0)
    b.brick('#d93a3a', x+.4, y+.4, z+2.8, 1, 1, .8, studs=True); b.brick('#f4f4f0', x+1.6, y+.5, z+2.8, 1.2, 1, .6, studs=True)
def clock(b, x, y, z, r=1.0):
    b.cyl('#f4f4f0', x, y, z, r, .2, 20, .2); tube(b, '#15161a', 'x', x-.05, x+.05, y, z, 0.01) if False else None
    b.box('#15161a', x-.06, y-.05, z+.1, x+.06, y+.05, z+.1+r*.8, inset=0) if False else None
def cross_sign(b, x, y, z):
    b.box('#f4f4f0', x-1, y, z-1, x+1, y+.25, z+1, inset=0); b.box('#d93a3a', x-.2, y-.05, z-.8, x+.2, y+.3, z+.8, inset=0); b.box('#d93a3a', x-.8, y-.05, z-.2, x+.8, y+.3, z+.2, inset=0)
