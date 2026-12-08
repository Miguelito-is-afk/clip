# Deagzzz-shorts style (user ref gm2_please_v5.mp4) for the Ohnepixel x Caedrel Fortnite clips -> src/dg.gen.json (Deag.tsx).
# Story in order, split screen (cam top / game bottom), seam captions in rotating deagzzz styles (Lemon Milk caps, 1-4 words),
# *callouts* in the gaps (typed / pop / slam), B&W freeze + aura callout at the end, hearts, emoji, speed lines. SE grade on source.
# Campaign (Reach x Ohnepixel): stream footage only, no logos, #Fortnite #OhnePixel #Caedrel.
import json
def words(f, fix={}, drop=()):
    out = []
    for s in json.load(open(f)):
        for a, b, w in s['w']:
            k = round(a, 2)
            if k in drop: continue
            out.append((a, b, fix.get(k, w.strip())))
    return out
WT = words('../footage/op/thorhammer_m.json', {6.58: 'worthy.', 7.24: 'just', 10.60: 'it?'})
WF = words('../footage/op/flying.json', {13.52: 'What,', 14.32: "that's", 15.08: 'me?', 15.54: "That's", 15.88: 'me!', 15.96: 'Slam', 16.40: 'ground,',
                                         16.82: 'ground,', 17.22: 'ground,', 17.36: 'BANG!', 17.80: 'Oh', 19.16: 'god!'}, drop=(13.92, 15.24))
WP = words('../footage/op/infpistol.json', {24.08: 'Caedrel!', 12.38: 'Infinity', 9.50: "That's", 10.02: 'now,'})
WL = words('../footage/op/where.json', {0.08: 'F***!'}, drop=(8.08, 8.20, 8.48))
WTH = [(a - 8.0, b - 8.0, w) for a, b, w in WF if 8.0 <= a < 19.8] + [(a + 8.6, b + 8.6, w) for a, b, w in WP if 3.2 <= a < 11.0]

ROT = ['yellow_shine', 'pink_italic', 'cyan_italic', 'white_yellow_accent']
FR = lambda s: round(s * 30)

def build(src, W, pieces, music_from, extra_caps=(), extra_fx=(), extra_sfx=(), style_over={}):
    """pieces: (a, b, mode, opts). opts: bw, freeze, push, cam, game. Captions from words inside each piece.
    style_over: {first word of a caption chunk (lower, no punct): style}"""
    segs, caps, sfx, t, ri, wmap = [], [], [], 0, 0, []
    for a, b, mode, o in pieces:
        d = FR(b - a)
        segs.append({'a': a, 'd': d, 'mode': mode, **o})
        if segs[-1:] and len(segs) > 1 and segs[-2]['mode'] != mode: sfx.append(['r_swoosh.mp3', t - 2, 0.3])
        if not o.get('freeze'):
            ws = [(t + FR(s - a), t + FR(min(e, b) - a), w) for s, e, w in W if a - 0.01 <= s < b]
            # chunk: 1-4 words, break after punctuation
            sent, cur = [], []
            for x in ws:
                cur.append(x)
                if x[2][-1] in '.?!': sent.append(cur); cur = []
            if cur: sent.append(cur)
            for sn in sent:   # clauses at commas, short clauses merged (<= 3 words), long ones in even chunks (no orphan words)
                cl, cur = [], []
                for x in sn:
                    cur.append(x)
                    if x[2][-1] == ',': cl.append(cur); cur = []
                if cur: cl.append(cur)
                mg = []
                for c in cl:
                    if mg and len(mg[-1]) + len(c) <= 3 and (len(mg[-1]) == 1 or len(c) == 1): mg[-1] = mg[-1] + c
                    else: mg.append(c)
                for c in mg:
                    k = -(-len(c) // 3); q, r = divmod(len(c), k); i0 = 0
                    for j in range(k):
                        m = q + (1 if j < r else 0); wmap.append(c[i0:i0 + m]); i0 += m
        t += d
    # caption timing: show from first word to last word end + 6, cut at next chunk
    for i, ch in enumerate(wmap):
        f0 = ch[0][0]; f1 = ch[-1][1] + 6
        if i + 1 < len(wmap): f1 = min(f1, wmap[i + 1][0][0])
        key = ''.join(c for c in ch[0][2].lower() if c.isalnum() or c == "'")
        st = style_over.get(key) or ROT[ri % len(ROT)]; ri += 0 if key in style_over else 1
        caps.append({'f': f0, 'd': max(8, f1 - f0), 'style': st, 'scale': 1.3, 'words': [{'text': w, 'at': s - f0} for s, e, w in ch]})
    caps += list(extra_caps)
    return {'src': src, 'seam': 860, 'music': {'file': 'aura.mp3', 'from': music_from, 'vol': 0.07}, 'segs': segs, 'caps': caps,
            'fx': list(extra_fx), 'sfx': sfx + list(extra_sfx), 'dur': t}

def cap(f, d, style, text, y=None, scale=1):
    c = {'f': f, 'd': d, 'style': style, 'words': [{'text': w} for w in text.split()], 'scale': scale}
    if y is not None: c['y'] = y
    return c

G = {}
# ---------- 1. THOR: hammer says not worthy, Ohne can't lift it, Caedrel almost ----------
P = [(0.40, 3.95, 'split', {}), (6.05, 8.05, 'split', {}), (8.25, 11.0, 'split', {}), (12.0, 13.95, 'cam', {}),
     (15.85, 18.2, 'split', {'push': 0.1}), (19.6, 21.0, 'split', {}), (22.5, 24.45, 'cam', {}), (24.8, 26.1, 'split', {}),
     (37.05, 38.65, 'split', {}), (38.65, 40.45, 'split', {'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
def tf(i, s): return starts[i] + FR(s - P[i][0])   # source second s inside piece i -> timeline frame
e = build('dg_thorhammer.mp4', WT, P, 30,
    style_over={'you\'re': 'white_yellow_accent', 'it': 'pink_italic', 'who\'s': 'red_stroke_lime', 'i': 'cyan_italic', 'no': 'split_green_red'},
    extra_caps=[cap(tf(5, 19.6), FR(1.4), 'money_lime', '*TRYING HIS HARDEST*', y=860, scale=0.8),
                cap(tf(9, 38.65), FR(1.8), 'aura_crimson_bevel', '*NOT WORTHY*', y=860)],
    extra_fx=[{'f': 0, 'kind': 'hearts', 'd': tf(7, 24.8), 'n': 4, 'lose': [tf(2, 10.6), tf(4, 17.1), tf(5, 20.3), tf(6, 23.3)]},
              {'f': tf(1, 6.15), 'kind': 'punch'}, {'f': tf(1, 7.78), 'kind': 'punch'}, {'f': tf(4, 16.4), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 40},
              {'f': tf(4, 17.1), 'kind': 'shake', 'd': 10}, {'f': tf(5, 19.6), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 40},
              {'f': tf(6, 23.3), 'kind': 'punch'}, {'f': tf(8, 38.02), 'kind': 'punch'},
              {'f': tf(9, 38.65), 'kind': 'flash'}, {'f': tf(9, 38.65), 'kind': 'shake', 'd': 8},
              {'f': tf(9, 38.9), 'kind': 'emoji', 'file': 'e_skull.png', 'x': 540, 'y': 700, 'size': 150, 'd': 45}],
    extra_sfx=[['r_huh.mp3', tf(1, 7.85), 0.3], ['r_shock.mp3', tf(4, 17.1), 0.25],
               ['r_suspense.mp3', tf(5, 19.6), 0.25], ['r_fah.mp3', tf(9, 38.65), 0.35]]
               + [['r_mchit.mp3', x, 0.5] for x in [tf(2, 10.6), tf(4, 17.1), tf(5, 20.3), tf(6, 23.3)]])
G['dgthor'] = e

# ---------- 2. THUNDER: lightning flight + ground slam, "Hey Twitch, clip that" ----------
P = [(1.0, 5.4, 'game', {'push': 0.08}), (5.4, 11.8, 'split', {}), (12.15, 13.65, 'split', {}), (15.8, 17.6, 'cam', {}), (17.6, 19.25, 'split', {}),
     (19.25, 20.85, 'split', {'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
e = build('dg_thunder.mp4', WTH, P, 52,
    style_over={'slam': 'red_stroke_lime', 'bang': 'ending_gold_sweep', 'hey': 'split_green_red', 'clip': 'yellow_shine'},
    extra_caps=[cap(tf(0, 1.3), FR(2.6), 'money_lime', '*BECOMES LIGHTNING*', y=806),
                cap(tf(5, 19.25), FR(1.6), 'aura_crimson_bevel', '*NOT A BUG*', y=860)],
    extra_fx=[{'f': tf(0, 1.0), 'kind': 'lines', 'x': 540, 'y': 960, 'd': FR(4.4)}, {'f': tf(1, 9.36), 'kind': 'shake', 'd': 12},
              {'f': tf(1, 9.36), 'kind': 'flash'}, {'f': tf(1, 9.36), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 30},
              {'f': tf(1, 5.52), 'kind': 'punch'}, {'f': tf(1, 7.96), 'kind': 'punch'}, {'f': tf(1, 8.54), 'kind': 'punch'}, {'f': tf(1, 8.96), 'kind': 'punch'},
              {'f': tf(2, 12.6), 'kind': 'emoji', 'file': 'e_think.png', 'x': 540, 'y': 700, 'size': 150, 'd': 40},
              {'f': tf(3, 15.86), 'kind': 'punch'}, {'f': tf(4, 18.1), 'kind': 'punch'},
              {'f': tf(5, 19.25), 'kind': 'flash'}, {'f': tf(5, 19.5), 'kind': 'emoji', 'file': 'e_laugh.png', 'x': 540, 'y': 700, 'size': 150, 'd': 40}],
    extra_sfx=[['r_swoosh.mp3', 0, 0.35], ['r_wow.mp3', tf(1, 7.0), 0.25], ['r_shock.mp3', tf(1, 9.36), 0.3], ['r_ding.mp3', tf(3, 16.4), 0.3],
               ['r_fah.mp3', tf(5, 19.25), 0.35]])
G['dgthunder'] = e

# ---------- 3. REVOLVER: Infinite Ruins loot -> infinite revolver ----------
P = [(11.55, 14.2, 'split', {}), (15.6, 19.1, 'split', {}), (19.95, 23.2, 'split', {}), (23.2, 24.95, 'cam', {}), (25.95, 27.3, 'split', {}),
     (27.3, 28.9, 'split', {'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
e = build('dg_infpistol.mp4', WP, P, 75,
    style_over={'gold': 'yellow_shine', 'wait': 'pink_italic', 'infinity': 'flag_tricolor', 'powerful': 'ending_gold_sweep', 'oh': 'cyan_italic', 'yeah': 'split_green_red'},
    extra_caps=[cap(tf(5, 27.3), FR(1.6), 'aura_crimson_bevel', '*NEVER SEEN BEFORE*', y=860)],
    extra_fx=[{'f': tf(1, 15.72), 'kind': 'punch'}, {'f': tf(1, 17.94), 'kind': 'punch'}, {'f': tf(2, 22.14), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 30},
              {'f': tf(2, 22.14), 'kind': 'shake', 'd': 10}, {'f': tf(2, 22.14), 'kind': 'flash'}, {'f': tf(3, 24.08), 'kind': 'punch'},
              {'f': tf(1, 18.54), 'kind': 'emoji', 'file': 'e_think.png', 'x': 540, 'y': 700, 'size': 150, 'd': 30},
              {'f': tf(5, 27.3), 'kind': 'flash'}, {'f': tf(5, 27.5), 'kind': 'emoji', 'file': 'e_skull.png', 'x': 540, 'y': 700, 'size': 150, 'd': 40}],
    extra_sfx=[['r_money.mp3', tf(1, 15.72), 0.3], ['r_wow.mp3', tf(1, 17.94), 0.25], ['r_shock.mp3', tf(2, 22.14), 0.25], ['r_ayo.mp3', tf(3, 24.5), 0.3],
               ['r_fah.mp3', tf(5, 27.3), 0.35]])
G['dgrevolver'] = e

# ---------- 4. LAN: campers upstairs "LAN party with chicken nuggets from mum" ----------
P = [(0.0, 0.6, 'split', {}), (1.9, 4.2, 'split', {}), (4.9, 7.4, 'split', {}), (9.2, 12.85, 'split', {}), (12.95, 13.9, 'cam', {}),
     (13.9, 14.6, 'cam', {})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
e = build('dg_where.mp4', WL, P, 95,
    style_over={'f***!': 'pink_italic', 'they\'re': 'white_yellow_accent', 'party': 'flag_tricolor', 'chicken': 'ending_gold_sweep', 'upstairs': 'red_stroke_lime'},
    extra_caps=[cap(tf(5, 13.9), FR(0.7), 'checking_orange_type', '*ROASTED*', y=1180, scale=0.8)],
    extra_fx=[{'f': 0, 'kind': 'punch'}, {'f': tf(1, 3.14), 'kind': 'punch'}, {'f': tf(2, 5.02), 'kind': 'punch'}, {'f': tf(2, 6.38), 'kind': 'shake', 'd': 6},
              {'f': tf(3, 11.22), 'kind': 'punch'}, {'f': tf(3, 11.92), 'kind': 'lines', 'x': 540, 'y': 430, 'd': 25},
              {'f': tf(3, 12.0), 'kind': 'emoji', 'file': 'e_laugh.png', 'x': 860, 'y': 300, 'size': 160, 'd': 40}],
    extra_sfx=[['r_ding.mp3', tf(1, 3.14), 0.25], ['r_huh.mp3', tf(3, 11.36), 0.3], ['r_typing.mp3', tf(5, 13.9), 0.35]])
G['dglan'] = e

# no caption under a callout
for k, e in G.items():
    calls = [c for c in e['caps'] if c['style'] in ('aura_crimson_bevel', 'money_lime', 'checking_orange_type') and c.get('y')]
    keep = []
    for c in e['caps']:
        if c not in calls:
            if any(x['f'] <= c['f'] < x['f'] + x['d'] for x in calls): continue
            nxt = [x['f'] for x in calls if c['f'] < x['f'] < c['f'] + c['d']]
            if nxt: c['d'] = min(nxt) - c['f']
        keep.append(c)
    e['caps'] = keep
    print(k, round(e.pop('dur') / 30, 1), 's')
    for c in e['caps']: print('  ', c['f'], c['style'], ' '.join(w['text'] for w in c['words']))
json.dump(G, open('src/dg.gen.json', 'w'))
