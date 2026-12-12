# Foltyn GTA 6 batch 2 (same video as plan_fol.py): 5 more Deadzzz clips. Run plan_fol.py instead to rebuild batch 1.
# Sources: public/fol_<clip>.mp4 = src cut [OFF, ...], upscaled 1080p, tools/grade_se.sh.
# npc / dollar use the full-height framing (G1) so the game's own NPC subtitles stay readable (whisper only hears Foltyn).
import json
TX = json.load(open('../footage/foltyn/src.json'))
FIX = {159.81: 'flirt', 159.97: 'with me', 732.06: 'follow', 732.2: 'the', 732.74: 'follow', 732.9: 'the', 733.6: 'follow', 733.74: 'the'}   # whisper: "don't flur me little weirdo"
W = [(a, b, FIX.get(round(a, 2), w.strip())) for s in TX for a, b, w in s['w']]
DROP = {354.59, 118.63, 118.75, 118.85, 118.99}   # "refuse" (noise), "I thought the loose" (unclear)
W = [x for x in W if x[2] and round(x[0], 2) not in DROP]
G, G1, F = (960, 1.12, 480), (960, 1.0, 540), (235, 2.3, 235)
OFF = {'folnpc': 156, 'foldollar': 351, 'folcop': 727, 'folbugatti': 436, 'folstare': 114}
def scene(ed, id, a, b, shots):
    o = OFF[ed]; fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': round(a - o, 3), 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
def spread(words):
    for i in range(1, len(words)):
        if words[i]['startFrame'] < words[i - 1]['startFrame'] + 3:
            words[i]['startFrame'] = words[i - 1]['startFrame'] + 3; words[i]['endFrame'] = max(words[i]['endFrame'], words[i]['startFrame'] + 3)
gen = {
 'folnpc': [scene('folnpc', 'hook', 167.70, 170.25, [(167.70, F), (169.00, G1)]),
            scene('folnpc', 'main', 157.30, 167.65, [(157.30, G1), (159.00, F), (160.40, G1), (163.20, F), (164.40, G1)]),
            scene('folnpc', 'main_b', 170.85, 174.15, [(170.85, F), (172.40, G1)])],
 'foldollar': [scene('foldollar', 'hook', 378.40, 382.85, [(378.40, F), (380.90, G1)]),
               scene('foldollar', 'main', 352.60, 356.95, [(352.60, G1), (355.50, F)]),
               scene('foldollar', 'main_b', 365.85, 376.35, [(365.85, G1), (368.00, F), (369.00, G1), (373.10, F), (374.20, G1)])],
 'folcop': [scene('folcop', 'hook', 739.00, 742.35, [(739.00, G), (741.00, F)]),
            scene('folcop', 'main', 728.25, 738.55, [(728.25, F), (729.50, G), (731.60, F), (733.40, G), (736.80, G)]),
            scene('folcop', 'main_b', 742.65, 753.85, [(742.65, G), (744.70, F), (745.90, G), (748.50, F), (749.90, G), (752.60, F)])],
 'folbugatti': [scene('folbugatti', 'hook', 460.90, 465.65, [(460.90, (700, 1.12, 480)), (463.10, F), (464.90, (700, 1.12, 480))]),
                scene('folbugatti', 'main', 436.95, 440.40, [(436.95, G)]),
                scene('folbugatti', 'main_b', 444.60, 459.30, [(444.60, G), (446.10, F), (447.30, G), (450.30, G), (452.30, F), (453.40, G), (455.50, F), (456.40, G)])],
 'folstare': [scene('folstare', 'hook', 123.85, 125.55, [(123.85, G), (124.80, F)]),
              scene('folstare', 'main', 114.80, 122.45, [(114.80, F), (115.90, G), (119.70, F), (121.00, G)]),
              scene('folstare', 'main_b', 125.95, 135.45, [(125.95, G), (128.30, F), (129.50, G), (132.40, F), (133.60, G)])],
}
base = {'style': 'deadzzz', 'noSkull': True, 'capChunk': 3, 'capSize': 60, 'topSize': 50, 'cta': '', 'musicVol': 0.32,
        'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'ctaAt': None, 'track': '', 'calls': [], 'rizz': []}
cfg = {
 'folnpc': {**base, 'src': 'fol_npc.mp4', 'music': ['m_booth', 15],
    'top': "GTA 6 NPCs talk back to Foltyn now", 'hl': {'GTA': '#2E9BFF', '6': '#2E9BFF', 'talk': '#E81CE8', 'back': '#E81CE8'},
    'capHl': {'flirt': '#E81CE8', 'weirdo': '#FFB020', 'baby': '#E81CE8', 'responding': '#FF1A1A', 'hear': '#FF1A1A', 'npcs': '#2E9BFF', 'real': '#3BE83B'},
    'tints': [[['hook', 'responding'], 'R'], [['main', 'baby,'], 'G']],
    'punch': [['hook', 'responding'], ['hook', 'hear'], ['main', 'flirt'], ['main', 'weirdo!'], ['main', 'baby,'], ['main_b', 'NPCs'], ['main_b', 'real']],
    'blowouts': [['hook', 'responding']], 'blackFlash': [['main_b']], 'streaks': [['main', 'Don\'t', 1]],
    'extras': [{'at': ['hook', 'responding'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.3},
               {'at': ['main', 'baby,'], 'kind': 'png', 'file': 'e_skull.png', 'dur': 26, 'x': 830, 'y': 640, 'size': 160, 'sfx': 'r_ayo.mp3', 'sv': 0.3},
               {'at': ['main_b', 'real'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.25}],
    'ask': [{'at': ['main_b', 'NPCs'], 'text': 'Are GTA 6 NPCs TOO real? 🤔'}]},
 'foldollar': {**base, 'src': 'fol_dollar.mp4', 'music': ['m_curb', 0],
    'top': "Everyone in GTA 6 wants something from Foltyn", 'hl': {'GTA': '#2E9BFF', '6': '#2E9BFF', 'Everyone': '#FFB020', 'something': '#3BE83B'},
    'capHl': {'dollar': '#3BE83B', 'dollar.': '#3BE83B', 'money': '#3BE83B', 'cigarettes': '#FFB020', 'sorry': '#E81CE8', 'sorry.': '#E81CE8', 'would': '#2E9BFF'},
    'tints': [[['main_b', 'dollar'], 'G']],
    'punch': [['hook', 'dollar.'], ['hook', 'would'], ['hook', 'money?'], ['main', 'cigarettes,'], ['main', 'out'], ['main_b', 'cigarette?'], ['main_b', 'dollar'], ['main_b', 'dollar', 2]],
    'blowouts': [['hook', 'money?']], 'blackFlash': [['main_b']], 'streaks': [['main_b', 'No,']],
    'extras': [{'at': ['main', 'out'], 'kind': 'sfx', 'file': 'r_awk.mp3', 'v': 0.3},
               {'at': ['main_b', 'dollar', 1], 'kind': 'png', 'file': 'e_think.png', 'dur': 26, 'x': 830, 'y': 640, 'size': 160},
               {'at': ['hook', 'money?'], 'kind': 'sfx', 'file': 'r_money.mp3', 'v': 0.3}],
    'ask': [{'at': ['main_b', 'dollar', 2], 'text': 'Would YOU give her a dollar? 💵'}]},
 'folcop': {**base, 'src': 'fol_cop.mp4', 'music': ['m_alq', 27],
    'top': "Foltyn heard gunshots in GTA 6 and chased the cops", 'hl': {'gunshots': '#FF1A1A', 'GTA': '#2E9BFF', '6': '#2E9BFF', 'cops': '#2E9BFF'},
    'capHl': {'gunshots': '#FF1A1A', 'cops': '#2E9BFF', 'cop': '#2E9BFF', 'action': '#FFB020', 'follow': '#3BE83B', 'shootout': '#FF1A1A', 'lose': '#E81CE8', 'good': '#3BE83B'},
    'tints': [[['hook', 'Cop!'], 'R'], [['main', 'gunshots!'], 'R']],
    'punch': [['hook', 'Cop!'], ['hook', 'good?'], ['main', 'gunshots!'], ['main', 'action.'], ['main', 'drive?'], ['main_b', 'lose'], ['main_b', 'Wait'], ['main_b', 'shootout']],
    'blowouts': [['main', 'gunshots!']], 'blackFlash': [['main_b']], 'streaks': [['main', 'Follow']],
    'extras': [{'at': ['main', 'gunshots!'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35},
               {'at': ['hook', 'Cop!'], 'kind': 'png', 'file': 'e_skull.png', 'dur': 26, 'x': 830, 'y': 640, 'size': 160},
               {'at': ['main_b', 'shootout'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.25}],
    'ask': [{'at': ['main_b', 'We'], 'text': 'Would YOU chase the shootout? 🚓'}]},
 'folbugatti': {**base, 'src': 'fol_bugatti.mp4', 'music': ['m_abnormal', 9],
    'top': "Foltyn found a Bugatti in the GTA 6 hood", 'hl': {'Bugatti': '#FFB020', 'GTA': '#2E9BFF', '6': '#2E9BFF', 'hood': '#FF1A1A'},
    'capHl': {'bugatti': '#FFB020', 'stolen': '#FF1A1A', 'steal': '#FF1A1A', 'hood': '#FF1A1A', 'throwing': '#3BE83B', 'threw': '#3BE83B', 'chain': '#2E9BFF', 'victim': '#E81CE8', '19': '#2E9BFF'},
    'tints': [[['hook', 'Bugatti'], 'G'], [['main', 'throwing'], 'G']],
    'punch': [['hook', 'Bugatti'], ['hook', 'hood?'], ['hook', 'stolen.'], ['hook', 'steal'], ['main', 'throwing'], ['main_b', 'good'], ['main_b', 'chain'], ['main_b', 'threw'], ['main_b', 'victim'], ['main_b', 'car']],
    'blowouts': [['hook', 'Bugatti']], 'blackFlash': [['main_b', 'Hey,']], 'streaks': [['main_b', 'We\'re']],
    'extras': [{'at': ['hook', 'Bugatti'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
               {'at': ['main', 'throwing'], 'kind': 'png', 'file': 'e_sob.png', 'dur': 28, 'x': 830, 'y': 640, 'size': 170, 'sfx': 'r_huh.mp3', 'sv': 0.3},
               {'at': ['hook', 'steal'], 'kind': 'sfx', 'file': 'r_money.mp3', 'v': 0.3}],
    'ask': [{'at': ['main_b', 'car'], 'text': 'Should he steal the Bugatti? 🏎️'}]},
 'folstare': {**base, 'src': 'fol_stare.mp4', 'music': ['m_empire', 21],
    'top': "Foltyn walked into the wrong GTA 6 hood", 'hl': {'wrong': '#FF1A1A', 'GTA': '#2E9BFF', '6': '#2E9BFF', 'hood': '#FFB020'},
    'capHl': {'staring': '#FF1A1A', 'scary': '#FF1A1A', 'scary.': '#FF1A1A', 'wrong': '#FF1A1A', 'hood': '#FFB020', 'chain': '#2E9BFF', 'sls': '#FFB020', 'gang': '#E81CE8', 'looking': '#FF1A1A'},
    'tints': [[['hook', 'Stop'], 'R'], [['main', 'staring'], 'R']],
    'punch': [['hook', 'Stop'], ['hook', 'looking'], ['main', 'staring'], ['main', 'scary.'], ['main', 'wrong'], ['main_b', 'chain'], ['main_b', 'gang'], ['main_b', 'SLS'], ['main_b', 'mean?']],
    'blowouts': [['hook', 'Stop']], 'blackFlash': [['main_b']], 'streaks': [['main', 'This', 1]],
    'extras': [{'at': ['hook', 'Stop'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35},
               {'at': ['main_b', 'SLS'], 'kind': 'png', 'file': 'e_think.png', 'dur': 26, 'x': 830, 'y': 640, 'size': 160, 'sfx': 'r_huh.mp3', 'sv': 0.3},
               {'at': ['main', 'scary.'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.25}],
    'ask': [{'at': ['main_b', 'mean?'], 'text': 'What does SLS mean? 🤔'}]},
}
[spread(sc['words']) for v in gen.values() for sc in v]
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: round(sum(s['durationInFrames'] for s in v) / 30, 1) for k, v in gen.items()}, 's')
for k, v in gen.items():
    for s in v: print(k, s['id'], ' '.join(w['word'] for w in s['words']))
