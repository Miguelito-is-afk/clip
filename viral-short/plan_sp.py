# IShowSpeed x Aspire with Emma Grede (campaign: Clipping Culture, Dec 2026). VverPaldo, square box, Aspire logo watermark.
# Sources: public/sp_<clip>.mp4 = graded excerpts of the episode (tools/grade.sh), starting at OFF[clip] s of the full episode.
# Times below are FULL-EPISODE seconds (footage/speed.json, small.en); captions come from the medium.en excerpt transcripts
# (footage/sp_<clip>.json). Hook = payoff line -> 2-frame white flash -> story in order, ending right before the hook line.
# Music per mood, loudness-matched to -20 LUFS (res/*_n.mp3) at 0.3 ~= 14 dB under the voices (campaign: voice clearly audible).
import json

OFF = {'mom': 871.5, 'fame': 1080.5, 'money': 2299.5, 'subs': 1997.5}
FIX = {'mom': {},
       'fame': {"domino's": 'dominoes'},
       'money': {},
       'subs': {}}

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
    s('hook', 2012.28, 2019.95, [(2012.28, TWO), (2012.76, (1250, 1.05, 520)), (2017.14, SL), (2018.56, (1250, 1.05, 520))]),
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

json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
for k, v in gen.items():
    print(k, round(sum(x['durationInFrames'] for x in v) / 30, 1), 's')
    for x in v: print('  ', x['id'], ' '.join(w['word'] for w in x['words']))
