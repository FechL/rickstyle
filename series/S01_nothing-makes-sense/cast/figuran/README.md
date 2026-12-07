# FIGURAN — tokoh tambahan / orang biasa

> Ingat ini: **Figuran = orang biasa yang lewat sebentar; tidak punya nama dan tidak bicara panjang.**

## Daftar
| Figuran | Episode | Catatan |
|---|---|---|
| Pengendara motor di pinggir jalan | E04 | Damian merampas kunci motornya lalu kabur |
| Warga rumah / penghuni (opsional) | E03 | Naskah: rumah "sepi", pintu belakang tidak terkunci. Kemungkinan tanpa orang; hanya bila ingin menambah ketegangan |
| Wartawan + kilatan kamera di TV | E03 | Tampil di layar televisi bersama Marcus |
| Pengunjung klub tenis | E14 | Latar tempat Clara menunggu dijemput |
| Orang-orang ketakutan di kontainer | E12 | Korban perdagangan manusia di kilas balik |
| Pekerja gudang, pasukan di pelabuhan | E12 | Kilas balik kerajaan Damian |
| Orang di jalan umum | E02-E04 | Mengisi latar kota |

## Catatan
- Sesuai RULEBOOK: figuran/kerumunan (D21) boleh baru tiap episode, tidak perlu desain tetap.
- Kalau ada figuran yang muncul lagi, pindahkan jadi tokoh tetap (lihat RULEBOOK S3).

## DESAIN LEGO (draf 2, 2026-12-06, mengikuti acuan minifigure asli)
Gaya LEGO. Pengendara motor (E4), wartawan dengan kamera (E3), korban kontainer (E12), pekerja gudang/pelabuhan (E12).

| Versi | Judul | Design sheet | Model Blender |
|---|---|---|---|
| pengendara | FIGURAN — PENGENDARA MOTOR (E4) | `figuran_pengendara_sheet.jpg` | `lego/figuran_pengendara.blend` |
| wartawan | FIGURAN — WARTAWAN (E3, DI TV) | `figuran_wartawan_sheet.jpg` | `lego/figuran_wartawan.blend` |
| korban | FIGURAN — KORBAN KONTAINER (E12, KILAS BALIK) | `figuran_korban_sheet.jpg` | `lego/figuran_korban.blend` |
| pekerja | FIGURAN — PEKERJA GUDANG / PELABUHAN (E12) | `figuran_pekerja_sheet.jpg` | `lego/figuran_pekerja.blend` |

- Bentuk minifigure: kepala silinder + stud, leher pendek, torso trapesium dengan cetakan (kancing, kantong, ritsleting, dasi), lengan silinder dengan bahu bulat, tangan capit C yang bisa memegang benda, rambut potongan bervolume, wajah cetak (mata bulat dengan kilau, alis, mulut D bergigi dan berlidah).
- Render per sudut (latar transparan): `lego/renders/` (depan, samping, belakang, wajah: netral, marah, menangis, senyum, panik, kedip).
- Model .blend = model 3D asli (bukan gambar): bisa diputar, diposisikan, dianimasikan. Rig sederhana 9 tulang: hips, torso, head, arm.L/R, hand.L/R, leg.L/R. Kaki menekuk di pinggul, lengan di bahu, tangan di pergelangan.
- Ganti ekspresi: pilih objek `<Nama>_rig` > Properties > Object > Custom Properties > `expression` (0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik, 5 kedip).
- Batasan: tidak ada siku/lutut (seperti LEGO asli), pose awal statis, belum diuji dalam adegan atau animasi panjang.
- Alat pembuat: `../_tools_lego/lego_char.py`.

## TODO
- [x] (draf LEGO jadi, lihat bagian DESAIN LEGO) Buat Design Sheet / variasi figuran (gaya 3D kartun semi-realistis: pengendara motor E04, wartawan TV E03, warga/korban kontainer)
- [x] Model 3D Blender draf 1 (menunggu persetujuan owner)


**Revisi leher (2026-12-06):** leher pendek berbentuk silinder terlihat di antara dagu dan torso, kerah V terbuka. Semua render/.blend/sheet sudah diperbarui.
