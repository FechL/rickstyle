# Seri 2 — CARA KERJA

> "Kitab seri". Claude WAJIB membaca file ini (dan README episode sebelumnya) sebelum menulis naskah episode mana pun di seri ini.
> Folder seri: `series/S02_cara-kerja/`. Seri ini TERPISAH dari Seri 1 (Nothing Makes Sense); tidak ada file Seri 1 yang dipakai bersama kecuali alat pembuat (lihat bawah).

## Premis
Setiap episode membongkar **cara kerja satu benda atau sistem** sehari-hari (GPS, kulkas, internet, pesawat, dll.).
Selalu dipandu oleh **tokoh pemandu yang sama**, di dunia bergaya Ricks Clips yang sama.

## Format episode
- Bahasa: Indonesia, kalimat sederhana.
- Video pendek vertikal 9:16 (1080x1920), target 50-75 detik (sekitar 150-220 kata, ±3 kata/detik).
- Berdiri sendiri: tiap episode bisa ditonton tanpa episode lain (bukan cerita bersambung).
- Pola: **masalah nyata -> "kok bisa?" -> langkah demi langkah -> twist/fakta mengejutkan -> penutup**.
- Suara: TTS gratis edge-tts. Narator = suara tokoh pemandu, SAMA di semua episode (aturan S5).
- Musik: baru tiap episode (aturan 50).

## Catatan RULEBOOK
RULEBOOK A minta "cerita dengan orang, trik, dan twist, bukan sekadar penjelasan". Seri ini memang seri penjelasan, jadi
setiap episode tetap DIBUNGKUS cerita kecil: ada orang dengan masalah (mis. tersesat), pemandu menolong sambil menjelaskan,
dan ada twist fakta di akhir (mis. "GPS sebenarnya mengukur WAKTU, bukan jarak").

## Tokoh tetap (aturan pemilik: SAMA di semua episode)
Lihat `cast/README.md`. 4 tokoh tetap: KAK NARA (pemandu + narator), DODO (si penanya), BU TARI (insinyur), PAK ODI (orang biasa yang kena masalah). Kode: `cast/cast.js`. Tokoh tamu (orang yang ditolong) boleh berbeda per
episode, tapi kalau muncul lagi dipromosikan jadi tokoh tetap. Pemandu TIDAK PERNAH didesain ulang di tengah seri (aturan S2).

## Tempat tetap
Lihat `sets/README.md`. 1 tempat tetap: **studio pemandu** (pembuka + penutup tiap episode). Diorama khusus topik dibuat per episode.

## Gaya visual (keputusan pemilik 2026-12-07: gaya RICK, BUKAN LEGO)
Gaya Ricks Clips yang terkunci: `docs/01_STYLE_BIBLE.md`, `docs/07_RICKS_DEEP_STUDY.md`, RULEBOOK bagian D-I.
- Tokoh = kartu 2D digambar `characters/rick.js` (kepala putih bulat, garis tinta cokelat tebal, badan pir, tangan-kaki cokelat tebal, wajah ekspresif).
- Semua selain tokoh = 3D sungguhan bergaris tinta (satelit, sinyal, jam, bumi, peta).
- Wajah selalu putih bersih; 4+ keluarga warna per frame; sesuatu bergerak di setiap frame.
- Seri 1 (LEGO) tidak dipakai di sini; alat LEGO (lego_char.py, brick.py) TIDAK dipakai untuk seri ini.

## Daftar episode
Folder: `episodes/E##_<judul>/` (README + WORKFLOW + folder kerja).

| # | Judul | Status |
|---|---|---|
| E01 | Cara Kerja GPS: Satelit dan Waktu | Persiapan (workflow + riset awal); menunggu tokoh disetujui |
| E02+ | (belum ditentukan; usul: Kulkas, Wi-Fi, Pesawat Terbang, Microwave, Layar Sentuh) | - |

## Aturan isi
- Setiap fakta harus dicek ke sumber resmi/terpercaya dan dicatat di `episodes/E##/riset_fakta.md` sebelum naskah ditulis.
- Angka dibulatkan supaya mudah dipahami, tapi tidak boleh salah ("sekitar 20.000 km" boleh, "200 km" tidak).
- Analogi sederhana boleh, asal tidak menyesatkan; tulis di riset_fakta bagian "Penyederhanaan".
