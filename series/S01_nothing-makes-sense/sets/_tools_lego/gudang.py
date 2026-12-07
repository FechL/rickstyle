import sys; sys.path.insert(0, '/tmp/lego/sets')
from brick import *
OUT = sys.argv[sys.argv.index('--')+1]; QUICK = '--quick' in sys.argv
S = reset((540, 960) if QUICK else (1080, 1920), 24 if QUICK else 64, '#0c1220', .9)
b = B(7)
X0, X1, Y0, Y1 = -8, 8, -2, 14
FZ = PH
# lantai: baseplate abu gelap + sedikit ubin lebih terang
b.box('#3b4048', X0-1, Y0-1, 0, X1+1, Y1+1, PH, inset=0)
b.studs('#3b4048', X0, Y0, X1, Y1, PH)
for (x, y, w, d, c) in ((-5, 2, 5, 3, '#454b54'), (2, 7, 4, 4, '#454b54'), (-3, 11, 6, 2, '#454b54')): b.plate(c, x, y, PH, w, d, studs=True)
# titik merah (tempat Damian bangun)
b.cyl('#a0192a', 0, 2.5, PH, 2.4, .2, 28, .1); b.cyl('#3b4048', 0, 2.5, PH, 1.9, .21, 28, .1)
# dinding belakang dengan pintu terang
door = (-3, 3, FZ, FZ+9*BH)
b.wall('#59616d', 'x', X0, X1, Y1, FZ, 12, thick=1, holes=[door], alt='#4d5560', top_studs=True)
b.box('#d9ecff', -3, Y1+.2, FZ, 3, Y1+.5, FZ+9*BH, emit=14, inset=0)       # cahaya jalan di luar pintu
b.brick('#2b2f36', -3.4, Y1-.2, FZ+9*BH, 6.8, 1.4, PH*2, studs=False)          # ambang atas pintu
# dinding samping (kiri & kanan), kiri: bolong kena rusak
b.wall('#59616d', 'y', Y0+5, Y1, X0, FZ, 12, thick=1, alt='#4d5560', holes=[(8, 12, FZ+6*BH, FZ+12*BH)])
b.wall('#59616d', 'y', Y0+5, Y1, X1-1, FZ, 12, thick=1, alt='#4d5560')
# balok atap besi (rangka) memanjang di atas
for y in (0, 6, 12, 18): b.brick('#2b2f36', X0, y, FZ+12*BH, X1-X0, 1, PH*2, studs=False)
# rak besi kiri & kanan
def rack(xs, ys):
    for y in ys:
        for dy in (0, 5):
            for dx in (0, 2):
                b.brick('#5d6672', xs+dx, y+dy, FZ, 1, 1, 9.6, studs=True)
        for k, zz in enumerate((2.4, 5.2, 8.0)):
            b.plate('#6f7885', xs, y, FZ+zz, 3, 6, studs=True)
            for j in range(3):
                col = ('#a97a3c', '#8a5a2b', '#506b4a', '#b08d4e')[(j+k+int(y)) % 4]
                if (j+k) % 3 != 2: b.brick(col, xs+.5, y+.4+j*1.9, FZ+zz+PH, 2, 1.7, studs=True)
rack(X0+1.2, (3,))
rack(X0+1.2, (9,))
rack(X1-4.2, (3,))
rack(X1-4.2, (9,))
# peti terguling & berserakan
for (x, y, z, w, d, h, c) in ((4.2, 0, FZ, 2, 2, 1.2, '#a97a3c'), (5.8, 1.4, FZ, 2, 2, 1.2, '#8a5a2b'), (4.9, .8, FZ+BH, 2, 2, 1.2, '#a97a3c'), (-6.5, -1.5, FZ, 2, 1.6, 1.2, '#506b4a'), (-2.2, 10.2, FZ, 2, 2, 1.2, '#8a5a2b')):
    b.brick(c, x, y, z, w, d, h)
# senjata & bungkus putih berserakan (bata kecil)
for (x, y, l, c) in ((-3, 5.5, 4, '#15161a'), (2.8, 6.8, 3, '#2a2d33'), (-1.5, 1.2, 2, '#15161a'), (4, 4.2, 2, '#c8c8cc')): b.plate(c, x, y, FZ, l, 1, studs=True)
for (x, y) in ((-5, 6), (-4, 8), (3.5, 2), (5, 5), (-2.4, 8.6), (1, 11)): b.brick('#f4f4f2', x, y, FZ, 2, 1, PH*2, studs=True)
# pisau kecil abu-terang
for (x, y) in ((-2.4, 3.2), (3, 8)): b.plate('#cfd3da', x, y, FZ, 3, 1, studs=False, rough=.05)
exec(open('/tmp/lego/sets/add_gudang.py').read())
b.build()
# lampu-lampu
light('SPOT', (0, 4, 30), 26000, '#cfe3ff', 5, (0, 3, 0), 38)            # sorot dari atap bolong
light('AREA', (-14, 6, 10), 4000, '#a01028', 6, (-6, 8, 4))               # aksen merah kiri
light('AREA', (0, Y1-1, 6), 2200, '#cfe3ff', 8, (0, 5, 3))                # pantulan cahaya pintu
light('AREA', (0, -20, 14), 3500, '#7a8fb4', 14, (0, 6, 4))               # isian dingin dari depan
# minifigure: Damian bos berdiri di titik merah, 6 tubuh tergeletak
D = figure('damian_bos', (0, 2.5, PH+.2), (0, 0, 0), expr=4)
import math
bodies = [('anakbuah_preman', (-3.5, 6, 0.9), .4), ('anakbuah_penjaga', (3.5, 7.5, 0.9), -.8), ('anakbuah_tangguh', (-1, 10, 0.9), 1.5),
          ('anakbuah_preman', (5.5, 4, 0.9), 2.2), ('anakbuah_penjaga', (-5, 3, 0.9), -1.3), ('anakbuah_tangguh', (2, 11, 0.9), 3.0)]
for (n, p, rz) in bodies:
    figure(n, (p[0], p[1], PH+.55), (-math.pi/2, 0, rz), expr=2)
camera((0, -20, 13.5), (0, 5.5, 5.4), 30)
if not QUICK: save(f'{OUT}/gudang_persenjataan.blend')
render(f'{OUT}/gudang_persenjataan{"_q" if QUICK else ""}.png')
