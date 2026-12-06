# Trevor Lawrence / Backyard Breaks: Peyton Manning (tracker row "TREVOR TALKS ABOUT HIS RELATIONSHIP WITH PEYTON MANNING").
# Default (VverPaldo) style. Hook = "he had some challenges early on his career in Indy" -> Grant: "He led the league in interceptions too."
# Story in order: real relationship? / we text through the season / a guy you look up to? "He was one of them." / rookie year,
# "talked to him when it was not going well... to get a perspective" -> loops into "because he had some challenges...". No card -> no price.
import json
TX = json.load(open('../footage/tl/peyton.json'))
FIXT = {47.82: 'led', 48.44: 'in'}   # whisper: "He liked the league and interceptions"
W = [(a, b, FIXT.get(round(a, 2), w.strip())) for s in TX for a, b, w in s['w']]
L, T, TF, R = (420, 1.6, 480), (1000, 1.6, 470), (1000, 1.9, 450), (1540, 1.6, 470)
T2, TF2 = (1000, 1.6, 575), (1000, 1.9, 565)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tlpeyton': [
    scene('hook', 43.70, 49.55, [(43.70, T), (45.30, TF), (47.30, L)]),
    scene('main', 11.38, 19.98, [(11.38, L), (13.55, T), (17.20, TF)]),
    scene('main_b', 20.50, 26.35, [(20.50, L), (25.55, TF2)]),
    scene('main_c', 36.65, 43.70, [(36.65, T2), (40.50, TF2)]),
]}
cfg = {'tlpeyton': {
    'top': "Who Trevor Lawrence calls when it's not going well", 'hl': {'not': '#FF2A2A', 'going': '#FF2A2A', 'well': '#FF2A2A'},
    'cta': '', 'music': ['goodbye', 20], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_peyton.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'interceptions'], 'R'], [['main', 'relationship'], 'G'], [['main_b', 'one'], 'G']], 'rizz': [],
    'punch': [['hook', 'challenges'], ['hook', 'Indy'], ['hook', 'led'], ['hook', 'interceptions'], ['main', 'real'], ['main', 'relationship'],
              ['main', 'text'], ['main', 'great'], ['main_b', 'look'], ['main_b', 'call'], ['main_b', 'one'],
              ['main_c', 'rookie'], ['main_c', 'not'], ['main_c', 'perspective']],
    'blowouts': [['hook', 'interceptions']], 'blackFlash': [['main_c']], 'streaks': [['main_b'], ['main_c', 'during']],
    'extras': [
        {'at': ['hook', 'interceptions'], 'off': 4, 'kind': 'sfx', 'file': 'r_fah.mp3', 'v': 0.35},
        {'at': ['hook', 'interceptions'], 'off': 10, 'kind': 'png', 'file': 'e_laugh.png', 'dur': 34, 'x': 820, 'y': 700, 'size': 200},
        {'at': ['main', 'relationship'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main_b', 'one'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.4},
        {'at': ['main_c', 'not'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.3}],
    'ask': [{'at': ['main_b', 'He'], 'text': 'Who would YOU call? 📞'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlpeyton']: print(s['id'], ' '.join(w['word'] for w in s['words']))
