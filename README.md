# Telegram Sticker & Emoji Converter

A universal, cross-platform tool (Windows, macOS, Linux) to convert videos into Telegram-ready VP9 `.webm` stickers and custom emojis.

## Features

- **100% Browser Web App (GitHub Pages)**: Convert videos directly in your browser with FFmpeg.wasm — no installation required (`docs/index.html`).
- **Telegram Spec Compliant**: VP9 (`libvpx-vp9`), `yuva420p` alpha support, 30 FPS, max 2.99s duration, no audio, auto-cropped from any aspect ratio (horizontal or vertical) to **512×512** (Sticker) or **100×100** (Emoji).
- **Auto Bitrate Compression**: Automatically steps down bitrate (`400k` → `100k`) so outputs stay under Telegram's **256 KB** limit.
- **Universal Desktop Web UI**: Zero-dependency Python local web app with drag-and-drop support.
- **Auto Dependency Installer**: Checks for `FFmpeg`, `Python`, and `Node.js`, and installs missing tools automatically for your OS.

## Quick Start

### Web App (No Install)

Open the GitHub Pages app at:
`https://rmanmetaverse.github.io/Telegram-Video-Sticker-Converter/`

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
