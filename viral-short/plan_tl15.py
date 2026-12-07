# Trevor Lawrence / Backyard Breaks: Lair invite (tracker row "TREVOR SAID HE IS DOWN FOR A LAIR STREAM").
# Default (VverPaldo) style. Hook = Trevor: "You guys are always welcome. You guys know that in Jacksonville." -> "We appreciate it. 100%."
# Hard cut, then in order: "He was everything we envisioned and more" / would you come back to the Lair in the off season? /
# Fort Lauderdale, rip product and chill / "Yeah, that'd be awesome." -> loops into "You guys are always welcome". No card -> no price.
import json
TX = json.load(open('../footage/tl/lair.json'))
FIXT = {2.02: 'and', 6.98: 'Lair'}   # whisper: "envisioned in more", "the layer"
W = [(a, b, FIXT.get(round(a, 2), w.strip())) for s in TX for a, b, w in s['w']]
L, T, TF, R = (390, 1.6, 520), (980, 1.6, 560), (980, 1.9, 560), (1510, 1.6, 540)
TF2 = (980, 1.9, 665)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tllair': [
    scene('hook', 15.40, 19.20, [(15.40, TF), (18.15, R)]),
    scene('main', 0.00, 15.40, [(0.00, L), (3.55, R), (4.90, TF), (5.50, L), (8.10, T), (9.85, R), (12.40, L), (14.20, TF2)]),
]}
cfg = {'tllair': {
    'top': "Trevor Lawrence is down to pull up to the Lair 👀", 'hl': {'Lair': '#FFD400'},
    'cta': '', 'music': ['goodbye', 60], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_lair.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'welcome'], 'G'], [['main', 'awesome'], 'G']], 'rizz': [],
    'punch': [['hook', 'always'], ['hook', 'welcome'], ['hook', 'Jacksonville'], ['hook', '100'], ['main', 'everything'], ['main', 'envisioned'],
              ['main', 'honestly'], ['main', 'Lair'], ['main', 'Florida'], ['main', 'Lauderdale', 1], ['main', 'rip'], ['main', 'awesome']],
    'blowouts': [['hook', 'welcome']], 'blackFlash': [['main', 'Would']], 'streaks': [['main', 'Yeah'], ['main', 'Like']],
    'extras': [
        {'at': ['hook', 'welcome'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.4},
        {'at': ['main', 'envisioned'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main', 'Lair'], 'kind': 'png', 'file': 'e_think.png', 'dur': 28, 'x': 820, 'y': 700, 'size': 170, 'sfx': 'r_suspense.mp3', 'sv': 0.3},
        {'at': ['main', 'awesome'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main', 'rip'], 'text': 'Should Trevor pull up to the Lair? 👀'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tllair']: print(s['id'], ' '.join(w['word'] for w in s['words']))
