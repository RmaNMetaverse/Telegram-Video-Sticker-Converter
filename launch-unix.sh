#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if command -v python3 >/dev/null 2>&1; then
  exec python3 "$SCRIPT_DIR/sticker_converter_ui.py"
fi

echo "Python 3 not found. Attempting to install Python 3..."
OS_NAME="$(uname -s)"

if [ "$OS_NAME" = "Darwin" ]; then
  if command -v brew >/dev/null 2>&1; then
    brew install python
  else
    echo "Homebrew not found. Installing Homebrew or download Python from https://www.python.org/downloads/macos/"
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    brew install python
  fi
elif [ "$OS_NAME" = "Linux" ]; then
  if command -v apt-get >/dev/null 2>&1; then
    sudo apt-get update && sudo apt-get install -y python3
  elif command -v dnf >/dev/null 2>&1; then
    sudo dnf install -y python3
  elif command -v pacman >/dev/null 2>&1; then
    sudo pacman -S --noconfirm python
  elif command -v zypper >/dev/null 2>&1; then
    sudo zypper install -y python3
  else
    echo "Unsupported package manager. Please install python3 manually."
    exit 1
  fi
else
  echo "Unsupported OS: $OS_NAME"
  exit 1
fi

exec python3 "$SCRIPT_DIR/sticker_converter_ui.py"
