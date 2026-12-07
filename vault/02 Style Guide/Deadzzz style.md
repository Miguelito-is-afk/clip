# Deadzzz style (deadzzzshorts presets)

Source packs (user, Dec 2026): EDITING PACK CCs (GOLD / PERFECT / QUALITY .ffx), SE Speed Edits (cc.xml, text_anim.xml),
poori pack, vipfx pack (texts xml, snow overlay, Lemon Milk).

## What the packs contain
- GOLD_CC.ffx (After Effects): Sapphire S_Sharpen, BCC Brightness-Contrast, BCC Unsharp Mask, BCC Fast Film Glow.
- PERFECT_CC.ffx: S_Sharpen, Exposure, Hue/Saturation, BCC Unsharp Mask, 4-Color Gradient, Magic Bullet Looks.
- QUALITY_CC.ffx: PERFECT without the gradient. All three need AE + paid plugins: approximated, not run.
- SE cc.xml (Alight Motion): highlights 1.19 / shadows 0.88, white->black gradient 25 %, soft-light colourize
  (hue 62, sat 0.40, desaturated), blurred +0.5 exposure circle, two horizontal 900 % stretch streak layers (add), flicker 4.37 Hz.
- vipfx texts: LEMONMILK, white bevel, blue #0088FF edge glow (0.19 + 0.81), black drop shadow (5,2 @ 65 %), 5 % spacing.
  Animations: pop up (elastic scale 1.05 -> 1.39), scale up/down (0.9 -> 1.48 -> 0.93), fade + letter reveal,
  colour change (orange -> yellow -> green), money pop-up (yellow, elastic 2.2 -> 1.4), wave warp, turbulence texture.
- SE text_anim: LEMONMILK Bold Italic, 3 % spacing, words in one at a time ~0.18 s apart, deep glow.
- poori: speed-edit transitions (motion blur, tile, shake, swing, random displace, streaks). For montages only.
- Snow overlay: 854x480 30 fps 10 s (soft if used full-frame).

## How it is built here
- Guess.tsx `style: 'deadzzz'`: Lemon Milk caps, neon same-colour glow, word pop-in, 3-word lines, coloured key words.
- tools/grade_se.sh: curve (hi 1.19 / sh 0.88), warm soft-light colourize 35 %, soft glow, horizontal highlight streaks, sharpen.

## Podcast use (IShowSpeed x Aspire, Dec 2026)
- `plan_sp.py` makes `<id>dz` copies of every VverPaldo cut: same scenes/music/SFX/logo, Lemon Milk hook at **46 px**
  (54 wraps to 3 lines in a 1000 px band), capSize 60, 3-word lines, per-clip `capHl`.
- Source: `tools/grade_se.sh <raw> public/sp_<clip>_se.mp4 14`.
- vipfx falling-snow overlay (`res/r_snow.mp4`) as `ov` extras every 300 frames over the box, screen blend at 40 %.
- Hooks use plain ASCII (`...`, `'`): Lemon Milk has no curly quote / ellipsis glyphs.
