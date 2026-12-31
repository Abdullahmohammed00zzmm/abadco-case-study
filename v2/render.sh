#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p output/v2 v2/cache
unzip -oq Abadco_Case_Study_Part01.zip
unzip -oq Abadco_Case_Study_Part02.zip
unzip -oq Abadco_V2_Direction_Pack.zip -d direction
python3 verify.py
node v2/geometry.mjs
python3 v2/sound.py
python3 v2/assemble.py "$@"
python3 v2/validate.py
python3 v2/continuity.py
for stem in voice effects; do
  ffmpeg -v error -y -i "output/v2/$stem.wav" -c:a flac "output/v2/$stem.flac"
done
