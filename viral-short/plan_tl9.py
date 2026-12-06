# Trevor Lawrence / Backyard Breaks: redemptions explained (tracker video "redeem"). Deadzzz style, funny.
# Hook = "this product we just ripped had your most expensive sale ever" -> story in order: why redeem? / do you sign on time? /
# "You've emailed me." "I've emailed you." / product not packed yet / "Oh really?" -> loops back into hook ("because this product...").
# No price said on camera -> no price in text. First 7 s ($20,000 line) skipped: already used in tlnt.
import json
TX = json.load(open('../footage/tl/redeem.json'))
W = [(a, b, w.strip()) for s in TX for a, b, w in s['w']]
W = [x for x in W if not (17.19 < x[0] < 17.3 and x[2] in ('So', 'I'))]   # garbled "So I pay off" tail
L, T, TF, R = (330, 1.6, 430), (1010, 1.6, 440), (1010, 1.9, 420), (1520, 1.6, 450)
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
def spread(words):   # words whisper stamps at the same time -> 3 frames apart, so each pops on its own
    for i in range(1, len(words)):
        if words[i]['startFrame'] < words[i - 1]['startFrame'] + 3:
            words[i]['startFrame'] = words[i - 1]['startFrame'] + 3; words[i]['endFrame'] = max(words[i]['endFrame'], words[i]['startFrame'] + 3)
gen = {'tlredeem': [
    scene('hook', 28.00, 33.10, [(28.00, L), (31.25, TF)]),
    scene('main', 6.95, 17.38, [(6.95, R), (9.60, T), (11.95, L), (13.90, TF), (14.80, L), (16.95, TF)]),
    scene('main_b', 19.50, 27.95, [(19.50, L), (21.95, T), (24.10, L), (27.05, R)]),
]}
cfg = {'tlredeem': {
    'style': 'deadzzz', 'noSkull': True, 'capChunk': 3, 'capSize': 60, 'topSize': 52,
    'top': "Trevor learns why redemptions take forever", 'hl': {'redemptions': '#FFB020', 'forever': '#FF1A1A'},
    'capHl': {'expensive': '#3BE83B', 'sale': '#3BE83B', 'ever': '#3BE83B', 'ripped': '#FFB020', 'redeem': '#FFB020',
              'sign': '#2E9BFF', 'time': '#2E9BFF', 'emailed': '#E81CE8', 'dislike': '#FF1A1A', 'hobby': '#FFB020',
              'packed': '#2E9BFF', 'really': '#E81CE8', 'product': '#FFB020'},
    'cta': '', 'music': ['goodbye', 30], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_redeem_se.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'expensive'], 'G'], [['main_b', 'dislike'], 'R']], 'rizz': [],
    'punch': [['hook', 'ripped'], ['hook', 'expensive'], ['hook', 'ever'], ['main', 'redeem'], ['main', 'sign'], ['main', 'time'],
              ['main', 'emailed', 0], ['main', 'emailed', 1], ['main_b', 'packed'], ['main_b', 'dislike'], ['main_b', 'really']],
    'blowouts': [['hook', 'expensive']], 'blackFlash': [['main_b']], 'streaks': [['main', 'emailed', 1], ['main_b', 'Oh']],
    'extras': [
        {'at': ['hook', 'expensive'], 'kind': 'ov', 'file': 'r_gflash.mp4', 'dur': 30, 'op': 0.9},
        {'at': ['hook', 'ever'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.35},
        {'at': ['main', 'emailed', 0], 'kind': 'png', 'file': 'e_think.png', 'dur': 26, 'x': 820, 'y': 700, 'size': 170},
        {'at': ['main', 'emailed', 1], 'off': 6, 'kind': 'png', 'file': 'e_laugh.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 190, 'sfx': 'r_huh.mp3', 'sv': 0.35},
        {'at': ['main_b', 'dislike'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_b', 'people'], 'text': 'Ever waited on a redemption? ⏳'}]}}
[spread(sc['words']) for v in gen.values() for sc in v]
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlredeem']: print(s['id'], ' '.join(w['word'] for w in s['words']))
