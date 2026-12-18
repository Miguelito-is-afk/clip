"""Campaign layout (Beast Games brief, Sample 3 look): show footage in the middle of a 9:16 frame,
blurred copy above and below, hook on top, word-by-word captions under the footage.
Own audio only: no music, no SFX.
usage: python3 tools/boxblur_clip.py <plan.json>
plan: {src, words_json, start, end, hook, out,
       fix: {old: new}, hl: [words], precrop: 'w:h:x:y',
       hook_emoji: '1f62d',                 # emoji PNG name from public/emoji, drawn after the hook text
       pops: [[time, '1f480'], ...],        # reaction emoji that bounce in above the captions (~1.4 s)
       chunk: 3}                            # words per caption line; spoken word lit yellow
Hook style: sentence case, black text on a white rounded box (native TikTok text look)."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMOJI = os.path.join(ROOT, 'public', 'emoji')
p = json.load(open(sys.argv[1]))
S, E = p['start'], p['end']; D = E - S
fix = {k.lower(): v for k, v in p.get('fix', {}).items()}
hl = {w.lower() for w in p.get('hl', [])}
CHUNK = p.get('chunk', 3)
FONT = 'Inter Black'
HOOK_FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
PRE = p.get('precrop')            # e.g. '1920:820:0:130' to drop baked-in letterbox bars
sw, sh = (int(v) for v in PRE.split(':')[:2]) if PRE else (1920, 1080)
BOX_H = round(1280 * sh / sw / 2) * 2   # footage scaled to 1280 wide, centre 1080 kept
BOX_Y = (1920 - BOX_H) // 2
base = p['out'].rsplit('.', 1)[0]

# ---- words -> timed list
words = []
for seg in json.load(open(p['words_json'])):
    for s, e, w in seg['w']:
        w = w.strip()
        if s < S or s >= E:
            continue
        w = fix.get(w.lower().strip('.,!?'), w)
        if w:
            words.append([s - S, min(e, E) - S, w])
for i, w in enumerate(words):   # hold each word until the next one when the gap is short
    nxt = words[i + 1][0] if i + 1 < len(words) else D
    w[1] = nxt if nxt - w[1] < 0.3 else w[1] + 0.15

# ---- caption lines: break on chunk size or sentence end / pause
lines, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    end_sent = w[2][-1] in '.?!,'
    gap = (words[i + 1][0] - w[1]) if i + 1 < len(words) else 9
    if len(cur) >= CHUNK or end_sent or gap > 0.25:
        lines.append(cur); cur = []
if cur: lines.append(cur)

def t(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'

def esc(s):
    return s.replace('{', '(').replace('}', ')')

def key(w):
    return w.lower().strip('.,!?$"')

ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{FONT},84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,1,8,5,8,50,50,{BOX_Y + BOX_H + 70},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for ln in lines:
    for j, i in enumerate(ln):
        s = words[i][0]; e = words[ln[j + 1]][0] if j + 1 < len(ln) else words[i][1]
        parts = []
        for k in ln:
            txt = esc(words[k][2].upper().rstrip(',.'))
            if k == i:
                parts.append(r'{\c&H0000E5FF&\fscx108\fscy108}' + txt + r'{\r}')   # spoken word: yellow
            elif k < i or True:
                c = r'{\c&H0000E5FF&}' if (key(words[k][2]) in hl and k < i) else ''
                parts.append(c + txt + (r'{\r}' if c else ''))
        pop = r'{\fscx90\fscy90\t(0,80,\fscx100\fscy100)}' if j == 0 else ''
        ass += f'Dialogue: 1,{t(s)},{t(e)},Cap,,0,0,0,,{pop}{" ".join(parts)}\n'
DZ = p.get('style') == 'deadzzz'
DZ_FONT = os.path.join(ROOT, 'public', 'fonts', 'LEMONMILK-Bold.otf')
cap_hl = {k.lower(): v for k, v in p.get('capHl', {}).items()}

def bgr(hexc):
    h = hexc.lstrip('#'); return f'&H{h[4:6]}{h[2:4]}{h[0:2]}&'

if DZ:   # Deadzzz (vipfx / SE text_anim): Lemon Milk caps, 5 % spacing, neon same-colour glow, elastic pop 1.39 -> 1,
         # 3-word lines that build word by word, dark drop shadow
    ass = ass.split('[V4+ Styles]')[0] + f"""[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Glow,LEMON MILK,92,&H40FFFFFF,&H00FFFFFF,&H00FFFFFF,&H00000000,-1,0,0,0,100,100,4,0,1,6,0,8,50,50,{BOX_Y + BOX_H + 70},1
Style: Cap,LEMON MILK,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H5A000000,-1,0,0,0,100,100,4,0,1,0,3,8,50,50,{BOX_Y + BOX_H + 70},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    pop = r'\fscx139\fscy139\t(0,100,\fscx97\fscy97)\t(100,200,\fscx103\fscy103)\t(200,300,\fscx100\fscy100)'
    for ln in lines:
        for j, i in enumerate(ln):
            s_ = words[i][0]; e_ = words[ln[j + 1]][0] if j + 1 < len(ln) else words[i][1]
            glow, crisp = [], []
            for k in ln[:j + 1]:
                txt = esc(words[k][2].upper().rstrip(',.'))
                c = cap_hl.get(key(words[k][2]), '#FFFFFF'); C = bgr(c)
                pk = pop if k == i else ''
                gc = '&HFFFFFF&' if c == '#FFFFFF' else C
                glow.append(f'{{\\1c{gc}\\3c{gc}\\blur9{pk}}}{txt}')
                crisp.append(f'{{\\1c{C}{pk}}}{txt}')
            ass += f'Dialogue: 0,{t(s_)},{t(e_)},Glow,,0,0,0,,{" ".join(glow)}\n'
            ass += f'Dialogue: 1,{t(s_)},{t(e_)},Cap,,0,0,0,,{" ".join(crisp)}\n'

ass_path = base + '.ass'
open(ass_path, 'w').write(ass)

# ---- hook PNG: white rounded box, black sentence-case text, emoji at the end of the last line
def hook_png(text, emoji, path):
    f = ImageFont.truetype(HOOK_FONT, 58)
    maxw, words_, rows, row = 900, text.split(), [], ''
    for w in words_:
        test = (row + ' ' + w).strip()
        if f.getlength(test) + (80 if w == words_[-1] and emoji else 0) > maxw and row:
            rows.append(row); row = w
        else:
            row = test
    rows.append(row)
    lh, pad, es = 74, 30, 66
    widths = [f.getlength(r) + (es + 12 if emoji and r is rows[-1] else 0) for r in rows]
    W = int(max(widths)) + pad * 2; H = lh * len(rows) + pad * 2 - 8
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, W - 1, H - 1], radius=26, fill=(255, 255, 255, 255))
    for n, r in enumerate(rows):
        x = (W - widths[n]) / 2; y = pad + n * lh - 6
        d.text((x, y), r, font=f, fill=(0, 0, 0, 255))
        if emoji and n == len(rows) - 1:
            em = Image.open(os.path.join(EMOJI, emoji + '.png')).convert('RGBA').resize((es, es))
            img.alpha_composite(em, (int(x + f.getlength(r) + 12), int(y + 6)))
    img.save(path)
    return W, H

from PIL import ImageFilter

def dz_hook_png(text, emoji, path, hook_hl):
    """Lemon Milk caps, 5 % tracking, white neon glow (key words: own colour + glow), dark drop shadow, emoji at the end."""
    size = 60; f = ImageFont.truetype(DZ_FONT, size); tr = size * 0.05
    wlen = lambda w: sum(f.getlength(ch) + tr for ch in w) - tr
    sp = f.getlength(' ') + tr; es = 70
    ws = text.upper().split(); rows, row, rw = [], [], 0
    for w in ws:
        add = wlen(w) + (sp if row else 0) + (es + 14 if w is ws[-1] and emoji else 0)
        if row and rw + add > 940: rows.append(row); row, rw = [], 0; add = wlen(w) + (es + 14 if w is ws[-1] and emoji else 0)
        row.append(w); rw += add
    rows.append(row)
    lh, m = 78, 40
    widths = [sum(wlen(w) for w in r) + sp * (len(r) - 1) + (es + 14 if emoji and r is rows[-1] else 0) for r in rows]
    W = int(max(widths)) + m * 2; H = lh * len(rows) + m * 2
    glow = Image.new('RGBA', (W, H)); txt = Image.new('RGBA', (W, H)); gd, td = ImageDraw.Draw(glow), ImageDraw.Draw(txt)
    for n, r in enumerate(rows):
        x = m + (max(widths) - widths[n]) / 2; y = m + n * lh
        for w in r:
            c = hook_hl.get(w.lower().strip('.,!?"'), '#FFFFFF'); rgb = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
            for ch in w:
                gd.text((x, y), ch, font=f, fill=rgb + (255,)); td.text((x, y), ch, font=f, fill=rgb + (255,))
                x += f.getlength(ch) + tr
            x += sp - tr + tr
        if emoji and n == len(rows) - 1:
            em = Image.open(os.path.join(EMOJI, emoji + '.png')).convert('RGBA').resize((es, es), Image.LANCZOS)
            txt.alpha_composite(em, (int(x + 4), int(y - 4)))
    a = txt.getchannel('A'); shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); shadow.putalpha(a.point(lambda v: v * 0.65))
    out = Image.new('RGBA', (W, H))
    out.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(4)), (5, 4))
    g = glow.filter(ImageFilter.GaussianBlur(12)); out.alpha_composite(g); out.alpha_composite(g)
    out.alpha_composite(glow.filter(ImageFilter.GaussianBlur(4)))
    out.alpha_composite(txt); out.save(path)
    return W, H

hp = base + '_hook.png'
hw, hh = (dz_hook_png(p['hook'], p.get('hook_emoji'), hp, {k.lower(): v for k, v in p.get('hookHl', {}).items()})
          if DZ else hook_png(p['hook'], p.get('hook_emoji'), hp))
hx, hy = (1080 - hw) // 2, BOX_Y - hh - (10 if DZ else 50)

# ---- ffmpeg graph
pc = f"crop={PRE}," if PRE else ""
inputs = ['-ss', str(S), '-to', str(E), '-i', p['src'], '-loop', '1', '-framerate', '30', '-t', str(D), '-i', hp]
g = (f"[0:v]{pc}split[a][b];"
     f"[a]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.18[bg];"
     f"[b]scale=1280:{BOX_H},crop=1080:{BOX_H}[fg];"
     f"[bg][fg]overlay=0:{BOX_Y}[v0];"
     f"[v0][1:v]overlay={hx}:'{hy}+60*max(0,1-t*6)':shortest=1[v1];"     # hook slides in on frame 1
     f"[v1]ass={ass_path}:fontsdir={os.path.join(ROOT, 'public', 'fonts')}[v2];")
last = 'v2'
for n, (pt, em) in enumerate(p.get('pops', [])):
    pt -= S
    idx = 2 + n; sz = 150
    ep = f'{base}_pop{n}.png'      # re-save through PIL: some source PNGs trip ffmpeg's decoder
    Image.open(os.path.join(EMOJI, em + '.png')).convert('RGBA').resize((sz, sz), Image.LANCZOS).save(ep)
    inputs += ['-loop', '1', '-framerate', '30', '-t', str(D), '-i', ep]
    ex = 1080 - sz - 70; ey = BOX_Y + BOX_H - sz // 2 - 10        # sits on the footage's bottom-right edge
    g += (f"[{idx}:v]format=rgba,rotate='0.18*sin(2*PI*1.2*t)':c=none:ow={sz + 30}:oh={sz + 30}[e{n}];"
          f"[{last}][e{n}]overlay={ex}:'{ey}+90*max(0,1-(t-{pt:.2f})*7)':"
          f"enable='between(t,{pt:.2f},{pt + 1.4:.2f})':shortest=1[p{n}];")
    last = f'p{n}'
g += f"[{last}]format=yuv420p[v]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', g, '-map', '[v]', '-map', '0:a',
                '-af', 'afade=t=out:st=%.2f:d=0.15' % (D - 0.15),
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-c:a', 'aac', '-b:a', '192k', p['out']], check=True)
print(p['out'])
