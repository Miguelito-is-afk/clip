# Trevor Lawrence / Backyard Breaks: "a whole other layer" (third cut of the "coen" video, 43.9-66.3 s - unused by tlcoen/tlcover3).
# Default (VverPaldo) style. Hook = Trevor: "but it's just a whole other... layer of how to diagnose the defense and what you're looking for."
# Hard cut, then in order: past systems were different / didn't put as much on the QB / plays called in the huddle, run + protection
# adjustments / some of that got me prepared for this -> loops into "but it's just a whole other layer". No card -> no price.
import json
TX = json.load(open('../footage/tl/coen.json'))
W = [(a, b, w.strip()) for s in TX for a, b, w in s['w']]
L, T, TF = (420, 1.6, 480), (1000, 1.6, 470), (1000, 1.9, 450)
T2, TF2 = (1000, 1.6, 575), (1000, 1.9, 565)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tllayer': [
    scene('hook', 59.08, 60.45, [(59.08, TF)]),
    scene('hook_b', 62.55, 66.40, [(62.55, TF), (64.40, T)]),
    scene('main', 43.85, 48.20, [(43.85, T), (46.45, TF)]),
    scene('main_b', 48.20, 53.95, [(48.20, T), (51.00, TF), (52.85, T)]),
    scene('main_c', 54.15, 59.08, [(54.15, TF2), (56.80, T2)]),
]}
cfg = {'tllayer': {
    'top': "Trevor on why this offense is a whole other level", 'hl': {'whole': '#3BE83B', 'other': '#3BE83B', 'level': '#3BE83B'},
    'cta': '', 'music': ['goodbye', 80], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_coen.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook_b', 'layer'], 'G'], [['main', 'much'], 'G']], 'rizz': [],
    'punch': [['hook', 'whole'], ['hook_b', 'layer'], ['hook_b', 'diagnose'], ['hook_b', 'defense'], ['main', 'past'], ['main', 'different.'],
              ['main', 'quarterbacks,'], ['main_b', 'huddle,'], ['main_b', 'run'], ['main_b', 'protection'], ['main_c', 'prepared']],
    'blowouts': [['hook_b', 'layer']], 'blackFlash': [['main_b']], 'streaks': [['main'], ['main_c']],
    'extras': [
        {'at': ['hook_b', 'diagnose'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.4},
        {'at': ['main', 'quarterbacks,'], 'kind': 'png', 'file': 'e_think.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170},
        {'at': ['main_b', 'protection'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_c', 'got'], 'text': 'Could YOU learn this offense? 🧠'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tllayer']: print(s['id'], ' '.join(w['word'] for w in s['words']))
