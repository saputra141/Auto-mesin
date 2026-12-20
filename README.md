# Auto Mesin

Installer lintas platform untuk menyiapkan workstation kreatif dan otomasi.

## Yang dipasang
- Blender (3D, animasi, rendering)
- FFmpeg (konversi dan pemrosesan video)
- Python 3 + pip
- Git
- Node.js + npm
- Visual Studio Code (Windows/Linux bila tersedia)

> Installer memasang aplikasi ke mesin yang menjalankannya. Binary aplikasi besar tidak disimpan di repo GitHub.

## Windows 10/11
Buka PowerShell (Administrator):
```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\install\windows.ps1
```

## Linux / Cloud Server (Ubuntu/Debian)
```bash
chmod +x install/linux.sh
./install/linux.sh
```

## Android (Termux)
```bash
chmod +x install/termux.sh
./install/termux.sh
```
Tool command-line dipasang native. Blender tidak tersedia sebagai aplikasi native Termux yang didukung. Untuk mencoba Blender Linux melalui Ubuntu/proot:
```bash
bash install/termux-ubuntu-blender.sh
```
Blender GUI memerlukan lingkungan grafis Linux/VNC/X11 yang kompatibel; performa bergantung perangkat. Rendering berat lebih cocok di server.

## Verifikasi
```bash
blender --version
ffmpeg -version
python3 --version
git --version
node --version
npm --version
```

## Catatan
- Skrip tidak mengunduh model AI, checkpoint, atau aset berlisensi.
- Tinjau skrip sebelum menjalankan; instalasi memerlukan internet dan ruang disk.
- Linux installer memakai apt dan meminta sudo.


## Gemini Video Skill + Auto Mesin renderer

The repository now includes a starter Gemini Skill and an MCP renderer:
- `gemini-skill/SKILL.md`: creative director instructions for Gemini.
- `engine/server.py`: MCP tools `engine_status` and `render_video`.
- `engine/Dockerfile`: container image with FFmpeg.
- `GEMINI-CONNECTION.md`: setup and security notes.

The starter renderer currently creates kinetic-typography MP4 videos from scenes. It is not yet a full AI video generator and does not yet render animated stickman/cartoon/realistic footage. The Gemini Skill cannot execute code by itself; direct control requires Gemini Connected Apps/MCP availability and a securely hosted MCP server. See the connection guide before deployment.
