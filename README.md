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
