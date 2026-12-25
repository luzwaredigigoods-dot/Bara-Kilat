# SOP publikasi website Bara & Kilat

Branch website: gh-pages. Repo distribusi aplikasi: main. Jangan mengubah rilis aplikasi atau repo sumber privat untuk perbaikan website.

## Wajib setiap perubahan

1. Ubah file sumber CSS/JS yang tidak memiliki akhiran hash (gaya.css, panel.css, assets/adegan.js dan demo.js) atau HTML. Jangan mengubah isi file berakhiran hash yang sudah terbit; jangan hapus file berakhiran hash lama karena HTML pengunjung dapat masih berada di cache.
2. Jalankan **python tools/web_asset_guard.py prepare**. Script membuat nama berisi hash konten SHA-256 (16 hex), mengarahkan HTML ke file baru, dan menghitung SRI SHA-384 dari byte asli. Jika isi tidak berubah, nama tetap sama. SRI dan CSP tidak boleh dikurangi.
3. Jalankan **python tools/web_asset_guard.py check --previous HEAD**; commit HTML, aset baru, dan file sumber yang diperbarui bersama-sama. Jangan gunakan git push --force atau mengganti seluruh branch sehingga workflow terhapus.
4. Push branch gh-pages. Workflow **Guarded Bara & Kilat website** memeriksa nama/hash aset, SRI, file versi lama, dan Chrome 1920×900 serta 390×844 (judul, stylesheet, tombol Star, dialog statistik). Jika validasi gagal, jangan publikasikan. Perbarui pengujian bila desain memang berubah.
5. Setelah sumber Pages menggunakan GitHub Actions, hanya artefak yang lulus validasi dipublikasikan. Job verify-live memeriksa byte HTML terbit dan menguji Chrome terhadap URL publik. Pastikan seluruh job hijau sebelum menyatakan selesai. Cek juga tautan Instagram dengan query tracking dan Chrome yang pernah mengunjungi situs.
6. Jika deployment atau post-check gagal, jangan klaim selesai: perbaiki lalu push commit baru. Jika versi sudah terbit dan rusak, rollback melalui commit revert yang mempertahankan aset versi lama dan workflow, lalu ulangi semua pemeriksaan.

Riwayat insiden 26 Des 2026: Chrome memuat CSS dari cache saat nama file tetap sama tetapi integrity hash berubah. Layout menjadi burung raksasa. Perbaikan mengganti URL CSS dengan file versi baru. Guard ini mencegah revisi HTML/SRI dan aset CSS/JS tercampur; tidak menjamin tidak ada bug desain lain.
