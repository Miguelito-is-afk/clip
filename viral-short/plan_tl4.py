# Trevor Lawrence / Backyard Breaks: Grant gifts Trevor an Exquisite Tiger Woods game-worn patch auto booklet (tracker row 10.20.26
# "ONLY THE BEST FOR THE DUVAL PRINCE"). No value in tracker or footage -> rarity text, no price. Hook = "That's for me?" payoff ->
# flash -> story in order (coffee joke cut: filler + misheard), ending right before the hook line so it loops. Pauses > 0.6 s trimmed.
import json
TX = json.load(open('../footage/tl/tiger.json'))
FIX = {'exquisite,': 'Exquisite,', 'GameWorn': 'game-worn'}
W = []
for s in TX:
    for a, b, w in s['w']:
        w = w.strip()
        if w.startswith('.') and W: W[-1] = (W[-1][0], b, W[-1][2] + w)   # "9" ".5" -> "9.5"
        else: W.append((a, b, FIX.get(w, w)))
WIDE, DUO, GRANT, SLAB, BOOK, TREV, TSLAB = (960, 1), (780, 1.25, 540), (560, 1.5, 520), (650, 2.0, 790), (720, 1.9, 795), (1000, 1.6, 480), (1030, 1.7, 700)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2] if len(f) > 2 else 540] for t, f in shots], 'words': words}
gen = {'tltiger': [
    scene('hook', 25.95, 29.26, [(25.95, TREV), (26.70, DUO), (28.70, TSLAB)]),
    scene('main', 0.00, 1.95, [(0.00, DUO)]),
    scene('main_b', 2.55, 5.75, [(2.55, GRANT), (4.56, SLAB)]),
    scene('main_b2', 6.20, 6.95, [(6.20, SLAB)]),
    scene('main_c', 8.15, 11.55, [(8.15, SLAB), (10.40, GRANT)]),
    scene('main_d', 17.80, 25.95, [(17.80, BOOK), (20.34, BOOK), (22.95, TREV), (24.10, DUO)]),
]}
cfg = {'tltiger': {
    'top': "Trevor Lawrence got Tiger's game-worn auto", 'hl': {"Tiger's": '#58EE28'},
    'cta': '', 'music': ['goodbye', 90], 'musicVol': 0.41,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_tiger.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['main_b', 'Exquisite'], 'G'], [['main_d', 'Wow'], 'G']], 'rizz': [],
    'punch': [['hook', 'me'], ['hook', 'golfer'], ['main', 'toes'], ['main_b', 'four'], ['main_b2', 'Tiger'], ['main_c', 'Patch'], ['main_c', '9.5'],
              ['main_d', 'Tiger'], ['main_d', 'shirt'], ['main_d', 'glove'], ['main_d', 'cap'], ['main_d', 'package']],
    'blowouts': [['hook', 'me']], 'blackFlash': [['main_d']], 'streaks': [['main_c'], ['main_d', 'that']],
    'extras': [
        {'at': ['main_c', 'Patch'], 'kind': 'ov', 'file': 'r_gflash.mp4', 'dur': 30, 'op': 0.9},
        {'at': ['main_c', 'Patch'], 'off': 2, 'kind': 'sfx', 'file': 'r_money.mp3', 'v': 0.45},
        {'at': ['main_c', '9.5'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.4},
        {'at': ['main_d', 'Wow'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.35},
        {'at': ['hook', 'awesome'], 'kind': 'png', 'file': 'e_heart.png', 'dur': 14, 'x': 820, 'y': 700, 'size': 170, 'sfx': 'r_aww.mp3', 'sv': 0.3}],
    'ask': [{'at': ['main_d', 'So'], 'text': 'Would you ever sell this? 🤔'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tltiger']: print(s['id'], ' '.join(w['word'] for w in s['words']))
