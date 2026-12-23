# Verifikasi / Verification

## Bahasa Indonesia

Paket 1.26.31 belum memakai tanda tangan Authenticode dengan sertifikat penerbit Windows. Windows dapat memperingatkan tentang penerbit yang tidak dikenal. Periksa alamat repositori dan berkas sebelum membuka. Jika nilai berbeda, hentikan pemasangan.

Unduh **SHA256SUMS.txt**, **SHA256SUMS.txt.sig**, dan **Bara-Kilat-public.pem** bersama pemasang atau ZIP dari [rilis yang sama](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/latest). Jalankan perintah PowerShell 7 di bawah dalam folder unduhan. Ganti nama pemasang dengan nama ZIP bila perlu. Bandingkan sidik jari kunci dengan salinan tepercaya yang disimpan sebelumnya. Kunci yang baru diambil dari lokasi yang sama dengan paket tidak dapat membuktikan identitas penerbit secara mandiri.

## English

Version 1.26.31 has no Windows Authenticode publisher signature. Windows may display an unknown publisher warning. Check the repository address and verify the files before opening them. Stop if any check fails.

Download **SHA256SUMS.txt**, **SHA256SUMS.txt.sig**, and **Bara-Kilat-public.pem** alongside the installer or portable ZIP from the [same release](https://github.com/luzwaredigigoods-dot/Bara-Kilat/releases/latest). Run the PowerShell 7 commands below in that folder. Substitute the ZIP filename if needed. Compare the public key fingerprint with a trusted copy saved earlier. A key downloaded alongside a package cannot establish publisher identity by itself.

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
