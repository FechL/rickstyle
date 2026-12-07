# VICTOR — "Gembong" mafia

> Ingat ini: **Victor = si "Gembong" mafia, pengkhianat yang memegang wilayah kecil berkat Damian.**

## Siapa dia
- Bos mafia di salah satu wilayah kota (markas: rumah besar dengan loteng dan gudang di sebelahnya).
- Wilayahnya **kecil**, terselip di antara wilayah besar milik Damian. Damian sendiri yang mengizinkannya duduk sebagai "Gembong" ("Kau bisa duduk sebagai Gembong hari ini karena aku menghendaki kamu menduduki wilayah kecil...").
- Bisnisnya: peredaran narkotika, perdagangan wanita, penyelundupan senjata.
- **Berkhianat** bersama Clara, Marcus, Julian. Suaranya ada di rekaman E13 ("Kamu yakin sanggup?").
- Di E11 ia yang menampar Damian dan berkata "Kasihan... pelupa kamu, Damian."

## Peran
Antagonis utama di mata Damian (target pertama balas dendam di F3). Wajah kekuasaan mafia yang kini menertawakan bos lamanya.

## Kepribadian
Kasar, sombong, suka menghina, tertawa mengejek. Berani karena punya polisi di sisinya.

## Arahan suara (belum dipilih)
Pria dewasa, **berat dan kasar**, agak parau, tawa mengejek. Harus jelas beda dari Damian dan Marcus.

## Tampilan (KONSEP DISETUJUI — siap dibuatkan Design Sheet)
- **Usia & Siluet:** Pria mafia **agak tua (~45–55 tahun)**, bertubuh **besar, lebar, dan kasar** (kontras dengan Damian yang tinggi-ramping dan Julian yang tipis).
- **Ciri Khas:** **Berjenggot / berewok tebal** (sedikit beruban), wajah keras, sering menyeringai sombong; **tato** terlihat di leher/lengan, memakai **kalung rantai emas** tebal dan cincin/jam mencolok.
- **Pakaian:** Kemeja kerah agak terbuka dengan jas atau jaket kulit mewah warna gelap/merah marun (lipatan kain tegas, kesan "gembong" pamer kekuasaan).
- **Ekspresi yang dibutuhkan:** `SMUG / MOCKING` (menyeringai mengejek), `ANGRY / ROUGH` (kasar), `PANIC` (saat diserang di E10/E12).

## Hubungan
- **Damian:** mantan atasan yang ia khianati.
- **Marcus, Julian:** sekutu. Berjabat tangan akrab di E9.
- **Clara:** rekan komplotan.
- **Anak buah:** memerintah mereka.

## Muncul di episode
| Ep | Catatan |
|---|---|
| E08 | Dibahas dari loteng; membicarakan bisnis gelap bersama petinggi |
| E09 | Menerima tamu (Marcus, Julian), berjabat tangan, transaksi kotor |
| E10 | Panik, pindah ruangan bersama Marcus dan Julian |
| E11 | Menampar Damian, "Kasihan... pelupa kamu" |
| E12 | Tertawa; tersenyum lenyap saat Damian mengingat |
| E13 | Dituduh Damian; tertawa mengejek; suaranya dalam rekaman |
| E14 | Tertawa puas bersama yang lain |

## DESAIN LEGO (draf 2, 2026-12-06, mengikuti acuan minifigure asli)
Gaya LEGO. Besar, jenggot tebal beruban, rambut pendek abu, jaket kulit marun, kalung dan gelang emas, tato leher dan lengan.

| Versi | Judul | Design sheet | Model Blender |
|---|---|---|---|
| gembong | VICTOR — "GEMBONG" MAFIA | `victor_gembong_sheet.jpg` | `lego/victor_gembong.blend` |

- Bentuk minifigure: kepala silinder + stud, leher pendek, torso trapesium dengan cetakan (kancing, kantong, ritsleting, dasi), lengan silinder dengan bahu bulat, tangan capit C yang bisa memegang benda, rambut potongan bervolume, wajah cetak (mata bulat dengan kilau, alis, mulut D bergigi dan berlidah).
- Render per sudut (latar transparan): `lego/renders/` (depan, samping, belakang, wajah: netral, marah, menangis, senyum, panik, kedip).
- Model .blend = model 3D asli (bukan gambar): bisa diputar, diposisikan, dianimasikan. Rig sederhana 9 tulang: hips, torso, head, arm.L/R, hand.L/R, leg.L/R. Kaki menekuk di pinggul, lengan di bahu, tangan di pergelangan.
- Ganti ekspresi: pilih objek `<Nama>_rig` > Properties > Object > Custom Properties > `expression` (0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik, 5 kedip).
- Batasan: tidak ada siku/lutut (seperti LEGO asli), pose awal statis, belum diuji dalam adegan atau animasi panjang.
- Alat pembuat: `../_tools_lego/lego_char.py`.

## TODO
- [x] (draf LEGO jadi, lihat bagian DESAIN LEGO) Buat Design Sheet (`victor_design_sheet.jpg`: depan, samping, belakang, 3 ekspresi) — tunggu kuota *image-generator* reset
- [ ] Konfirmasi design sheet Victor sebelum dimodelkan 3D
- [ ] Model 3D di Blender (proporsi besar, berjenggot, tato, kalung emas)
- [ ] Pilih suara (pria berat, kasar)
- Putusan owner: pistol di E14 dipegang Marcus, bukan Victor.


**Revisi leher (2026-12-06):** leher pendek berbentuk silinder terlihat di antara dagu dan torso, kerah V terbuka. Semua render/.blend/sheet sudah diperbarui.
