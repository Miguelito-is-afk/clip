# Clip editing system

Vertical Reels/TikTok/Shorts edits (streams, podcasts, stand-up). Remotion 4.0.538 (pinned, both folders) + Python/ffmpeg.
Full spec, every style and the clip-picking rules: `CLONE_PROMPT.md`. Default style: **VverPaldo** unless another is named.
Style notes for reference: `vault/02 Style Guide/`.

## Layout
- `viral-short/src/Guess.tsx` main edit template. Edits load from `vp.cfg.json` (VverPaldo), `sb.cfg.json` (plan_sb2.py), `jo.cfg.json` (plan_jo.py / fulltrack.py); scene data from `edits.gen.json`. Composition id: `Guess-<edit>`.
- `viral-short/public/res/` per-edit assets (gitignored). Rebuild: `tools/get_resources.sh` then `tools/build_res.sh`.
- `tools/`: transcribe.py, cuts.py, lag.py, peaks.py, grade.sh (CapCut 4K look, source only), export.sh, build_res.sh.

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
