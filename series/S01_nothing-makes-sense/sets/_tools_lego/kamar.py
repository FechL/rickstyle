import sys; sys.path.insert(0, '/tmp/lego/sets')
from brick import *
OUT = sys.argv[sys.argv.index('--')+1]; QUICK = '--quick' in sys.argv
S = reset((540, 960) if QUICK else (1080, 1920), 24 if QUICK else 64, '#070b12', .5)
b = B(5); FZ = PH
X0, X1, Y0, Y1 = -9, 9, -1, 15
b.box('#aeb7c0', X0-1, Y0-1, 0, X1+1, Y1+1, PH); b.studs('#aeb7c0', X0, Y0, X1, Y1, PH)
for x in range(X0, X1, 4):
    for y in range(Y0, Y1, 4):
        if (x//4+y//4) % 2 == 0: b.plate('#c3cad2', x, y, PH, 4, 4, studs=True)
wc, wa = '#8fa6b8', '#839bb0'
b.wall(wc, 'x', X0, X1, Y1, FZ, 11, thick=1, alt=wa, holes=[(-8, -4, FZ+4*BH, FZ+8*BH)])
b.box('#4a6a88', -8, Y1+.2, FZ+4*BH, -4, Y1+.7, FZ+8*BH, emit=.7, inset=0)               # jendela malam
b.wall(wc, 'y', Y0+4, Y1, X0, FZ, 11, thick=1, alt=wa)
b.wall(wc, 'y', Y0+4, Y1, X1-1, FZ, 11, thick=1, alt=wa, holes=[(8, 12.5, FZ, FZ+8*BH)])         # pintu di kanan
b.box('#0e1117', X1-.9, 8, FZ, X1-.4, 12.5, FZ+8*BH, inset=0)
b.brick('#d9dde2', X0, Y1, FZ+11*BH, X1-X0, 1, PH, studs=False)
# langit-langit sebagian + panel lampu
b.box('#f3f8ff', -4, 5, FZ+11*BH+.5, 4, 8, FZ+11*BH+.9, emit=6, inset=0); b.box('#3a3f47', -4.2, 4.8, FZ+11*BH+.9, 4.2, 8.2, FZ+11*BH+1.1, inset=0)
# ranjang rangka besi
BX0, BX1, BY0, BY1 = -4.4, 1.4, 3, 12.5
for (x, y) in ((BX0, BY0), (BX1-1, BY0), (BX0, BY1-1), (BX1-1, BY1-1)): b.brick('#7b8490', x, y, FZ, 1, 1, 2.4, studs=False)
b.plate('#6b737e', BX0, BY0, FZ+2.4, BX1-BX0, BY1-BY0, studs=False)
b.brick('#f1f2f4', BX0+.3, BY0+.3, FZ+2.4+PH, BX1-BX0-.6, BY1-BY0-.6, BH, studs=True)               # kasur
b.brick('#ffffff', -3.4, 10.0, FZ+2.4+PH+BH, 3.8, 2.2, .8, studs=False)                              # bantal
b.plate('#7b8490', BX0, BY1-1, FZ+2.4, BX1-BX0, 1, studs=False); b.brick('#7b8490', BX0, BY1-1, FZ+2.4, BX1-BX0, 1, 3.6, studs=False)   # papan kepala
b.brick('#7b8490', BX0, BY0, FZ+2.4, BX1-BX0, 1, 2.0, studs=False)                                    # papan kaki
b.box('#7b8490', BX0-.35, BY0, FZ+4.1, BX0-.05, BY1, FZ+4.5, inset=0)                                 # rel kiri
b.box('#7b8490', BX1+.05, BY0, FZ+4.1, BX1+.35, BY1, FZ+4.5, inset=0)
b.box('#b8bcc2', BX0-.35, 6.4, FZ+4.5, BX0-.05, 7.4, FZ+5.5, rough=.08, inset=0)                      # cincin borgol (dari bata kecil)
# meja samping + ponsel retak
b.brick('#e8eaee', 2.8, 7, FZ, 2, 2, BH*2, studs=True)
b.plate('#16181d', 3.2, 7.4, FZ+BH*2+PH-.1, 1, 1.4, studs=False); b.box('#7ad7ff', 3.3, 7.5, FZ+BH*2+PH+.0, 3.9, 8.6, FZ+BH*2+PH+.08, emit=2.4, inset=0)
# monitor jantung + tiang
b.brick('#5b6470', 3.2, 10.5, FZ, 1, 1, 7*BH*.7, studs=False)
b.brick('#16181d', 2.4, 10.1, FZ+5.8, 2.6, 1.6, 2.0, studs=False)
b.box('#44ff7a', 2.6, 10.0, FZ+6.0, 4.8, 10.12, FZ+7.6, emit=3.5, inset=0)
b.box('#0b3a1c', 2.9, 9.98, FZ+6.8, 4.5, 10.1, FZ+6.9, emit=0, inset=0)
# tiang infus
b.brick('#c8ccd2', -7, 9, FZ, 1, 1, 10.4, studs=False)
b.plate('#c8ccd2', -7.8, 9, FZ+10.4, 2.6, 1, studs=False)
b.box('#bfe4ff', -7.6, 9.1, FZ+8.0, -6.6, 9.9, FZ+10.2, alpha=.55, rough=.03, inset=0)
b.cyl('#c8ccd2', -7, 9.5, FZ, 1.4, .3, 16)                                                         # kaki roda
exec(open('/tmp/lego/sets/add_kamar.py').read())
b.build()
light('AREA', (0, 6.5, 14.2), 4500, '#dfeaf5', 8, (0, 7, 0))
light('AREA', (-16, 4, 9), 1800, '#8a1424', 5, (-5, 8, 3))
light('AREA', (3, 3, 12), 1800, '#cfe3ff', 6, (0, 9, 3))
light('POINT', (3.7, 9.6, 8.5), 140, '#44ff7a', .6)
figure('damian_gown', (-1.5, 4.7, FZ+2.4+PH+BH+.58), (-math.pi/2, 0, 0), expr=4)
figure('julian_polisi', (6.3, 9.6, FZ), (0, 0, -math.pi/2+.15), expr=0)
camera((2, -12, 17), (-0.5, 8, 3.6), 24)
if not QUICK: save(f'{OUT}/kamar_rumah_sakit.blend')
render(f'{OUT}/kamar_rumah_sakit{"_q" if QUICK else ""}.png')
