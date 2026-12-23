# Sumber web niceincinerator.id (cabang `sumber`, tidak ditayangkan)

Cabang `main` = isi web yang tayang. Cabang ini = pembangkitnya.

Cara update:
1. Clone repo, ambil `main`.
2. Buat folder kerja berisi `build.py` (dari cabang ini) dan `site/` (salinan isi `main`, termasuk assets).
3. Ubah `build.py`, jalankan `python3 build.py`.
4. Cek tampilan (`shot.py`, server: `python3 -m http.server 8765` di dalam `site/`).
5. Salin isi `site/` ke `main`, commit, push. Commit juga `build.py` terbaru ke cabang `sumber`.
