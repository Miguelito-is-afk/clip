#!/bin/bash
# Revana campaign assembler: your Revana clips + hook text + full 2 s "Made with Revana" bumper -> 1080x1920 post.
# Rules (campaign guide): footage must be made in Revana; bumper is the full 2 s at the end; total >= 10 s.
# usage: tools/revana.sh <out.mp4> "<hook text or ->" <music.mp3|-> <clip1.mp4> [clip2.mp4 ...]
#   hook text shows on the first 3 s ("\n" for a line break). music plays through the bumper.
# Bumper: viral-short/public/res/revana/Made-with-Revana.mp4 (gitignored; get it from
#   https://revana.cosmic-brook-7954.chatgpt.site/Made-with-Revana.mp4?v=2)
set -e
OUT="$1"; HOOK="$2"; MUSIC="$3"; shift 3
D="$(cd "$(dirname "$0")/.." && pwd)"
BUMP="$D/viral-short/public/res/revana/Made-with-Revana.mp4"
FONT=/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf
[ -f "$BUMP" ] || { echo "missing bumper: $BUMP"; exit 1; }
[ $# -ge 1 ] || { echo "need at least one Revana clip"; exit 1; }
T=$(mktemp -d)
# 1. normalise each clip to 1080x1920 30 fps (crop to fill), drop audio
i=0; LIST=""
for c in "$@"; do
  ffmpeg -v error -y -i "$c" -an -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,format=yuv420p" \
    -c:v libx264 -preset veryfast -crf 14 "$T/c$i.mp4"; LIST="$LIST file '$T/c$i.mp4'\n"; i=$((i+1))
done
printf "$LIST" > "$T/l.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$T/l.txt" -c copy "$T/body.mp4"
BD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$T/body.mp4")
# 2. pad the body (freeze last frame) so body + 2 s bumper >= 10 s
PAD=$(python3 -c "print(max(0, 8.05-$BD))")
VF="tpad=stop_mode=clone:stop_duration=$PAD"
if [ "$HOOK" != "-" ]; then
  printf "%b" "$HOOK" > "$T/hook.txt"
  VF="$VF,drawtext=fontfile=$FONT:textfile=$T/hook.txt:fontsize=64:fontcolor=white:line_spacing=12:text_align=center:borderw=6:bordercolor=black@0.85:x=(w-text_w)/2:y=h*0.16:enable='lt(t,3)'"
fi
ffmpeg -v error -y -i "$T/body.mp4" -vf "$VF" -c:v libx264 -preset veryfast -crf 14 "$T/body2.mp4"
# 3. body + full bumper, then audio (music or silence) over the whole thing
ffmpeg -v error -y -i "$T/body2.mp4" -i "$BUMP" -filter_complex \
  "[1:v]scale=1080:1920,fps=30,setsar=1,format=yuv420p[b];[0:v][b]concat=n=2:v=1:a=0[v]" -map "[v]" -c:v libx264 -preset veryfast -crf 14 "$T/vid.mp4"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$T/vid.mp4")
if [ "$MUSIC" != "-" ]; then
  ffmpeg -v error -y -i "$T/vid.mp4" -i "$MUSIC" -map 0:v -map 1:a -c:v copy -af "afade=t=out:st=$(python3 -c "print($DUR-0.6)"):d=0.6" -t "$DUR" -c:a aac "$T/mix.mp4"
else
  ffmpeg -v error -y -i "$T/vid.mp4" -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -c:v copy -t "$DUR" -c:a aac "$T/mix.mp4"
fi
if [ "$MUSIC" != "-" ]; then "$D/tools/export.sh" "$T/mix.mp4" "$OUT"; else cp "$T/mix.mp4" "$OUT"; fi
echo "done: $OUT ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT") s)"
rm -rf "$T"
