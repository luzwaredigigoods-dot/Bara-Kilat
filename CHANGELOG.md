# Riwayat perubahan / Changelog

## [2.0.2](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/tag/v2.0.2)

### Bahasa Indonesia

- Kartu pertanyaan tugas mendukung jawaban ketik hingga 500 karakter, pilihan tunggal atau jamak, dan catatan tambahan.
- Di sesi baru, Kilat mendukung pertanyaan tanpa opsi melalui tanya_kilat. Bara menerima teks pada kartu AskUserQuestion yang diteruskan oleh Claude Code.
- Jawaban tugas tidak memberikan izin tindakan. Pertanyaan bawaan yang tidak diteruskan tetap dijawab di aplikasi agen. Jangan masukkan rahasia ke kolom jawaban.

### English

- Task cards support typed replies up to 500 characters, single or multiple choices, and additional notes.
- In new sessions, Kilat accepts open questions via tanya_kilat. Bara accepts text on AskUserQuestion cards forwarded by Claude Code.
- Replies do not authorize actions. Answer prompts that are not forwarded in the original agent app. Keep secrets out of replies.

## [2.0.1](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/tag/v2.0.1)

### Bahasa Indonesia

- Setiap sesi Claude Code dan Codex kini memiliki pemberitahuan dan animasi selesai sendiri. Jika satu sesi selesai saat sesi lain masih bekerja, Bara atau Kilat tetap menampilkan kabarnya.
- Saat sesi yang sama melanjutkan pekerjaan, animasi selesainya berhenti. Aktivitas sesi lain tetap terlihat.
- Tampilan Gulungan memakai pola kayu dan kertas dari CSS sehingga paket tidak memerlukan dua gambar tekstur lama.

### English

- Each Claude Code and Codex session now has its own completion notification and animation. Bara or Kilat shows when one session finishes even while another is still working.
- When that session resumes work, its completion animation stops. Other sessions keep their activity indicators.
- The scroll theme now draws its wood and paper patterns in CSS, removing two image files from the package.

## [2.0.0](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/tag/v2.0.0)

- Start Senja menampilkan panorama tanpa sapaan. Tab Pengaturan dan pilihan bahasa kini bergerak mengikuti pilihan Anda.
- Bara dan Kilat mengikuti aktivitas lokal Claude Code dan Codex. Animasi membaca, mengetik dan menguji berulang selama aktivitas terdeteksi. Perintah yang tidak dikenali memakai animasi proses umum.
- Buka Pengaturan → Agen untuk menghubungkan pertanyaan dan izin. Codex mungkin meminta Anda meninjau hook. Profil lama tetap digunakan saat memperbarui.
- Paket Windows x64 memiliki tanda tangan pembaruan aplikasi. Belum ada sertifikat penerbit Windows. Lihat [verifikasi](VERIFIKASI.md).

### English

- Start features a sunset panorama without a greeting. Settings tabs and language selection now animate.
- Bara and Kilat follow local Claude Code and Codex activity. Reading, typing and testing animations repeat while detected. Unrecognized commands use the general processing animation.
- Open Settings → Agents to connect questions and permissions. Codex may require hook review. Updates reuse the existing profile.
- Windows x64 packages include application update signatures. No Windows publisher certificate is included. See [verification](VERIFIKASI.md).

## [1.26.31](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/tag/v1.26.31)

### Bahasa Indonesia

- Pemasang memakai jalur sementara yang lebih pendek untuk memeriksa paket. Jika jalur TEMP terlalu panjang, pemeriksaan beralih ke folder sementara akun Windows tanpa mengubah pengaturan sistem.
- Sesi cloud memiliki tombol Hubungkan untuk Claude Code dan Codex. Pemeriksaan membedakan jalur yang siap dari laporan tugas yang benar-benar diterima. Pemasangan pertama tetap memerlukan pengaturan di akun penyedia.
- Untuk memperbarui dari versi 1.26.30, buka **Pengaturan → Tentang → Periksa pembaruan**, pilih **Perbarui**, lalu **Mulai ulang** saat siap. Pilih **Nanti** untuk menunda.

### English

- Setup uses a shorter temporary path to verify the package. When TEMP is too long, verification uses the Windows account’s temporary folder without changing system settings.
- Cloud sessions now have separate Connect buttons for Claude Code and Codex. The app distinguishes a working route from a received task report. First-time setup still requires configuration in the provider account.
- To update from version 1.26.30, open **Settings → About → Check for updates**, select **Update**, then choose **Restart** when ready. Choose **Later** to postpone.

## [1.26.30](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/tag/v1.26.30)

### Bahasa Indonesia

- Pemasang Windows per akun dan ZIP portable memakai profil yang sama. Saat pemasangan gagal di tahap awal, peluncur mempertahankan tujuan lama atau memulihkannya setelah proses baru berhenti.
- Kartu pembaruan menampilkan Bara membawa paket dan Kilat mengisi indikator unduhan. Kartu menunggu selama layar penuh, layar terkunci, atau ada permintaan izin agen. Pemasangan menunggu pilihan pengguna.
- Pengaturan → Tentang menampilkan riwayat lokal, pemeriksaan GitHub dan kendali unduhan. Aplikasi memeriksa tanda tangan rilis serta SHA-256 sebelum menjalankan pemasang.
- Jarak antara jam, lambang, tanggal dan sampul musik diperbaiki pada panel dan pil. Terjemahan mencakup status agen, kuota mingguan, kartu izin dan kontrol Windows. Pengaturan Fokus otomatis kini menjelaskan pemicunya tanpa menyebut mode Pomodoro.
- SociaBuzz dan pencarian lirik opsional tetap tersedia. Paket menyertakan pemberitahuan pihak ketiga beserta arsip sumber yang diperlukan.

### English

- The per-user Windows installer and portable ZIP share the same profile. If the new process fails to start, Setup retains the previous launch target or restores it after the failed process exits.
- Bara carries a parcel while Kilat powers the download indicator. Full-screen apps, a locked screen and pending agent approvals take priority. Installing an update requires your choice.
- Settings → About includes local history, GitHub checks and download preferences. The app verifies the release signature and SHA-256 before running Setup.
- The clock, logo, date and media cover have more room in both panel and pill layouts. Agent status, weekly quotas, permission prompts and Windows controls have updated English labels. Automatic Focus now describes its actual triggers without referring to a Pomodoro mode.
- Optional SociaBuzz donations and lyrics lookup remain available. Packages include third-party notices and required source archives.

## 1.26.29

Versi sebelumnya memuat kebijakan, lisensi, donasi sukarela, dan pemeriksaan versi lokal. Untuk beralih ke versi terbaru, gunakan [unduhan terbaru](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/latest).

The previous build included privacy information, licenses, optional donations and local version checks. Use the [latest download](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/latest) to upgrade.
