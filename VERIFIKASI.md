# Verifikasi / Verification

**[2.1.0 R2](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/tag/v2.1.0-r2)** · Ambil semua berkas dari halaman R2. Nama berkas sama dengan rilis awal, tetapi isinya berbeda. Simpan unduhan R2 di folder tersendiri. Tautan `latest` di bawah hanya untuk rilis otomatis.

**[2.1.0 R2](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/tag/v2.1.0-r2)** · Get all files from the R2 page and use a separate folder. File names match the original release, but the contents differ. The `latest` links below are for the automatic update only.

**R2 · Windows 11 x64**

[Installer R2](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/download/v2.1.0-r2/Bara-Kilat-Setup.exe) · [ZIP R2](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/download/v2.1.0-r2/Bara-Kilat-2.1.0.zip)

[SHA256SUMS.txt](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/download/v2.1.0-r2/SHA256SUMS.txt) · [SHA256SUMS.txt.sig](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/download/v2.1.0-r2/SHA256SUMS.txt.sig) · [Bara-Kilat-public.pem](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/download/v2.1.0-r2/Bara-Kilat-public.pem) · [bara-kilat.json](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/download/v2.1.0-r2/bara-kilat.json)

Manifes R2 hanya untuk verifikasi manual. / The R2 manifest is for manual verification only.

## Bahasa Indonesia

Paket 2.1.0 belum memakai tanda tangan Authenticode dengan sertifikat penerbit Windows. Windows dapat memperingatkan tentang penerbit yang tidak dikenal. Periksa alamat repositori dan berkas sebelum membuka. Jika nilai berbeda, hentikan pemasangan.

Unduh **SHA256SUMS.txt**, **SHA256SUMS.txt.sig**, dan **Bara-Kilat-public.pem** bersama pemasang atau ZIP dari [halaman R2](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/tag/v2.1.0-r2) untuk pemasangan manual, atau [Latest](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/latest) untuk jalur otomatis. Jalankan perintah PowerShell 7 di bawah dalam folder unduhan. Ganti nama pemasang dengan nama ZIP bila perlu. Bandingkan sidik jari kunci dengan salinan tepercaya yang disimpan sebelumnya. Kunci yang baru diambil dari lokasi yang sama dengan paket tidak dapat membuktikan identitas penerbit secara mandiri.

## English

Version 2.1.0 has no Windows Authenticode publisher signature. Windows may display an unknown publisher warning. Check the repository address and verify the files before opening them. Stop if any check fails.

Download **SHA256SUMS.txt**, **SHA256SUMS.txt.sig**, and **Bara-Kilat-public.pem** alongside the installer or portable ZIP from the [R2 release](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/tag/v2.1.0-r2) for manual installation or [Latest](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/latest) for automatic updates. Run the PowerShell 7 commands below in that folder. Substitute the ZIP filename if needed. Compare the public key fingerprint with a trusted copy saved earlier. A key downloaded alongside a package cannot establish publisher identity by itself.

**SHA-256 · Bara-Kilat-public.pem**

`E6F0FCA20C3BCD6758B9FBE614F425EEC1C872165306B67490167F0ED2B466E8`

```powershell
$ErrorActionPreference = 'Stop'
$target = 'Bara-Kilat-Setup.exe'
$key = 'Bara-Kilat-public.pem'
if ((Get-FileHash -LiteralPath $key).Hash -ne 'E6F0FCA20C3BCD6758B9FBE614F425EEC1C872165306B67490167F0ED2B466E8') { throw 'Key mismatch' }
$rsa = [Security.Cryptography.RSA]::Create()
try {
  $rsa.ImportFromPem((Get-Content -LiteralPath $key -Raw))
  $list = [IO.File]::ReadAllBytes((Resolve-Path -LiteralPath 'SHA256SUMS.txt').Path)
  $signature = [Convert]::FromBase64String((Get-Content -LiteralPath 'SHA256SUMS.txt.sig' -Raw))
  if (!$rsa.VerifyData($list,$signature,[Security.Cryptography.HashAlgorithmName]::SHA256,[Security.Cryptography.RSASignaturePadding]::Pkcs1)) { throw 'Invalid signature' }
  $expected = (Get-FileHash -LiteralPath $target).Hash.ToLowerInvariant() + '  ' + $target
  if ($expected -cnotin ([Text.Encoding]::UTF8.GetString($list) -split '\r?\n')) { throw 'Checksum mismatch' }
  Write-Output 'OK'
} finally { $rsa.Dispose() }
```

Pemeriksaan dari dalam aplikasi memakai kunci publik bawaan untuk memverifikasi manifes rilis dan mencocokkan SHA-256 paket. Tidak ada token GitHub pengguna yang diperlukan.

The in-app updater uses a bundled public key to verify signed release metadata and checks the installer’s SHA-256 digest. No user GitHub token is required.
