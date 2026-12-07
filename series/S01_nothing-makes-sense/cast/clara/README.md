# CLARA — istri Damian

> Ingat ini: **Clara = istri Damian yang dibunuh Damian. Ia mengkhianati Damian bersama Victor, Marcus, dan Julian.**

## Siapa dia
- Istri Damian. Cantik, tersenyum manis, dicintai Damian secara obsesif.
- Ia **berkhianat**: bersekongkol dengan Victor (Gembong), Marcus (Kepala Polisi), Julian (Polisi RS) untuk menjatuhkan Damian. Ia sendiri yang jadi "umpan"/jebakannya.
- Malam terakhir: ia mengirim pesan "Kamu jemput aku jam berapa?" lalu Damian menjemputnya di klub tenis privat. Damian membawanya ke gua dan **membunuhnya**, lalu **mengawetkan dan merawat jasadnya sendiri** (menyisir rambut, bunga, gua tetap dingin).
- Jasadnya dibaringkan di **meja batu** (dirawat Damian sendiri; itu sebabnya terawat) di dalam gua, berbalut kain putih sampai dada, rambut rapi, bunga layu di sampingnya.

## Peran di cerita
Pemicu seluruh cerita: orang yang dicari Damian (di ponsel dan dendamnya). Ia tidak pernah muncul "hidup di masa kini" kecuali lewat kilas balik dan rekaman.

## Bentuk kemunculan (PENTING: tidak pernah bicara langsung di masa kini)
1. **Wajah buram / bayangan** di kepala Damian (E2).
2. **Foto** di galeri ponsel (E2 sekilas, E4 banyak foto: tertawa, berpelukan).
3. **Foto pernikahan** (E5) + foto bersama anak kecil (E5, hanya sekilas, tidak diceritakan).
4. **Jasad di meja batu** (E6, E7).
5. **Rekaman suara** (E13): dialog dengan Victor.
6. **Kilas balik** (E11 pernikahan; E14 hidup, senyum manis, masuk mobil).

## Kepribadian
Manis di depan Damian, tapi menyembunyikan rencana. Tenang, "ikuti saja rencana kita".

## Arahan suara (belum dipilih)
Perempuan dewasa, lembut, tenang. Kandidat gratis: **Gadis**. Dipakai untuk rekaman E13 dan dialog kilas balik.

## Dialog penting
- Pesan ponsel: "Kamu jemput aku jam berapa?" (E2, E14)
- Rekaman E13:
  - Clara: "Dia percaya penuh sama aku. Besok malam aku minta dijemput, dia pasti datang sendirian."
  - Victor: "Kamu yakin sanggup?"
  - Clara: (diam lama) "Aku punya alasan. Sudah, ikuti saja rencana kita."

## Muncul di episode
| Ep | Catatan |
|---|---|
| E02 | bayangan wajah buram; foto di ponsel + pesan |
| E04 | foto-foto di galeri; "My Sweetheart" |
| E05 | foto pernikahan; foto bersama anak kecil (sekilas) |
| E06 | jasad di meja batu |
| E07 | jasad (perpisahan Damian sebelum berangkat) |
| E11 | kilas balik: hujan, pernikahan, tukar cincin |
| E13 | rekaman suara |
| E14 | kilas balik: senyum, masuk mobil, dibunuh di gua |

## Kondisi/versi (gaya 3D kartun semi-realistis, lebih pendek & ramping dari Damian)
- **Kasual / Flashback & Galeri (`clara_kasual_sheet.jpg` — SUDAH JADI):** Blus *slate-blue* lembut, celana navy rapi, hak rendah, rambut panjang cokelat gelap bergelombang rapi; ekspresi: `SWEET SMILE`, `SECRETIVE`, `FEAR`.
- **Pakaian Tenis E14 (`clara_tenis_sheet.jpg` — SUDAH JADI):** Atasan polo tenis krem tanpa lengan, rok lipit navy, sweater rajut di bahu (catatan Blender: ubah sepatu jadi *sneakers* tenis putih); ekspresi: `SWEET SMILE`, `GUARDED`, `SHOCKED`.
- **Pengantin E5/E11 (`clara_pengantin_sheet.jpg` — BELUM):** Gaun pengantin putih anggun berpotongan bersih, rambut tertata rapi; ekspresi: `HAPPY SMILE`, `LOVING`, `TEARY`.
- **Jasad di Meja Batu E6–E7 (`clara_jasad_sheet.jpg` — BELUM):** Terbaring berbalut kain putih sampai dada, kulit pucat dingin, mata terpejam tenang, rambut tetap tersisir rapi.

## DESAIN LEGO (draf 2, 2026-12-06, mengikuti acuan minifigure asli)
Gaya LEGO. Rambut cokelat panjang bergelombang dengan poni, bulu mata, bibir merah. Versi: kasual (foto/kilas balik, rok marun) dan pernikahan (gaun putih, cadar, buket). Jasad di meja batu belum dibuat (urusan set gua).

| Versi | Judul | Design sheet | Model Blender |
|---|---|---|---|
| kasual | CLARA — KASUAL (FOTO / KILAS BALIK) | `clara_kasual_sheet.jpg` | `lego/clara_kasual.blend` |
| pernikahan | CLARA — GAUN PERNIKAHAN | `clara_pernikahan_sheet.jpg` | `lego/clara_pernikahan.blend` |

- Bentuk minifigure: kepala silinder + stud, leher pendek, torso trapesium dengan cetakan (kancing, kantong, ritsleting, dasi), lengan silinder dengan bahu bulat, tangan capit C yang bisa memegang benda, rambut potongan bervolume, wajah cetak (mata bulat dengan kilau, alis, mulut D bergigi dan berlidah).
- Render per sudut (latar transparan): `lego/renders/` (depan, samping, belakang, wajah: netral, marah, menangis, senyum, panik, kedip).
- Model .blend = model 3D asli (bukan gambar): bisa diputar, diposisikan, dianimasikan. Rig sederhana 9 tulang: hips, torso, head, arm.L/R, hand.L/R, leg.L/R. Kaki menekuk di pinggul, lengan di bahu, tangan di pergelangan.
- Ganti ekspresi: pilih objek `<Nama>_rig` > Properties > Object > Custom Properties > `expression` (0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik, 5 kedip).
- Batasan: tidak ada siku/lutut (seperti LEGO asli), pose awal statis, belum diuji dalam adegan atau animasi panjang.
- Alat pembuat: `../_tools_lego/lego_char.py`.

## TODO
- [x] Design sheet kasual/flashback (`clara_kasual_sheet.jpg`)
- [x] Design sheet pakaian tenis (`clara_tenis_sheet.jpg`)
- [ ] Design sheet gaun pengantin (`clara_pengantin_sheet.jpg`) — tunggu kuota *image-generator* reset
- [ ] Design sheet jasad di meja batu (`clara_jasad_sheet.jpg`) — tunggu kuota *image-generator* reset
- [ ] Model 3D di Blender mengikuti semua design sheet yang disetujui
- [ ] Pilih suara untuk rekaman (lihat `../README.md`)
- Alasan Clara berkhianat = **easter egg, sengaja tidak dijelaskan** (untuk seri berikutnya).
- Anak kecil di foto = **easter egg, sengaja tidak dijelaskan** (untuk seri berikutnya).


**Revisi leher (2026-12-06):** leher pendek berbentuk silinder terlihat di antara dagu dan torso, kerah V terbuka. Semua render/.blend/sheet sudah diperbarui.
