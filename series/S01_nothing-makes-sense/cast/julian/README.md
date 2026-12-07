# JULIAN — Polisi Rumah Sakit

> Ingat ini: **Julian = polisi yang menunggu di kamar rumah sakit, tersenyum dingin, menyimpan rekaman Clara. Dulu tangan kanan Damian.**

## Siapa dia
- "Polisi Rumah Sakit": polisi yang menjaga Damian di rumah sakit (E1) dan menghilang tanpa jejak (E2).
- Dulu **tangan kanan** Damian ("hanya polisi kecil yang cuma jadi tangan kanan dan pijakan saja", kata Damian di E13).
- Berkhianat bersama Clara, Victor, Marcus.
- **Menyimpan rekaman suara Clara** di ponselnya sebagai pegangan, dan memutarnya di E13.
- Di E11 ia menertawakan Damian: "Itu terlalu mudah. Orang yang tidak ingat dosanya tidak akan merasa dihukum. Aku mau kamu mati saat sudah sadar seratus persen."

## Peran
Antagonis yang paling dingin dan licik. Ia sengaja membiarkan Damian kabur agar Damian "datang sendiri". Muncul sebagai kejutan di akhir E1 dan E9.

## Kepribadian
Tenang, dingin, **senyum tipis yang bikin merinding**, bicara pelan, sabar. Familier tapi menakutkan.

## Arahan suara (belum dipilih)
Pria dewasa, **pelan, datar, dingin**, nada ramah-palsu. Cenderung ringan/tenang (bukan berat seperti Victor). Dibedakan jelas dari Marcus.

## Tampilan (KONSEP DISETUJUI — siap dibuatkan Design Sheet)
- **Usia & Siluet:** Pria **agak muda (~25–30 tahun)**, **tinggi dan ramping/tipis** (kontras jelas dengan Victor yang besar dan Marcus yang berisi).
- **Ciri Khas:** Wajah tirus/tajam, rambut pendek rapi, tatapan dingin tenang, dan **senyum miring tipis yang bikin merinding**.
- **Pakaian:** Seragam polisi patroli/jaga warna biru standar (lebih sederhana dari seragam Kepala Polisi Marcus), plus **sepatu pantofel kulit hitam mengkilap** (wajib detail untuk *close-up* akhir E10).
- **Ekspresi yang dibutuhkan:** `COLD SMIRK` (senyum miring dingin "Halo, masih ingat aku?"), `BLANK / CALM` (datar tanpa emosi), `MOCKING` (saat memutar rekaman Clara di E13).

## Hubungan
Damian (dulu bosnya), Clara, Victor, Marcus.

## Muncul di episode
| Ep | Catatan |
|---|---|
| E01 | Masuk kamar RS, berhenti di ujung ranjang, senyum tipis: "Halo, masih ingat aku?" |
| E02 | Menghilang tanpa jejak dari kamar |
| E09 | Masuk bersama Marcus sebagai tamu penting |
| E10 | Ikut pindah ruangan; sepatu kulitnya di akhir (putusan owner) |
| E11 | Mencengkeram dagu Damian, "Pembunuh? Lucu sekali melihatmu" |
| E12 | Terdiam saat Damian ingat namanya |
| E13 | Memutar rekaman Clara |
| E14 | Memutar ulang rekaman; tertawa puas |

## DESAIN LEGO (draf 2, 2026-12-06, mengikuti acuan minifigure asli)
Gaya LEGO. Tinggi ramping, rambut cokelat tua rapi, seragam patroli biru, sepatu hitam mengkilap, bekas luka tipis di pipi, senyum miring dingin.

| Versi | Judul | Design sheet | Model Blender |
|---|---|---|---|
| polisi | JULIAN — POLISI (RUMAH SAKIT) | `julian_polisi_sheet.jpg` | `lego/julian_polisi.blend` |

- Bentuk minifigure: kepala silinder + stud, leher pendek, torso trapesium dengan cetakan (kancing, kantong, ritsleting, dasi), lengan silinder dengan bahu bulat, tangan capit C yang bisa memegang benda, rambut potongan bervolume, wajah cetak (mata bulat dengan kilau, alis, mulut D bergigi dan berlidah).
- Render per sudut (latar transparan): `lego/renders/` (depan, samping, belakang, wajah: netral, marah, menangis, senyum, panik, kedip).
- Model .blend = model 3D asli (bukan gambar): bisa diputar, diposisikan, dianimasikan. Rig sederhana 9 tulang: hips, torso, head, arm.L/R, hand.L/R, leg.L/R. Kaki menekuk di pinggul, lengan di bahu, tangan di pergelangan.
- Ganti ekspresi: pilih objek `<Nama>_rig` > Properties > Object > Custom Properties > `expression` (0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik, 5 kedip).
- Batasan: tidak ada siku/lutut (seperti LEGO asli), pose awal statis, belum diuji dalam adegan atau animasi panjang.
- Alat pembuat: `../_tools_lego/lego_char.py`.

## TODO
- [x] (draf LEGO jadi, lihat bagian DESAIN LEGO) Buat Design Sheet (`julian_design_sheet.jpg`: depan, samping, belakang, 3 ekspresi) — tunggu kuota *image-generator* reset
- [ ] Konfirmasi design sheet Julian sebelum dimodelkan 3D
- [ ] Model 3D di Blender (tinggi-tipis, muda, seragam polisi, sepatu kulit detail)
- [ ] Pilih suara (pria pelan, datar, dingin)


**Revisi leher (2026-12-06):** leher pendek berbentuk silinder terlihat di antara dagu dan torso, kerah V terbuka. Semua render/.blend/sheet sudah diperbarui.
