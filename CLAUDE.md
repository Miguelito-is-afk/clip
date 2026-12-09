# Clip editing system

Vertical Reels/TikTok/Shorts edits (streams, podcasts, stand-up). Remotion 4.0.538 (pinned, both folders) + Python/ffmpeg.
Full spec, every style and the clip-picking rules: `CLONE_PROMPT.md`. Default style: **VverPaldo** unless another is named.
Style notes for reference: `vault/02 Style Guide/`.

## Layout
- `viral-short/src/Guess.tsx` main edit template. Edits load from `vp.cfg.json` (VverPaldo), `sb.cfg.json` (plan_sb2.py), `jo.cfg.json` (plan_jo.py / fulltrack.py); scene data from `edits.gen.json`. Composition id: `Guess-<edit>`.
- `viral-short/public/res/` per-edit assets (gitignored). Rebuild: `tools/get_resources.sh` then `tools/build_res.sh`.
- `tools/`: transcribe.py, cuts.py, lag.py, peaks.py, viral_score.py (0-100 heuristic: hook, hype words, loud peaks, pace, length), grade.sh (CapCut 4K look, source only), export.sh, build_res.sh.

## Deadzzz style (only when asked by name)
From the deadzzzshorts preset packs (vipfx texts, SE Speed Edits cc.xml + text_anim.xml; notes in `vault/02 Style Guide/Deadzzz style.md`).
- Cfg: `style: 'deadzzz'`, `noSkull: true`, `capChunk: 3`, `capHl: {word: colour}` (key = lowercase word, no punctuation), `hl` for hook words.
- Text: Lemon Milk Bold caps (`public/res/LEMONMILK-Bold.otf`), 5 % spacing, white with white neon glow, key words in
  blue #2E9BFF / green #3BE83B / magenta #E81CE8 / red #FF1A1A / orange #FFB020 with same-colour glow, dark drop shadow,
  elastic pop-in per word (1.39 -> 1). Captions build word by word in 3-word lines.
- Grade: `tools/grade_se.sh` on the source (instead of grade.sh).
- v2 (current, user ref): split-screen template `src/Deag.tsx` with the 11 deagzzz text styles (`src/deag/`), planner `plan_dg.py`,
  timelines in `src/dg.gen.json`, render `Deag-<edit>`. Notes: `vault/02 Style Guide/Deadzzz style.md`, `Deagzzz text styles.md`.

## Render (one clip at a time, 4 cores)
```
cd viral-short
npx remotion render src/index.ts Guess-<edit> out/<edit>.mp4 --browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell --concurrency=4 --x264-preset=veryfast --crf=14
../tools/export.sh out/<edit>.mp4 out/<edit>_final.mp4
```

## Working rules
- Reply in short, plain caveman sentences.
- Commit and push after every change. Never commit source footage (*.mp4 is gitignored).
- Send each video with its title and description in code blocks.
- Show a plan per clip before rendering when asked.
- No paid APIs; ask before installing anything new.
