#!/data/data/com.termux/files/usr/bin/bash
set -Eeuo pipefail
echo "== Auto Mesin: Android Termux setup =="
pkg update -y
pkg upgrade -y
pkg install -y python git nodejs ffmpeg clang make cmake pkg-config rust
python -m pip install --upgrade pip
echo
echo "Tool command-line selesai dipasang."
echo "Blender tidak tersedia sebagai aplikasi native Termux yang didukung."
echo "Untuk mencoba Blender Linux melalui Ubuntu/proot, jalankan:"
echo "  bash install/termux-ubuntu-blender.sh"
