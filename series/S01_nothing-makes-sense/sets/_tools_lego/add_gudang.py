from props import *
rr = random.Random(4)
zr = FZ+12*BH
# lampu gantung, pipa, kabel
for (lx, ly) in ((-4, 6.5), (4, 6.5), (0, 12.5), (-4, 0.5)): hang_lamp(b, lx, ly, FZ+14.4-.1, 3.2)
pipe_run(b, 'x', X0+1, X1-1, Y1-.6, FZ+12.8, '#6b737e', .4)
pipe_run(b, 'x', X0+1, X1-1, Y1-.6, FZ+11.6, '#8a5a2b', .28)
b.cyl('#6b737e', X1-1.6, Y1-.6, FZ, .4, 14.6, 12, .2); b.cyl('#6b737e', X0+1.6, Y1-.6, FZ, .4, 14.6, 12, .2)
cable(b, 'x', X0+1, X1-1, 6.3, FZ+14.2, 1.4); cable(b, 'x', X0+1, X1-1, 12.3, FZ+14.2, 1.2)
# tanda bahaya di atas pintu, lantai ambang
for i in range(12): b.box('#e0b81c' if i % 2 == 0 else '#16181d', -6+i, Y1-.28, FZ+9*BH+PH*2+.35, -5+i, Y1-.02, FZ+9*BH+PH*2+1.25, inset=0)
hazard(b, -3.4, Y1-4.2, 3.4, Y1-3.2, PH, 14, 'x')
# lubang peluru (plat gelap) di dinding belakang + panah
for (hx, hz) in ((-6.5, 5.5), (-5.2, 7.9), (5.7, 4.8), (6.4, 9.0), (-1.5, 11.5), (3.3, 12.2), (-7.0, 3.0), (4.9, 7.0)): b.box('#0b0c0f', hx, Y1-.1, FZ+hz, hx+.8, Y1-.0, FZ+hz+.8, inset=0)
# lampu alarm merah
sphere(b, '#ff2a3a', X0+1.4, Y1-1.0, FZ+12.9, .55, emit=18, seg=10); b.box('#15161a', X0+1.0, Y1-.6, FZ+12.2, X0+1.9, Y1-.0, FZ+12.5, inset=0)
# drum, palet, peti tambahan
for (bx, by, bc) in ((-5.0, -1.0, '#a0192a'), (-3.6, -.6, '#a0192a'), (-4.2, .9, '#2a6fb0'), (6.2, 10.0, '#a0192a'), (7.0-.6, 11.8, '#2a6fb0')): barrel(b, bx, by, PH, bc)
tube(b, '#a0192a', 'x', 3.0, 5.4, 9.0, PH+.95, .95, rough=.2, seg=18)         # drum rebah
pallet(b, -1.2, 9.0, PH, 4, 3); crate(b, -.8, 9.3, PH+.7, 2, 2, 1.5, '#a97a3c'); crate(b, 1.0, 9.4, PH+.7, 1.6, 1.8, 1.2, '#8a5a2b')
pallet(b, 2.8, 11.0, PH, 3, 3, '#a8814c')
# batu bata lepas dari lubang dinding kiri
for k, (rx, ry, rc) in enumerate(((-6.2, 8.0, '#59616d'), (-5.4, 9.1, '#4d5560'), (-6.6, 10.4, '#59616d'), (-4.6, 10.9, '#6a7380'), (-5.8, 6.8, '#4d5560'))): b.brick(rc, rx, ry, PH, 2 if k % 2 else 3, 1, studs=True)
# bercak merah kartun di lantai (bukan gore)
for (sx, sy, sr) in ((3.0, 6.0, .6), (-3.4, 4.6, .5), (1.8, 8.0, .4)): b.cyl('#6b1018', sx, sy, PH, sr, .06, 16, .1)
# tangga kecil & papan peringatan
sign(b, 6.0, 12.2, PH, '#e0b81c', 2.4, 1.6)
