# Trevor Lawrence / Backyard Breaks: throwing on the move (second cut of the "travel" video, first 53 s - tltravel used 56-98 s).
# Default (VverPaldo) style. Hook = Trevor: "Sometimes I think I throw a little bit better moving left than right on the move."
# -> Grant: "You're the best quarterback I've ever seen in my life." (Trevor laughs). Hard cut, then in order: God given or drills? /
# as a kid coaches only want rollouts to your right... "I just hated that" / "So I threw way more going to my left" /
# "So I've worked going left so much." -> loops into "Sometimes I think I throw a little bit better moving left". No card -> no price.
import json
TX = json.load(open('../footage/tl/travel.json'))
W = [(a, b, w.strip()) for s in TX for a, b, w in s['w']]
L, T, TF = (420, 1.6, 480), (1000, 1.6, 470), (1000, 1.9, 450)
T2, TF2 = (1000, 1.6, 575), (1000, 1.9, 565)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
def spread(words):
    for i in range(1, len(words)):
        if words[i]['startFrame'] < words[i - 1]['startFrame'] + 3:
            words[i]['startFrame'] = words[i - 1]['startFrame'] + 3; words[i]['endFrame'] = max(words[i]['endFrame'], words[i]['startFrame'] + 3)
gen = {'tlleft': [
    scene('hook', 47.45, 53.30, [(47.45, T), (49.00, TF), (50.80, L), (52.75, TF)]),
    scene('main', 4.30, 10.80, [(4.30, L)]),
    scene('main_b', 22.45, 24.50, [(22.45, T)]),
    scene('main_c', 25.85, 33.30, [(25.85, TF), (29.10, T), (32.00, TF)]),
    scene('main_d', 33.95, 39.70, [(33.95, T2), (36.40, TF2)]),
    scene('main_e', 44.70, 46.45, [(44.70, TF2)]),
]}
cfg = {'tlleft': {
    'top': "Why Trevor Lawrence throws better rolling LEFT", 'hl': {'LEFT': '#3BE83B'},
    'cta': '', 'music': ['goodbye', 25], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_travel.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'best'], 'G'], [['main_c', 'hated'], 'R']], 'rizz': [],
    'punch': [['hook', 'better'], ['hook', 'left'], ['hook', 'right'], ['hook', 'best'], ['hook', 'life'], ['main', 'God'], ['main', 'drills'],
              ['main', 'rollouts'], ['main_b', 'kid'], ['main_c', 'only'], ['main_c', 'right'], ['main_c', 'hated'], ['main_d', 'left'],
              ['main_d', 'only'], ['main_e', 'left']],
    'blowouts': [['hook', 'best']], 'blackFlash': [['main_c']], 'streaks': [['main_d'], ['main_e']],
    'extras': [
        {'at': ['hook', 'best'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.35},
        {'at': ['hook', 'life'], 'off': 4, 'kind': 'png', 'file': 'e_laugh.png', 'dur': 34, 'x': 820, 'y': 700, 'size': 200},
        {'at': ['main', 'God'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.3},
        {'at': ['main_c', 'hated'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.35},
        {'at': ['main_d', 'left'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_d', 'So'], 'text': 'Can YOU throw rolling left? 🏈'}]}}
[spread(sc['words']) for v in gen.values() for sc in v]
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlleft']: print(s['id'], ' '.join(w['word'] for w in s['words']))
