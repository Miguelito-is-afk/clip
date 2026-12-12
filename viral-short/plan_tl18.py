# PART 2 (second cut, user asked for more clips): when the coverage changes. Same source as tlqb, different answer lines.
# Trevor Lawrence / Backyard Breaks: pre-snap reads (tracker row "GETTING INTO THE MIND OF A NFL TOP RATED QB").
# Default (VverPaldo) style. Hook = Trevor: "55% of the time, you know. ...I know it should go here and it ends up going there."
# Hard cut, then in order: Grant's question (how often do you know pre-snap who's open?) / "I would say probably about... 50 to 60,"
# (thinking pauses trimmed) -> loops into "55% of the time". No card -> no price.
import json
TX = json.load(open('../footage/tl/qbmind.json'))
FIX = {'pre-stamps': 'pre-snaps', 'chain,': 'changes,'}
W = []
for s in TX:
    for a, b, w in s['w']:
        w = w.strip()
        if w[:1] in '-%' and W: W[-1] = (W[-1][0], b, W[-1][2] + w)   # "pre" "-stamps", "55" "%"
        else: W.append((a, b, w))
W = [(a, b, FIX.get(w, w)) for a, b, w in W]
L, T, TF = (420, 1.6, 480), (1000, 1.6, 470), (1000, 1.9, 450)
T2, TF2 = (1000, 1.6, 575), (1000, 1.9, 565)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tlqb2': [
    scene('hook', 29.12, 34.80, [(29.12, TF), (32.55, T)]),
    scene('main', 0.00, 9.05, [(0.00, L), (3.60, T), (5.75, L)]),
    scene('main_b', 23.12, 29.12, [(23.12, T2), (26.10, TF2)]),
]}
cfg = {'tlqb2': {
    'top': "What Trevor does when the defense tricks him", 'hl': {'tricks': '#FF2A2A'},
    'cta': '', 'music': ['goodbye', 45], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_qbmind.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'tricks'], 'R'], [['main_b', '25%'], 'G']], 'rizz': [],
    'punch': [['hook', '15%'], ['hook', 'tricks'], ['hook', 'move'], ['hook', 'cover'], ['hook', 'move', 1], ['main', 'percentage'], ['main', 'pre-snaps'],
              ['main', 'open'], ['main', 'think', 1], ['main_b', 'sometimes'], ['main_b', '25%'], ['main_b', 'changes']],
    'blowouts': [['hook', 'tricks']], 'blackFlash': [['main_b']], 'streaks': [['main', 'It']],
    'extras': [
        {'at': ['hook', 'tricks'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.35},
        {'at': ['hook', 'move', 1], 'kind': 'sfx', 'file': 'r_swoosh.mp3', 'v': 0.35},
        {'at': ['main', 'open'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.3},
        {'at': ['main_b', 'maybe'], 'kind': 'png', 'file': 'e_think.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170}],
    'ask': [{'at': ['main', 'but'], 'text': 'Could YOU read it pre-snap? 🧠'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlqb2']: print(s['id'], ' '.join(w['word'] for w in s['words']))
