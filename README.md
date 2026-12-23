# Bara & Kilat

**Windows 11 x64** · Bahasa Indonesia / English · Luzware Digital Goods

[Unduh pemasang Windows / Download Windows Setup](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/latest/download/Bara-Kilat-Setup.exe) · [ZIP portable dan checksum / Portable ZIP and checksums](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/latest) · [Riwayat / Changelog](CHANGELOG.md)

## Bahasa Indonesia

Bara & Kilat menempatkan tugas, agenda, catatan, kontrol musik dan kabar aplikasi di tepi layar. Bara dan Kilat juga bisa menunjukkan aktivitas Claude Code dan Codex. Pemakaian pribadi maupun pekerjaan gratis. [Traktir Bara & Kilat](https://sociabuzz.com/luzvicode/tribe) bersifat sukarela.

1. Bila versi lama sedang berjalan, keluar melalui ikon baki. Simpan folder versi lama hingga berhasil membuka versi baru. Pengguna 1.26.29 perlu mengunduh versi terbaru secara manual satu kali. Mulai 1.26.30, gunakan pembaruan di dalam aplikasi.
2. [Periksa unduhan](VERIFIKASI.md). Jalankan **Bara-Kilat-Setup.exe** sebagai pengguna biasa. Untuk versi portable, ekstrak seluruh ZIP ke lokasi tetap dan buka **Bara & Kilat.exe**. Jangan jalankan dari dalam ZIP.
3. Arahkan kursor ke notch, lalu pilih fitur. Tekan **Ctrl + Alt + B** untuk membuka panel dengan pintasan bawaan. Saat aplikasi berjalan, **Ctrl + Alt + Shift + B** memulihkan taskbar.
4. Di **Pengaturan → Tentang**, pilih **Periksa pembaruan**. Aplikasi memeriksa rilis stabil di GitHub ketika dibuka dan setiap 12 jam. Pemeriksaan otomatis bisa dimatikan. Unduh otomatis mati secara bawaan. Pilih **Perbarui** untuk mengunduh dan **Mulai ulang** untuk memasang. **Nanti** mempertahankan sesi saat ini.

Kedua paket memakai profil akun Windows yang sama dan mendaftarkan peluncur di Start. Saat profil agen yang didukung ditemukan, aplikasi dapat memasang integrasi pertanyaan lokal dan mencadangkan pengaturan terkait. Izin tindakan terpisah dari pilihan tugas. Tinjau **Pengaturan → Agen** dan [Privasi](PRIVASI.md) sebelum mengaktifkan integrasi tambahan.

Untuk menghapus aplikasi, putuskan integrasi agen, matikan Mulai bersama Windows dan mode tanpa taskbar, kemudian keluar dari aplikasi. Hapus folder aplikasi dan pintasannya. Profil dan cadangan terpisah dari program. Simpan data yang diperlukan sebelum menghapusnya.

### Sesi cloud opsional

Buka **Pengaturan → Agen → Sesi cloud**. Pilih **Hubungkan** pada Claude Code atau Codex. Pemeriksaan menggunakan [Tailscale Funnel](https://tailscale.com/docs/reference/tailscale-cli/funnel). Jika perlu membuat rute publik baru, aplikasi meminta konfirmasi. Funnel dapat tetap aktif setelah aplikasi keluar. Tinjau rute yang akan dimatikan di **Lanjutan**.

**Jalur siap** berarti pemeriksaan mencapai penerima. **Laporan sesi diterima** muncul setelah status agen masuk. Saat pertama kali memasang, buka **Pemasangan pertama** dan ikuti petunjuk di lingkungan [Claude Code](https://code.claude.com/docs/en/claude-code-on-the-web) atau [Codex](https://learn.chatgpt.com/docs/environments/cloud-environments). Pertahankan skrip lain yang sudah ada. Izinkan hanya host tujuan. Jangan tempel token ke percakapan, kode, atau laporan masalah. Mulai tugas baru untuk menguji pengiriman. Laporan Codex bergantung pada agen yang menjalankan instruksi. Jawab izin di aplikasi penyedia.

## English

Bara & Kilat puts tasks, calendar events, notes, media controls and notifications at the edge of your desktop. The two mascots can also show activity in Claude Code and Codex. All features are free for personal and professional use. [Donations](https://sociabuzz.com/luzvicode/tribe) are optional.

1. Quit any previous version from the tray. Keep the old folder until the new app opens successfully. Version 1.26.29 needs a one-time manual download of the latest build. From 1.26.30 onward, use the in-app updater.
2. [Verify the download](VERIFIKASI.md). Run **Bara-Kilat-Setup.exe** as a standard user. For portable use, extract the entire ZIP to a permanent folder, then open **Bara & Kilat.exe**.
3. Hover over the notch or press **Ctrl + Alt + B** with default shortcuts. Select English in **Pengaturan → Umum → Bahasa**. Press **Ctrl + Alt + Shift + B** while the app is running to restore the taskbar.
4. Open **Settings → About → Check for updates**. Stable releases are checked on startup and every 12 hours. You can turn this off. Automatic downloads are off by default. Choose **Update** to download and **Restart** to install. Choose **Later** to keep working.

Both packages share a Windows user profile and register a Start shortcut. If supported agent profiles are found, the app can install local question integrations and back up the affected configuration. Task choices are separate from action approvals. Check **Settings → Agents** and [Privacy](PRIVASI.md) before enabling further integrations.

To remove the app, disconnect the agent integrations, disable startup and taskbar replacement, and quit. Remove the program folders and shortcuts. Back up any data you want to keep before deleting profiles or backups.

### Optional cloud sessions

Open **Settings → Agents → Cloud sessions**. Choose **Connect** for Claude Code or Codex. The check uses [Tailscale Funnel](https://tailscale.com/docs/reference/tailscale-cli/funnel). The app asks before creating a public route. Funnel can stay active after the app closes. Review the route under **Advanced** before turning it off.

**Connection ready** means the check reached your receiver. **Session report received** appears after an agent sends a status update. For new connections, open **First-time setup** and follow the instructions in your [Claude Code](https://code.claude.com/docs/en/claude-code-on-the-web) or [Codex](https://learn.chatgpt.com/docs/environments/cloud-environments) environment. Keep existing scripts intact. Allow only the intended host. Keep the token out of chat, code and issue reports. Start a new task to test delivery. Codex reports depend on the agent following the instructions. Answer approval requests in the provider’s app.

[Lisensi / License](LISENSI.md) · [Privasi / Privacy](PRIVASI.md) · [Verifikasi / Verification](VERIFIKASI.md) · [Semua rilis / All releases](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases)

Repositori distribusi ini memuat dokumentasi dan paket rilis. Kode aplikasi dikelola secara privat. GitHub membuat arsip otomatis dari dokumentasi di repositori ini.

This distribution repository contains documentation and published builds. Application source is private. GitHub’s automatic source archives contain this repository’s documentation.
