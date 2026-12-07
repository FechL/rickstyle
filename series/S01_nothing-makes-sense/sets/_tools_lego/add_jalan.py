from props import *
rr = random.Random(9)
# awan LEGO di langit
for (cx, cy, cz, cs) in ((-26, 40, 34, 1.5), (4, 46, 40, 1.8), (22, 38, 30, 1.3), (-8, 36, 46, 1.2)): cloud(b, cx, cy, cz, cs)
# pohon, semak, bunga, bangku
for tx in (-17.5, 17, -22): tree(b, tx, 10.6, PH+.0, 5 if tx != -22 else 6.5)
for bx in (-9.5, 9.8): bush(b, bx, 12.2); flowers(b, bx+(2 if bx < 0 else -2), 12.0, PH, 5, rr)
bench(b, -13.5, 9.3, PH, 4); bench(b, 13.2, 9.3, PH, 4)
hydrant(b, 11.6, 9.0); cone(b, -4.4, 10.4); cone(b, 4.6, 10.2); cone(b, 1.5, 12.6)
sign(b, -11.3, 9.6, PH, '#2a6fb0', 3, 2)
# pintu & toko di lantai dasar gedung kiri/kanan
b.box('#2a4a6a', -22, 13.85, FZ, -19, 14.05, FZ+6.4, inset=0); window(b, -21.5, -19.5, 13.7, FZ+2.4, FZ+5.4, '#d8dde3', '#ffd98a', 1.4, False)
awning(b, -24, -17, 13.8, FZ+6.8, 2.2)
b.box('#f4d13a', -23.5, 13.8, FZ+7.4, -17.5, 14.0, FZ+8.8, inset=0)
b.box('#3a2a1a', 14, 13.85, FZ, 17, 14.05, FZ+6.4, inset=0); awning(b, 13, 20, 13.8, FZ+6.8, 2.2, ('#2a8a5a', '#f4f4f0'))
window(b, 18, 21, 13.7, FZ+1.6, FZ+5.4, '#d8dde3', '#ffd98a', 1.2, True)
# atap fasad: AC, tangki air, cerobong
zr = FZ+13*BH+PH
b.brick('#b8bcc2', -7, 13.3, zr, 3, 1.6, 1.2); b.brick('#b8bcc2', -3.5, 13.3, zr, 2, 1.6, 1.0)
for k in range(3): b.cyl('#6b737e', -6+k, 14.1, zr+1.2, .3, .18, 8)
b.cyl('#8a5a2b', 6.5, 14.4, zr, 1.4, 2.6, 18, .3); b.cyl('#6b737e', 6.5, 14.4, zr+2.6, 1.5, .25, 18, .3, r2=.1)
for lx in (5.4, 7.6): b.box('#6b737e', lx-.15, 14.2, zr-.0, lx+.15, 14.6, zr+.5, inset=0)
b.brick('#7a5a4a', 2, 13.2, zr, 1.6, 1.6, 3.0, studs=True)
# cahaya lantai & kabel melorot di antara tiang
cable(b, 'x', -8.5, 9.5, 7.8, FZ+10*BH+PH+.4, 1.2, n=14); cable(b, 'x', -8.5, 9.5, 6.6, FZ+10*BH+PH+.4, 1.6, n=14)
# mobil tambahan
car(b, 14, -2.5, FZ, '#2a6fb0', 7, 3.6); car(b, -26, 3.5, FZ, '#e8c43a', 7, 3.6)
# garis zebra di jalan
for i in range(14): b.plate('#e9e6d9', -10.5+i*1.5, -4, PH, 1, 5, studs=False)
for cx in (-5, 5): cone(b, cx, -9)

# papan iklan & poster di dinding fasad
b.box('#e8d9a8', -9.5, 13.88, FZ+5, -6.5, 14.0, FZ+9, inset=0); b.box('#a0192a', -9.0, 13.85, FZ+5.4, -7.0, 14.05, FZ+8.6, inset=0)
b.box('#e8d9a8', 6.5, 13.88, FZ+5, 9.5, 14.0, FZ+9, inset=0); b.box('#2a6fb0', 7.0, 13.85, FZ+5.4, 9.0, 14.05, FZ+8.6, inset=0)
# kardus & kantong sampah di samping tong
b.brick('#c8a46a', -8.5, 8.6, PH, 1.6, 1.4, 1.0); sphere(b, '#15161a', -7.4, 8.9, PH+.7, .7, seg=8)
