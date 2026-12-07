# Alat pembuat tokoh LEGO
- `lego_char.py`: `python lego_char.py -- <tokoh> <varian> <folder>` (butuh `pip install bpy`, Blender 5.x). Hasil: .blend + render depan/samping/belakang + 6 wajah (latar transparan).
- `sheet2.py <folder_render> <folder_sheet>`: menyusun design sheet (butuh Pillow).
- Semua model dibuat sendiri dari bentuk dasar (tanpa aset pihak ketiga) supaya gaya konsisten dan bebas masalah lisensi. Tokoh baru = tambah satu fungsi `@case('nama:varian')` di `lego_char.py`.


**Revisi leher (2026-12-06):** leher pendek berbentuk silinder terlihat di antara dagu dan torso, kerah V terbuka. Semua render/.blend/sheet sudah diperbarui.
