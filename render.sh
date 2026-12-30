#!/usr/bin/env bash
set -euo pipefail
mkdir -p output
opts=()
if [[ -n "${BROWSER_BIN:-}" ]]; then opts+=(--browser-executable="$BROWSER_BIN"); fi
node_modules/.bin/remotion render src/index.tsx Abadco output/visual.mp4 --public-dir=abadco/assets --muted --crf=16 --jpeg-quality=96 --concurrency=3 --overwrite "${opts[@]}" "$@"
ffmpeg -loglevel error -y -i output/visual.mp4 -i abadco/assets/mix.wav -c:v copy -c:a aac -b:a 256k -movflags +faststart output/abadco-case-study-1080p.mp4
