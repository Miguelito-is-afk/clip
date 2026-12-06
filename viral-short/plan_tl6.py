# Trevor Lawrence / Backyard Breaks: Tiger Woods auto -> "goated pen" -> "Ironically, Peyton Manning told me that" (tracker row 10.20.26
# "T LAW IS FOR THE HOBBY AND THE PEOPLE !"). The Anthony Richardson autograph roast (10.4-21.6 s) is cut: it can read as hosts
# disrespecting a player. No value in tracker/footage -> no price. Hook = Peyton line -> flash -> story in order -> loops into hook.
import json
TX = json.load(open('../footage/tl/tauto.json'))
FIX = {'Goated': 'goated'}
W = [(a, b, FIX.get(w.strip(), w.strip())) for s in TX for a, b, w in s['w']]
WIDE, TREV, TFACE, TSLAB, RIGHT, GRANT, DUOR = (960, 1), (975, 1.6, 470), (975, 1.9, 450), (975, 1.8, 790), (1500, 1.6, 480), (420, 1.6, 480), (1260, 1.3, 520)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2] if len(f) > 2 else 540] for t, f in shots], 'words': words}
gen = {'tlpen': [
    scene('hook', 27.30, 29.95, [(27.30, TREV)]),
    scene('hook_b', 30.60, 32.40, [(30.60, TFACE)]),
    scene('main', 0.00, 6.55, [(0.00, TSLAB), (3.04, RIGHT), (6.20, TREV)]),
    scene('main_b', 6.60, 10.38, [(6.60, GRANT), (9.26, WIDE)]),
    scene('main_c', 22.20, 27.30, [(22.20, DUOR), (24.30, TREV), (25.52, (975, 1.35, 640))]),
]}
cfg = {'tlpen': {
    'top': 'Peyton Manning told Trevor Lawrence the same thing', 'hl': {'Peyton': '#58EE28', 'Manning': '#58EE28'},
    'cta': '', 'music': ['goodbye', 10], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_tauto.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['main', 'goated'], 'G'], [['hook_b', 'Peyton'], 'G']], 'rizz': [],
    'punch': [['hook', 'told'], ['hook_b', 'Manning'], ['main', 'awesome'], ['main', 'sick'], ['main', 'pen'], ['main_b', 'look'], ['main_b', 'big'],
              ['main_c', 'autos'], ['main_c', 'beautiful'], ['main_c', 'goated']],
    'blowouts': [['hook_b', 'Peyton']], 'blackFlash': [['main_c']], 'streaks': [['main_b'], ['main_c', 'Every']],
    'extras': [
        {'at': ['main', 'goated'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.4},
        {'at': ['main_c', 'goated'], 'kind': 'ov', 'file': 'r_gflash.mp4', 'dur': 30, 'op': 0.9},
        {'at': ['main_c', 'goated'], 'off': 2, 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.4},
        {'at': ['hook_b', 'Peyton'], 'off': 3, 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.35},
        {'at': ['main_b', 'look'], 'kind': 'png', 'file': 'e_think.png', 'dur': 30, 'x': 820, 'y': 720, 'size': 170}],
    'ask': [{'at': ['main_c', 'Every'], 'text': 'Best autograph in the NFL? ✍️'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlpen']: print(s['id'], ' '.join(w['word'] for w in s['words']))
