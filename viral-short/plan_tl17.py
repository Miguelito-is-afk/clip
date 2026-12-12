# PART 2 (second cut, user asked for more clips): new plays per week. Same source as tlplaybook, different lines.
# Trevor Lawrence / Backyard Breaks: the NFL playbook (tracker row "GRANT TALKS WITH TREVOR ABOUT HOW COMPLEX THE NFL PLAYBOOK IS").
# Default (VverPaldo) style. Hook = Trevor: "So you're just installing your entire offense, which is hundreds of plays."
# Hard cut, then in order: Grant's question / OTAs, practicing against your own team, training camp's the same thing
# -> loops straight into "So you're just installing your entire offense". No card -> no price.
import json
TX = json.load(open('../footage/tl/playbook.json'))
FIX = {'pricing': 'practicing'}
W = []
for s in TX:
    for a, b, w in s['w']:
        w = w.strip()
        if w.startswith('-') and W: W[-1] = (W[-1][0], b, W[-1][2] + w)   # "week" "-to" "-week" -> "week-to-week"
        else: W.append((a, b, FIX.get(w, w)))
L, T, TF, R = (420, 1.6, 480), (1000, 1.6, 470), (1000, 1.9, 450), (1540, 1.6, 470)
T2, TF2 = (1000, 1.6, 575), (1000, 1.9, 565)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tlplaybook2': [
    scene('hook', 49.05, 54.85, [(49.05, T), (51.25, TF)]),
    scene('main', 0.00, 3.45, [(0.00, L)]),
    scene('main_b', 36.75, 47.80, [(36.75, T), (39.40, TF), (41.50, T2), (44.10, TF2)]),
]}
cfg = {'tlplaybook2': {
    'top': "How many NEW plays Trevor learns every week", 'hl': {'NEW': '#3BE83B', 'plays': '#3BE83B'},
    'cta': '', 'music': ['goodbye', 0], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_playbook2.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'eight'], 'G'], [['main_b', 'inventory'], 'G']], 'rizz': [],
    'punch': [['hook', 'couple'], ['hook', 'new'], ['hook', 'eight'], ['hook', '10'], ['main', 'playbook'], ['main', 'week'],
              ['main_b', 'whole'], ['main_b', 'inventory'], ['main_b', 'week'], ['main_b', 'formation'], ['main_b', 'motion'], ['main_b', 'progression']],
    'blowouts': [['hook', '10']], 'blackFlash': [['main_b']], 'streaks': [['main_b', 'And']],
    'extras': [
        {'at': ['hook', '10'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35},
        {'at': ['hook', 'week'], 'off': 4, 'kind': 'png', 'file': 'e_think.png', 'dur': 28, 'x': 820, 'y': 700, 'size': 180},
        {'at': ['main', 'week'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.3},
        {'at': ['main_b', 'progression'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_b', 'and'], 'text': 'Could YOU learn 10 plays a week? 🧠'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlplaybook2']: print(s['id'], ' '.join(w['word'] for w in s['words']))
