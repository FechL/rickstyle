# MARCUS — Kepala Kepolisian

> Ingat ini: **Marcus = Kepala Polisi yang tampil sebagai pahlawan di TV, padahal korup dan ikut mengkhianati Damian.**

## Siapa dia
- Kepala Kepolisian kota. Di TV (E3) berpidato dalam konferensi pers: "Kepolisian akan mengerahkan seluruh kekuatan kami... memerangi dan menghabisi para bandar narkoba sampai ke akar-akarnya."
- Aslinya **korup**: bersekutu dengan Victor, berjabat tangan akrab dengan "Gembong".
- **Dulu jabatannya diberikan Damian**: Damian berteriak "sudah lupa jabatan yang pernah aku kasih? ... pemberian apa, pengorbanan apa saja yang sudah aku berikan?" (E13).
- Di E12 ia maju dan berbicara lebih dulu pada Damian: "Kamu benar-benar tidak sadar, ya? Kenapa preman-preman di jalanan pucat ketakutan cuma karena melihat wajahmu? Kenapa tanganmu begitu mahir menembak dan merakit bom tanpa perlu belajar?"

## Peran
Dua wajah: wajah publik (ramah, tegas, TV) dan wajah asli (dingin, mengejek). Wajah di TV samar-samar memicu ingatan Damian (E3).

## Kepribadian
Berwibawa, terukur, otoritatif, licik. Suaranya meyakinkan di depan kamera.

## Arahan suara (belum dipilih)
Pria dewasa, **formal dan berwibawa**, tenang, artikulasi jelas (seperti juru bicara). Beda dari Victor (kasar) dan Julian (dingin pelan).

## Tampilan (KONSEP DISETUJUI — siap dibuatkan Design Sheet)
- **Usia & Siluet:** Pria **sudah tua tapi tidak terlalu tua (~50-an awal)**, bertubuh **agak gendut / berisi** (perut & bahu tebal, tapi tidak kegendutan berlebihan) — memberi kesan pejabat mapan yang korup.
- **Ciri Khas:** Rambut pendek rapi beruban tipis di pelipis (bisa berkumis rapi atau kacamata tipis opsional sebagai pembeda siluet), tatapan terukur & dua wajah (ramah berwibawa di TV vs dingin sinis di gudang).
- **Pakaian:** Seragam Kepala Kepolisian warna biru dongker tua berpangkat tinggi, lencana emas di dada, sabuk/holster pistol (penting untuk E14), topi polisi (opsional untuk konferensi pers TV E3).
- **Ekspresi yang dibutuhkan:** `PUBLIC SMILE / AUTHORITATIVE` (pidato TV), `COLD / SMUG` (mengejek Damian), `SINISTER` (menodongkan pistol di E14).

## Hubungan
Damian (dulu mengangkatnya), Victor dan Julian (sekutu), Clara (komplotan).

## Muncul di episode
| Ep | Catatan |
|---|---|
| E03 | Muncul di TV (konferensi pers, kilatan kamera wartawan); wajahnya memicu ingatan Damian |
| E09 | Masuk ruangan Gembong bersama Julian sebagai "tamu penting" |
| E10 | Dipindah ke ruangan aman bersama Gembong |
| E11 | Berdiri di samping Gembong saat Damian dibangunkan |
| E12 | Menghadapi Damian dan mengejek ("Kamu benar-benar tidak sadar, ya?") |
| E13 | Dituduh Damian |
| E14 | Tertawa puas; **memegang pistol dan menempelkannya ke kepala Damian** (putusan owner) |

## DESAIN LEGO (draf 2, 2026-12-06, mengikuti acuan minifigure asli)
Gaya LEGO. Agak gendut, rambut dan kumis beruban, seragam biru dongker, pangkat dan lencana emas, holster pistol (untuk E14). Versi: seragam, tv (dengan topi, pose pidato).

| Versi | Judul | Design sheet | Model Blender |
|---|---|---|---|
| seragam | MARCUS — KEPALA POLISI | `marcus_seragam_sheet.jpg` | `lego/marcus_seragam.blend` |
| tv | MARCUS — KONFERENSI PERS (TV) | `marcus_tv_sheet.jpg` | `lego/marcus_tv.blend` |

- Bentuk minifigure: kepala silinder + stud, leher pendek, torso trapesium dengan cetakan (kancing, kantong, ritsleting, dasi), lengan silinder dengan bahu bulat, tangan capit C yang bisa memegang benda, rambut potongan bervolume, wajah cetak (mata bulat dengan kilau, alis, mulut D bergigi dan berlidah).
- Render per sudut (latar transparan): `lego/renders/` (depan, samping, belakang, wajah: netral, marah, menangis, senyum, panik, kedip).
- Model .blend = model 3D asli (bukan gambar): bisa diputar, diposisikan, dianimasikan. Rig sederhana 9 tulang: hips, torso, head, arm.L/R, hand.L/R, leg.L/R. Kaki menekuk di pinggul, lengan di bahu, tangan di pergelangan.
- Ganti ekspresi: pilih objek `<Nama>_rig` > Properties > Object > Custom Properties > `expression` (0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik, 5 kedip).
- Batasan: tidak ada siku/lutut (seperti LEGO asli), pose awal statis, belum diuji dalam adegan atau animasi panjang.
- Alat pembuat: `../_tools_lego/lego_char.py`.

## TODO
- [x] (draf LEGO jadi, lihat bagian DESAIN LEGO) Buat Design Sheet (`marcus_design_sheet.jpg`: depan, samping, belakang, 3 ekspresi) — tunggu kuota *image-generator* reset
- [ ] Konfirmasi design sheet Marcus sebelum dimodelkan 3D
- [ ] Model 3D di Blender (agak tua, berisi/gendut wajar, seragam Kepala Polisi + versi TV E3)
- [ ] Pilih suara (pria formal, berwibawa)


**Revisi leher (2026-12-06):** leher pendek berbentuk silinder terlihat di antara dagu dan torso, kerah V terbuka. Semua render/.blend/sheet sudah diperbarui.
