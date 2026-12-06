# Trevor Lawrence / Backyard Breaks: dream golf foursome (tracker video "golf", 11-76 s only; the tail is the Tiger gift used in tltiger).
# Deadzzz style, funny. Hook = "you got to like throw Jesus in there" -> Trevor "That'd be a good one... that's unbelievable".
# Story in order: the question / "I need like a week to think about these" / Tiger, the goat / Chris Stapleton / mom and dad in the chat
# -> loops back into "you got to like throw Jesus in there". No card value in this clip -> no price.
import json
TX = json.load(open('../footage/tl/golf.json'))
FIXT = {12.80: 'foursome', 13.44: 'golf?', 13.66: ''}   # whisper: "dream force in all golf course?"
W = [(a, b, FIXT.get(round(a, 2), w.strip())) for s in TX for a, b, w in s['w']]
W = [x for x in W if x[2]]
L, T, TF, R = (420, 1.6, 430), (1000, 1.6, 440), (1000, 1.9, 420), (1540, 1.6, 440)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
def spread(words):   # words whisper stamps at the same time -> 3 frames apart, so each pops on its own
    for i in range(1, len(words)):
        if words[i]['startFrame'] < words[i - 1]['startFrame'] + 3:
            words[i]['startFrame'] = words[i - 1]['startFrame'] + 3; words[i]['endFrame'] = max(words[i]['endFrame'], words[i]['startFrame'] + 3)
gen = {'tlgolf': [
    scene('hook', 32.62, 36.95, [(32.62, R), (34.55, TF)]),
    scene('main', 11.18, 13.95, [(11.18, R)]),
    scene('main_b', 17.00, 18.50, [(17.00, L)]),
    scene('main_c', 20.45, 28.45, [(20.45, T), (23.60, TF)]),
    scene('main_d', 46.00, 48.36, [(46.00, T)]),
    scene('main_g', 50.45, 53.45, [(50.45, TF)]),
    scene('main_e', 68.85, 73.45, [(68.85, T), (71.50, L)]),
]}
cfg = {'tlgolf': {
    'style': 'deadzzz', 'noSkull': True, 'capChunk': 3, 'capSize': 60, 'topSize': 52,
    'top': "Trevor Lawrence picks his dream golf foursome", 'hl': {'dream': '#3BE83B', 'golf': '#2E9BFF', 'foursome': '#FFB020'},
    'capHl': {'jesus': '#FFB020', 'unbelievable': '#E81CE8', 'foursome': '#FFB020', 'golf': '#2E9BFF', 'week': '#FF1A1A',
              'tiger': '#FFB020', 'goat': '#3BE83B', 'sick': '#3BE83B', 'chris': '#2E9BFF', 'stapleton': '#2E9BFF',
              'mom': '#E81CE8', 'dad': '#E81CE8', 'anybody': '#3BE83B', 'prepared': '#FF1A1A', 'artist': '#E81CE8'},
    'cta': '', 'music': ['goodbye', 55], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_golf_se.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'Jesus'], 'G'], [['main_g', 'goat'], 'G']], 'rizz': [],
    'punch': [['hook', 'throw'], ['hook', 'Jesus'], ['hook', 'good'], ['hook', 'unbelievable'], ['main', 'foursome'], ['main_b', 'anybody'],
              ['main_c', 'prepared'], ['main_c', 'week'], ['main_d', 'tiger'], ['main_g', 'goat'], ['main_g', 'sick'],
              ['main_e', 'Stapleton', 1], ['main_e', 'mom'], ['main_e', 'chat']],
    'blowouts': [['hook', 'Jesus']], 'blackFlash': [['main_d']], 'streaks': [['main_c', 'We'], ['main_e']],
    'extras': [
        {'at': ['hook', 'Jesus'], 'kind': 'ov', 'file': 'r_gflash.mp4', 'dur': 30, 'op': 0.9},
        {'at': ['hook', 'unbelievable'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main_c', 'week'], 'kind': 'png', 'file': 'e_think.png', 'dur': 28, 'x': 820, 'y': 700, 'size': 170},
        {'at': ['main_g', 'goat'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.4},
        {'at': ['main_e', 'mom'], 'kind': 'png', 'file': 'e_heart.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170, 'sfx': 'r_aww.mp3', 'sv': 0.3}],
    'ask': [{'at': ['main_g', 'goat'], 'text': 'Who is in YOUR dream foursome? ⛳'}]}}
[spread(sc['words']) for v in gen.values() for sc in v]
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlgolf']: print(s['id'], ' '.join(w['word'] for w in s['words']))
