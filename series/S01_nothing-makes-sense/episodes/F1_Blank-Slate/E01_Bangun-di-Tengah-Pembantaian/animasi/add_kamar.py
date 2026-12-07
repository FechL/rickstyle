from props import *
rr = random.Random(6)
# tirai & bingkai jendela
window(b, -8, -4, 14.75, FZ+4*BH, FZ+8*BH, '#e8ecf0', '#4a6a88', .9)
b.box('#d9a8c0', -8.5, 14.3, FZ+3.8*BH, -7.9, 14.85, FZ+8.6*BH, inset=0); b.box('#d9a8c0', -4.1, 14.3, FZ+3.8*BH, -3.5, 14.85, FZ+8.6*BH, inset=0)
b.box('#b8bcc2', -8.7, 14.2, FZ+8.6*BH, -3.3, 14.9, FZ+8.6*BH+.2, inset=0)
sphere(b, '#fff3b0', -6, 15.3, FZ+7*BH, .9, emit=10, seg=12)       # bulan di luar jendela
# plakat palang merah, poster, jam
cross_sign(b, -1.5, 14.75, FZ+8.2)
b.box('#e8d9a8', 5.5, 14.8, FZ+5.5, 7.8, 15.0, FZ+8.5, inset=0); b.box('#6aa0c8', 5.8, 14.7, FZ+6.0, 7.5, 14.9, FZ+8.2, inset=0)
b.box('#e8d9a8', -7.95, 8.2, FZ+6, -7.7, 11.2, FZ+8.8, inset=0); b.box('#b8d8a0', -7.9, 8.5, FZ+6.4, -7.65, 10.9, FZ+8.4, inset=0)
b.cyl('#f4f4f0', 2.6, 14.7, FZ+9.6, 1.1, .25, 22, .2); b.box('#15161a', 2.55, 14.5, FZ+9.6, 2.65, 14.6, FZ+10.5, inset=0); b.box('#15161a', 2.6, 14.5, FZ+9.58, 3.4, 14.6, FZ+9.68, inset=0)
# pegangan dinding
b.box('#c8ccd2', -8.0, 3.2, FZ+3.4, -7.7, 14.8, FZ+3.7, inset=0)
for yy in (4, 8, 12): b.box('#9aa3ad', -8.0, yy, FZ+3.0, -7.7, yy+.4, FZ+3.7, inset=0)
b.box('#c8ccd2', 7.7, 3.2, FZ+3.4, 8.0, 8.0, FZ+3.7, inset=0); b.box('#c8ccd2', 7.7, 12.5, FZ+3.4, 8.0, 14.8, FZ+3.7, inset=0)
b.box('#f4f4f0', 7.6, 13.0, FZ+4.4, 8.0, 14.0, FZ+6.0, inset=0); b.box('#2a8a5a', 7.55, 13.3, FZ+5.4, 7.62, 13.7, FZ+5.8, inset=0, emit=1)   # dispenser pembersih tangan
# perabot
chair(b, 3.2, 3.0); chair(b, -7.0, 1.0, PH, '#8a9db0')
trolley(b, 4.4, -0.6); wheelchair(b, -7.0, 5.2)
# vas bunga di meja
b.cyl('#4a8ad0', 4.45, 7.2, FZ+BH*2, .3, .7, 12, .1); flowers(b, 4.45, 7.2, FZ+BH*2+.7, 4, rr, .25)
# selang infus & kabel monitor
b.box('#bfe4ff', -6.6, 9.1, FZ+5.2, -6.45, 9.3, FZ+8.0, inset=0, alpha=.7); b.box('#bfe4ff', -6.6, 9.1, FZ+5.2, -3.8, 9.3, FZ+5.35, inset=0, alpha=.7)
cable(b, 'x', 0.9, 3.2, 10.3, FZ+4.9, .9, '#2b8a3a', 10)
# lampu darurat merah kecil di atas pintu & strip lantai kuning
sphere(b, '#ff2a3a', 7.7, 10.2, FZ+9.4, .35, emit=12, seg=8)
for i in range(6): b.plate('#e0b81c', 0.5+i*1.2, 1.5, PH, .8, .8, studs=False)
# sinkron: tempat sampah medis
b.cyl('#d93a3a', 7.3, -0.4, PH, .6, 1.5, 12, .3); b.cyl('#f4f4f0', 7.3, -0.4, PH+1.5, .65, .15, 12)

# ponsel retak: retakan + bercak darah kering (kartun)
for (x0, y0, x1, y1) in ((3.3, 7.6, 4.3, 7.72), (3.7, 7.5, 3.82, 8.7), (3.4, 8.3, 4.2, 8.42), (3.95, 7.9, 4.05, 8.6)): b.box('#0e1117', x0, y0, 3.25, x1, y1, 3.28, inset=0)
for (x, y, r) in ((3.75, 8.0, .16), (4.1, 8.45, .1), (3.45, 8.55, .08)): b.cyl('#5a0f16', x, y, 3.25, r, .04, 10, .4)

# selimut di atas kaki Damian
b.brick('#9fc5e8', -3.9, 3.3, FZ+5.15, 4.8, 4.3, .5, studs=True)
b.box('#9fc5e8', -3.95, 3.3, FZ+4.0, -3.85, 7.6, FZ+5.6, inset=0); b.box('#9fc5e8', .85, 3.3, FZ+4.0, .95, 7.6, FZ+5.6, inset=0); b.box('#9fc5e8', -3.95, 3.25, FZ+4.0, .95, 3.35, FZ+5.6, inset=0)
