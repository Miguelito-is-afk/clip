# Trevor Lawrence / Backyard Breaks: "pulls his teammate" (tracker row 10.20.26). VverPaldo default.
# Hook = payoff line (19.00-25.75) -> hard cut + white flash -> story in order 0.00-19.00 (loops into the hook).
# Pause 12.80->13.78 trimmed to ~0.3 s. One fixed wide camera: framings are crops (cx, zoom, cy in 1920x1080 source px).
import json
TX = json.load(open('../footage/tl/teammate.json'))
FIX = {'prison': 'Prizm', 'Heinz': 'Hines'}   # misheard by whisper
W = [(a, b, FIX.get(w.strip(), w.strip())) for s in TX for a, b, w in s['w']]
WIDE, PEOPLE, TREV, CARD = (960, 1), (1000, 1.33, 470), (1010, 1.6, 480), (1010, 1.8, 830)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    crops = [[fr(t), f[0], f[1], f[2] if len(f) > 2 else 540] for t, f in shots]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960, 'crops': crops, 'words': words}
gen = {'tlmate': [
    scene('hook', 19.00, 25.75, [(19.00, TREV), (20.72, PEOPLE), (22.06, TREV), (23.40, WIDE), (24.44, TREV)]),
    scene('main', 0.00, 12.95, [(0.00, WIDE), (2.58, CARD), (4.40, TREV), (6.73, PEOPLE), (9.12, WIDE), (11.60, TREV)]),
    scene('main_b', 13.65, 19.00, [(13.65, CARD), (15.24, TREV), (17.60, TREV)]),
]}
cfg = {'tlmate': {
    'top': 'Trevor Lawrence pulled his own teammate', 'hl': {'teammate': '#58EE28'}, 'cta': '', 'music': ['goodbye', 0], 'musicVol': 0.42,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_teammate.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['main', 'gold'], 'G'], [['main', 'glove'], 'R'], [['main_b', 'fire'], 'G'], [['hook', 'changed'], 'R']],
    'rizz': [], 'punch': [['hook', 'not'], ['hook', 'real'], ['hook', 'Hines'], ['main', 'Prizm'], ['main', 'no'], ['main', 'Josh'], ['main_b', 'rookie']],
    'blowouts': [['hook', 'real']], 'blackFlash': [['main', 'no', 3]], 'streaks': [['main', 'It', 1], ['main_b']],
    'extras': [{'at': ['main', 'glove'], 'kind': 'png', 'file': 'e_laugh.png', 'dur': 30, 'x': 830, 'y': 700, 'size': 190, 'sfx': 'r_huh.mp3', 'sv': 0.4}],
    'ask': [{'at': ['main_b', 'fire'], 'text': 'Keep it or sell it? 🤔'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
