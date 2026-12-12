# Trevor Lawrence / Backyard Breaks: cover three tells (second cut of the "coen" video, 76-109 s - tlcoen used 6-70 s).
# Default (VverPaldo) style. Hook = Trevor: "And I know like right away it's cover three, like I got the seam."
# Hard cut, then in order: "it looks like, oh, that guy's wide open. It's because there's a certain motion or formation... makes the defense show you"
# / "you can tell immediately what the coverage is" / confidence, running seams against cover three / formation tell shows you what the defense
# is playing -> loops into "And I know like right away it's cover three". No card -> no price.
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
gen = {'tlcover3': [
    scene('hook', 106.70, 109.00, [(106.70, TF)]),
    scene('main', 76.48, 83.25, [(76.48, T), (77.85, TF), (80.50, T)]),
    scene('main_b', 87.18, 88.80, [(87.18, TF)]),
    scene('main_c', 91.75, 100.25, [(91.75, T), (95.00, TF), (97.30, T2)]),
    scene('main_d', 100.90, 106.55, [(100.90, TF2), (103.40, T2)]),
]}
cfg = {'tlcover3': {
    'top': "How Trevor reads the coverage before the snap", 'hl': {'before': '#3BE83B', 'the': '#3BE83B', 'snap': '#3BE83B'},
    'cta': '', 'music': ['goodbye', 80], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_coen2.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'cover'], 'G'], [['main_b', 'immediately'], 'G']], 'rizz': [],
    'punch': [['hook', 'right'], ['hook', 'cover'], ['hook', 'seam'], ['main', 'wide'], ['main', 'motion'], ['main', 'formation'], ['main', 'show'],
              ['main_b', 'immediately'], ['main_c', 'confidence'], ['main_c', 'seams'], ['main_c', 'cover'], ['main_d', 'huddle'], ['main_d', 'tell'], ['main_d', 'playing']],
    'blowouts': [['hook', 'cover']], 'blackFlash': [['main_c']], 'streaks': [['main_b'], ['main_d']],
    'extras': [
        {'at': ['hook', 'seam'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.4},
        {'at': ['main', 'wide'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main', 'motion'], 'kind': 'png', 'file': 'e_think.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170},
        {'at': ['main_c', 'cover'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_c', 'got'], 'text': 'Could YOU spot cover 3? 🧠'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlcover3']: print(s['id'], ' '.join(w['word'] for w in s['words']))
