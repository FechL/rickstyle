import sys; sys.path.insert(0, '/tmp/lego/sets')
from brick import *
OUT = sys.argv[sys.argv.index('--')+1]; QUICK = '--quick' in sys.argv
S = reset((540, 960) if QUICK else (1080, 1920), 24 if QUICK else 64, '#8fa4c0', 1.3)
b = B(11); FZ = PH
XL, XR, YF, YB = -30, 30, -26, 16
# jalan & trotoar
b.box('#5b6068', XL, YF, 0, XR, YB, PH); b.studs('#5b6068', XL, YF, XR, YB, PH)
b.plate('#8a8f98', XL, 8, PH, XR-XL, 6, studs=True)                       # trotoar depan bangunan
b.plate('#8a8f98', XL, YF, PH, XR-XL, 2, studs=True)
for x in range(XL+1, XR-3, 6): b.plate('#e9e6d9', x, 2.5, PH, 3, 1, studs=False)     # marka jalan putus
b.plate('#e9c14a', XL, 5, PH, XR-XL, 0.4, studs=False) if False else None
# fasad gudang (tengah)
W0, W1, WY = -11, 11, 14
b.wall('#4a525e', 'x', W0, W1, WY, FZ, 13, thick=1, alt='#414955', holes=[(-2.5, 2.5, FZ, FZ+7*BH)])
b.box('#7a0f1e', -2.5, WY+.05, FZ, 2.5, WY+.5, FZ+7*BH, emit=1.1, inset=0)        # pintu gelap bersinar merah
b.brick('#2b2f36', -3, WY-.2, FZ+7*BH, 6, 1.4, PH*2, studs=False)
b.brick('#2b2f36', -3.4, WY-.5, FZ, .4, 1.4, 7*BH, studs=False); b.brick('#2b2f36', 3, WY-.5, FZ, .4, 1.4, 7*BH, studs=False)
b.plate('#2b2f36', W0-.5, WY-1, FZ+13*BH, W1-W0+1, 2.5, studs=True)               # atap
b.plate('#d6b53a', -2.5, WY-1, PH+.0, 5, 1.4, studs=False) if False else None
# jendela kecil tinggi di fasad
for x in (-8, -5.5, 5.5, 8):
    pass
# gedung kiri & kanan lebih tinggi
def tower(x0, x1, y0, depth, courses, col, alt):
    holes = []; gl = []
    for cx in range(int(x0)+2, int(x1)-2, 4):
        for cz in range(2, courses-1, 3): holes.append((cx, cx+2, FZ+cz*BH, FZ+(cz+1.7)*BH))
    b.wall(col, 'x', x0, x1, y0, FZ, courses, holes=holes, alt=alt)
    for (h0, h1, z0, z1) in holes:
        lit = b.rnd.random() < .3; b.box('#ffd98a' if lit else '#a9d0e8', h0, y0+.25, z0, h1, y0+.75, z1, emit=1.3 if lit else .35, rough=.02, inset=0); b.box('#d8dde3', h0-.1, y0+.1, z0-.12, h1+.1, y0+.9, z0+.1, inset=0)
    b.plate('#2b2f36', x0-.4, y0-.3, FZ+courses*BH, x1-x0+.8, 2, studs=True)
tower(-30, -11, 14, 1, 26, '#7a5a4a', '#6c4f40')
tower(11, 30, 14, 1, 22, '#556a7a', '#4a5d6c')
# tiang listrik + kabel
for px in (-8.5, 9):
    for k in range(10): b.brick('#4a3d33', px, 7, FZ+k*BH, 1, 1, BH, studs=(k == 9))
    b.brick('#4a3d33', px-1.5, 6.8, FZ+10*BH, 4, 1.4, PH, studs=True)
b.box('#15161a', -8.5, 7.4, FZ+10*BH+PH, 9.5, 7.6, FZ+10*BH+PH+.18)
b.box('#15161a', -8.5, 7.1, FZ+10*BH+PH+.18, 9.5, 7.3, FZ+10*BH+PH+.36)
# lampu jalan
for lx in (-14, 14):
    for k in range(7): b.brick('#2b2f36', lx, 9, FZ+k*BH, 1, 1, BH, studs=False)
    b.brick('#2b2f36', lx, 9, FZ+7*BH, 3 if lx < 0 else 1, 1, PH, studs=True)
    b.box('#ffe9a8', lx+(2 if lx < 0 else -.0), 9, FZ+7*BH-.3, lx+(3 if lx < 0 else 1)+0, 10, FZ+7*BH, emit=7, inset=0)
# tong sampah
for (tx, ty) in ((-6.5, 9), (8.2, 9.3), (-13.5, 11)):
    b.cyl('#4a6a55', tx, ty, FZ, .9, 2.1, 16, .2); b.cyl('#3a5445', tx, ty, FZ+2.1, 1.0, .35, 16, .2)
# mobil kecil parkir di jalan (bata) untuk skala
for (cx, col) in ((-17, '#a8342e'),):
    b.brick(col, cx, 0, FZ+.4, 6, 3, BH*1.0, studs=True); b.brick(col, cx+1.2, .2, FZ+BH+.4, 3, 2.6, BH, studs=True)
    for (wx, wy) in ((cx+1, -.2), (cx+4.2, -.2), (cx+1, 3.2), (cx+4.2, 3.2)): b.cyl('#15161a', wx, wy, FZ, .75, .6, 16, .3)
exec(open('/tmp/lego/sets/add_jalan.py').read())
b.build()
sun = light('SUN', (0, 0, 0), 5.5, '#fff1d6'); sun.data.angle = math.radians(2); sun.rotation_euler = (math.radians(55), math.radians(20), math.radians(-30))
light('AREA', (0, -18, 6), 6000, '#9db4d8', 20, (0, 8, 3))
light('POINT', (0, 12.5, 2.5), 1500, '#ff2a3a', 1.2)
# anak-anak (bola) + Damian ambruk
kids = [('anak_bola', (-6.0, 8.0, FZ+.2), .5), ('anak_perempuan', (6.2, 8.2, FZ+.2), -.6), ('anak_hoodie', (-3.4, 6.2, FZ+.2), .2),
        ('anak_foto', (3.6, 6.0, FZ+.2), -.2), ('anak_bola', (-8.2, 5.0, FZ+.2), .8), ('anak_perempuan', (8.4, 5.2, FZ+.2), -.9)]
for (n, p, rz) in kids: figure(n, p, (0, 0, rz), expr=4)
figure('damian_bos', (0.3, 11.0, FZ+.55), (-math.pi/2, 0, math.pi+.25), expr=2)
b2 = B(1); b2.cyl('#f2f2f0', -4.4, 4.0, FZ+.0, .6, 1.1, 14, .2); b2.build()      # bola
camera((0, -25, 6.5), (0, 9, 9.5), 22)
if not QUICK: save(f'{OUT}/jalan_depan_gudang.blend')
render(f'{OUT}/jalan_depan_gudang{"_q" if QUICK else ""}.png')
