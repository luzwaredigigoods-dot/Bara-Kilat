# Privasi / Privacy

## Bahasa Indonesia

Sejak 2.1.0 R2, kartu dapat menampilkan keterangan permintaan dari agen. Bila pemantauan lokal aktif, nama sesi yang tersedia dari metadata lokal dapat muncul pada kartu, panel dan riwayat. Label tambahan disusun di PC. Aplikasi tidak menyalin teks perintah atau deskripsi tindakan ke riwayat notifikasi.

Profil lokal di %APPDATA%\Bara & Kilat\Profil menyimpan pengaturan dan data fitur seperti tugas, catatan, riwayat dan cache. Integrasi aktif dapat membaca clipboard, notifikasi, jendela, media, berkas dan kegiatan agen di komputer. Jangan bagikan folder profil. Untuk menghapus data lokal, putuskan integrasi, keluar dari aplikasi, lalu hapus profil setelah mencadangkan data yang diperlukan.

Saat dipakai, cuaca mengirim koordinat dibulatkan ke MET Norway. Mode lirik mengirim judul, artis, album dan durasi ke LRCLIB serta menyimpan hasil di cache. Pencarian lirik dapat dimatikan di pengaturan Musik. Kurs memakai Frankfurter atau ExchangeRate-API. Pencarian kota dan hitungan salat berjalan lokal.

Pemantauan awal hanya untuk sesi lokal. Bila dipilih, pemantauan Desktop membaca catatan aktivitas Claude dan Codex di PC untuk mencocokkan status. Hubungkan VPS memakai SSH dan menampilkan metadata sesi. Pemasangan penghubung status memerlukan konfirmasi. Sambung ulang otomatis hanya memeriksa jalur aktif dan VPS yang disetujui. Matikan pemantauan atau putuskan sambungan melalui Pengaturan → Agen. Mengaktifkan Funnel membuka penerima status ke internet dan rute tetap aktif setelah aplikasi ditutup. Pengirim dapat mengirim waktu, ID sesi, nama proyek, nama alat dan status tugas. Token khusus Kilat hanya dapat mengirim status Codex. Penerima mencatat waktu verifikasi pengirim secara terpisah dari laporan tugas. Mengganti token utama juga membatalkan token khusus Kilat. Simpan token hanya di lingkungan yang Anda percayai. Izin cloud dijawab di aplikasi penyedia.

Asisten mengirim konteks, pesan dan isi lampiran yang dipilih ke penyedia yang Anda atur. iCal dan pratinjau tautan dapat menghubungi situs terkait. Pemeriksaan pembaruan menghubungi GitHub saat mulai dan tiap 12 jam, tanpa token atau isi profil. Unduhan otomatis awalnya mati. Atur keduanya di Tentang. Donasi membuka SociaBuzz di peramban. Layanan daring menerima alamat IP dan menerapkan kebijakan penyimpanan masing-masing. Penghapusan profil tidak menghapus salinan di layanan lain.

Pembaruan memakai GitHub Releases. GitHub dan penyedia pengirimannya dapat melihat alamat IP, waktu, nama pengunduh dan alamat berkas yang diminta. Aplikasi tidak mengirim catatan, pertanyaan agen, kunci API, riwayat media atau identitas akun GitHub saat memeriksa pembaruan. Buka Pengaturan → Tentang untuk mengubah pemeriksaan dan unduhan otomatis.

Setelah Anda menyetujui sambungan agen, aplikasi dapat menambahkan blok petunjuk yang ditandai ke panduan Codex atau Claude Code dan mencadangkan berkas lama. Kilat mendaftarkan alat pertanyaan lokal melalui Codex CLI. Bara dapat menambahkan penerima AskUserQuestion. Periksa pilihan ini di Pengaturan → Agen. Untuk izin tindakan, pengguna harus menghubungkan penerima tersebut secara terpisah. Teks pertanyaan, aktivitas dan judul sesi dapat terlihat di layar. Pilihan dan teks yang Anda kirim diteruskan ke sesi agen dan dapat disimpan dalam riwayat agen. Jangan memasukkan rahasia atau data pribadi sensitif.

Kunci layanan disimpan menggunakan fasilitas enkripsi Windows melalui Electron bila tersedia. Jika enkripsi tidak tersedia, aplikasi dapat memakai penyimpanan sementara di memori. Cadangan profil disimpan di %APPDATA%\Bara & Kilat\Cadangan. Pemasang, data peluncur dan berkas unduhan berada di %LOCALAPPDATA%\Bara & Kilat. Hapus cadangan terpisah bila tidak diperlukan. Jangan bagikan profil, log, cadangan maupun konfigurasi agen dalam laporan publik.

## English

Starting with 2.1.0 R2, cards can display the agent’s description of a request. When local monitoring is enabled, session names from local metadata may appear on cards, in the panel and in history. These labels are prepared on your PC. The app does not copy commands or action descriptions into notification history.

The local profile at %APPDATA%\Bara & Kilat\Profil stores settings and feature data such as tasks, notes, history and caches. Enabled integrations may read clipboard contents, notifications, windows, media, files and agent activity on your device. Keep the profile private. To erase local data, disconnect integrations, exit the app and delete the profile after backing up what you need.

Weather sends rounded coordinates to MET Norway. Lyrics mode sends track title, artist, album and duration to LRCLIB and caches results. You can disable lookups in Music settings. Rates use Frankfurter or ExchangeRate-API. City lookup and prayer calculations run locally.

Only local sessions are monitored by default. Optional Desktop monitoring reads Claude and Codex activity logs on your PC to match session status. Connect VPS uses SSH to display session metadata. Installing the status bridge requires confirmation. Automatic reconnect checks enabled connections and approved VPS hosts. Disable monitoring or disconnect in Settings → Agents. Enabling Funnel exposes the status receiver to the internet and the route stays active after the app closes. Senders can report timestamps, session IDs, project names, tool names and task status. The dedicated Kilat token only permits Codex status reports. The receiver tracks sender verification time separately from task reports. Replacing the main token also revokes the Kilat token. Store the token only in a trusted environment. Answer cloud approvals in the provider’s app.

The assistant sends context, messages and selected attachment contents to the configured provider. iCal and link previews may contact the relevant sites. Update checks contact GitHub at startup and every 12 hours without tokens or profile data. Automatic downloads are off by default. Change either option in About. Donations open SociaBuzz in your browser. Online services receive your IP address and apply their own retention policies. Deleting the profile does not remove external copies.

Updates use GitHub Releases. GitHub and its delivery providers can see the IP address, timestamp, updater name and requested file URL. Update checks do not send notes, agent questions, API keys, media history or GitHub account identity. Use Settings → About to change automatic checks and downloads.

After you approve an agent connection, the app can add marked instructions to Codex or Claude Code guidance files and back up the originals. Kilat registers a local question tool through the Codex CLI. Bara can add an AskUserQuestion handler. Review these options in Settings → Agents. Action approvals require a separate connection. Session titles, activity and questions may appear on screen. Submitted choices and typed replies go to the requesting session and may be retained in agent history. Keep sensitive data and credentials out of questions and replies.

Service keys use Windows encryption through Electron when available. The app can fall back to temporary memory when encryption is unavailable. Profile backups live in %APPDATA%\Bara & Kilat\Cadangan. Setup uses %LOCALAPPDATA%\Bara & Kilat for installed versions, launcher data and downloads. Remove backups separately if no longer needed. Keep profiles, logs, backups and agent configuration out of public reports.

[GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)

© 2026 Luzware Digital Goods
