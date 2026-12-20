#!/usr/bin/env bash
set -Eeuo pipefail
echo "== Auto Mesin: Linux / Ubuntu / Debian setup =="
if ! command -v apt-get >/dev/null 2>&1; then
  echo "Installer ini mendukung distro berbasis Debian/Ubuntu (apt)." >&2
  exit 1
fi
sudo apt-get update
sudo apt-get install -y blender ffmpeg python3 python3-pip python3-venv git nodejs npm
if apt-cache show code >/dev/null 2>&1; then
  sudo apt-get install -y code || true
else
  echo "VS Code tidak tersedia dari repo apt aktif; lewati (opsional)."
fi
echo "Selesai. Periksa: blender --version; ffmpeg -version; python3 --version; git --version; node --version"
