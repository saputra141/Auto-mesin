#!/data/data/com.termux/files/usr/bin/bash
set -Eeuo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"

echo "== Auto Mesin: instalasi Android Termux =="
pkg update -y
pkg upgrade -y
pkg install -y python python-pillow git ffmpeg clang make pkg-config rust

echo
echo "== Menyiapkan virtual environment =="
python -m venv --system-site-packages .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r engine/requirements.txt

echo
echo "== Instalasi selesai =="
echo "Jalankan mesin dengan:"
echo "  bash start-termux.sh"
echo
echo "Catatan: renderer saat ini membuat MP4 teks/typography per-scene."
echo "Stickman, kartun, video realistis, dan Blender belum menjadi renderer aktif."
