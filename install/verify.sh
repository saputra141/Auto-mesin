#!/usr/bin/env bash
set +e
for cmd in blender ffmpeg python3 python git node npm; do
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "FOUND: $cmd"
    "$cmd" --version 2>&1 | head -n 1
  else
    echo "MISSING: $cmd"
  fi
done
