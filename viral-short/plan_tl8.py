# Trevor Lawrence / Backyard Breaks: PSA 10 celly (tracker row 10.20.26 "TREVOR PSA 10 CELLY COMING TO A ENDZONE NEAR YOU !").
# Deadzzz style. Hook = "just 10-10" -> Trevor does it ("10-10, it's easy") -> "I like that". Story in order ends on "you point and go like,"
# which runs straight back into "just 10-10" (seamless loop). No card value in this clip -> no price.
import json
TX = json.load(open('../footage/tl/celly.json'))
FIX = {'Selly': 'celly', 'Bishaw': 'Bishaw', 'Tuddy.': 'tuddy.'}
W = []
for s in TX:
    for a, b, w in s['w']:
        w = w.strip()
        if w.startswith('-') and W: W[-1] = (W[-1][0], b, W[-1][2] + w)   # "10" "-10" -> "10-10"
        else: W.append((a, b, FIX.get(w, w)))
WIDE, GT, GRANT, TREV, TFACE = (960, 1), (650, 1.3, 520), (380, 1.6, 470), (975, 1.6, 470), (975, 1.9, 440)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2] if len(f) > 2 else 540] for t, f in shots], 'words': words}
gen = {'tlcelly': [
    scene('hook', 27.15, 30.40, [(27.15, GRANT), (28.10, TREV), (29.38, GT)]),
    scene('main', 3.95, 11.65, [(3.95, GRANT), (6.26, TREV), (8.60, TFACE), (9.52, GT)]),
    scene('main_b', 11.95, 20.35, [(11.95, GRANT), (12.98, TFACE), (15.62, GT), (17.28, GRANT)]),
    scene('main_c', 20.80, 27.15, [(20.80, GT), (23.12, TREV), (25.52, GRANT)]),
]}
cfg = {'tlcelly': {
    'style': 'deadzzz', 'noSkull': True, 'capChunk': 3, 'capSize': 60, 'topSize': 52,
    'top': "Trevor Lawrence's next TD celly might be a PSA 10", 'hl': {'PSA': '#3BE83B', '10': '#3BE83B', 'celly': '#FFB020'},
    'capHl': {'celly': '#FFB020', 'touchdown': '#2E9BFF', 'tuddy': '#2E9BFF', 'dance': '#FF1A1A', 'choreographed': '#E81CE8',
              '1010': '#3BE83B', 'psa': '#3BE83B', 'best': '#3BE83B', 'grade': '#3BE83B', 'easy': '#2E9BFF', 'collectors': '#FFB020',
              'stadium': '#2E9BFF', 'point': '#FFB020', 'like': '#FFFFFF'},
    'cta': '', 'music': ['goodbye', 70], 'musicVol': 0.42,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_celly_se.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', '10-10', 1], 'G'], [['main_b', 'dance'], 'R'], [['main_c', '10-10'], 'G']], 'rizz': [],
    'punch': [['hook', '10-10'], ['hook', 'easy'], ['hook', 'like'], ['main', 'celly'], ['main', 'touchdown'], ['main', 'depends'],
              ['main_b', 'tuddy'], ['main_b', 'choreographed'], ['main_b', 'stadium'], ['main_b', 'point'], ['main_c', 'PSA'], ['main_c', 'best'], ['main_c', 'point']],
    'blowouts': [['hook', '10-10', 1]], 'blackFlash': [['main_c']], 'streaks': [['main_b'], ['main_c', 'So', 1]],
    'extras': [
        {'at': ['hook', '10-10', 1], 'kind': 'ov', 'file': 'r_gflash.mp4', 'dur': 30, 'op': 0.9},
        {'at': ['hook', '10-10', 1], 'off': 2, 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.45},
        {'at': ['hook', 'like'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main_b', 'dance'], 'off': 4, 'kind': 'png', 'file': 'e_laugh.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 190, 'sfx': 'r_huh.mp3', 'sv': 0.35},
        {'at': ['main_c', '10-10'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.4},
        {'at': ['main', 'depends'], 'kind': 'png', 'file': 'e_think.png', 'dur': 26, 'x': 820, 'y': 700, 'size': 170}],
    'ask': [{'at': ['main_c', 'best'], 'text': 'Should Trevor do this celly? 🏈'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlcelly']: print(s['id'], ' '.join(w['word'] for w in s['words']))
