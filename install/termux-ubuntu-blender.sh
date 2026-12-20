#!/data/data/com.termux/files/usr/bin/bash
set -Eeuo pipefail
echo "== Auto Mesin: Ubuntu proot + Blender =="
pkg update -y
pkg install -y proot-distro
if ! proot-distro list | grep -q '^  ubuntu'; then
  echo "Ubuntu belum tersedia pada daftar proot-distro di versi Termux ini." >&2
fi
proot-distro install ubuntu
proot-distro login ubuntu -- bash -lc 'apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y blender ffmpeg python3 python3-pip git nodejs npm'
cat <<'EOF'
Ubuntu dan paket Blender sudah dipasang di lingkungan proot.
Catatan: Blender GUI perlu server grafis Linux/VNC/X11 yang kompatibel.
Tanpa GUI, Blender dapat dipakai untuk tugas background/headless jika build mendukungnya:
  proot-distro login ubuntu -- blender --background --version
EOF
