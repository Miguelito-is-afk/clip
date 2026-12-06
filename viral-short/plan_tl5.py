# Trevor Lawrence / Backyard Breaks: Grant gifts Trevor a signed ticket from his national championship game (tracker row 10.20.26
# "THE NATIONAL CHAMPIONSHIP GAME TICKET FROM THE MAN HIMSELF GRANT!"). No value: the "$2,000" said later is about a hypothetical
# card, not the ticket -> no price on screen. Hook = Trevor's twist ("signed a ton of these... don't think I have one") -> flash ->
# gift story in order (the "kind of weird" aside cut), ending on "Thank you guys" right before the hook line so it loops.
import json
TX = json.load(open('../footage/tl/ticket.json'))
W = [(a, b, w.strip()) for s in TX for a, b, w in s['w']]
WIDE, GT, GRANT, TREV, TICK, TTICK = (960, 1), (660, 1.3, 520), (420, 1.6, 480), (975, 1.6, 470), (610, 1.8, 790), (960, 1.8, 790)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2] if len(f) > 2 else 540] for t, f in shots], 'words': words}
gen = {'tlticket': [
    scene('hook', 44.95, 50.10, [(44.95, TREV), (46.65, GT), (48.29, TREV)]),
    scene('main', 9.70, 13.85, [(9.70, GT), (12.31, GRANT)]),
    scene('main_b', 21.15, 22.95, [(21.15, TICK)]),
    scene('main_b2', 23.40, 29.20, [(23.40, TICK), (25.45, TREV), (27.15, TICK)]),
    scene('main_c', 29.20, 33.35, [(29.20, GT), (31.71, TTICK), (32.71, WIDE)]),
]}
cfg = {'tlticket': {
    'top': 'Trevor Lawrence signed a ton of these but never had one', 'hl': {'never': '#FF2A2A'},
    'cta': '', 'music': ['goodbye', 40], 'musicVol': 0.41,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_ticket.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'never'], 'R'], [['main_b', 'signed'], 'G'], [['main_c', 'me'], 'G']], 'rizz': [],
    'punch': [['hook', 'signed'], ['hook', 'ton'], ['main', 'gift'], ['main', 'two'], ['main_b', 'ticket'], ['main_b2', 'national'],
              ['main_b2', 'MVP'], ['main_b2', 'signature'], ['main_b2', 'Clemson'], ['main_c', 'sweet'], ['main_c', 'Thank']],
    'blowouts': [['main_c', 'me']], 'blackFlash': [['main_b2']], 'streaks': [['main_b'], ['main_c']],
    'extras': [
        {'at': ['main_b', 'ticket'], 'kind': 'ov', 'file': 'r_gflash.mp4', 'dur': 30, 'op': 0.9},
        {'at': ['main_b', 'ticket'], 'off': 2, 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.4},
        {'at': ['main_b2', 'MVP'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main_c', 'Thank'], 'kind': 'png', 'file': 'e_heart.png', 'dur': 18, 'x': 820, 'y': 700, 'size': 170, 'sfx': 'r_aww.mp3', 'sv': 0.3}],
    'ask': [{'at': ['main_c', 'So'], 'text': 'What would you gift Trevor? 🎁'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlticket']: print(s['id'], ' '.join(w['word'] for w in s['words']))
