# Auto Mesin - Windows installer
$ErrorActionPreference = "Stop"
Write-Host "== Auto Mesin: Windows setup ==" -ForegroundColor Cyan
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
  throw "winget tidak ditemukan. Install/Update App Installer dari Microsoft Store, lalu ulangi."
}
$packages = @(
  "BlenderFoundation.Blender",
  "Gyan.FFmpeg",
  "Python.Python.3.12",
  "Git.Git",
  "OpenJS.NodeJS.LTS",
  "Microsoft.VisualStudioCode"
)
foreach ($id in $packages) {
  Write-Host "Installing $id ..."
  winget install --id $id --exact --silent --accept-package-agreements --accept-source-agreements
  if ($LASTEXITCODE -ne 0) { Write-Warning "Pemasangan $id gagal atau perlu tindakan manual." }
}
Write-Host "Selesai. Tutup dan buka kembali terminal, lalu verifikasi versi aplikasi." -ForegroundColor Green
