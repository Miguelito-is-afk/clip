#!/bin/bash
# "SE Speed Edits CC" look (Alight Motion cc.xml) for the Deadzzz style, on the SOURCE only. Translated to ffmpeg:
# highlights 1.19 / shadows 0.88 (curve), warm desaturated soft-light colourize (hue 62, sat 0.40), soft bloom (blur + exposure),
# horizontal light streaks from the highlights (900 % stretch, add), then a crisp sharpen like the GOLD/QUALITY CCs.
# usage: tools/grade_se.sh <in.mp4> <out.mp4> [crf]
set -e; IN="$1"; OUT="$2"; CRF="${3:-10}"
ffmpeg -v error -y -i "$IN" -filter_complex "
[0:v]format=gbrp,curves=all='0/0 0.25/0.215 0.5/0.52 0.75/0.82 1/1',split=4[base][tint][glo][st];
[tint]hue=s=0,colorize=hue=62:saturation=0.40:lightness=0:mix=1[tc];
[base][tc]blend=all_mode=softlight:all_opacity=0.35[g1];
[glo]gblur=sigma=14[gl];
[g1][gl]blend=all_mode=softlight:all_opacity=0.25[g2];
[st]curves=all='0/0 0.78/0 1/1',gblur=sigma=90:sigmaV=0.5[streak];
[g2][streak]blend=all_mode=addition:all_opacity=0.35[g3];
[g3]unsharp=5:5:1.3,unsharp=3:3:0.5,eq=contrast=1.05:saturation=1.18:brightness=0.015,format=yuv420p[v]" \
  -map "[v]" -map 0:a? -c:v libx264 -preset medium -crf "$CRF" -c:a copy "$OUT"
