# Trevor Lawrence / Backyard Breaks: National Treasures rip -> True RPA Gold (tracker row 10.20.26 "TREVOR RIPS HIS YEAR NATIONAL TREASURES").
# Value overlay uses ONLY what the host says on camera ("back in 2021 ... I promise you 20,000 ... now? 200, 500 bucks maybe"):
# the tracker gives no value. Hook = that payoff -> flash -> story in order, ending right before "Oh my god" so it loops.
# Card name: audio "Justin Beals" = Justin Fields (host: "Davis Mills was ... Fields", 2021 class); not readable on the card.
import json
TX = json.load(open('../footage/tl/nt.json'))
FIX = {'Beals.': 'Fields.', 'golds.': 'gold.'}
W = []
for s in TX:
    for a, b, w in s['w']:
        w = w.strip()
        if w.startswith(',') and W: W[-1] = (W[-1][0], b, W[-1][2] + w)   # "15" ",000" -> "15,000"
        else: W.append((a, b, FIX.get(w, w)))
WIDE, PEOPLE, TREV, CARD = (960, 1), (920, 1.33, 520), (960, 1.6, 480), (900, 2.1, 820)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2] if len(f) > 2 else 540] for t, f in shots], 'words': words}
gen = {'tlnt': [
    scene('hook', 123.10, 129.65, [(123.10, TREV), (124.79, CARD), (126.41, WIDE), (127.83, TREV)]),
    scene('hook_b', 130.55, 132.75, [(130.55, PEOPLE)]),
    scene('main', 0.00, 3.95, [(0.00, WIDE), (1.54, (1050, 1.5, 500))]),
    scene('main_b', 94.55, 98.85, [(94.55, PEOPLE), (96.53, TREV)]),
    scene('main_c', 115.75, 118.10, [(115.75, WIDE)]),
    scene('main_d', 119.68, 123.10, [(119.68, TREV), (121.40, CARD)]),
]}
cfg = {'tlnt': {
    'top': 'This card was a $20,000 pull in 2021', 'hl': {'$20,000': '#58EE28'},
    'top2': {'text': 'Now? Maybe $200-$500', 'at': 6.6, 'dur': 2.2},
    'cta': '', 'music': ['goodbye', 60], 'musicVol': 0.41,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_nt.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', '20,000'], 'G'], [['hook_b', 'maybe'], 'R'], [['main', '15,000'], 'G'], [['main_d', 'Justin'], 'G']], 'rizz': [],
    'punch': [['hook', 'god'], ['hook', '2021'], ['hook', 'now'], ['hook_b', '200'], ['main', 'patch'], ['main_b', 'rookie'], ['main_b', 'RPA'], ['main_c', 'chasing'], ['main_d', 'slide'], ['main_d', 'name']],
    'blowouts': [['hook', '20,000']], 'blackFlash': [['main_c']], 'streaks': [['main_b'], ['main_d']],
    'extras': [
        {'at': ['hook', '20,000'], 'kind': 'ov', 'file': 'r_gflash.mp4', 'dur': 30, 'op': 0.9},
        {'at': ['hook', '20,000'], 'off': 2, 'kind': 'sfx', 'file': 'r_money.mp3', 'v': 0.45},
        {'at': ['hook_b', 'maybe'], 'kind': 'sfx', 'file': 'r_fah.mp3', 'v': 0.4},
        {'at': ['main_b', 'RPA'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.35},
        {'at': ['main_d'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.35},
        {'at': ['main_d', 'Justin'], 'off': -12, 'kind': 'sfx', 'file': 'r_riser.mp3', 'v': 0.3}],
    'ask': [{'at': ['main_d', 'see'], 'text': 'Hold it or sell it? 🤔'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlnt']: print(s['id'], ' '.join(w['word'] for w in s['words']))
