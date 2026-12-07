# Alur kerja (pipeline) Seri CARA KERJA — gaya Rick

Berlaku untuk SEMUA episode. Langkah khusus tiap topik ada di `episodes/E##_*/WORKFLOW.md`.
Setiap langkah punya **gerbang**: jangan lanjut sebelum gerbangnya lolos (dan pemilik setuju bila tertulis "OK pemilik").
Gaya: Ricks Clips (tokoh 2D dari `characters/rick.js` di dunia 3D bergaris tinta). Bukan LEGO.

| # | Langkah | Yang dikerjakan | Hasil | Gerbang |
|---|---|---|---|---|
| 0 | Pilih topik | Satu benda/sistem sehari-hari + satu "kok bisa?" yang memancing | judul + hook 1 kalimat | OK pemilik |
| 1 | Riset & cek fakta | Fakta dari sumber resmi (situs pemerintah, NASA/ESA, buku teks). Tulis angka + sumber + tanggal cek | `riset_fakta.md` | Tiap angka punya sumber |
| 2 | Kerangka cerita | Pak Odi kena masalah -> Dodo tanya "kok bisa?" -> Kak Nara menjelaskan 4-6 langkah (Bu Tari di bagian mesin/teknis) -> twist fakta -> penutup lucu | bagian "Alur" di README episode | Ada orang, masalah, twist (RULEBOOK A) |
| 3 | Naskah | 150-220 kata, bahasa sederhana; hook 3 lapis (docs/03) | `script.txt` | OK pemilik SEBELUM suara |
| 4 | Storyboard per shot | Tabel: shot, detik, kalimat, yang terlihat, gerak kamera, aksi tokoh, reaksi, FX/props 3D, lingkungan hidup, SFX. Tiap shot >= 4 lapisan gerak (A/D + F + G), ganti komposisi tiap <= 2,2 dtk | `storyboard.md` | Semua kalimat tertutup shot |
| 5 | Suara TTS gratis | `pip install edge-tts`; `python tools/tts_free.py script.txt audio/voice.mp3 --voice <suara Kak Nara>`. Suara Kak Nara SAMA tiap episode. Dodo/Pak Odi = kalimat pendek, suara lain (lihat cast/README) | `audio/voice.mp3` | Dengar ulang; OK pemilik |
| 6 | Rapikan + timing + caption | `tools/tighten_voice.py` -> `tools/timing.py --lang id` -> `tools/captions.py` (MENU.bat opsi 5) | `work/words.json`, `work/captions.ass` | Baca ulang tiap kata (`--fix`) |
| 7 | Bundel tokoh | MENU.bat opsi 6: `cast/cast.js` seri -> `web/toon.js` + `web/cast_data.js` | web/ siap | Tidak ada tokoh baru tanpa persetujuan |
| 8 | Adegan + kamera | `web/story.js` (TOTAL, SHOTS{id,a,b,set}, XF, shotAt, camAt, dofAt, actorsAt). Pola: `kit/example/soldier/story.js` | story.js | Aksi tokoh tepat di kata yang diucapkan |
| 9 | Set 3D | Studio tetap + diorama topik di `sets/sets.py` (pembangun Blender gaya `blender/parts/`). Set sedetail mungkin (aturan 49) | sets.py | Bandingkan dengan `reference/celyxi/` |
| 10 | Foto cek (stills) | Frame tengah SETIAP shot + contact sheet (`tools/sheet.py`) | `stills/` | Tidak kosong/terpotong/topi saja/terlalu zoom; OK pemilik |
| 11 | Proxy + QA gerak | Proxy seluruh video resolusi kecil, lalu `python tools/study/qa_motion.py preview.mp4` | preview.mp4 | qa_motion PASS (gerbang 48) |
| 12 | Mix | Musik BARU (catat di log musik + lisensi) ~20 dB di bawah suara, SFX asli ~8 per 10 dtk, -14 LUFS | `audio/mix.wav` | Tidak ada kata terpotong |
| 13 | Render penuh | Laptop pemilik: Blender (`blender/RENDER_BLENDER.bat`), EEVEE atau Cycles GPU **RTX 4050** (OptiX dulu, lalu CUDA). 1080x1920, 30 fps, bisa dilanjutkan (`--resume`). ffmpeg: glow wajah 0.4 + caption + suara | `out/E##_<judul>.mp4` (tidak menimpa: _v2, _v3) | Checklist RULEBOOK lengkap |
| 14 | Setelah jadi | Ringkasan 1 baris ke `SERI.md`; catatan kontinuitas di README episode; pelajaran ke `docs/05` | | |

## Aturan tokoh (pemilik)
- Tokoh di `cast/cast.js` SAMA di semua episode. Tidak ganti per video (menimpa RULEBOOK D19 untuk seri ini, sesuai aturan S1).
- Tampilan tokoh tidak boleh diubah di tengah seri. Butuh variasi (mis. jas hujan) = kunci baru, catat di `cast/README.md`.
- Tokoh tamu satu episode ditulis di blok GUEST cast.js; figuran/kerumunan boleh baru tiap episode.

## Catatan teknis
- Per-episode render Blender (MENU opsi 7/8) BELUM tersambung (lihat docs/14). Sampai itu dibuat, render episode memakai folder `blender/` bersama: kerjakan satu episode sekali jalan.
- Suara gratis Indonesia: `id-ID-ArdiNeural` (pria), `id-ID-GadisNeural` (perempuan). Beda karakter lewat `--rate` dan pitch.
- Caption: satu kata sekali tampil, Lilita One putih bergaris hitam, y=1250; angka penting ditonjolkan.
