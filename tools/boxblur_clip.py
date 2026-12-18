"""Campaign layout (Beast Games brief, Sample 3 look): show footage in the middle of a 9:16 frame,
blurred copy above and below, CAPS hook in a black box on top, word-by-word captions on the footage.
Own audio only: no music, no SFX.
usage: python3 tools/boxblur_clip.py <plan.json>
plan: {src, words_json, start, end, hook, out, fix: {old: new}, hl: [words], drop: [[s, e]]}"""
import json, subprocess, sys

p = json.load(open(sys.argv[1]))
S, E = p['start'], p['end']
fix = {k.lower(): v for k, v in p.get('fix', {}).items()}
hl = {w.lower() for w in p.get('hl', [])}
FONT = 'Inter Black'
PRE = p.get('precrop')            # e.g. '1920:820:0:130' to drop baked-in letterbox bars
sw, sh = (int(v) for v in PRE.split(':')[:2]) if PRE else (1920, 1080)
BOX_H = round(1280 * sh / sw / 2) * 2   # footage scaled to 1280 wide, centre 1080 kept
BOX_Y = (1920 - BOX_H) // 2

words = []
for seg in json.load(open(p['words_json'])):
    for s, e, w in seg['w']:
        w = w.strip()
        if s < S or s >= E:
            continue
        key = w.lower().strip('.,!?')
        w = fix.get(key, w)
        if w:
            words.append([s - S, min(e, E) - S, w])
# hold each word until the next one (gap under 0.3 s) so captions do not flicker
for i, w in enumerate(words):
    nxt = words[i + 1][0] if i + 1 < len(words) else E - S
    w[1] = nxt if nxt - w[1] < 0.3 else w[1] + 0.12

def t(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'

def esc(s):
    return s.replace('{', '(').replace('}', ')')

ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,{FONT},64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,3,26,0,2,80,80,{1920 - BOX_Y + 70},1
Style: Cap,{FONT},96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,9,4,8,60,60,{BOX_Y + BOX_H + 60},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,{t(0)},{t(E - S)},Hook,,0,0,0,,{esc(p['hook'].upper())}
"""
for s, e, w in words:
    up = w.upper().strip(',.')
    col = r'\c&H0000E5FF&' if w.lower().strip('.,!?$') in hl or any(c.isdigit() for c in w) else ''
    pop = r'\fscx112\fscy112\t(0,90,\fscx100\fscy100)'
    ass += f'Dialogue: 1,{t(s)},{t(e)},Cap,,0,0,0,,{{{pop}{col}}}{esc(up)}\n'

ass_path = p['out'].rsplit('.', 1)[0] + '.ass'
open(ass_path, 'w').write(ass)

pc = f"crop={PRE}," if PRE else ""
vf = (f"[0:v]{pc}split[a][b];"
      f"[a]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.18[bg];"
      f"[b]scale=1280:{BOX_H},crop=1080:{BOX_H}[fg];"
      f"[bg][fg]overlay=0:{BOX_Y},ass={ass_path},format=yuv420p[v]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(S), '-to', str(E), '-i', p['src'],
                '-filter_complex', vf, '-map', '[v]', '-map', '0:a',
                '-af', 'afade=t=out:st=%.2f:d=0.15' % (E - S - 0.15),
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-c:a', 'aac', '-b:a', '192k', p['out']], check=True)
print(p['out'])
