# NOTHING MAKES SENSE — Seri 1 (S01)

Panduan lengkap folder seri ini: isinya apa, sudah sampai mana, dan cara melanjutkan sendiri.
Terakhir diperbarui: 7 Desember 2026.

> **Status singkat:** semua tokoh sudah jadi dalam gaya LEGO (22 versi). Lokasi untuk Episode 1 sudah jadi (3 lokasi). Episode 1 sudah punya suara, musik efek, caption, dan video uji kecil (proxy). Revisi Episode 1 (15 gambar diam) sudah jadi tapi **belum dipasang ke folder ini** dan **render penuh belum dijalankan**, ditahan atas permintaan pemilik.

---

## 1. Gambaran seri

**Premis:** Seorang pria (Damian) terbangun di tengah mayat-mayat tanpa ingatan. Ia lari, mencari tahu siapa perempuan di ponselnya, menemukan jasadnya, lalu bersumpah membalas dendam. Ujungnya: pembunuh yang ia buru ternyata dirinya sendiri. Damian dulu bos mafia terbesar dan membunuh istrinya, Clara, karena dikhianati.

- Bahasa: Indonesia. Format video tegak 9:16 (1080x1920).
- 14 episode dalam 4 fase. Tiap episode berakhir cliffhanger, layar memotong gelap.
- Suara: ada **narator tetap** plus suara tiap tokoh.
- Gaya visual: **semua LEGO** (tokoh minifigure dan lokasi dari brick).
- "Kitab seri" yang wajib dibaca sebelum menulis episode: [`SERI.md`](SERI.md).

| Fase | Episode |
|---|---|
| F1 Blank Slate | E01 Bangun di Tengah Pembantaian, E02 Pelarian & Pesan Terakhir, E03 Wajah di Layar Kaca |
| F2 Chasing Ghosts | E04 My Sweetheart & Pelarian Motor, E05 Mulut Gua, E06 Meja Batu |
| F3 Blind Vengeance | E07 Persiapan Perang, E08 Bayangan di Loteng, E09 Tamu di Tengah Hujan, E10 Pertarungan di Gudang |
| F4 The Monster in the Mirror | E11 Siapa Damian?, E12 Penguasa yang Terlupa, E13 Bukti yang Membungkam, E14 Kebenaran yang Menghancurkan |

---

## 2. Keputusan penting (jangan diubah tanpa sengaja)

1. **Gaya semua LEGO.** Tokoh = minifigure LEGO (wajah cetak, tangan capit C, rambut bervolume, leher silinder pendek yang terlihat, kerah V terbuka). Lokasi = dibangun dari brick. Konsep lama (kotak/silinder dan gaya kartun semi-realistis) **tidak dipakai lagi**. Catatan: beberapa README lama di `cast/` (mis. `CAST.md`, `damian/README.md`) masih menyebut gaya "3D kartun semi-realistis"; itu catatan lama, yang berlaku sekarang LEGO.
2. **Tokoh dan lokasi SAMA di seluruh 14 episode.** Ini menimpa aturan "tokoh baru tiap video" di `RULEBOOK.md` (lihat bagian S di RULEBOOK dan `docs/14_SERIES_MODE.md`).
3. Gudang persenjataan di E01 = gudang yang sama di E14, **bukan** markas Victor. Victor, Marcus, Julian tidak ada di sana.
4. Pistol di E14 dipegang **Marcus**. Sepatu polisi di akhir E10 = **Julian**.
5. Easter egg untuk seri berikutnya, sengaja tidak dijelaskan: alasan Clara berkhianat, dan anak kecil di foto Clara.
6. Semua model dibuat sendiri dari bentuk dasar, tanpa aset pihak ketiga (dicatat di `THIRD_PARTY_NOTICES.md` di akar repo).
7. Kualitas lebih penting daripada kecepatan.

Plot hole yang **masih terbuka** (belum diputuskan) ada di `SERI.md` bagian akhir.

---

## 3. Struktur folder

```
series/S01_nothing-makes-sense/
  README.md                 <- file ini
  SERI.md                   kitab seri: premis, aturan dunia, daftar episode
  naskah_asli.pdf           naskah asli dari pemilik
  naskah_revisi.md / .pdf   naskah revisi (perbaikan plot)
  cast/                     tokoh tetap
    README.md, CAST.md      ringkasan tokoh (CAST.md bagian status desain sudah lama)
    cast.js                 kode tokoh untuk engine web lama (belum diisi)
    _tools_lego/            alat pembuat tokoh LEGO (lego_char.py, sheet2.py)
    <tokoh>/                README + *_sheet.jpg + lego/*.blend + lego/renders/*.png
  sets/                     lokasi tetap
    SETS.md, sets.py        tabel lokasi (masih kosong, belum diisi)
    _tools_lego/            pustaka brick + skrip lokasi (brick.py, props.py, gudang/jalan/kamar.py)
    _tools/                 alat gambar konsep lama (bukan produksi)
    _arsip_konsep_lama/     konsep lokasi lama (bukan LEGO), disimpan saja
    <lokasi>/               README + render_lego_01.png + *_lego.blend
  episodes/
    F1_Blank-Slate/ ... F4_The-Monster-in-the-Mirror/
      README.md             ringkasan fase
      E##_<judul>/README.md alur, tokoh, lokasi, dialog, cliffhanger tiap episode
      E01_.../animasi/      skrip animasi + suara + video proxy Episode 1
```

---

## 4. Daftar tokoh dan versinya (22 versi, semua LEGO)

Tiap versi punya: `*_sheet.jpg` (design sheet), `lego/<nama>.blend` (model + rig), dan `lego/renders/` (depan, samping, belakang, 6 wajah).

| Folder | Tokoh | Versi (.blend) | Muncul di |
|---|---|---|---|
| `cast/damian/` | Damian, protagonis (amnesia; dulu bos mafia) | `damian_bos`, `damian_hoodie`, `damian_gown`, `damian_tertawan`, `damian_pernikahan` | E01-E14 |
| `cast/clara/` | Clara, istri (jasad, foto, rekaman, kilas balik) | `clara_kasual`, `clara_pernikahan` | E02, E04-E07, E11, E13, E14 |
| `cast/victor/` | Victor, "Gembong" mafia | `victor_gembong` | E08-E14 |
| `cast/marcus/` | Marcus, Kepala Polisi (korup) | `marcus_seragam`, `marcus_tv` | E03, E09-E14 |
| `cast/julian/` | Julian, polisi RS, mantan tangan kanan | `julian_polisi` | E01, E02, E09-E14 |
| `cast/anak-buah-mafia/` | Anak buah mafia | `anakbuah_preman`, `anakbuah_penjaga`, `anakbuah_tangguh` | E02-E04, E08-E14 |
| `cast/anak-anak/` | Anak jalanan + anak di foto | `anak_bola`, `anak_perempuan`, `anak_hoodie`, `anak_foto` | E01, E05 |
| `cast/figuran/` | Orang biasa | `figuran_pengendara`, `figuran_wartawan`, `figuran_korban`, `figuran_pekerja` | E03, E04, E12, E14 |

Kapan pakai versi Damian: `gown` (baju RS, E01-E02), `hoodie` (jaket curian, setelah kabur), `tertawan` (diikat, F4), `bos` dan `pernikahan` (kilas balik).

**Belum dibuat:** Clara versi tenis (baru ada sheet lama `clara_tenis_sheet.jpg`, belum ada .blend LEGO) dan jasad Clara di meja batu.

**Ekspresi:** diatur lewat angka `expression` di rig.
- Versi di folder ini (draf 2): 0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik, 5 kedip.
- Versi revisi E01 (belum dipasang, lihat bagian 6): 16 ekspresi, yaitu 0-5 di atas plus 6 lelah, 7 kaget, 8 bingung, 9 setengah kedip, 10 takut, 11 kosong, 12 lirik kiri, 13 lirik kanan, 14 sakit, 15 pingsan.

---

## 5. Lokasi LEGO: sudah jadi vs belum

**Sudah jadi (draf, untuk E01):**

| Folder | Lokasi | Isi folder | Dipakai di |
|---|---|---|---|
| `sets/gudang-persenjataan/` | Gudang persenjataan hancur | `gudang_persenjataan_lego.blend`, `render_lego_01.png` | E01, E14 |
| `sets/jalan-depan-gudang/` | Jalan depan gudang (siang) | `jalan_depan_gudang_lego.blend`, `render_lego_01.png` | E01 |
| `sets/kamar-rumah-sakit/` | Kamar rumah sakit | `kamar_rumah_sakit_lego.blend`, `render_lego_01.png` | E01, E02 |

Catatan: file .blend di folder `sets/` ini masih **draf 1**. Gudang versi lebar berlantai beton dan jalan versi kampung LEGO hanya ada di revisi E01 (bagian 6), belum disalin ke sini.

**Belum dibuat** (diambil dari README tiap episode):
- Koridor/gang rumah sakit, jalanan dan gang wilayah mafia, pinggir jalan (E02-E04)
- Rumah warga + ruang tamu dengan TV (E03)
- Pinggiran kota, hutan, mulut gua, dalam gua + meja batu (E05-E07, E14)
- Markas "Gembong" Victor: rumah besar, samping/belakang, loteng, ruang utama, lorong, gudang sebelah (E08-E10)
- Ruangan lembap bertiang besi (E11-E14)
- Kilas balik: pernikahan, gudang narkotika, pelabuhan + kontainer, markas Damian, klub tenis privat (E11, E12, E14)
- Kendaraan: motor (E04), mobil (E14)

---

## 6. Status Episode 1 — "Bangun di Tengah Pembantaian"

Folder: `episodes/F1_Blank-Slate/E01_Bangun-di-Tengah-Pembantaian/`

| Bagian | Status |
|---|---|
| Naskah | Selesai (ada di `naskah_revisi.md` dan `animasi/voice_lines.json`, 12 baris) |
| Suara | Selesai, TTS gratis (`animasi/voice/*.wav`, `timing.json`) |
| Efek suara + mix | Selesai (`animasi/sfx/`, `mix.wav`). Musik belum ada. |
| Caption | Selesai (`animasi/captions.ass`) |
| Video uji kecil | Selesai: `animasi/Rendered/E01_proxy.mp4` (540x960, 84,8 detik) + `E01_proxy_contact_sheet.jpg` |
| Revisi (15 still) | Selesai di luar laptop, **belum dipasang** ke folder ini |
| Render penuh | **Belum.** Ditahan atas permintaan pemilik. |

**Isi revisi E01** (dinilai dari 15 gambar diam, belum jadi video):
- **Awal first person:** sekitar 12 detik pertama dari mata Damian: kelopak mata membuka sipit, kedip berat, pandangan buram lalu fokus, tangan naik ke pelipis, telapak berdarah terlihat, lalu menoleh ke korban.
- **Ekspresi:** 10 ekspresi baru (lihat bagian 4), tiap shot punya urutan ekspresi sendiri plus kedip, goyang kepala, napas.
- **Gudang lebar berlantai beton:** 3 kali lebih luas, lantai beton polos (tanpa stud), 22 korban tergeletak (tanpa gore), banyak bungkusan putih, 3 forklift, peti, drum, puing, pintu rolling.
- **Jalan kampung LEGO:** rumah beratap genteng dan seng, palem, pagar putih, paving warna-warni, bukit di latar, anak-anak di tengah jalan, kamera rendah.

Kekurangan revisi yang sudah tercatat: gudang di shot lebar masih terlalu padat; still nomor 1 dan 3 gelap/buram karena momen kedip (disengaja); rumah di jalan belum sepadat acuan.

**Di mana file revisi?** Saat ini ada di folder bersama proyek Claude (`e01/revisi/`), belum di laptop:
- `e01/revisi/src/`: skrip animasi versi revisi (`e01.py` baru, `lego_char.py` 16 ekspresi, `add_gudang2.py`, `jalan_body.py` baru, dan lain-lain)
- `e01/revisi/blend_tokoh/`: 10 tokoh .blend versi 16 ekspresi (damian_gown, damian_tertawan, julian_polisi, 4 anak, 3 anak buah)
- `e01/revisi/E01_revisi_still_sheet.jpg` + `still_f*.jpg`: 15 gambar diam

Untuk memasangnya, minta Claude "pasang revisi E01 ke laptop", atau salin sendiri: isi `src/` ke folder `animasi/`, dan `blend_tokoh/` ke `cast/<tokoh>/lego/`. Simpan cadangan file lama dulu.

---

## 7. Cara membuka dan memakai file .blend

1. Pasang **Blender 5.3** (yang dipakai saat ini). Buka file `.blend` dengan klik dua kali atau File > Open.
2. **Tokoh:** tiap file berisi satu minifigure dengan rig sederhana (9 tulang). Pilih objek `<Nama>_rig`, lalu buka Properties > Object > Custom Properties > `expression`. Ganti angkanya untuk mengganti wajah (daftar angka di bagian 4). Untuk pose, masuk Pose Mode dan putar tulangnya.
3. **Lokasi:** file di `sets/<lokasi>/` sudah berisi lokasi plus tokoh lengkap dengan rig dan kamera 9:16. Tekan F12 untuk render satu gambar.
4. Ukuran dunia: 1 satuan = 1 jarak stud. Brick tinggi 1,2, plate 0,4, minifigure sekitar 5 satuan.
5. File `*.blend1` adalah cadangan otomatis Blender, boleh diabaikan.
6. Catatan: `.blend`, `.wav`, `.mp3`, `.mp4` tidak ikut git (lihat `.gitignore`), jadi cadangkan folder ini secara manual.

---

## 8. Alat dan skrip

Semua skrip memakai Python + Blender 5.x. Bisa dijalankan lewat Blender (`blender -b -P skrip.py -- ...`) atau lewat modul `pip install bpy`.

| Skrip | Lokasi | Gunanya |
|---|---|---|
| `lego_char.py` | `cast/_tools_lego/` | Membuat tokoh LEGO: `python lego_char.py -- <tokoh> <varian> <folder>`. Hasil: .blend + render depan/samping/belakang + wajah. Tambah tokoh baru = tambah satu fungsi `@case('nama:varian')`. Tambah `--norender` untuk .blend saja. |
| `sheet2.py` | `cast/_tools_lego/` | Menyusun design sheet dari render: `python sheet2.py <folder_render> <folder_sheet>` (butuh Pillow). |
| `brick.py` | `sets/_tools_lego/` | Pustaka dunia LEGO: brick, plate, dinding, bahan, lampu. Dipakai semua lokasi dan animasi. |
| `props.py` | `sets/_tools_lego/` | Properti kecil (senjata, bungkusan, peti, dll). |
| `gudang.py`, `jalan.py`, `kamar.py` | `sets/_tools_lego/` | Membangun tiap lokasi E01: `python <skrip>.py -- <folder_keluaran>` (`--quick` untuk render kecil). |
| `run_e01.py` | `episodes/.../E01_.../animasi/` | Menjalankan semua langkah Episode 1: suara, mix, render Blender, gabung jadi video. |
| `e01.py` | sama | Isi animasi Episode 1 (kamera, gerak, ekspresi, shot). Dijalankan oleh `run_e01.py`. |
| `cues.py` | sama | Jadwal waktu tiap shot (30 fps). |
| `make_voice.py` | sama | Membuat suara TTS dari `voice_lines.json`. |
| `make_mix.py` | sama | Menggabung suara + efek jadi `mix.wav` dan membuat caption. |
| `gudang_body.py`, `jalan_body.py`, `kamar_body.py`, `add_*.py` | sama | Potongan lokasi yang dipakai di dalam animasi. |

`MENU.bat` di akar repo membuka menu seri (lihat status episode, membuat episode baru).

---

## 9. Suara: TTS gratis (edge-tts)

- Pasang sekali: `pip install edge-tts`. Butuh juga `ffmpeg` (`winget install ffmpeg`).
- Teks dan pengaturan suara ada di `animasi/voice_lines.json`. Suara yang dipakai E01:
  - narator: `id-ID-ArdiNeural` (rate -4%)
  - damian: `id-ID-ArdiNeural` (rate +10%, pitch -8Hz)
  - julian: `id-ID-ArdiNeural` (rate -20%, pitch -18Hz)
  - anak: `id-ID-GadisNeural` (rate +14%, pitch +28Hz)
- Buat ulang suara: `python make_voice.py` (hasil di `voice/` dan `timing.json`).
- Catatan: suara Indonesia gratis hanya ada 2 (Ardi pria, Gadis perempuan). Tokoh pria dibedakan lewat kecepatan dan nada. Untuk episode berikutnya cerita butuh minimal 5 suara tokoh + narator, jadi pemilihan suara masih perlu diputuskan (lihat `cast/README.md`).

---

## 10. Cara render

Laptop: **NVIDIA GeForce RTX 4050 Laptop GPU** (6 GB VRAM), Blender 5.3. Skrip otomatis memakai GPU lewat OptiX.

Sebelum mulai:
- Colokkan laptop ke listrik.
- Atur `blender.exe` ke "High performance" (Windows Settings > System > Display > Graphics) supaya pakai RTX, bukan GPU bawaan.
- Kalau Blender tidak ketemu, isi variabel `BLENDER_EXE` dengan path `blender.exe`.

Perintah (jalankan di folder `animasi/` Episode 1):
```
python run_e01.py --proxy        uji cepat, resolusi kecil (sekitar 1,5 jam)
python run_e01.py --skip-voice   render penuh 1080x1920, pakai suara yang sudah ada (sekitar 8 jam)
python run_e01.py --engine EEVEE lebih cepat, tampilan sedikit beda
```
- Render penuh: Cycles GPU, 24 sampel, sekitar 2.543 frame (84,8 detik, 30 fps). **Estimasi sekitar 8 jam.**
- Boleh dihentikan lalu dijalankan lagi: frame yang sudah jadi dilewati.
- Hasil: `animasi/Rendered/E01_Bangun-di-Tengah-Pembantaian.mp4`. File lama tidak ditimpa (otomatis `_v2`, `_v3`).
- Kalau memori GPU habis: tambah `--scale 0.75`.
- Setelah memasang revisi, jalankan `--proxy` dulu untuk cek gerak sebelum render penuh.

---

## 11. Langkah lanjutan (urutan yang disarankan)

1. Nilai 15 still revisi E01 (`E01_revisi_still_sheet.jpg`). Putuskan: rapikan kekurangan dulu, atau langsung pasang.
2. Pasang revisi E01 ke laptop (skrip + 10 tokoh baru), lalu salin gudang dan jalan versi baru ke `sets/`.
3. Render proxy E01, tonton, cek gerakan.
4. Render penuh E01 (sekitar 8 jam). Pertimbangkan menambah musik latar.
5. Perbarui README E01 (kotak status) dan `sets/SETS.md` dengan lokasi yang sudah jadi.
6. Lengkapi tokoh yang kurang: Clara tenis, jasad Clara di meja batu. Terapkan 16 ekspresi ke semua 22 versi tokoh.
7. Bangun lokasi E02 (koridor RS, jalanan wilayah mafia), lalu lanjut per episode.
8. Putuskan suara untuk tokoh lain (Victor, Marcus, Clara) dan plot hole yang masih terbuka di `SERI.md`.
