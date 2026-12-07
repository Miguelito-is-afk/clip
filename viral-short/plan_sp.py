# IShowSpeed x Aspire with Emma Grede (campaign: Clipping Culture, Dec 2026). VverPaldo, square box, Aspire logo watermark.
# Sources: public/sp_<clip>.mp4 = graded excerpts of the episode (tools/grade.sh), starting at OFF[clip] s of the full episode.
# Times below are FULL-EPISODE seconds (footage/speed.json, small.en); captions come from the medium.en excerpt transcripts
# (footage/sp_<clip>.json). Hook = payoff line -> 2-frame white flash -> story in order, ending right before the hook line.
# Music per mood, loudness-matched to -20 LUFS (res/*_n.mp3) at 0.3 ~= 14 dB under the voices (campaign: voice clearly audible).
import json

OFF = {'mom': 871.5, 'fame': 1080.5, 'money': 2299.5, 'subs': 1997.5, 'fifa': 1630, 'rules': 1741.5, 'school': 326.5, 'boxes': 2149, 'emma': 2963.5}
FIX = {'mom': {},
       'fame': {"domino's": 'dominoes'},
       'money': {},
       'subs': {}, 'fifa': {}, 'rules': {'niece,': 'niche,'}, 'school': {}, 'boxes': {}, 'emma': {}}

def words(clip, med=True):
    TX, off = json.load(open('footage/speed.json')), 0
    if med:
        try: TX = json.load(open(f'footage/sp_{clip}.json')); off = OFF[clip]
        except FileNotFoundError: pass
    W = [[a + off, b + off, w.strip()] for s in TX for a, b, w in s['w']]
    out = []   # merge whisper splits like "300" ",000"
    for w in W:
        if out and ((w[2].startswith(',') and out[-1][2][-1:].isdigit()) or w[2].startswith('-')): out[-1][2] += w[2]; out[-1][1] = w[1]
        else: out.append(w)
    return [(a, b, FIX[clip].get(w, w)) for a, b, w in out]

# crop = (centre x, zoom, centre y) in 1920x1080 source px; per camera angle (contact sheets, scratchpad fr/*.jpg)
SL = (890, 1.18, 470)      # Speed medium, left of frame (mic on left)
SR = (930, 1.18, 470)      # Speed medium, right of frame
SC = (860, 1.0, 540)       # Speed close-up
EM = (880, 1.15, 450)      # Emma medium
EC = (800, 1.0, 540)       # Emma close-up
TWO = (960, 1.0, 540)      # wide two-shot (both in frame)

def make(clip):
    WM, WS = words(clip), words(clip, False); off = OFF[clip]
    def scene(id, a, b, shots, drop=(), tx=None):
        fr = lambda t: round((t - a) * 30)
        pick = lambda W: [(s, e, w) for s, e, w in W if e > a + 0.05 and s < b - 0.08 and w not in drop]   # a word cut in on keeps its caption
        m, sm = pick(WM), pick(WS)
        W = sm if tx == 'small' or (tx != 'med' and len(m) < 0.8 * len(sm)) else m   # medium.en sometimes drops a run (VAD)
        ws = [{'word': w, 'startFrame': max(0, fr(s)), 'endFrame': fr(e)} for s, e, w in W]
        return {'id': id, 'videoStartSec': round(a - off, 3), 'durationInFrames': round((b - a) * 30), 'cropX': 960,
                'crops': [[max(0, fr(t)), f[0], f[1], f[2]] for t, f in shots], 'words': ws}
    return scene

gen, cfg = {}, {}
BASE = {'cta': '', 'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'ctaAt': None, 'track': '', 'calls': [], 'rizz': [],
        'blurOff': [[0, 99999]], 'wm': {'file': 'wm_aspire.png', 'x': 22, 'y': 432, 'w': 354}, 'musicVol': 0.3}

# 1) Mom found out he was streaming at 15 -> moved in with his dad. Loops: "...And I got here." -> "My mom is the reason why I'm me."
s = make('mom')
gen['spmom'] = [
    s('hook', 941.95, 944.30, [(941.95, SC)], tx='small'),
    s('main', 872.70, 877.00, [(872.70, SL), (873.58, EM), (876.04, SC)]),
    s('main_b', 883.70, 893.95, [(883.70, SC), (888.6, (820, 1.0, 540)), (893.81, EM)]),
    s('main_c', 908.20, 915.30, [(908.20, SL), (909.78, (1010, 1.0, 540))]),
    s('main_d', 957.30, 963.95, [(957.30, SL), (959.17, SC), (960.25, SC)]),
]
cfg['spmom'] = {**BASE, 'src': 'sp_mom.mp4', 'music': ['einaudi_n', 35], 'noSkull': True,
    'top': 'Speed streamed in secret at 15… until his mom found out', 'hl': {'found': '#FF2A2A', 'out': '#FF2A2A'},
    'tints': [[['main_b', 'internet'], 'R'], [['main_d', 'here'], 'G']],
    'punch': [['hook', 'reason'], ['main', 'secret'], ['main', '15'], ['main_b', 'find'], ['main_b', 'doing', 1], ['main_c', '$20'],
              ['main_c', 'paycheck'], ['main_d', 'moved'], ['main_d', 'streaming']],
    'blowouts': [['main_d', 'here']], 'blackFlash': [], 'streaks': [['main_c'], ['main_d']],
    'extras': [{'at': ['main_c', 'paycheck'], 'kind': 'png', 'file': 'e_sob.png', 'dur': 34, 'x': 830, 'y': 760, 'size': 190},
               {'at': ['main_b', 'whoa'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.25}],
    'ask': [{'at': ['main_d', 'dad'], 'text': 'Would your parents let you? 🤔'}]}

# 2) What fame cost him: can't buy gum, "Is that Speed?" dominoes, then millions watching -> alone in the hotel room.
s = make('fame')
gen['spfame'] = [
    s('hook', 1165.55, 1170.75, [(1165.55, SR), (1167.88, (700, 1.1, 450)), (1169.71, SR)]),
    s('main', 1081.40, 1082.55, [(1081.40, EC)]),
    s('main_b', 1082.95, 1095.60, [(1082.95, EC), (1083.25, SL), (1089.5, (890, 1.32, 430))]),
    s('main_c', 1098.95, 1106.35, [(1098.95, SR), (1100.0, SC), (1102.64, TWO), (1104.6, (1330, 1.45, 520))]),
    s('main_d', 1106.50, 1111.30, [(1106.50, SR)]),
    s('main_e', 1160.40, 1165.15, [(1160.40, SL)], tx='small'),
]
cfg['spfame'] = {**BASE, 'src': 'sp_fame.mp4', 'music': ['interstellar_n', 140], 'noSkull': True,
    'top': 'Millions watch Speed… then he’s alone in his hotel room', 'hl': {'alone': '#FF2A2A'},
    'tints': [[['main_c', 'Boom'], 'R'], [['main_e', 'Indonesia'], 'G']],
    'punch': [['hook', 'mirror'], ['main_b', 'gum'], ['main_b', 'restaurant'], ['main_c', 'one'], ['main_c', 'dominoes'],
              ['main_d', 'earth'], ['main_e', 'all']],
    'blowouts': [], 'blackFlash': [], 'streaks': [['main_d'], ['main_e']],
    'extras': [{'at': ['main_c', 'Boom'], 'off': 18, 'kind': 'png', 'file': 'e_laugh.png', 'dur': 40, 'x': 830, 'y': 700, 'size': 190, 'sfx': 'r_wow.mp3', 'sv': 0.22}],
    'ask': [{'at': ['main_e', 'Indonesia'], 'text': 'Would you trade it for fame? 🤔'}]}

# 3) Money: six figures at 15, put it into a better PC, two cars, mom a house. Loops into "money just doesn't turn me on".
s = make('money')
gen['spmoney'] = [
    s('hook', 2417.10, 2422.25, [(2417.10, SR), (2419.46, SC)]),
    s('main', 2300.60, 2303.20, [(2300.60, SL)]),
    s('main_b', 2305.98, 2307.30, [(2305.98, SL)]),
    s('main_c', 2314.40, 2317.75, [(2314.40, (960, 1.0, 540))], tx='small'),
    s('main_d', 2337.58, 2344.25, [(2337.58, SL), (2341.63, EC)], drop=('Good.',)),
    s('main_e', 2347.42, 2353.65, [(2347.42, SR)]),
    s('main_f', 2385.65, 2390.45, [(2385.65, (900, 1.15, 470)), (2386.6, SL)]),
]
cfg['spmoney'] = {**BASE, 'src': 'sp_money.mp4', 'music': ['chess_n', 2.4],
    'top': 'Speed made six figures at 15… and bought just 2 cars', 'hl': {'six': '#58EE28', 'figures': '#58EE28'},
    'tints': [[['main_b', 'six'], 'G'], [['main_f', 'house'], 'G']],
    'punch': [['hook', 'turn'], ['main', '15'], ['main_c', 'PC'], ['main_d', 'two'], ['main_d', 'drive'], ['main_e', 'tours'],
              ['main_e', 'content'], ['main_f', 'mom'], ['main_f', 'dad']],
    'blowouts': [], 'blackFlash': [], 'streaks': [['main_c'], ['main_e']],
    'extras': [{'at': ['main_b', 'six'], 'off': 4, 'kind': 'sfx', 'file': 'r_money.mp3', 'v': 0.3},
               {'at': ['main_f', 'house'], 'kind': 'png', 'file': 'e_heart.png', 'dur': 34, 'x': 830, 'y': 760, 'size': 180, 'sfx': 'r_aww.mp3', 'sv': 0.22}],
    'ask': [{'at': ['main_f', 'dad'], 'text': 'What would you buy first? 💸'}]}

# 4) First million subs in one week at 16 (B-roll of the live counter), Emma: "300,000 slogging away… I need to do a backflip".
s = make('subs')
gen['spsubs'] = [
    s('hook', 2012.28, 2019.95, [(2012.28, TWO), (2012.76, (600, 1.05, 480)), (2017.14, SL), (2018.56, (640, 1.05, 480))]),
    s('main', 1998.15, 2012.28, [(1998.15, (760, 1.1, 480)), (2001.12, SL), (2003.13, (1050, 1.0, 540)), (2007.26, SL), (2008.76, TWO)]),
]
cfg['spsubs'] = {**BASE, 'src': 'sp_subs.mp4', 'music': ['monkeys_n', 0.5],
    'top': 'Speed hit 1 million subscribers in one week at 16', 'hl': {'one': '#58EE28', 'week': '#58EE28'},
    'tints': [[['main', 'week'], 'G']],
    'punch': [['hook', 'back'], ['hook', 'happening'], ['main', 'million'], ['main', '16'], ['main', 'fast']],
    'blowouts': [['main', 'week']], 'blackFlash': [], 'streaks': [],
    'extras': [{'at': ['hook', 'back'], 'off': 6, 'kind': 'png', 'file': 'e_laugh.png', 'dur': 36, 'x': 830, 'y': 720, 'size': 190, 'sfx': 'r_ayo.mp3', 'sv': 0.2},
               {'at': ['main', 'week'], 'off': 6, 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.25}],
    'ask': [{'at': ['main', 'week', 1], 'text': 'How fast did you hit 1k? 👀'}]}

# ---- batch 2 (user: "make more clips") ----
E = lambda x, z=1.1, y=450: (x, z, y)          # Emma at face x
S = lambda x, z=1.15, y=470: (x, z, y)         # Speed at face x

# 5) FIFA/Fox/YouTube gave him game rights: "I can stream games? What?" -> Emma: imagining the money "t-t-t"? "No, the streams."
s = make('fifa')
gen['spfifa'] = [
    s('hook', 1694.65, 1700.15, [(1694.65, (820, 1.0, 540)), (1698.49, S(940))]),
    s('main', 1630.65, 1638.85, [(1630.65, E(820, 1.15)), (1633.21, (1000, 1.0, 540)), (1637.05, (1040, 1.0, 540))], drop=('deal,',)),
    s('main_b', 1672.05, 1681.42, [(1672.05, (920, 1.0, 540)), (1675.47, E(720)), (1677.26, S(900))]),
    s('main_c', 1689.60, 1690.50, [(1689.60, (840, 1.0, 540))]),
]
cfg['spfifa'] = {**BASE, 'src': 'sp_fifa.mp4', 'music': ['dubist_n', 2.0],
    'top': 'Speed got FIFA rights… his first thought wasn’t money', 'hl': {'FIFA': '#58EE28', 'money': '#58EE28'},
    'tints': [[['main_b', 'crazy'], 'G']],
    'punch': [['hook', 'money'], ['hook', 'streams'], ['main', 'FIFA'], ['main', 'rights'], ['main_b', 'lose'], ['main_b', 'stream'], ['main_c', 'first']],
    'blowouts': [['main_b', 'games']], 'blackFlash': [], 'streaks': [['main_b'], ['main_c']],
    'extras': [{'at': ['hook', 'Nah'], 'kind': 'png', 'file': 'e_laugh.png', 'dur': 36, 'x': 830, 'y': 720, 'size': 190, 'sfx': 'r_huh.mp3', 'sv': 0.2},
               {'at': ['main_b', 'games'], 'off': 3, 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.22}],
    'ask': [{'at': ['main_c', 'first'], 'text': 'Content or the money first? 🤔'}]}

# 6) His rules: discipline, find your niche -> "I'm Speed. I'm the fastest man alive. I bark. Sui, that's me."
s = make('rules')
gen['sprules'] = [
    s('hook', 1767.85, 1772.62, [(1767.85, S(840, 1.18)), (1770.89, (940, 1.0, 540))]),
    s('main', 1742.45, 1743.40, [(1742.45, (800, 1.0, 540))]),
    s('main_b', 1755.27, 1756.55, [(1755.27, S(880, 1.18))]),
    s('main_c', 1757.60, 1763.10, [(1757.60, S(880, 1.18)), (1759.05, (880, 1.0, 540)), (1760.63, (960, 1.0, 540))]),
    s('main_d', 1764.30, 1767.60, [(1764.30, S(840, 1.18))]),
]
cfg['sprules'] = {**BASE, 'src': 'sp_rules.mp4', 'music': ['sigilo_n', 5.4],
    'top': 'Speed’s rules if you want to make it as a creator', 'hl': {'rules': '#58EE28'},
    'tints': [[['hook', 'bark'], 'G']],
    'punch': [['hook', 'fastest'], ['hook', 'Sui'], ['main', 'rules'], ['main_b', 'one'], ['main_c', 'show'], ['main_c', 'reps'], ['main_d', 'niche']],
    'blowouts': [['hook', 'Sui']], 'blackFlash': [], 'streaks': [['main_c'], ['main_d']],
    'extras': [{'at': ['main_c', 'discipline'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.25}],
    'ask': [{'at': ['main_d', 'Find', 1], 'text': 'What’s your niche? 👀'}]}

# 7) Back to school at 16 while streaming -> kicked out, isolated -> "yo, I'm just trying to make friends here."
s = make('school')
gen['spschool'] = [
    s('hook', 351.56, 355.20, [(351.56, S(930))], tx='small'),
    s('main', 327.10, 331.60, [(327.10, (920, 1.0, 540)), (330.12, E(740))]),
    s('main_b', 332.12, 347.30, [(332.12, E(740)), (332.46, S(860)), (337.17, E(820)), (339.01, S(940))]),
    s('main_c', 347.70, 351.56, [(347.70, E(860)), (349.47, S(930))]),
]
cfg['spschool'] = {**BASE, 'src': 'sp_school.mp4', 'music': ['blueyk_n', 23.5], 'noSkull': True,
    'top': 'Speed went back to school at 16… nobody talked to him', 'hl': {'nobody': '#FF2A2A'},
    'tints': [[['main_c', 'isolated'], 'R']],
    'punch': [['hook', 'friends'], ['main', 'fame'], ['main_b', 'normal'], ['main_b', 'school'], ['main_b', 'famous'], ['main_c', 'nobody']],
    'blowouts': [], 'blackFlash': [], 'streaks': [['main_b'], ['main_c']],
    'extras': [{'at': ['main_c', 'nobody'], 'kind': 'png', 'file': 'e_sob.png', 'dur': 34, 'x': 830, 'y': 760, 'size': 190, 'sfx': 'r_aww.mp3', 'sv': 0.2}],
    'ask': [{'at': ['main_c', 'talk'], 'text': 'Would you have talked to him? 🤔'}]}

# 8) His 3-box test for brand deals (fits who I am / fans love it / sustainable) -> "if it fits those three boxes, I give it a go." "So smart."
s = make('boxes')
gen['spboxes'] = [
    s('hook', 2179.45, 2184.95, [(2179.45, E(840)), (2180.47, S(960)), (2184.56, E(680))]),
    s('main', 2149.70, 2153.30, [(2149.70, E(820))]),
    s('main_b', 2158.55, 2160.10, [(2158.55, E(820)), (2158.86, S(960))]),
    s('main_c', 2163.48, 2164.35, [(2163.48, E(820))]),
    s('main_d', 2164.45, 2179.20, [(2164.45, E(820)), (2165.12, S(960))], drop=('now.',)),
]
cfg['spboxes'] = {**BASE, 'src': 'sp_boxes.mp4', 'music': ['uranium_n', 9.3], 'noSkull': True,
    'top': 'Speed’s 3-box test before he says yes to any brand deal', 'hl': {'3-box': '#58EE28'},
    'tints': [[['main_d', 'fake'], 'R'], [['hook', 'go'], 'G']],
    'punch': [['hook', 'three'], ['main', 'work'], ['main_b', 'three'], ['main_d', 'first'], ['main_d', 'second'], ['main_d', 'third'], ['main_d', 'sustainable']],
    'blowouts': [], 'blackFlash': [], 'streaks': [['main_d']],
    'extras': [{'at': ['hook', 'smart'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.28}],
    'ask': [{'at': ['main_d', 'third'], 'text': 'Which box matters most? 👀'}]}

# 9) Speed asks Emma how to keep the hype after launch -> cherry on the icing vs the cake -> "focus on the product and your customer."
s = make('emma')
gen['spemma'] = [
    s('hook', 3015.65, 3018.00, [(3015.65, E(780))]),
    s('main', 2964.40, 2970.90, [(2964.40, E(880)), (2965.09, S(960))]),
    s('main_b', 2995.47, 3015.30, [(2995.47, E(800)), (2997.62, (1020, 1.0, 540)), (2998.70, (860, 1.0, 540)), (3004.21, TWO), (3007.92, E(840))]),
]
cfg['spemma'] = {**BASE, 'src': 'sp_emma.mp4', 'music': ['buzeira_n', 19.3], 'noSkull': True,
    'top': 'Emma Grede’s advice to Speed on keeping the hype', 'hl': {'hype': '#58EE28'},
    'tints': [[['main_b', 'cake'], 'G']],
    'punch': [['hook', 'product'], ['hook', 'customer'], ['main', 'sustain'], ['main_b', 'everybody'], ['main_b', 'cherry'], ['main_b', 'two'], ['main_b', 'startup']],
    'blowouts': [], 'blackFlash': [], 'streaks': [['main_b']],
    'extras': [],
    'ask': [{'at': ['main_b', 'apparel'], 'text': 'Would you buy his shoe? 👟'}]}

# ---- Deadzzz versions (user's preset packs: vipfx texts, SE Speed Edits cc/text_anim, EDITING PACK CCs, snow overlay) ----
# Same cuts. Lemon Milk caps + neon glow, 3-word lines, key words coloured, SE grade (tools/grade_se.sh -> sp_<clip>_se.mp4),
# vipfx falling-snow overlay (screen, 40 %) over the box for the whole clip. Music/SFX/logo unchanged.
import copy
B, G, M, R, O = '#2E9BFF', '#3BE83B', '#E81CE8', '#FF1A1A', '#FFB020'
DZ = {
 'spmom': ("Speed streamed in secret at 15... until his mom found out", {'found': R, 'out': R},
           {'secret': O, '15': O, 'mom': M, 'youtube': R, 'internet': B, '$20': G, 'paycheck': G, 'google': B, 'adsense': B, 'dad': M, 'streaming': B, 'career': G, 'here': G, 'reason': M}),
 'spfame': ("Millions watch Speed... then he's alone in his hotel room", {'alone': R},
           {'gum': O, 'deli': O, 'mall': B, 'restaurant': B, 'family': M, 'relax': G, 'one': R, 'person': R, 'dominoes': O, 'boom': R, 'earth': G, 'indonesia': G, 'mirror': M, 'hotel': B, 'whoa': R}),
 'spmoney': ("Speed made six figures at 15... and bought just 2 cars", {'six': G, 'figures': G},
           {'money': G, 'six': G, 'figures': G, '15': O, 'pc': B, 'two': O, 'cars': O, 'tours': M, 'content': B, 'house': G, 'mom': M, 'dad': M, 'car': O, 'turn': R}),
 'spsubs': ("Speed hit 1 million subscribers in one week at 16", {'one': G, 'week': G},
           {'million': G, 'subscribers': B, 'week': G, '16': O, 'fast': R, '300000': O, 'backflip': M, 'happening': R}),
 'spfifa': ("Speed got FIFA rights... his first thought wasn't money", {'FIFA': G, 'money': G},
           {'fifa': G, 'fox': B, 'youtube': R, 'rights': O, 'games': G, 'crazy': R, 'money': G, 'streams': B, 'mind': M}),
 'sprules': ("Speed's rules if you want to make it as a creator", {'rules': G},
           {'discipline': R, 'one': O, 'two': O, 'niche': G, 'yourself': G, 'speed': B, 'fastest': O, 'alive': O, 'bark': M, 'sui': G, 'reps': B, 'hours': B, 'rules': G}),
 'spschool': ("Speed went back to school at 16... nobody talked to him", {'nobody': R},
           {'school': B, '16': O, 'kicked': R, 'out': R, 'famous': O, 'isolated': M, 'nobody': R, 'friends': G, 'normal': B, 'fame': O}),
 'spboxes': ("Speed's 3-box test before he says yes to any brand deal", {'3-box': G},
           {'three': G, 'boxes': G, 'first': O, 'second': O, 'third': O, 'fans': B, 'fake': R, 'sustainable': M, 'smart': G, 'go': G}),
 'spemma': ("Emma Grede's advice to Speed on keeping the hype", {'hype': G},
           {'hype': G, 'cherry': R, 'cake': M, 'product': B, 'customer': O, 'two': O, 'startup': B, 'marketing': O}),
}
for k, (top, hl, caphl) in DZ.items():
    n = sum(x['durationInFrames'] for x in gen[k])
    d = copy.deepcopy(cfg[k]); gen[k + 'dz'] = gen[k]
    d.update({'style': 'deadzzz', 'noSkull': True, 'capChunk': 3, 'capSize': 60, 'topSize': 46, 'src': d['src'].replace('.mp4', '_se.mp4'),
              'top': top, 'hl': hl, 'capHl': caphl})
    d['extras'] = d['extras'] + [{'at': ['hook'], 'off': o, 'kind': 'ov', 'file': 'r_snow.mp4', 'dur': min(300, n - o), 'op': 0.4} for o in range(0, n, 300)]
    cfg[k + 'dz'] = d

json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
for k, v in gen.items():
    print(k, round(sum(x['durationInFrames'] for x in v) / 30, 1), 's')
    for x in v: print('  ', x['id'], ' '.join(w['word'] for w in x['words']))
