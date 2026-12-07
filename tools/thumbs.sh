#!/bin/bash
# Covers for the Aspire 3:4 clips: grab each frame from the graded 4K excerpt, render Thumb-<clip> -> out/thumb_<clip>.jpg
# usage: tools/thumbs.sh [clip ...]   (run from viral-short/; frames/crops/titles in src/thumbs.json)
set -e; B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
CL="$@"; [ -z "$CL" ] && CL=$(python3 -c "import json;print(' '.join(json.load(open('src/thumbs.json'))))")
for c in $CL; do
  t=$(python3 -c "import json;print(json.load(open('src/thumbs.json'))['$c']['t'])")
  ffmpeg -v error -y -ss $t -i public/sp_${c}_4k.mp4 -frames:v 1 public/res/th_$c.png
  npx remotion still src/index.ts Thumb-$c out/thumb_$c.png --browser-executable=$B --log=error
  ffmpeg -v error -y -i out/thumb_$c.png -q:v 2 out/thumb_$c.jpg && rm out/thumb_$c.png
done
