# Trevor Lawrence / Backyard Breaks: "who is your NBA GOAT" (tracker row 10.20.26, "DELLY IS THE NEW GOAT"). VverPaldo default.
# Hook = payoff (13.40-17.10: Dellavedova answer, "oh no", laugh capped 1.44 s) -> white flash -> question in order -> Trevor thinking,
# ending right before his answer so it loops. Pause 3.60->4.62 trimmed. The thinking beat (8.90-13.40) is kept: it is the joke,
# and the clip must stay >= 15 s for the campaign.
import json
TX = json.load(open('../footage/tl/goat.json'))
FIX = {'Delvedova.': 'Dellavedova.', 'goat?': 'GOAT?'}
W = [(a, b, FIX.get(w.strip(), w.strip())) for s in TX for a, b, w in s['w']]
WIDE, LEFT, TREV, FACE, RIGHT = (960, 1), (600, 1.4, 470), (990, 1.6, 450), (990, 1.9, 420), (1420, 1.4, 470)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2] if len(f) > 2 else 540] for t, f in shots], 'words': words}
gen = {'tlgoat': [
    scene('hook', 13.40, 17.10, [(13.40, TREV), (14.90, WIDE), (15.95, LEFT)]),
    scene('main', 0.00, 3.85, [(0.00, LEFT), (2.28, TREV)]),
    scene('main_b', 4.40, 7.60, [(4.40, FACE), (5.70, WIDE), (6.60, TREV)]),
    scene('main_c', 8.90, 13.40, [(8.90, (990, 1.9, 570)), (10.50, (980, 1.25, 640)), (12.00, (990, 1.6, 600))]),
]}
cfg = {'tlgoat': {
    'top': "Trevor Lawrence's NBA GOAT is not who you think", 'hl': {'not': '#FF2A2A'}, 'cta': '', 'music': ['goodbye', 30], 'musicVol': 0.55,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_goat.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['main', 'GOAT'], 'G'], [['hook', 'Oh'], 'R']], 'rizz': [],
    'punch': [['hook', 'Matthew'], ['hook', 'no'], ['main', 'NBA'], ['main_b', 'NBA'], ['main_b', 'Greatest']],
    'blowouts': [['hook', 'Dellavedova']], 'blackFlash': [['main_c']], 'streaks': [['main_b']],
    'extras': [
        {'at': ['hook', 'Dellavedova'], 'kind': 'png', 'file': 'i_delly.png', 'dur': 40, 'x': 800, 'y': 760, 'size': 360, 'sfx': 'r_wow.mp3', 'sv': 0.45},
        {'at': ['hook', 'no'], 'off': 12, 'kind': 'png', 'file': 'e_laugh.png', 'dur': 30, 'x': 260, 'y': 720, 'size': 190, 'sfx': 'r_aww.mp3', 'sv': 0.35},
        {'at': ['main_c'], 'off': 8, 'kind': 'png', 'file': 'e_think.png', 'dur': 40, 'x': 820, 'y': 720, 'size': 190},
        {'at': ['main_c'], 'off': 4, 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.4},
        {'at': ['main_c'], 'off': 75, 'kind': 'sfx', 'file': 'r_riser.mp3', 'v': 0.3}],
    'ask': [{'at': ['main_c'], 'text': "Who's your NBA GOAT? 🐐"}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
