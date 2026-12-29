#!/usr/bin/env bash
set -euo pipefail

ARCH="$(uname -m)"
[ "$ARCH" = "x86_64" ] && ARCH="amd64"

ZIP_NAME="wakatime-cli-darwin-${ARCH}.zip"
BIN_NAME="wakatime-cli-darwin-${ARCH}"
ZIP_SRC="$HOME/Downloads/$ZIP_NAME"
WAKA_DIR="$HOME/.wakatime"

[ -f "$ZIP_SRC" ] || { echo "error: $ZIP_SRC not found" >&2; exit 1; }

mkdir -p "$WAKA_DIR"

# Unlock any previously locked files so moving to Trash succeeds
chflags -R nouchg "$WAKA_DIR" 2>/dev/null || true

# Move existing contents (including dotfiles) to Trash if directory is non-empty
shopt -s nullglob dotglob
existing=("$WAKA_DIR"/*)
if [ ${#existing[@]} -gt 0 ]; then
  mv "${existing[@]}" "$HOME/.Trash/"
fi
shopt -u nullglob dotglob

cp "$ZIP_SRC" "$WAKA_DIR/"
cd "$WAKA_DIR"
unzip -oq "$ZIP_NAME"
rm -f "$ZIP_NAME"

xattr -d com.apple.quarantine "$BIN_NAME" 2>/dev/null || true
chmod 555 "$BIN_NAME"
chflags uchg "$BIN_NAME"
