# ANAK-ANAK — anak kecil di jalan dan di foto

> Ingat ini: **Anak-anak = anak-anak di jalan yang berteriak "Panggil polisi!" (E1) + anak kecil di foto Clara (E5, sekilas saja).**

## Siapa mereka
1. **Anak-anak jalanan (E1):** sekumpulan anak kecil yang sedang bermain di depan rumah; mereka mendadak terdiam melihat Damian keluar berdarah, lalu berteriak panik: **"Panggil polisi! Panggil polisi!"** Teriakan ini yang menggema di kepala Damian sebelum ia pingsan.
2. **Anak kecil di foto (E5):** saat galeri digeser, ada foto Clara bersama anak kecil. **Catatan animasi: cukup lewat saja, tidak diceritakan.** Jangan diberi penjelasan atau nama (belum diputuskan siapa dia).

## Kepribadian
Polos, bermain riang, lalu ketakutan.

## Arahan suara
Suara anak-anak (grup): kerumunan teriak "Panggil polisi!". Bisa pakai suara perempuan (Gadis) yang dinaikkan nada, atau efek crowd. Tidak perlu suara per tokoh.

## Muncul di episode
| Ep | Catatan |
|---|---|
| E01 | Kelompok anak bermain, melihat Damian, berteriak |
| E05 | Hanya sekilas di foto bersama Clara |

## DESAIN LEGO (draf 2, 2026-12-06, mengikuti acuan minifigure asli)
Gaya LEGO. Tubuh lebih pendek dari dewasa. Anak laki-laki (kaus kuning, topi), anak perempuan (kuncir dua), anak hoodie hijau, dan anak kecil di foto Clara (E5, sekilas).

| Versi | Judul | Design sheet | Model Blender |
|---|---|---|---|
| bola | ANAK-ANAK — ANAK LAKI (KAOS KUNING) | `anak_bola_sheet.jpg` | `lego/anak_bola.blend` |
| perempuan | ANAK-ANAK — ANAK PEREMPUAN (PIGTAIL) | `anak_perempuan_sheet.jpg` | `lego/anak_perempuan.blend` |
| hoodie | ANAK-ANAK — ANAK HOODIE HIJAU | `anak_hoodie_sheet.jpg` | `lego/anak_hoodie.blend` |
| foto | ANAK KECIL DI FOTO CLARA (E5, SEKILAS) | `anak_foto_sheet.jpg` | `lego/anak_foto.blend` |

- Bentuk minifigure: kepala silinder + stud, leher pendek, torso trapesium dengan cetakan (kancing, kantong, ritsleting, dasi), lengan silinder dengan bahu bulat, tangan capit C yang bisa memegang benda, rambut potongan bervolume, wajah cetak (mata bulat dengan kilau, alis, mulut D bergigi dan berlidah).
- Render per sudut (latar transparan): `lego/renders/` (depan, samping, belakang, wajah: netral, marah, menangis, senyum, panik, kedip).
- Model .blend = model 3D asli (bukan gambar): bisa diputar, diposisikan, dianimasikan. Rig sederhana 9 tulang: hips, torso, head, arm.L/R, hand.L/R, leg.L/R. Kaki menekuk di pinggul, lengan di bahu, tangan di pergelangan.
- Ganti ekspresi: pilih objek `<Nama>_rig` > Properties > Object > Custom Properties > `expression` (0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik, 5 kedip).
- Batasan: tidak ada siku/lutut (seperti LEGO asli), pose awal statis, belum diuji dalam adegan atau animasi panjang.
- Alat pembuat: `../_tools_lego/lego_char.py`.

## TODO
- [x] (draf LEGO jadi, lihat bagian DESAIN LEGO) Buat Design Sheet (gaya 3D kartun semi-realistis: 3–4 anak kecil E1 + 1 anak kecil di foto Clara E5 sebagai *easter egg*)
- [x] Model 3D Blender draf 1 (menunggu persetujuan owner)
- [ ] Tentukan: suara anak (pitch-shift atau crowd)


**Revisi leher (2026-12-06):** leher pendek berbentuk silinder terlihat di antara dagu dan torso, kerah V terbuka. Semua render/.blend/sheet sudah diperbarui.
