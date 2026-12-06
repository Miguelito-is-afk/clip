# Trevor Lawrence / Backyard Breaks: the NFL playbook (tracker row "GRANT TALKS WITH TREVOR ABOUT HOW COMPLEX THE NFL PLAYBOOK IS").
# Default (VverPaldo) style. Hook = Trevor: "So you're just installing your entire offense, which is hundreds of plays."
# Hard cut, then in order: Grant's question / OTAs, practicing against your own team, training camp's the same thing
# -> loops straight into "So you're just installing your entire offense". No card -> no price.
import json
TX = json.load(open('../footage/tl/playbook.json'))
FIX = {'pricing': 'practicing'}
W = []
for s in TX:
    for a, b, w in s['w']:
        w = w.strip()
        if w.startswith('-') and W: W[-1] = (W[-1][0], b, W[-1][2] + w)   # "week" "-to" "-week" -> "week-to-week"
        else: W.append((a, b, FIX.get(w, w)))
L, T, TF, R = (420, 1.6, 480), (1000, 1.6, 470), (1000, 1.9, 450), (1540, 1.6, 470)
T2, TF2 = (1000, 1.6, 575), (1000, 1.9, 565)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tlplaybook': [
    scene('hook', 14.20, 18.35, [(14.20, T), (16.55, TF)]),
    scene('main', 0.00, 3.45, [(0.00, L)]),
    scene('main_b', 3.50, 14.20, [(3.50, T), (7.60, TF), (9.25, T2), (11.20, TF2)]),
]}
cfg = {'tlplaybook': {
    'top': "How big is Trevor Lawrence's NFL playbook?", 'hl': {'NFL': '#3BE83B', 'playbook?': '#3BE83B'},
    'cta': '', 'music': ['goodbye', 0], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_playbook.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'hundreds'], 'G'], [['main_b', 'OTAs'], 'G']], 'rizz': [],
    'punch': [['hook', 'installing'], ['hook', 'entire'], ['hook', 'hundreds'], ['hook', 'plays'], ['main', 'playbook'], ['main', 'week'],
              ['main_b', 'offense'], ['main_b', 'whole'], ['main_b', 'OTAs'], ['main_b', 'own'], ['main_b', 'training']],
    'blowouts': [['hook', 'hundreds']], 'blackFlash': [['main_b']], 'streaks': [['main_b', 'so']],
    'extras': [
        {'at': ['hook', 'hundreds'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35},
        {'at': ['hook', 'plays'], 'off': 6, 'kind': 'png', 'file': 'e_think.png', 'dur': 28, 'x': 820, 'y': 700, 'size': 180},
        {'at': ['main', 'week'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.3},
        {'at': ['main_b', 'same'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_b', 'because'], 'text': 'Could YOU learn it in 3 months? 🧠'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlplaybook']: print(s['id'], ' '.join(w['word'] for w in s['words']))
