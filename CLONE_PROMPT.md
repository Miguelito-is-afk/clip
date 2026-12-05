# Clone prompt: video-editing system + styles (VverPaldo default)

Paste everything below the line into a new Claude Code session on a repo you control.

---

You are setting up my short-form video editing system: vertical Reels/TikTok/Shorts edits of streams, podcasts and stand-up, built with Remotion (React) plus Python/ffmpeg tools. Rebuild it exactly as described, then confirm with one test render.

## 1. Source
- Repo: `revwhoprick1-ship-it/Me-editing`.
  - The current branch has a clean base: `src/` (empty `Main` comp), `tools/` and `public/` assets.
  - The full old system is in git history at commit **`b80de67`**. Restore what you need with `git show b80de67:<path>` (or `git checkout b80de67 -- <path>`) instead of rewriting it.
- Restore these from `b80de67`:
  - `viral-short/src/Guess.tsx`: the main edit template.
    - Box layout and tall vertical box (`boxTop`/`boxBottom`).
    - Intro box-open, one-word captions (`capCycle`, `capPill`, `capChunk`), top hook text with skull.
    - Tints, punch-ins, blowouts, black flash, streaks.
    - Extras (png/ov/sfx/txt), per-edit `sfxSwap`, `full` mode, `steady`, `noFocus`.
  - `viral-short/src/Root.tsx`, `viral-short/src/index.ts`, `viral-short/package.json`, `viral-short/tsconfig.json`.
  - `viral-short/fulltrack.py`: head-tracked 9:16 crop, zoom fixed at 1.0.
  - `viral-short/plan_sb2.py`: vertical-box planner with resource SFX and framings.
  - `viral-short/plan_jo.py`: stand-up planner with snap, pause tightening and laugh caps.
  - `src/jorho/kit.tsx` and the files in `public/sfx/` named `jorho-*`.
  - `vault/02 Style Guide/*.md`, for reference.
  - Leave out campaign notes, title logs and research.
- Packages:
  - Install with `npm ci` at the root and in `viral-short`. Pin Remotion to **4.0.538** in both folders, or the renderer breaks.
  - Python: `faster-whisper`, `opencv-python-headless`, `numpy`, `gdown`.
  - System: ffmpeg with libass. Chromium for Remotion is at `/opt/pw-browsers/...chrome-headless-shell` (pass `--browser-executable`).
- Assets:
  - `public/sfx`, `public/music`, `public/fonts` and `public/emoji` are in the repo.
  - My EDITING RESOURCES folder (songs, SFX, overlays, emoji PNGs) is not: run `tools/get_resources.sh`. Copy what an edit uses into `viral-short/public/res/`:
    - SFX: loudnorm -16 LUFS and trim leading silence, named `r_<name>.mp3`.
    - Overlays: `r_gflash.mp4`, `r_cash.mp4`.
    - Emojis: `e_laugh`, `e_sob`, `e_think`, `e_skull`, `e_heart` (`.png`).
    - Songs: Say Goodbye, Blue.
    - Fonts: Montserrat-Black and Inter-Bold `.woff2`.
- Tools in `tools/`:
  - `transcribe.py`: word-level faster-whisper `small.en`.
  - `cuts.py`: scene-cut times.
  - `lag.py`: share of frozen frames.
  - `peaks.py`: loudest moments.
  - `export.sh`: 1080x1920 H.264 High, constant 30 fps, 12 Mbps, AAC 128k 48 kHz, two-pass loudnorm to -14 LUFS / -1.5 dBTP, faststart, metadata stripped.
- Render fast: `--concurrency=4 --x264-preset=veryfast --crf=14`, then `tools/export.sh`. Render one clip at a time on 4 cores (two at once ran out of memory).

## 2. Default style: VverPaldo (use unless I name another)
- **Frame:** black 1080x1920, video box y 417–1494 (square). A vertical version uses a tall box at y 250–1900 with the hook in the black band above.
- **Intro:** the box opens from 609/1308 to its full size over 24 frames, starting blown-out with a horizontal smear. Speech is on frame 1.
- **Top hook:**
  - Font: Montserrat 700, 58 px, white, sitting on the box, ending in the 💀 skull PNG.
  - One key word in colour: red `#FF2A2A` for a twist, green `#58EE28` for money or something good.
  - Voice: curious and specific, a number or twist that is true to the footage. Never reuse a hook.
- **Captions:**
  - One word at a time, exactly on the word, and off the screen when the word ends.
  - Montserrat 800, 68 px, white with a 7 px black stroke, 2-frame horizontal smear on entry, y ≈ 1060.
  - Swears get starred.
- **Structure:** the hook is the payoff line, then a hard cut with a 2-frame white flash and flash SFX into the story told in order. The story ends right before the hook line so the clip loops. 15–30 s.
- **Camera:**
  - Cut to whoever is talking.
  - Punch-ins (1.13×, pop SFX) on key words.
  - Hold each framing at least 0.4 s.
- **Effects:**
  - Green tint (rizz SFX, a riser 10 frames before the first one) and red tint (shock SFX).
  - White blow-out (flash), black flash, motion-streak cuts.
  - Something changes about every 3 s.
- **Grade:** CapCut "4K filter" look on the source only:
  - Soft-light glow: gblur 14 at 24.5 %.
  - Unsharp 1.74 then 0.79.
  - Contrast 1.11, saturation 1.26, gentle S-curve, 8000 K.
  - Skip the grade when I say "no filters".
- **Sound:**
  - Say Goodbye under the clip, 10–12 dB below the voices.
  - One SFX per 5-frame window.
  - Final mix -14 LUFS.
- **Engagement:**
  - End with a comment question pop-up (think emoji and a ding) inside the video, above the captions.
  - Never in the bottom bar, never tilted, no arrows or circles pointing at app UI.
- **Cut rules:**
  - Never cut a line: start before the first word and end at a pause of 0.35 s or more.
  - Snap cuts onto the source's own camera cuts, with no slivers under 0.5 s.
  - Trim pauses over 0.6 s down to 0.3 s and cap laughs at 1.5 s.
  - No face blur, ever.

## 3. Other styles (only when I ask for them by name)
- **VverPaldo narrator:** a pitched-up AI narrator line opens the clip (2.5–3.7 s) over fast cuts, source muted under it. Whoosh on every cut. ALL CAPS captions (weight 900, size 80, 10 px stroke) cycling cyan `#2EE8F2`, green `#3BE83B`, yellow `#FFE14A`, white.
- **VverPaldo meme:**
  - Freeze-frame push-ins with a vine boom.
  - Stuttered punchline (2–3 hits, each zooming 1.0 → 1.22 → 1.44, white flash, shake).
  - Muted slow-mo.
  - Meme SFX. Never fake what anyone said.
- **Jorho:**
  - Same box as VverPaldo, no skull PNG. The top line is a sentence-case meme take ending in a 💀 emoji.
  - Captions in random colours (yellow `#F9FC35`, cyan `#21F5E6`, green `#58EE28`, white).
  - A ting at frame 0.
  - White 11-frame strobe used as the cut, with a camera-flash SFX.
  - Green tint rgb(167,234,4) at 62 % with a swish; red tint silent.
  - Hard cuts between wide and tight (about 1.6×), no animated zooms, no grade.
  - Blue (yung kai) about 10 dB under the voice.
- **YoungLA reference:**
  - Square box on a light-grey `#EEF2F2` frame, black Inter 50 px hook line above it, static from frame 1.
  - Small coloured one-word captions with no pill.
  - Red flashes on key words, zoom fixed at 1.0.
- **Plain vertical:** full 9:16 head-tracked crop with plain captions only. No grade, hook, flashes or SFX.
- **Card-break vertical (streams with a hosts cam over a card cam):**
  - Tall box with three framings: wide (hosts and card), people (1.33×), card (1.5× or 2× on the card for reveals).
  - The host's face and name must be on screen in the first second.
  - Effects follow my EDITING GUIDELINE:
    - A good hit gets the green-flash overlay, money and ding.
    - A meme or bad moment gets a red tint, fah and shock.
    - A riser leads into each reveal and a swoosh plays on every cut.
    - Reaction SFX where they fit: wow, huh, aww, awk, ayo, correct, suspense.
    - Money-fall overlay on the biggest hit.
  - Every overlay and sound comes only from my editing resources.

## 4. Clip-picking defaults
- Pick hype moments, not talking:
  - Rank by hype words, hit words and loudness peaks (`tools/peaks.py`).
  - Check each window with `tools/lag.py` and skip anything over about 20 % repeated frames.
  - Look at frames as well as the transcript.
- Captions and hooks:
  - Never put words in anyone's mouth; fix misheard captions.
  - The hook names the viewer's niche when it helps.
  - Descriptions are unique, in my own words, and carry every campaign tag, hashtag and required phrase word for word.

## 5. Working rules
- Reply in short, plain "caveman" sentences.
- Commit and push after every change.
- Send each video with its title and description in code blocks.
- Show a plan for each clip before rendering when I ask for one.
- Don't use paid APIs or install things without asking. Never commit source footage.

Finish by rendering a 5-second VverPaldo test clip from any footage I give you and send it to me.
