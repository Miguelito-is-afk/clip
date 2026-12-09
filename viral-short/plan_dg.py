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
    for a, b, mode, o0 in pieces:
        d = FR(b - a)
        Wp = o0.get('W', W); o = {k: v for k, v in o0.items() if k != 'W'}   # per-piece words (montage of several sources)
        segs.append({'a': a, 'd': d, 'mode': mode, **o})
        if segs[-1:] and len(segs) > 1 and segs[-2]['mode'] != mode: sfx.append(['r_swoosh.mp3', t - 2, 0.3])
        if not o.get('freeze'):
            ws = [(t + FR(s - a), t + FR(min(e, b) - a), w) for s, e, w in Wp if a - 0.01 <= s < b]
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

# ---------- 5. BUBBLE: "come in my bubble", team wipe, heal up, then placed #11 ----------
WB = words('../footage/op/bubble_m.json', {22.12: 'Caedrel,'}, drop=(19.46, 19.62))
P = [(3.6, 6.85, 'game', {'push': 0.08}), (6.85, 10.6, 'split', {}), (10.9, 13.95, 'split', {}), (15.0, 20.85, 'split', {}),
     (21.95, 27.15, 'split', {}), (29.6, 31.0, 'cam', {}), (31.6, 33.2, 'split', {'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
e = build('dg_bubble.mp4', WB, P, 112,
    style_over={'come': 'cyan_italic', 'inside': 'red_stroke_lime', 'caedrel': 'split_green_red', 'on': 'yellow_shine', 'nice': 'white_yellow_accent'},
    extra_caps=[cap(tf(0, 4.2), FR(2.4), 'money_lime', '*TEAM WIPED*', y=806),
                cap(tf(6, 31.6), FR(1.6), 'aura_crimson_bevel', '*PLACED 11TH*', y=860)],
    extra_fx=[{'f': 0, 'kind': 'lines', 'x': 540, 'y': 960, 'd': 50}, {'f': tf(0, 5.0), 'kind': 'shake', 'd': 8},
              {'f': tf(1, 7.54), 'kind': 'punch'}, {'f': tf(1, 8.68), 'kind': 'shake', 'd': 8}, {'f': tf(2, 11.3), 'kind': 'punch'},
              {'f': tf(3, 15.06), 'kind': 'punch'}, {'f': tf(3, 18.16), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 30},
              {'f': tf(4, 22.12), 'kind': 'punch'}, {'f': tf(4, 25.32), 'kind': 'emoji', 'file': 'e_think.png', 'x': 540, 'y': 700, 'size': 150, 'd': 35},
              {'f': tf(6, 31.6), 'kind': 'flash'}, {'f': tf(6, 31.6), 'kind': 'shake', 'd': 8},
              {'f': tf(6, 31.85), 'kind': 'emoji', 'file': 'e_skull.png', 'x': 540, 'y': 700, 'size': 150, 'd': 40}],
    extra_sfx=[['r_swoosh.mp3', 0, 0.35], ['r_money.mp3', tf(0, 4.2), 0.3], ['r_shock.mp3', tf(1, 8.68), 0.25], ['r_huh.mp3', tf(4, 25.4), 0.3],
               ['r_fah.mp3', tf(6, 31.6), 0.35]])
G['dgbubble'] = e

# ---------- 6. GRENADE: "we have a grenade", one kill, "casual teamwork", "we need heals", "how do you drop?" ----------
WG = words('../footage/op/granade_m.json', {1.06: 'yo,', 38.00: '130,', 38.94: 'casual', 3.02: 'grenade,', 24.11: 'guy?', 13.66: 'Nice,', 18.32: 'doing?', 4.02: 'up!'})
P = [(0.45, 4.3, 'split', {}), (7.0, 10.3, 'game', {'push': 0.08}), (13.6, 16.3, 'split', {}), (17.3, 18.75, 'cam', {}), (20.3, 20.95, 'cam', {}),
     (23.4, 24.7, 'split', {}), (25.85, 26.65, 'split', {}), (37.9, 39.75, 'split', {}), (40.6, 43.35, 'split', {}), (46.1, 48.55, 'split', {}),
     (48.55, 50.15, 'split', {'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
e = build('dg_granade.mp4', WG, P, 130,
    style_over={'yeah': 'red_stroke_lime', 'nice': 'yellow_shine', 'what': 'pink_italic', 'heal': 'split_green_red', '130': 'money_lime', 'how': 'cyan_italic'},
    extra_caps=[cap(tf(1, 7.2), FR(2.6), 'money_lime', '*FULL SEND*', y=806),
                cap(tf(10, 48.55), FR(1.6), 'ending_gold_sweep', '*CASUAL TEAMWORK*', y=860)],
    extra_fx=[{'f': tf(0, 3.02), 'kind': 'punch'}, {'f': tf(1, 7.0), 'kind': 'lines', 'x': 540, 'y': 960, 'd': FR(3.3)}, {'f': tf(1, 8.3), 'kind': 'shake', 'd': 10},
              {'f': tf(2, 13.66), 'kind': 'punch'}, {'f': tf(3, 17.4), 'kind': 'punch'}, {'f': tf(4, 20.41), 'kind': 'shake', 'd': 8},
              {'f': tf(4, 20.41), 'kind': 'emoji', 'file': 'e_skull.png', 'x': 540, 'y': 1300, 'size': 160, 'd': 20},
              {'f': tf(6, 25.93), 'kind': 'punch'}, {'f': tf(7, 38.94), 'kind': 'punch'}, {'f': tf(8, 40.74), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 25},
              {'f': tf(9, 47.39), 'kind': 'punch'}, {'f': tf(9, 47.39), 'kind': 'emoji', 'file': 'e_laugh.png', 'x': 860, 'y': 300, 'size': 150, 'd': 35},
              {'f': tf(10, 48.55), 'kind': 'flash'}, {'f': tf(10, 48.55), 'kind': 'shake', 'd': 8}],
    extra_sfx=[['r_riser.mp3', tf(0, 3.0), 0.25], ['r_shock.mp3', tf(1, 8.3), 0.25], ['r_huh.mp3', tf(4, 20.45), 0.3], ['r_money.mp3', tf(7, 38.0), 0.25],
               ['r_awk.mp3', tf(9, 47.6), 0.3], ['r_fah.mp3', tf(10, 48.55), 0.35]])
G['dggrenade'] = e

# ---------- 7. HE LEFT: "be cool be cool", knock, "that's not me", "he left?" ----------
WA = words('../footage/op/aaaa_m.json', {5.14: '79!', 0.14: 'no,'})
P = [(0.0, 1.75, 'split', {}), (1.75, 5.0, 'game', {'push': 0.08}), (5.0, 7.65, 'split', {}), (9.9, 10.95, 'cam', {}), (12.8, 15.1, 'split', {}),
     (16.6, 17.45, 'split', {}), (17.45, 19.05, 'split', {'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
e = build('dg_aaaa.mp4', WA, P, 150,
    style_over={'be': 'pink_italic', 'knocked': 'red_stroke_lime', 'no': 'cyan_italic', 'you': 'split_green_red', 'he': 'yellow_shine'},
    extra_caps=[cap(tf(1, 2.0), FR(2.6), 'money_lime', '*LOCKED IN*', y=806),
                cap(tf(6, 17.45), FR(1.6), 'aura_crimson_bevel', '*HE LEFT*', y=860)],
    extra_fx=[{'f': tf(0, 0.34), 'kind': 'punch'}, {'f': tf(1, 1.75), 'kind': 'lines', 'x': 540, 'y': 960, 'd': FR(3.2)},
              {'f': tf(2, 5.14), 'kind': 'punch'}, {'f': tf(2, 5.98), 'kind': 'shake', 'd': 10}, {'f': tf(2, 5.98), 'kind': 'flash'},
              {'f': tf(3, 10.36), 'kind': 'punch'}, {'f': tf(4, 14.05), 'kind': 'punch'},
              {'f': tf(5, 16.75), 'kind': 'emoji', 'file': 'e_think.png', 'x': 540, 'y': 700, 'size': 150, 'd': 25},
              {'f': tf(6, 17.45), 'kind': 'flash'}, {'f': tf(6, 17.7), 'kind': 'emoji', 'file': 'e_laugh.png', 'x': 540, 'y': 700, 'size': 150, 'd': 40}],
    extra_sfx=[['r_swoosh.mp3', tf(1, 1.75), 0.35], ['r_ding.mp3', tf(2, 5.72), 0.3], ['r_shock.mp3', tf(2, 5.98), 0.25], ['r_huh.mp3', tf(5, 16.8), 0.3],
               ['r_fah.mp3', tf(6, 17.45), 0.35]])
G['dghelleft'] = e

# ================= v2 cuts for a higher viral score (tools/viral_score.py): cold open on the loudest/funniest line, 12-18 s =================
def cold(i):   # flash + whoosh on the hard cut after the cold open (piece 0 -> piece 1)
    return [{'f': starts[i], 'kind': 'flash'}, {'f': starts[i], 'kind': 'shake', 'd': 6}], [['r_flash.mp3', starts[i], 0.35]]

# ---------- 8. BUBBLE v2: opens on "Where where where? On top!" ----------
P = [(25.3, 27.15, 'split', {}), (3.6, 6.85, 'game', {'push': 0.08}), (6.85, 10.6, 'split', {}), (15.0, 17.3, 'split', {}),
     (21.95, 25.3, 'split', {}), (29.6, 31.0, 'cam', {}), (31.6, 33.2, 'split', {'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
cf, cs = cold(1)
e = build('dg_bubble.mp4', WB, P, 40,
    style_over={'where': 'red_stroke_lime', 'come': 'cyan_italic', 'inside': 'split_green_red', 'caedrel': 'split_green_red', 'on': 'yellow_shine', 'nice': 'white_yellow_accent'},
    extra_caps=[cap(tf(1, 4.0), FR(2.6), 'money_lime', '*TEAM WIPED*', y=806),
                cap(tf(6, 31.6), FR(1.6), 'aura_crimson_bevel', '*PLACED 11TH*', y=860)],
    extra_fx=cf + [{'f': 0, 'kind': 'punch'}, {'f': tf(0, 25.62), 'kind': 'punch'}, {'f': tf(0, 26.26), 'kind': 'shake', 'd': 8},
              {'f': tf(1, 3.6), 'kind': 'lines', 'x': 540, 'y': 960, 'd': 50}, {'f': tf(1, 5.0), 'kind': 'shake', 'd': 8},
              {'f': tf(2, 7.54), 'kind': 'punch'}, {'f': tf(2, 8.68), 'kind': 'shake', 'd': 8}, {'f': tf(3, 15.06), 'kind': 'punch'},
              {'f': tf(3, 16.62), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 25}, {'f': tf(4, 22.12), 'kind': 'punch'},
              {'f': tf(4, 24.5), 'kind': 'emoji', 'file': 'e_think.png', 'x': 540, 'y': 700, 'size': 150, 'd': 25},
              {'f': tf(5, 29.73), 'kind': 'punch'}, {'f': tf(6, 31.6), 'kind': 'flash'}, {'f': tf(6, 31.6), 'kind': 'shake', 'd': 8},
              {'f': tf(6, 31.85), 'kind': 'emoji', 'file': 'e_skull.png', 'x': 540, 'y': 700, 'size': 150, 'd': 40}],
    extra_sfx=cs + [['r_shock.mp3', tf(0, 26.26), 0.25], ['r_money.mp3', tf(1, 4.0), 0.3], ['r_wow.mp3', tf(2, 8.68), 0.25], ['r_ding.mp3', tf(3, 15.06), 0.25],
               ['r_huh.mp3', tf(4, 24.6), 0.3], ['r_fah.mp3', tf(6, 31.6), 0.35]])
G['dgbubble2'] = e

# ---------- 9. LAN v2: opens on "LAN party ... chicken nuggets from mum!" ----------
P = [(10.1, 12.85, 'split', {}), (0.0, 0.6, 'cam', {}), (1.9, 4.2, 'split', {}), (4.9, 7.4, 'split', {}), (9.2, 10.1, 'split', {}),
     (12.95, 13.9, 'cam', {}), (13.9, 15.3, 'split', {'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
cf, cs = cold(1)
e = build('dg_where.mp4', WL, P, 64,
    style_over={'they\'re': 'white_yellow_accent', 'party': 'flag_tricolor', 'chicken': 'ending_gold_sweep', 'upstairs': 'red_stroke_lime', 'f': 'pink_italic', 'ping': 'cyan_italic'},
    extra_caps=[cap(tf(6, 13.9), FR(1.4), 'aura_crimson_bevel', '*LAN PARTY*', y=860)],
    extra_fx=cf + [{'f': 0, 'kind': 'punch'}, {'f': tf(0, 11.22), 'kind': 'punch'}, {'f': tf(0, 11.92), 'kind': 'lines', 'x': 540, 'y': 430, 'd': 25},
              {'f': tf(0, 12.1), 'kind': 'emoji', 'file': 'e_laugh.png', 'x': 860, 'y': 300, 'size': 160, 'd': 30},
              {'f': tf(1, 0.08), 'kind': 'punch'}, {'f': tf(2, 3.14), 'kind': 'punch'}, {'f': tf(3, 5.02), 'kind': 'punch'}, {'f': tf(3, 6.38), 'kind': 'shake', 'd': 6},
              {'f': tf(4, 9.66), 'kind': 'punch'}, {'f': tf(5, 13.0), 'kind': 'punch'},
              {'f': tf(6, 13.9), 'kind': 'flash'}, {'f': tf(6, 13.9), 'kind': 'shake', 'd': 8},
              {'f': tf(6, 14.1), 'kind': 'emoji', 'file': 'e_laugh.png', 'x': 540, 'y': 700, 'size': 150, 'd': 35}],
    extra_sfx=cs + [['r_huh.mp3', tf(0, 11.36), 0.3], ['r_ayo.mp3', tf(0, 12.3), 0.3], ['r_ding.mp3', tf(2, 3.14), 0.25], ['r_shock.mp3', tf(3, 6.38), 0.25],
               ['r_awk.mp3', tf(4, 9.66), 0.3], ['r_fah.mp3', tf(6, 13.9), 0.35]])
G['dglan2'] = e

# ---------- 10. GRENADE v2: opens on "How do you drop? How do you drop?" ----------
P = [(46.1, 48.55, 'split', {}), (2.0, 4.3, 'split', {}), (7.0, 9.3, 'game', {'push': 0.08}), (13.6, 16.3, 'split', {}), (17.3, 18.75, 'cam', {}),
     (20.3, 20.95, 'cam', {}), (37.9, 39.75, 'split', {}), (40.6, 43.35, 'split', {}), (43.35, 44.95, 'split', {'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
cf, cs = cold(1)
e = build('dg_granade.mp4', WG, P, 88,
    style_over={'yeah': 'red_stroke_lime', 'nice': 'yellow_shine', 'what': 'pink_italic', 'heal': 'split_green_red', '130': 'money_lime', 'how': 'cyan_italic', 'i': 'white_yellow_accent'},
    extra_caps=[cap(tf(2, 7.1), FR(2.1), 'money_lime', '*FULL SEND*', y=806),
                cap(tf(8, 43.35), FR(1.6), 'ending_gold_sweep', '*CASUAL TEAMWORK*', y=860)],
    extra_fx=cf + [{'f': 0, 'kind': 'punch'}, {'f': tf(0, 47.39), 'kind': 'punch'}, {'f': tf(0, 48.15), 'kind': 'shake', 'd': 8},
              {'f': tf(0, 47.5), 'kind': 'emoji', 'file': 'e_laugh.png', 'x': 860, 'y': 300, 'size': 150, 'd': 30},
              {'f': tf(1, 3.02), 'kind': 'punch'}, {'f': tf(2, 7.0), 'kind': 'lines', 'x': 540, 'y': 960, 'd': FR(2.3)}, {'f': tf(2, 8.3), 'kind': 'shake', 'd': 10},
              {'f': tf(3, 13.66), 'kind': 'punch'}, {'f': tf(4, 17.4), 'kind': 'punch'}, {'f': tf(5, 20.41), 'kind': 'shake', 'd': 8},
              {'f': tf(5, 20.41), 'kind': 'emoji', 'file': 'e_skull.png', 'x': 540, 'y': 1300, 'size': 160, 'd': 20},
              {'f': tf(6, 38.94), 'kind': 'punch'}, {'f': tf(7, 40.74), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 25}, {'f': tf(7, 41.8), 'kind': 'punch'},
              {'f': tf(8, 43.35), 'kind': 'flash'}, {'f': tf(8, 43.35), 'kind': 'shake', 'd': 8}],
    extra_sfx=cs + [['r_awk.mp3', tf(0, 47.6), 0.3], ['r_riser.mp3', tf(1, 2.0), 0.25], ['r_shock.mp3', tf(2, 8.3), 0.25], ['r_huh.mp3', tf(5, 20.45), 0.3],
               ['r_money.mp3', tf(6, 38.0), 0.25], ['r_wow.mp3', tf(7, 41.8), 0.25], ['r_fah.mp3', tf(8, 43.35), 0.35]])
G['dggrenade2'] = e

# ---------- 11. BEST OF: first day in the new chapter (all the loudest beats, ~16 s) ----------
P = [(8.9, 11.2, 'split', {'src': 'dg_thunder.mp4', 'W': WTH}),
     (6.05, 8.05, 'split', {'src': 'dg_thorhammer.mp4', 'W': WT}), (22.5, 24.1, 'cam', {'src': 'dg_thorhammer.mp4', 'W': WT}),
     (15.6, 17.2, 'split', {'src': 'dg_infpistol.mp4', 'W': WP}), (17.55, 19.1, 'split', {'src': 'dg_infpistol.mp4', 'W': WP}),
     (22.05, 23.15, 'split', {'src': 'dg_infpistol.mp4', 'W': WP}),
     (10.1, 12.85, 'split', {'src': 'dg_where.mp4', 'W': WL}), (16.6, 17.45, 'split', {'src': 'dg_aaaa.mp4', 'W': WA}),
     (25.3, 26.2, 'split', {'src': 'dg_bubble.mp4', 'W': WB}),
     (31.6, 33.2, 'split', {'src': 'dg_bubble.mp4', 'freeze': True, 'bw': True, 'push': 0.12})]
starts = [sum(FR(b - a) for a, b, _, _ in P[:i]) for i in range(len(P))]
e = build('dg_thunder.mp4', WTH, P, 10,
    style_over={'slam': 'red_stroke_lime', 'bang': 'ending_gold_sweep', 'you\'re': 'white_yellow_accent', 'gold': 'yellow_shine', 'powerful': 'ending_gold_sweep',
                'chicken': 'ending_gold_sweep', 'party': 'flag_tricolor', 'he': 'split_green_red', 'where': 'red_stroke_lime', 'wait': 'pink_italic'},
    extra_caps=[cap(2, FR(2.2), 'checking_orange_type', "*OHNEPIXEL'S FIRST DAY IN NEW FORTNITE*", y=150, scale=0.6),
                cap(tf(9, 31.6), FR(1.6), 'aura_crimson_bevel', '*PLACED 11TH*', y=860)],
    extra_fx=[{'f': 0, 'kind': 'punch'}, {'f': tf(0, 9.36), 'kind': 'shake', 'd': 12}, {'f': tf(0, 9.36), 'kind': 'flash'},
              {'f': tf(0, 9.36), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 30}] +
             [{'f': starts[i], 'kind': 'punch'} for i in range(1, 9)] +
             [{'f': tf(1, 7.78), 'kind': 'shake', 'd': 6}, {'f': tf(5, 22.14), 'kind': 'lines', 'x': 540, 'y': 1390, 'd': 25},
              {'f': tf(6, 12.1), 'kind': 'emoji', 'file': 'e_laugh.png', 'x': 860, 'y': 300, 'size': 150, 'd': 30},
              {'f': tf(7, 16.75), 'kind': 'emoji', 'file': 'e_think.png', 'x': 540, 'y': 700, 'size': 150, 'd': 25},
              {'f': tf(9, 31.6), 'kind': 'flash'}, {'f': tf(9, 31.85), 'kind': 'emoji', 'file': 'e_skull.png', 'x': 540, 'y': 700, 'size': 150, 'd': 40}],
    extra_sfx=[['r_typing.mp3', 2, 0.3], ['r_shock.mp3', tf(0, 9.36), 0.3], ['r_huh.mp3', tf(1, 7.85), 0.3], ['r_money.mp3', tf(3, 15.72), 0.25],
               ['r_wow.mp3', tf(4, 17.94), 0.25], ['r_ding.mp3', tf(5, 22.14), 0.3], ['r_ayo.mp3', tf(6, 12.3), 0.3], ['r_fah.mp3', tf(9, 31.6), 0.35]])
G['dgbest'] = e

# no caption under a callout
for k, e in G.items():
    calls = [c for c in e['caps'] if c['style'] in ('aura_crimson_bevel', 'money_lime', 'checking_orange_type', 'ending_gold_sweep') and c.get('y') and abs(c['y'] - 840) < 150]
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
