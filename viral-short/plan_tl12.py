# Trevor Lawrence / Backyard Breaks: Liam Coen (tracker row "TREVOR IS TALKING ABOUT HOW BIG OF A HELP COHEN THE HEAD COACH HAS BEEN").
# Default (VverPaldo) style. Hook (3 jump cuts) = Grant: "Liam Coen has taught me more / in this past year than your football life before"
# -> Trevor: "Yeah, definitely." Hard cut, then in order: Kurt Warner said it on broadcast / was that true? / a year and a half with this staff /
# "I didn't know a ton about defensive recognition..." / "he's taught me a lot about coverages, coverage tells" -> loops into "Liam Coen has taught me more".
import json
TX = json.load(open('../footage/tl/coen.json'))
FIX = {'Cohen': 'Coen'}
W = [(a, b, FIX.get(w.strip(), w.strip())) for s in TX for a, b, w in s['w']]
L, T, TF = (420, 1.6, 480), (1000, 1.6, 470), (1000, 1.9, 450)
T2, TF2 = (1000, 1.6, 575), (1000, 1.9, 565)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tlcoen': [
    scene('hook', 6.55, 7.90, [(6.55, L)]),
    scene('hook_b', 11.80, 15.30, [(11.80, L)]),
    scene('hook_c', 18.30, 19.25, [(18.30, TF)]),
    scene('main', 8.90, 11.65, [(8.90, L)]),
    scene('main_b', 15.95, 17.90, [(15.95, L)]),
    scene('main_c', 19.40, 22.95, [(19.40, T)]),
    scene('main_d', 30.60, 43.10, [(30.60, T), (34.70, TF), (36.95, T2), (40.20, TF2)]),
    scene('main_e', 66.55, 69.45, [(66.55, T2)]),
]}
cfg = {'tlcoen': {
    'top': "What Liam Coen taught Trevor Lawrence in one year", 'hl': {'Liam': '#FFD400', 'Coen': '#FFD400', 'one': '#3BE83B', 'year': '#3BE83B'},
    'cta': '', 'music': ['goodbye', 10], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_coen.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook_c', 'definitely'], 'G'], [['main_d', 'successful'], 'G']], 'rizz': [],
    'punch': [['hook', 'Coen'], ['hook', 'taught'], ['hook_b', 'past'], ['hook_b', 'football'], ['hook_c', 'definitely'], ['main', 'Kurt'],
              ['main_b', 'true'], ['main_c', 'year'], ['main_c', 'staff'], ['main_d', 'defensive'], ['main_d', 'protections'],
              ['main_d', 'fundamental'], ['main_d', 'quarterback'], ['main_e', 'coverages'], ['main_e', 'tells']],
    'blowouts': [['hook_c', 'definitely']], 'blackFlash': [['main_d']], 'streaks': [['main_c'], ['main_e']],
    'extras': [
        {'at': ['hook_c', 'definitely'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.4},
        {'at': ['main', 'Kurt'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main_d', 'recognition'], 'kind': 'png', 'file': 'e_think.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170},
        {'at': ['main_d', 'successful'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_d', 'and', 2], 'text': 'Best QB + coach duo? 🏈'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlcoen']: print(s['id'], ' '.join(w['word'] for w in s['words']))
