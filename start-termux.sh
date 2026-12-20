#!/data/data/com.termux/files/usr/bin/bash
set -Eeuo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO_DIR"

if [ ! -x ".venv/bin/python" ]; then
  echo "Auto Mesin belum diinstal. Jalankan: bash install/termux.sh"
  exit 1
fi

export AUTO_MESIN_HOME="${AUTO_MESIN_HOME:-$HOME/auto-mesin-data}"
export MCP_HOST="127.0.0.1"
export MCP_PORT="${MCP_PORT:-8000}"

echo "Auto Mesin berjalan di Android."
echo "MCP lokal: http://127.0.0.1:$MCP_PORT"
echo "Tekan CTRL+C untuk menghentikan server."
exec .venv/bin/python engine/server.py
