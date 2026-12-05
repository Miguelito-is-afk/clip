#!/bin/bash
# CapCut "4K filter" look, applied to the SOURCE only (skip when told "no filters"):
# soft-light glow (gblur 14 @ 24.5 %), unsharp 1.74 then 0.79, contrast 1.11, saturation 1.26, gentle S-curve, 8000 K.
# usage: tools/grade.sh <in.mp4> <out.mp4>   (audio copied untouched)
set -e; IN="$1"; OUT="$2"
ffmpeg -v error -y -i "$IN" -filter_complex "[0:v]format=gbrp,split[a][b];[b]gblur=sigma=14[g];[a][g]blend=all_mode=softlight:all_opacity=0.245,\
unsharp=5:5:1.74,unsharp=5:5:0.79,eq=contrast=1.11:saturation=1.26,curves=all='0/0 0.25/0.23 0.75/0.77 1/1',colortemperature=temperature=8000,format=yuv420p[v]" \
  -map "[v]" -map 0:a? -c:v libx264 -preset veryfast -crf 14 -c:a copy "$OUT"
