# Workflow E01 — GPS (urutan langkah)
Pipeline umum: `../../WORKFLOW_SERI.md`. Di bawah ini isi khusus GPS. Jangan lanjut ke langkah berikut sebelum gerbangnya lolos.

## A. Persiapan (sebelum menyentuh animasi)
| # | Langkah | Detail | Gerbang |
|---|---|---|---|
| A1 | Riset + cek fakta | Isi `riset_fakta.md` dari sumber resmi (gps.gov, NASA, ESA). Daftar yang WAJIB dicek: jumlah satelit aktif, tinggi orbit, periode orbit, jenis jam atom, kecepatan cahaya, waktu tempuh sinyal, minimal 4 satelit, koreksi relativitas (+38 mikrodetik per hari), akurasi HP | Tiap angka punya sumber + tanggal cek |
| A2 | Tentukan penyederhanaan | Mis. "trilaterasi di bidang datar = 3 lingkaran" untuk visual; tulis di riset sebagai penyederhanaan, bukan kebohongan | Tidak menyesatkan |
| A3 | Naskah | 150-220 kata, 6-8 baris suara per tokoh (Nara dominan). Hook: "GPS tidak mengukur jarak. Ia mengukur waktu" | OK pemilik |
| A4 | Storyboard | Satu shot per langkah GPS (lihat urutan di bawah) | Semua kalimat tertutup |
| A5 | Suara | edge-tts: Nara=Ardi, Dodo=Gadis tinggi, Pak Odi=Ardi rendah | OK pemilik |

## B. Urutan visual per langkah (draf storyboard)
| Langkah | Visual 3D (bergaris tinta) | Aksi tokoh | Lapisan gerak |
|---|---|---|---|
| 1 Masalah | jalan kota, titik biru di peta HP Pak Odi | Pak Odi tersesat, Dodo menunjuk HP | pejalan lewat, awan, kamera orbit |
| 2 Satelit | Bumi berputar, 30-an satelit mengorbit, kamera mundur dari HP ke luar angkasa | Nara menunjuk ke atas | satelit bergerak, bintang, parallax |
| 3 Sinyal | cincin sinyal memancar dari satelit ke bawah | Dodo: "HP-ku bicara ke satelit?" Nara: "Tidak, cuma mendengar" | cincin merambat, HP bergetar |
| 4 Waktu atom | jam atom besar di satelit, stopwatch di HP | Bu Tari (opsional) memeriksa jam atom | jarum jam, percikan |
| 5 Jarak dari waktu | sinyal bertanda waktu, penggaris cahaya 300.000 km/s | Nara menghitung di papan | angka muncul, kilatan cahaya |
| 6 Trilaterasi | 1 bola, 2 bola, 3 bola berpotongan di titik di Bumi | Dodo dan Pak Odi berdiri di titik perpotongan | bola mengembang, titik bersinar |
| 7 Satelit ke-4 | bola ke-4 mengoreksi jam HP | Pak Odi: "Jamku salah?!" | jam HP berputar, sweat drop |
| 8 Twist + penutup | "GPS = jam" tertulis, Pak Odi menemukan jalan, baterai habis | Nara tersenyum, Dodo tertawa | konfeti, layar HP mati |

## C. Produksi
C1 Bundel tokoh (MENU opsi 6) -> C2 set 3D (studio, jalan, Bumi+satelit, bola trilaterasi, jam atom) -> C3 `story.js` -> C4 stills tiap shot -> C5 proxy + `qa_motion.py` -> C6 mix (musik baru, SFX asli) -> C7 render penuh di laptop (RTX 4050) -> C8 ringkasan ke SERI.md.
Aturan produksi: lihat RULEBOOK (D, E, F, G, H, I). Render hanya setelah gerbang 48 selesai dan OK pemilik.
