# Trevor Lawrence / Backyard Breaks: "Traveling Trevors" (tracker row 10.20.26 "THE PRINCE KNOW WHO THE TRAVELING TREVORS ARE !").
# Funny + explains the wigs. Hook = "these guys are whack" + the table cracking up (laugh capped 1.5 s) -> flash -> story in order,
# ending on "these guys are pretty funny" so the hosts come off well and it loops back into "whack". No card -> no price.
import json
TX = json.load(open('../footage/tl/travel.json'))
FIX = {"Trevor's.": 'Trevors.', 'traveling': 'Traveling'}
W = [(a, b, FIX.get(w.strip(), w.strip())) for s in TX for a, b, w in s['w']]
WIDE, GT, GRANT, TREV, FACE = (960, 1), (660, 1.3, 520), (420, 1.6, 480), (975, 1.6, 470), (975, 1.9, 450)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2] if len(f) > 2 else 540] for t, f in shots], 'words': words}
gen = {'tltravel': [
    scene('hook', 78.65, 84.10, [(78.65, TREV), (81.16, FACE), (82.60, WIDE)]),
    scene('main', 56.80, 62.95, [(56.80, GRANT), (59.64, GT), (61.56, TREV)]),
    scene('main_b', 63.95, 71.75, [(63.95, TREV), (66.88, WIDE), (68.76, FACE)]),
    scene('main_c', 91.55, 95.55, [(91.55, (975, 1.4, 630)), (93.80, (700, 1.25, 640))]),
    scene('main_d', 95.95, 98.45, [(95.95, (975, 1.6, 600))]),
]}
cfg = {'tltravel': {
    'top': "Trevor Lawrence's honest first take on his wig superfans", 'hl': {'honest': '#FF2A2A'},
    'cta': '', 'music': ['goodbye', 50], 'musicVol': 0.38,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_travel.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'whack'], 'R'], [['main', 'Everybody'], 'G'], [['main_d', 'funny'], 'G']], 'rizz': [],
    'punch': [['hook', 'first'], ['hook', 'dude'], ['main', 'biggest'], ['main', 'Traveling'], ['main', 'us'], ['main_b', 'follow'],
              ['main_b', 'algorithm'], ['main_c', 'second'], ['main_c', 'obviously'], ['main_d', 'pretty']],
    'blowouts': [['main_d', 'funny']], 'blackFlash': [['hook', 'whack']], 'streaks': [['main_b'], ['main_c']],
    'extras': [
        {'at': ['hook', 'whack'], 'off': 6, 'kind': 'sfx', 'file': 'r_fah.mp3', 'v': 0.4},
        {'at': ['hook', 'whack'], 'off': 10, 'kind': 'png', 'file': 'e_laugh.png', 'dur': 34, 'x': 820, 'y': 700, 'size': 200, 'sfx': 'r_ayo.mp3', 'sv': 0.3},
        {'at': ['main', 'us'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.3},
        {'at': ['main_b', 'Instagram'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.35},
        {'at': ['main_d', 'funny'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.4}],
    'ask': [{'at': ['main_c', 'second'], 'text': 'Would you wear the wig? 💀'}]}}
# Deadzzz version (same cut): Lemon Milk neon captions in 3-word lines, SE grade (tools/grade_se.sh), no skull, keyword colours.
import copy
gen['tltraveldz'] = gen['tltravel']
dz = copy.deepcopy(cfg['tltravel'])
dz.update({'style': 'deadzzz', 'src': 'tl_travel_se.mp4', 'noSkull': True, 'capChunk': 3, 'capSize': 60,
           'top': 'Trevor Lawrence on his wig superfans', 'hl': {'wig': '#FF1A1A', 'superfans': '#FF1A1A'}, 'topSize': 54,
           'capHl': {'whack': '#FF1A1A', 'first': '#FFB020', 'biggest': '#2E9BFF', 'fans': '#2E9BFF', 'traveling': '#3BE83B', 'trevors': '#3BE83B',
                     'algorithm': '#E81CE8', 'instagram': '#E81CE8', 'second': '#FFB020', 'funny': '#3BE83B', 'dude': '#FF1A1A'}})
cfg['tltraveldz'] = dz
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tltravel']: print(s['id'], ' '.join(w['word'] for w in s['words']))
