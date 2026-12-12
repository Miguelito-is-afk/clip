# Trevor Lawrence / Backyard Breaks: what Trevor keeps (second cut of the "ticket" video, 50.8-69 s - tlticket used 9.7-50.1 s).
# Default (VverPaldo) style. Hook = Trevor: "now I've kept a couple from like big games in my closet, like game worn" (also plays again in the story).
# Hard cut, then in order: Grant: "At your house, like signed jerseys, game worn?" / Trevor: jersey from college, NFL ones in his closet,
# stuff to look back on, "I don't have like the ticket for the National game" -> loops into the hook. Card value talk after 69 s left out
# (unclear price) -> no price.
import json
TX = json.load(open('../footage/tl/ticket.json'))
FIX = {'Closet': 'closet', 'war': 'worn', 'Just': 'just', 'Games': 'game.'}   # whisper casing / "game war" / "National Games"
W = [(a, b, FIX.get(w.strip(), w.strip())) for s in TX for a, b, w in s['w']]
L, T, TF = (420, 1.6, 480), (1000, 1.6, 470), (1000, 1.9, 450)
T2, TF2 = (1000, 1.6, 575), (1000, 1.9, 565)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tlcloset': [
    scene('hook', 59.10, 62.78, [(59.10, TF)]),
    scene('main', 50.85, 53.20, [(50.85, L)]),
    scene('main_b', 53.80, 68.88, [(53.80, T), (56.40, TF), (59.10, T2), (62.40, TF2), (65.70, T2), (67.40, TF2)]),
]}
cfg = {'tlcloset': {
    'top': "What Trevor Lawrence keeps in his closet 👀", 'hl': {'closet': '#FFD400'},
    'cta': '', 'music': ['goodbye', 90], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_ticket2.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'closet'], 'G'], [['main_b', 'ticket'], 'G']], 'rizz': [],
    'punch': [['hook', 'big'], ['hook', 'closet'], ['hook', 'game'], ['main', 'signed'], ['main', 'game'], ['main_b', 'college'], ['main_b', 'NFL'],
              ['main_b', 'closet'], ['main_b', 'hold'], ['main_b', 'look'], ['main_b', 'ticket'], ['main_b', 'National']],
    'blowouts': [['hook', 'closet']], 'blackFlash': [['main_b', 'well']], 'streaks': [['main_b', 'just']],
    'extras': [
        {'at': ['hook', 'closet'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main', 'game'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.3},
        {'at': ['main_b', 'jersey'], 'kind': 'png', 'file': 'e_think.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170},
        {'at': ['main_b', 'ticket'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_b', 'now'], 'text': 'What would YOU keep? 🏈'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlcloset']: print(s['id'], ' '.join(w['word'] for w in s['words']))
