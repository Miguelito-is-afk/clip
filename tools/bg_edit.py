"""Beast Games campaign edit (Sample 3 layout): 1080x1920, blurred copy of the footage as the background,
16:9 footage in the middle, a caps hook in a black box at the top, coloured word-by-word captions on the footage.
usage: python3 tools/bg_edit.py <cfg.json> <out.mp4>
cfg: {src, t0, t1, hook: [lines], hookHl: [words], words: [[s, e, text], ...] (source times),
      hl: {word: colour}, chunk: 3}
"""
import json, subprocess, sys, os

cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
t0, t1 = cfg['t0'], cfg['t1']
W, H = 1080, 1920
VW, VH = 1080, 729            # crop 1600x1080 of the 1920x1080 source, scaled
VY = (H - VH) // 2 + 40       # footage top
YEL = '&H004AE1FF&'           # #FFE14A in ASS BGR

def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'

def col(hexrgb):
    r, g, b = hexrgb[1:3], hexrgb[3:5], hexrgb[5:7]
    return f'&H00{b}{g}{r}&'.upper().replace('&H00', '&H00')

ass = [
 '[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {W}', f'PlayResY: {H}', 'WrapStyle: 2', '',
 '[V4+ Styles]',
 'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
 # hook: white caps on an opaque black box (BorderStyle 3)
 'Style: Hook,Inter Black,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,3,22,0,8,90,90,0,1',
 'Style: Cap,Inter Black,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,7,3,2,60,60,0,1',
 '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']

# hook, whole clip, sits in the band above the footage
hl = {w.strip('.,?!\'"').upper() for w in cfg.get('hookHl', [])}
def hookline(line):
    return ' '.join(f'{{\\c{YEL}}}{w}{{\\c&H00FFFFFF&}}' if w.strip('.,?!\'"').upper() in hl else w for w in line.upper().split())
hook = '\\N'.join(hookline(l) for l in cfg['hook'])
ass.append(f'Dialogue: 1,{ts(0)},{ts(t1 - t0)},Hook,,0,0,0,,{{\\an8\\pos({W//2},{VY - 230})\\fad(0,0)}}{hook}')

# captions: chunks of N words, the word being said lights up (yellow / its own colour), pop-in scale on each word
words = [w for w in cfg['words'] if w[1] > t0 and w[0] < t1]
N = cfg.get('chunk', 3); capHl = {k.lower(): v for k, v in cfg.get('hl', {}).items()}
chunks, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) == N or w[2].rstrip().endswith(('.', '?', '!', ',')):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
CY = VY + VH + 130
for ci, ch in enumerate(chunks):
    end_chunk = ch[-1][1]
    nxt = chunks[ci + 1][0][0] if ci + 1 < len(chunks) else None
    hold = min(end_chunk + 0.35, nxt) if nxt is not None else end_chunk + 0.5
    for i, w in enumerate(ch):
        s = w[0]; e = ch[i + 1][0] if i + 1 < len(ch) else hold
        parts = []
        for j, x in enumerate(ch):
            txt = x[2].strip().upper()
            key = x[2].strip().lower().strip('.,?!\'"')
            if j == i:
                c = col(capHl[key]) if key in capHl else YEL
                parts.append(f'{{\\c{c}\\fscx118\\fscy118\\t(0,90,\\fscx100\\fscy100)}}{txt}{{\\c&H00FFFFFF&\\fscx100\\fscy100}}')
            elif j < i or True:
                parts.append(txt)
        ass.append(f'Dialogue: 2,{ts(s - t0)},{ts(e - t0)},Cap,,0,0,0,,{{\\an2\\pos({W//2},{CY})}}' + ' '.join(parts))

assf = out.rsplit('.', 1)[0] + '.ass'
open(assf, 'w').write('\n'.join(ass) + '\n')

fc = (f'[0:v]crop=1600:1080:160:0,scale={VW}:{VH},setsar=1,split[a][b];'
      f'[a]scale=-2:{H},crop={W}:{H},gblur=sigma=40,eq=brightness=-0.12:saturation=1.1[bg];'
      f'[bg][b]overlay=0:{VY},ass={assf}[v]')
cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(t0), '-to', str(t1), '-i', cfg['src'], '-filter_complex', fc,
       '-map', '[v]', '-map', '0:a', '-af', 'afade=t=in:d=0.05', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14',
       '-c:a', 'aac', '-b:a', '192k', out]
subprocess.run(cmd, check=True)
print(out)
