#!/bin/bash
# Copy what an edit uses from public/resources/EDITING RESOURCES into viral-short/public/res/.
# SFX: trim leading silence, loudnorm to -16 LUFS -> r_<name>.mp3 (+ the default names Guess.tsx plays).
set -e; cd "$(dirname "$0")/.."
R="public/resources/EDITING RESOURCES"; O=viral-short/public/res; mkdir -p "$O"
sfx() { ffmpeg -v error -y -i "$R/$2" -af "silenceremove=start_periods=1:start_threshold=-50dB,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -b:a 192k "$O/r_$1.mp3"; }
sfx flash "camera flash sfx.mp3";   sfx camflash "camera flash.mp3"
sfx shock "shock sfx.mp3";          sfx rizz "rizz sfx.mp3"
sfx riser "riser sfx.mp3";          sfx pop "pop-mouth-pop-bottle.mp3"
sfx ding "ding sfx.mp3";            sfx money "money sfx.mp3"
sfx fah "fahhh sfx.mp3";            sfx wow "anime-wow-sound-effect.mp3"
sfx huh "ceeday-huh-sound-effect (1).mp3"; sfx aww "studio-audience-awwww-sound-fx.mp3"
sfx awk "akward sfx.mp3";           sfx ayo "BGSONGS/ayo-wtf-meme-sound-effect.mp3"
sfx correct "correct sfx.mp3";      sfx suspense "sudden-suspense-sound-effect.mp3"
sfx swoosh "swoosh-sound-effects (1).mp3"; sfx camnice "camera nice.mp3"
# default names the Guess template plays
for p in flash:flash shock:shock rizz:rizz riser:riser pop:pop ask:ding whoosh:swoosh popecho:pop; do
  n=${p%%:*}; s=${p##*:}; case $n in ask|whoosh|popecho) cp "$O/r_$s.mp3" "$O/s_$n.mp3";; *) cp "$O/r_$s.mp3" "$O/$n.mp3";; esac; done
# overlays
cp "$R/OVERLAYS/green flash.mp4" "$O/r_gflash.mp4"; cp "$R/OVERLAYS/money cash falling.mp4" "$O/r_cash.mp4"
# emojis
cp "$R/laugh.png" "$O/e_laugh.png"; cp "$R/crying sob.png" "$O/e_sob.png"; cp "$R/think.png" "$O/e_think.png"
cp "$R/skull.png" "$O/e_skull.png"; cp "$R/skull.png" "$O/skull.png"; cp "$R/mending-heart_2764-fe0f-200d-1fa79.png" "$O/e_heart.png"
# songs
cp "$R/BGSONGS/Trevor Lawrence Audios/Say Goodbye - Lodoni.mp3" "$O/goodbye.mp3"; cp "$R/BGSONGS/yung kai - blue (Lyrics).mp3" "$O/blue.mp3"
# fonts
cp public/fonts/Montserrat-Black.woff2 "$O/Montserrat-Black.woff2"; cp public/fonts/inter-latin-700-normal.woff2 "$O/Inter-Bold.woff2"
cp public/fonts/LEMONMILK-Bold.otf "$O/LEMONMILK-Bold.otf"
echo "res ok: $(ls "$O" | wc -l) files"
