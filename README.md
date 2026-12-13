# Telegram Sticker & Emoji Converter

A universal, cross-platform tool (Windows, macOS, Linux) to convert videos into Telegram-ready VP9 `.webm` stickers and custom emojis.

## Features

- **Telegram Spec Compliant**: VP9 (`libvpx-vp9`), `yuva420p` alpha support, 30 FPS, max 2.99s duration, no audio, auto-scaled to **512px** (Sticker) or **100×100** (Emoji).
- **Auto Bitrate Compression**: Automatically steps down bitrate (`400k` → `100k`) so outputs stay under Telegram's **256 KB** limit.
- **Universal Web UI**: Zero-dependency Python local web app with drag-and-drop support.
- **Auto Dependency Installer**: Checks for `FFmpeg`, `Python`, and `Node.js`, and installs missing tools automatically for your OS.

## Quick Start

### Universal UI (Windows, macOS, Linux)

- **Windows**: Double-click `launch-windows.bat` (or run `python sticker_converter_ui.py`)
- **macOS / Linux**: Run `./launch-unix.sh` (or `python3 sticker_converter_ui.py`)

### Windows PowerShell Scripts

- **CLI batch converter**: `.\convert-to-telegram-stickers.ps1`
- **WinForms UI**: `.\sticker-converter-ui.ps1`

## Promotional Video

The Remotion source for the promotional video lives in `promo/`. To re-render `promo/out/promo.mp4`:

```bash
cd promo
npm install
npx remotion render Promo out/promo.mp4
```
