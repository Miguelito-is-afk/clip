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

## Deagzzz v2 (user ref gm2_please_v5.mp4, Dec 2026) — `src/Deag.tsx` + `src/deag/DText.tsx`, planner `viral-short/plan_dg.py`
- Split screen: facecam on top (0-860), gameplay below, thin white seam. Captions sit on the seam.
- Text: the 11 deagzzz styles from `Deagzzz text styles.md` (data in `src/deag/styles.json`), drawn as SVG + filters
  (back shadows, deep glows, under-fill shadow, strokes, gradient fill, evolving fractal noise, bevel, rim).
- Captions: Lemon Milk caps, 1-3 word chunks per clause, words appear when spoken, styles rotate yellow_shine / pink_italic /
  cyan_italic / white_yellow_accent; key lines get split_green_red, flag_tricolor, red_stroke_lime, ending_gold_sweep.
- Callouts in gaps: *ASTERISK* text (money_lime pop, checking_orange_type typed + typing SFX), ending = B&W freeze of the game panel
  + aura_crimson_bevel slam + fah. Pixel hearts that drain (minecraft hit SFX), emoji pops, speed lines, punches, shakes, flashes.
- Full-cam zoom moments (mode 'cam'). Music: Ogryzek - AURA (phonk) very low. Grade: tools/grade_se.sh. Render id `Deag-<edit>`.
