# Foltyn GTA 6: "I Followed GANG MEMBERS In GTA 6 For 24 Hours" -> 5 Deadzzz clips (presets_used packs), one graded source per clip.
# Sources: public/fol_<clip>.mp4 = src cut [OFF, ...], upscaled 1080p, tools/grade_se.sh. fol_gun has the one swear bleeped (781.92-782.44).
# Campaign rules: GTA 6 only, tag Foltyn first line, no negativity toward Foltyn, no cursing, no outside logos.
import json
TX = json.load(open('../footage/foltyn/src.json'))
FIX = {254.85: 'bro.', 255.87: 'him', 941.82: 'U-turn.', 941.94: ''}
W = [(a, b, FIX.get(round(a, 2), w.strip())) for s in TX for a, b, w in s['w']]
W = [x for x in W if x[2]]
W = [x for x in W if not (882.3 < x[0] < 882.6 and x[2] in ('Are', 'we'))]   # whisper filler, not said clearly
W = [x for x in W if not (781.9 < x[0] < 782.5 and x[2].lower().rstrip('?') in ('what', 'the', 'fuck'))]   # the bleeped swear: no caption
G, F, GL, GR = (960, 1.12, 480), (235, 2.3, 235), (820, 1.12, 480), (1100, 1.12, 480)   # gameplay (crops burned subs), facecam, left/right
OFF = {'folgun': 779, 'folshot': 853, 'folrob': 205, 'folscared': 244, 'folboring': 936}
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
 'folgun': [scene('folgun', 'hook', 789.80, 791.15, [(789.80, G)]),
            scene('folgun', 'main', 780.25, 789.75, [(780.25, G), (783.80, F), (785.00, G), (786.50, F), (788.40, G)]),
            scene('folgun', 'main_b', 793.20, 803.50, [(793.20, F), (794.60, G), (797.80, GR), (800.10, F), (801.70, G)]),
            scene('folgun', 'main_c', 807.80, 815.70, [(807.80, G), (812.20, F), (814.00, G)])],
 'folshot': [scene('folshot', 'hook', 869.40, 872.55, [(869.40, G), (871.90, F)]),
             scene('folshot', 'main', 854.15, 869.05, [(854.15, G), (856.20, F), (858.00, G), (860.20, F), (862.90, G), (866.00, F), (867.50, G)]),
             scene('folshot', 'main_b', 875.20, 884.40, [(875.20, G), (876.40, F), (878.00, G), (879.10, F), (881.50, G), (883.60, F)])],
 'folrob': [scene('folrob', 'hook', 213.50, 219.40, [(213.50, F), (214.80, G), (217.10, F), (218.40, G)]),
            scene('folrob', 'hook_b', 221.95, 224.15, [(221.95, F)]),
            scene('folrob', 'main', 206.10, 213.45, [(206.10, G), (208.15, F), (209.50, G), (212.10, F)])],
 'folscared': [scene('folscared', 'hook', 259.30, 261.00, [(259.30, G), (260.50, F)]),
               scene('folscared', 'main', 244.90, 256.70, [(244.90, G), (246.40, F), (247.50, G), (250.70, G), (253.40, F), (254.40, G)]),
               scene('folscared', 'main_b', 263.25, 274.75, [(263.25, G), (266.70, F), (267.30, G), (271.30, F), (272.50, G), (273.90, F)])],
 'folboring': [scene('folboring', 'hook', 957.80, 960.90, [(957.80, F), (959.40, G)]),
               scene('folboring', 'main', 937.65, 948.25, [(937.65, G), (941.20, G), (945.70, F), (947.40, G)]),
               scene('folboring', 'main_b', 949.80, 956.25, [(949.80, G), (953.40, F), (954.50, G)])],
}
base = {'style': 'deadzzz', 'noSkull': True, 'capChunk': 3, 'capSize': 60, 'topSize': 50, 'cta': '', 'musicVol': 0.32,
        'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'ctaAt': None, 'track': '', 'calls': [], 'rizz': []}
cfg = {
 'folgun': {**base, 'src': 'fol_gun.mp4', 'music': ['m_aura', 23],
    'top': "Foltyn followed a gang in GTA 6 and got carjacked", 'hl': {'gang': '#FF1A1A', 'GTA': '#2E9BFF', '6': '#2E9BFF', 'carjacked': '#FF1A1A'},
    'capHl': {'gun': '#FF1A1A', 'head': '#FF1A1A', 'calm': '#2E9BFF', 'drive': '#2E9BFF', 'lucia': '#E81CE8', 'stupid': '#FF1A1A',
              'red': '#FF1A1A', 'light': '#FF1A1A', 'side': '#3BE83B', 'quest': '#3BE83B', 'happening': '#FFB020'},
    'tints': [[['hook', 'gun'], 'R'], [['main_b', 'stupid'], 'R']],
    'punch': [['hook', 'gun'], ['hook', 'head?'], ['main', 'calm'], ['main', 'happening', 1], ['main_b', 'do?'], ['main_b', 'Lucia.'],
              ['main_b', 'stupid.'], ['main_c', 'red'], ['main_c', 'side']],
    'blowouts': [['hook', 'gun']], 'blackFlash': [['main_b']], 'streaks': [['main_c']],
    'extras': [{'at': ['hook', 'gun'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35},
               {'at': ['main_b', 'Lucia.'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.25},
               {'at': ['main_b', 'stupid.'], 'kind': 'png', 'file': 'e_skull.png', 'dur': 26, 'x': 830, 'y': 640, 'size': 160, 'sfx': 'r_huh.mp3', 'sv': 0.3},
               {'at': ['main_c', 'side'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_c', 'red'], 'text': 'Would YOU run the red light?'}]},
 'folshot': {**base, 'src': 'fol_shot.mp4', 'music': ['m_agress', 45],
    'top': "Foltyn answered the phone with a gangster in the car", 'hl': {'phone': '#2E9BFF', 'gangster': '#FF1A1A'},
    'capHl': {'shot': '#FF1A1A', 'jason': '#2E9BFF', 'calling': '#2E9BFF', 'answered': '#FFB020', 'hit': '#FF1A1A', 'ignore': '#FF1A1A',
              'pop': '#FF1A1A', 'buddy': '#E81CE8', 'money': '#3BE83B', 'thousand': '#3BE83B', 'bucks': '#3BE83B', 'w': '#3BE83B'},
    'tints': [[['hook', 'shot'], 'R'], [['main_b', 'money.'], 'G']],
    'punch': [['hook', 'shot'], ['main', 'Jason'], ['main', 'answered'], ['main', 'hit'], ['main', 'ignore'], ['main_b', 'Pop!'],
              ['main_b', 'buddy?'], ['main_b', 'Pop!', 1], ['main_b', 'thousand'], ['main_b', 'W,']],
    'blowouts': [['hook', 'shot'], ['main_b', 'Pop!']], 'blackFlash': [['main', 'answered']], 'streaks': [['main_b']],
    'extras': [{'at': ['hook', 'shot'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35},
               {'at': ['main', 'hit'], 'kind': 'png', 'file': 'e_skull.png', 'dur': 26, 'x': 830, 'y': 640, 'size': 160},
               {'at': ['main_b', 'money.'], 'kind': 'ov', 'file': 'r_cash.mp4', 'dur': 45, 'op': 0.85},
               {'at': ['main_b', 'thousand'], 'kind': 'sfx', 'file': 'r_money.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_b', 'Take'], 'text': 'Would YOU have answered?'}]},
 'folrob': {**base, 'src': 'fol_rob.mp4', 'music': ['m_getout', 6],
    'top': "Foltyn walked onto the wrong block in GTA 6", 'hl': {'wrong': '#FF1A1A', 'block': '#FF1A1A', 'GTA': '#2E9BFF', '6': '#2E9BFF'},
    'capHl': {'robbed': '#FF1A1A', 'chill': '#2E9BFF', 'wrong': '#FF1A1A', 'block': '#FF1A1A', 'hood': '#FFB020', 'met': '#E81CE8', 'never': '#E81CE8'},
    'tints': [[['hook', 'robbed'], 'R'], [['hook_b', 'wrong'], 'R']],
    'punch': [['hook', 'robbed'], ['hook', 'Ow!'], ['hook', 'Chill!'], ['hook_b', 'wrong'], ['hook_b', 'hood.'], ['main', 'met'], ['main', 'never'], ['main', 'What?', 2]],
    'blowouts': [['hook', 'Ow!']], 'blackFlash': [['main', 'Alright,']], 'streaks': [['hook_b']],
    'extras': [{'at': ['hook', 'Ow!'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35},
               {'at': ['main', 'never'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.3},
               {'at': ['main', 'What?', 1], 'kind': 'png', 'file': 'e_think.png', 'dur': 26, 'x': 830, 'y': 640, 'size': 160}],
    'ask': [{'at': ['main', 'Alright,'], 'text': 'Would YOU run or fight back?'}]},
 'folscared': {**base, 'src': 'fol_scared.mp4', 'music': ['m_monkeys', 0],
    'top': "This GTA 6 gang member is scared of Foltyn", 'hl': {'GTA': '#2E9BFF', '6': '#2E9BFF', 'scared': '#FFB020'},
    'capHl': {'fell': '#FF1A1A', 'face': '#FF1A1A', 'first': '#FF1A1A', 'scared': '#FFB020', 'fearless': '#2E9BFF', 'shooting': '#FF1A1A',
              'hurt': '#E81CE8', 'again': '#FF1A1A', 'good': '#3BE83B'},
    'tints': [[['hook', 'fell'], 'R'], [['main_b', 'again.'], 'R']],
    'punch': [['hook', 'face'], ['main', 'scared'], ['main', 'fearless'], ['main', 'fell'], ['main', 'fell', 1], ['main_b', 'stop'],
              ['main_b', 'hurt'], ['main_b', 'again.'], ['main_b', 'scared']],
    'blowouts': [['hook', 'face']], 'blackFlash': [['main_b']], 'streaks': [['main', 'He', 1]],
    'extras': [{'at': ['hook', 'face'], 'kind': 'png', 'file': 'e_laugh.png', 'dur': 28, 'x': 830, 'y': 640, 'size': 170, 'sfx': 'r_fah.mp3', 'sv': 0.25},
               {'at': ['main', 'fearless'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.3},
               {'at': ['main_b', 'again.'], 'kind': 'png', 'file': 'e_sob.png', 'dur': 28, 'x': 830, 'y': 640, 'size': 170, 'sfx': 'r_awk.mp3', 'sv': 0.3}],
    'ask': [{'at': ['main_b', 'Look', 1], 'text': 'How many times did he fall? 😂'}]},
 'folboring': {**base, 'src': 'fol_boring.mp4', 'music': ['m_snitch', 0],
    'top': "Foltyn called this GTA 6 NPC boring and then this happened", 'hl': {'GTA': '#2E9BFF', '6': '#2E9BFF', 'boring': '#FFB020', 'happened': '#FF1A1A'},
    'capHl': {'boring': '#FFB020', 'car': '#FF1A1A', 'runs': '#FF1A1A', 'u-turn': '#2E9BFF', 'okay': '#3BE83B', 'gosh': '#E81CE8'},
    'tints': [[['hook', 'runs'], 'R'], [['main_b', 'Gosh!'], 'R']],
    'punch': [['hook', 'boring'], ['hook', 'car.'], ['main', 'U-turn.'], ['main', 'boring'], ['main', 'boring.'], ['main_b', 'Gosh!'], ['main_b', 'okay?', 1]],
    'blowouts': [['main_b', 'Gosh!']], 'blackFlash': [['main', 'Okay,']], 'streaks': [['main', 'Wait,']],
    'extras': [{'at': ['main_b', 'Gosh!'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35},
               {'at': ['main', 'boring.'], 'kind': 'png', 'file': 'e_skull.png', 'dur': 26, 'x': 830, 'y': 640, 'size': 160, 'sfx': 'r_awk.mp3', 'sv': 0.3},
               {'at': ['hook', 'car.'], 'kind': 'png', 'file': 'e_laugh.png', 'dur': 28, 'x': 830, 'y': 640, 'size': 170}],
    'ask': [{'at': ['main_b', 'okay?', 1], 'text': 'Did Foltyn jinx him? 😂'}]},
}
[spread(sc['words']) for v in gen.values() for sc in v]
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: round(sum(s['durationInFrames'] for s in v) / 30, 1) for k, v in gen.items()}, 's')
for k, v in gen.items():
    for s in v: print(k, s['id'], ' '.join(w['word'] for w in s['words']))
