# Trevor Lawrence / Backyard Breaks: T-Law packs (tracker row "GRANT IS EXPLAINING WHAT BACKYARD PACKS IS").
# Default (VverPaldo) style. Hook = Grant: "Would be you." Trevor: "It's kind of weird." "Like every card?" (Grant facepalm).
# Hard cut, then in order: digital repack backyardpacks.com, shipped to your house / "the T-Law pack should be live...
# every pack you open would be a Trevor Lawrence" -> loops into "Would be you." No price said -> no price.
import json
TX = json.load(open('../footage/tl/packs.json'))
W = []
for s in TX:
    for a, b, w in s['w']:
        w = w.strip()
        if w[:1] in '-.' and W: W[-1] = (W[-1][0], b, W[-1][2] + w)   # "T" "-Law" -> "T-Law", "backyardpacks" ".com"
        else: W.append((a, b, w))
L, T, TF, R = (420, 1.6, 480), (1000, 1.6, 470), (1000, 1.9, 450), (1540, 1.6, 470)
TF2 = (1000, 1.9, 565)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tlpacks': [
    scene('hook', 21.60, 24.80, [(21.60, L), (22.62, TF), (24.10, L)]),
    scene('main', 0.00, 9.45, [(0.00, L), (3.30, T), (5.60, L), (7.10, TF)]),
    scene('main_b', 15.55, 21.60, [(15.55, L), (17.25, TF), (19.25, L), (20.70, TF2)]),
]}
cfg = {'tlpacks': {
    'top': "Trevor Lawrence reacts to packs full of only HIM", 'hl': {'only': '#FF2A2A', 'HIM': '#FF2A2A'},
    'cta': '', 'music': ['goodbye', 35], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_packs.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'weird'], 'R'], [['main_b', 'T-Law', 1], 'G']], 'rizz': [],
    'punch': [['hook', 'you'], ['hook', 'weird'], ['hook', 'every'], ['hook', 'card', 1], ['main', 'digital'], ['main', 'backyardpacks'],
              ['main', 'house'], ['main_b', 'T-Law'], ['main_b', 'live'], ['main_b', 'T-Law', 1], ['main_b', 'Trevor']],
    'blowouts': [['hook', 'weird']], 'blackFlash': [['main_b']], 'streaks': [['main', 'where'], ['main_b', 'So']],
    'extras': [
        {'at': ['hook', 'weird'], 'off': 4, 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.35},
        {'at': ['hook', 'card', 1], 'kind': 'png', 'file': 'e_skull.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 190, 'sfx': 'r_fah.mp3', 'sv': 0.3},
        {'at': ['main', 'backyardpacks'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35},
        {'at': ['main_b', 'Trevor'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3}],
    'ask': [{'at': ['main_b', 'every'], 'text': 'Would YOU rip a T-Law pack? 🔥'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlpacks']: print(s['id'], ' '.join(w['word'] for w in s['words']))
