# FoltynGaming "Busting 28 MYTHS In GTA 6!" (Foltyn GTA campaign). Default (VverPaldo) style, 4 clips.
# Source 1920x1080 gameplay with Foltyn's facecam top-left (x 15-450, y 12-400). Framings:
#   L = cx 540 (facecam + left of screen), M = cx 1000 (action, facecam out), C = facecam filling the box (2.4x).
# Segments: public/fm_<clip>.mp4 = source cut at OFF[clip] s, graded (tools/grade.sh), 30 fps.
# boat : hook "I did not think that would actually work... boat is underwater" -> story from shooting the boat -> loops.
# cop  : hook "I thought I would just get arrested, not brutally shot like that" -> selfie with a cop -> wasted -> loops.
# lazy : hook "laziest out of shape cops in GTA 6" -> walking up to cops with a body, chase, cops out of breath -> loops.
# clown: hook = clown jumpscare in the elevator -> pressing the button, lights out, singing -> loops into the jumpscare.
import json
TX = json.load(open('../footage/fm/myths.json'))
W0 = [(a, b, w.strip()) for s in TX for a, b, w in s['w']]
# whisper fixes: time -> word, or list of words (slot split evenly), or (start, end, word) to move it
FIX = {(200.10, 'glad.'): ['gonna', 'lie.'], (1040.36, 'tease'): 'tase', (1051.20, 'copies'): 'cops', (90.08, 'light'): 'lights',
       (90.24, "you're"): 'are', (92.70, 'blues'): 'lights', (100.54, 'gonna'): (98.40, 98.80, 'gonna'), (87.58, 'room?'): 'right?',
       (588.78, 'time'): 'to', (589.06, 'to'): 'take', (589.18, 'take'): None}
W = []
for a, b, w in W0:
    k = (round(a, 2), w)
    if k not in FIX: W.append((a, b, w)); continue
    f = FIX[k]
    if f is None: continue
    elif isinstance(f, tuple): W.append(f)
    elif isinstance(f, list):
        d = (b - a) / len(f); W += [(a + i * d, a + (i + 1) * d, x) for i, x in enumerate(f)]
    else: W.append((a, b, f))
W.sort()
OFF = {'boat': 176, 'cop': 583, 'lazy': 1025, 'clown': 83}
L, M, C, K = (540, 1.0, 540), (1000, 1.0, 540), (232, 2.4, 205), (1100, 1.0, 540)
def scene(clip, id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(min(e, b))} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': round(a - OFF[clip], 3), 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {
 'fmboat': [scene('boat', 'hook', 200.38, 203.50, [(200.38, M), (201.74, C), (202.10, M)]),
            scene('boat', 'main', 179.20, 200.38, [(179.20, L), (184.42, C), (187.80, M), (190.36, L), (192.98, M), (198.72, C), (199.60, M)])],
 'fmcop': [scene('cop', 'hook', 605.46, 608.30, [(605.46, C)]),
           scene('cop', 'main', 586.14, 605.46, [(586.14, M), (588.00, L), (589.86, M), (597.20, C), (598.40, M), (602.08, C), (603.74, M)])],
 'fmlazy': [scene('lazy', 'hook', 1047.64, 1052.64, [(1047.64, C), (1048.62, M)]),
            scene('lazy', 'main', 1028.10, 1047.64, [(1028.10, L), (1029.84, M), (1031.14, C), (1033.08, M), (1037.80, C), (1039.00, M), (1044.90, C), (1045.72, M)])],
 'fmclown': [scene('clown', 'hook', 100.45, 103.60, [(100.45, K)]),
             scene('clown', 'main', 85.10, 100.45, [(85.10, L), (88.02, C), (89.22, L), (92.70, M), (95.38, L), (97.28, C), (98.40, M)])],
}
base = {'cta': '', 'music': ['goodbye', 35], 'musicVol': 0.40, 'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'ctaAt': None, 'track': '', 'calls': [], 'rizz': []}
cfg = {
 'fmboat': {**base, 'src': 'fm_boat.mp4', 'top': "bro really sank a whole boat with just bullets in gta 6", 'hl': {'sank': '#58EE28'},
    'tints': [[['main', 'stars'], 'R'], [['main', 'confirmed'], 'G']],
    'punch': [['hook', 'actually'], ['hook', 'underwater'], ['main', 'three'], ['main', 'bad'], ['main', 'boat'], ['main', 'headshot'], ['main', "boat's"], ['main', 'actually'], ['main', 'Yes']],
    'blowouts': [['hook', 'underwater']], 'blackFlash': [['main', 'headshot']], 'streaks': [['main', 'Oh', 1], ['main', 'Okay', 1]],
    'extras': [{'at': ['main', 'stars'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.35},
               {'at': ['main', 'headshot'], 'kind': 'png', 'file': 'e_skull.png', 'dur': 28, 'x': 820, 'y': 700, 'size': 180, 'sfx': 'r_fah.mp3', 'sv': 0.3},
               {'at': ['main', "boat's"], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
               {'at': ['main', 'confirmed'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.4}],
    'ask': [{'at': ['main', 'Yes'], 'text': 'Did you know boats can sink in GTA 6? 🚤'}]},
 'fmcop': {**base, 'src': 'fm_cop.mp4', 'top': "bro took a selfie with a cop in gta 6 and got WASTED", 'hl': {'WASTED': '#FF2A2A'},
    'tints': [[['hook', 'brutally'], 'R'], [['main', 'confirmed'], 'G']],
    'punch': [['hook', 'arrested'], ['hook', 'brutally'], ['hook', 'shot'], ['main', 'cop'], ['main', 'picture'], ['main', 'phone'], ['main', 'pop'], ['main', 'girl'], ['main', 'myth']],
    'blowouts': [['main', 'pop']], 'blackFlash': [['main', 'Yeah', 1]], 'streaks': [['main', 'So'], ['main', "It's"]],
    'extras': [{'at': ['main', 'pop'], 'kind': 'sfx', 'file': 'r_camflash.mp3', 'v': 0.4},
               {'at': ['main', 'looking'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35, 'off': 18},
               {'at': ['main', 'Yeah', 1], 'kind': 'png', 'file': 'e_skull.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 180, 'sfx': 'r_fah.mp3', 'sv': 0.3},
               {'at': ['main', 'confirmed'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.4}],
    'ask': [{'at': ['main', 'myth'], 'text': 'Would you risk the selfie? 📸'}]},
 'fmlazy': {**base, 'src': 'fm_lazy.mp4', 'top': "the cops in gta 6 ran out of breath chasing him", 'hl': {'breath': '#FF2A2A'},
    'tints': [[['main', 'AHHHHH'], 'R'], [['main', 'ran'], 'G']],
    'punch': [['hook', 'laziest'], ['hook', 'shape'], ['hook', 'GTA'], ['main', 'officers'], ['main', 'dead'], ['main', 'see'], ['main', 'fast'], ['main', 'tase'], ['main', 'breath'], ['main', 'way']],
    'blowouts': [['main', 'AHHHHH']], 'blackFlash': [['main', 'Officer', 1]], 'streaks': [['main', 'Uh'], ['main', 'way']],
    'extras': [{'at': ['main', 'body'], 'kind': 'sfx', 'file': 'r_awk.mp3', 'v': 0.35},
               {'at': ['main', 'AHHHHH'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.3},
               {'at': ['main', 'breath'], 'kind': 'png', 'file': 'e_laugh.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 180, 'sfx': 'r_huh.mp3', 'sv': 0.3},
               {'at': ['main', 'Haha'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.3}],
    'ask': [{'at': ['main', 'way'], 'text': 'Laziest cops ever or nah? 😭'}]},
 'fmclown': {**base, 'src': 'fm_clown.mp4', 'top': "a killer clown was waiting in the gta 6 elevator", 'hl': {'clown': '#FF2A2A'},
    'tints': [[['hook'], 'R'], [['main', 'clown', 1], 'R']],
    'punch': [['hook', 'gosh'], ['main', 'sign'], ['main', 'scared'], ['main', 'clown'], ['main', 'spawn'], ['main', 'lights', 1], ['main', 'kill'], ['main', 'gonna', 2]],
    'blowouts': [['hook', 'Oh']], 'blackFlash': [['main', 'lights', 1]], 'streaks': [['main', 'Hey', 1], ['main', 'What']],
    'extras': [{'at': ['main', 'scared'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.35},
               {'at': ['main', 'spawn'], 'kind': 'png', 'file': 'e_sob.png', 'dur': 28, 'x': 820, 'y': 700, 'size': 170, 'sfx': 'r_huh.mp3', 'sv': 0.3},
               {'at': ['hook', 'Oh'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35}],
    'ask': [{'at': ['main', 'Hey', 1], 'text': 'Would you get in that elevator? 🤡'}]},
}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: round(sum(s['durationInFrames'] for s in v) / 30, 1) for k, v in gen.items()}, 's')
for k, v in gen.items():
    for s in v: print(k, s['id'], ' '.join(w['word'] for w in s['words']))
