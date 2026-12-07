# ANAK BUAH MAFIA — preman dan penjaga (tokoh massal)

> Ingat ini: **Anak buah = preman bertato yang menjaga wilayah mafia dan jadi lawan Damian di jalan, markas, dan gudang.**

## Siapa mereka
Pria-pria bertampang sangar, **bertato dan beratribut berbeda** per wilayah mafia (tiap daerah punya "identitas" sendiri). Kebanyakan figur massal (tanpa nama), bisa didesain sebagai satu "keluarga" tampilan dengan variasi.

## Variasi yang dibutuhkan
1. **Preman jalanan** (E2-E4): bersenjata di sudut blok, mengawasi transaksi, berseru memanggil teman.
2. **Penjaga rumah/markas** (E8, E9): rokok, ronda, pintu belakang, lorong samping.
3. **Anak buah panik** (E9): yang masuk basah kuyup, menunjuk keluar karena menemukan rekan yang dilumpuhkan.
4. **Penjaga TANGGUH di gudang (E10)**: lawan yang "jauh lebih tangguh"; menangkis serangan Damian, bertarung sengit, lalu memukulnya dengan benda tumpul. Perlu satu desain khusus yang lebih besar/kekar.
5. **Barisan anak buah ruang interogasi** (E11-E14): berdiri di sekeliling, pistol di E14 dipegang Marcus (bukan anak buah).

## Kepribadian
Garang, kompak, mudah panik jika pemimpin ancam. Jumlah banyak, kalah satu-satu dari Damian tapi menang jumlah.

## Arahan suara
Hanya teriakan/gumam pendek ("Hei! Itu dia!"). Cukup 1-2 suara pria pemeran pengganti atau efek suara; tidak perlu suara penuh.

## Muncul di episode
E02, E03 (kejar), E04 (kejar + motor), E08 (rokok + penjaga), E09 (yang panik), E10 (penjaga tangguh + banyak), E11-E12 (penjaga ruangan), E01 (mayat mereka di gudang persenjataan, sudah tewas) dan E14 (Damian menghabisi mereka di gudang persenjataan itu, bukan markas Victor).

## DESAIN LEGO (draf 2, 2026-12-06, mengikuti acuan minifigure asli)
Gaya LEGO. Tiga tipe: preman (bandana merah, tato), penjaga (topi, rompi, rokok), tangguh (besar, rompi taktis, dua bekas luka, untuk E10).

| Versi | Judul | Design sheet | Model Blender |
|---|---|---|---|
| preman | ANAK BUAH — PREMAN JALANAN | `anakbuah_preman_sheet.jpg` | `lego/anakbuah_preman.blend` |
| penjaga | ANAK BUAH — PENJAGA MARKAS | `anakbuah_penjaga_sheet.jpg` | `lego/anakbuah_penjaga.blend` |
| tangguh | ANAK BUAH — PENJAGA TANGGUH (E10) | `anakbuah_tangguh_sheet.jpg` | `lego/anakbuah_tangguh.blend` |

- Bentuk minifigure: kepala silinder + stud, leher pendek, torso trapesium dengan cetakan (kancing, kantong, ritsleting, dasi), lengan silinder dengan bahu bulat, tangan capit C yang bisa memegang benda, rambut potongan bervolume, wajah cetak (mata bulat dengan kilau, alis, mulut D bergigi dan berlidah).
- Render per sudut (latar transparan): `lego/renders/` (depan, samping, belakang, wajah: netral, marah, menangis, senyum, panik, kedip).
- Model .blend = model 3D asli (bukan gambar): bisa diputar, diposisikan, dianimasikan. Rig sederhana 9 tulang: hips, torso, head, arm.L/R, hand.L/R, leg.L/R. Kaki menekuk di pinggul, lengan di bahu, tangan di pergelangan.
- Ganti ekspresi: pilih objek `<Nama>_rig` > Properties > Object > Custom Properties > `expression` (0 netral, 1 marah, 2 menangis, 3 senyum, 4 panik, 5 kedip).
- Batasan: tidak ada siku/lutut (seperti LEGO asli), pose awal statis, belum diuji dalam adegan atau animasi panjang.
- Alat pembuat: `../_tools_lego/lego_char.py`.

## TODO
- [x] (draf LEGO jadi, lihat bagian DESAIN LEGO) Buat Design Sheet (gaya 3D kartun semi-realistis: 2–3 tipe preman bertato + 1 penjaga tangguh E10 yang lebih besar/kekar)
- [ ] Tentukan pola tato/atribut per wilayah
- [x] Model 3D Blender draf 1 (menunggu persetujuan owner)


**Revisi leher (2026-12-06):** leher pendek berbentuk silinder terlihat di antara dagu dan torso, kerah V terbuka. Semua render/.blend/sheet sudah diperbarui.
