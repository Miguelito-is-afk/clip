# Ohnepixel x Caedrel new Fortnite Chapter co-stream (Reach campaign, Dec 7). Default (VverPaldo) style.
# Sources: Twitch clips of Ohnepixel's stream from the campaign Drive folder (public/src_op, graded -> public/op_*.mp4).
# Campaign: no logos, stream footage only (hook too), #Fortnite #OhnePixel #Caedrel in the caption.
# thor:    hook "You're not yet worthy. It just called me a random." -> Ohne + Caedrel fail to lift the hammer -> loops.
# thunder: hook "Hey Twitch! Clip that! That's a feature now, no?" -> lightning flight + ground slam -> loops.
# revolver: hook "Oh my god, Caedrel! Can I have it?" -> Infinite Ruins loot: gold, purple, infinite revolver -> loops.
# lan:     hook "They're like having a LAN party and they got chicken nuggets from mum!" -> campers upstairs -> loops.
import json
def words(f, fix={}, drop=()):
    out = []
    for s in json.load(open(f)):
        for a, b, w in s['w']:
            k = round(a, 2)
            if k in drop: continue
            out.append((a, b, fix.get(k, w.strip())))
    return out
WT = words('../footage/op/thorhammer_m.json', {6.58: 'worthy.', 7.24: 'just', 10.60: 'it?'})
WF = words('../footage/op/flying.json', {13.52: 'What,', 14.32: "that's", 15.08: 'me?', 15.54: "That's", 15.88: 'me!', 15.96: 'Slam', 16.40: 'ground,',
                                         16.82: 'ground,', 17.22: 'ground,', 17.36: 'BANG!', 17.80: 'Oh', 19.16: 'god!'}, drop=(13.92, 15.24))
WP = words('../footage/op/infpistol.json', {24.08: 'Caedrel!', 12.38: 'Infinity', 9.50: "That's", 10.02: 'now,'})
WL = words('../footage/op/where.json', {0.08: 'F***!'}, drop=(8.08, 8.20, 8.48))
# thunder source = flying 8.0-19.8 then infpistol 3.2-11.0 (op_thunder.mp4): pistol t -> t + 8.6, flying t -> t - 8.0
WTH = [(a - 8.0, b - 8.0, w) for a, b, w in WF if 8.0 <= a < 19.8] + [(a + 8.6, b + 8.6, w) for a, b, w in WP if 3.2 <= a < 11.0]

# framings in 1920x1080 source space: [cx, zoom, cy]
G, W, F = (960, 1, 540), (620, 1, 540), (190, 3.4, 462)   # game / game + facecam / facecam (cam = x 0-452, y 310-615)
def scene(id, ws, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    wl = [{'word': w, 'startFrame': fr(s), 'endFrame': min(fr(e), round((b - a) * 30))} for s, e, w in ws if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), *f] for t, f in shots], 'words': wl}
gen = {
 'opthor': [
    scene('hook', WT, 6.05, 8.05, [(6.05, G)]),
    scene('main', WT, 0.40, 3.95, [(0.40, G), (2.4, W)]),
    scene('main_b', WT, 8.25, 11.0, [(8.25, G)]),
    scene('main_c', WT, 12.0, 13.95, [(12.0, F)]),
    scene('main_d', WT, 15.85, 18.2, [(15.85, G)]),
    scene('main_e', WT, 22.5, 24.45, [(22.5, F)]),
    scene('main_f', WT, 24.8, 26.1, [(24.8, G)]),
    scene('main_g', WT, 37.05, 38.65, [(37.05, G), (38.0, F)]),
 ],
 'opthunder': [
    scene('hook', WTH, 15.8, 19.25, [(15.8, F), (17.6, W)]),
    scene('main', WTH, 1.0, 11.8, [(1.0, G), (5.4, W), (7.9, G)]),
    scene('main_b', WTH, 12.15, 13.65, [(12.15, F)]),
 ],
 'oprevolver': [
    scene('hook', WP, 23.2, 24.95, [(23.2, F)]),
    scene('main', WP, 11.55, 14.2, [(11.55, G), (13.7, F)]),
    scene('main_b', WP, 15.6, 19.1, [(15.6, G), (17.55, W)]),
    scene('main_c', WP, 19.95, 23.2, [(19.95, G), (22.1, W)]),
 ],
 'oplan': [
    scene('hook', WL, 10.1, 12.85, [(10.1, F), (11.6, W)]),
    scene('main', WL, 0.0, 0.6, [(0.0, F)]),
    scene('main_b', WL, 1.9, 4.2, [(1.9, G), (3.1, W)]),
    scene('main_c', WL, 4.9, 7.4, [(4.9, G), (6.35, F)]),
    scene('main_d', WL, 9.2, 10.1, [(9.2, W)]),
 ],
}
base = {'cta': '', 'music': ['goodbye', 60], 'musicVol': 0.40, 'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'ctaAt': None, 'track': '', 'calls': [], 'rizz': [], 'sat': 1.05}
cfg = {
 'opthor': {**base, 'src': 'op_thorhammer.mp4',
    'top': "Ohnepixel tries to lift Thor's hammer in new Fortnite", 'hl': {'Thor\'s': '#FF2A2A', 'hammer': '#FF2A2A'},
    'tints': [[['hook', 'random'], 'R'], [['main_g', 'almost'], 'R']],
    'punch': [['hook', 'worthy'], ['hook', 'random'], ['main', 'Pick'], ['main_b', 'watch'], ['main_b', 'Do'], ['main_c', 'What'], ['main_c', 'What', 1],
              ['main_d', 'come', 2], ['main_e', 'can'], ['main_e', 'can', 1], ['main_f', 'try'], ['main_g', 'almost']],
    'blowouts': [['hook', 'random']], 'blackFlash': [['main_e']], 'streaks': [['main_b', 'Hey'], ['main_d', 'Who'], ['main_g', 'No']],
    'extras': [
        {'at': ['hook', 'random'], 'off': 4, 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.35},
        {'at': ['main_c', 'What'], 'kind': 'png', 'file': 'e_skull.png', 'dur': 28, 'x': 820, 'y': 700, 'size': 170, 'sfx': 'r_fah.mp3', 'sv': 0.3},
        {'at': ['main_d', 'come'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.3},
        {'at': ['main_g', 'almost'], 'kind': 'sfx', 'file': 'r_aww.mp3', 'v': 0.3}],
    'ask': [{'at': ['main_f', 'All'], 'text': 'Are YOU worthy enough to lift it? 🔨'}]},
 'opthunder': {**base, 'src': 'op_thunder.mp4', 'music': ['goodbye', 20],
    'top': 'Ohnepixel turns into LIGHTNING in the new Fortnite chapter', 'hl': {'LIGHTNING': '#58EE28'},
    'tints': [[['main', 'Slam'], 'G'], [['main', 'BANG'], 'G']],
    'punch': [['hook', 'Twitch'], ['hook', 'Clip'], ['hook', 'feature'], ['main', 'What'], ['main', 'me', 1], ['main', 'slam'], ['main', 'slam', 1], ['main', 'slam', 2],
              ['main', 'BANG'], ['main_b', 'Oh'], ['main_b', 'need']],
    'blowouts': [['main', 'BANG']], 'blackFlash': [['main', 'What']], 'streaks': [['main'], ['main_b']],
    'extras': [
        {'at': ['main'], 'off': 6, 'kind': 'sfx', 'file': 'r_swoosh.mp3', 'v': 0.35},
        {'at': ['main', 'me', 1], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main', 'BANG'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.3},
        {'at': ['main_b', 'need'], 'kind': 'png', 'file': 'e_think.png', 'dur': 26, 'x': 820, 'y': 700, 'size': 170, 'sfx': 'r_ding.mp3', 'sv': 0.3}],
    'ask': [{'at': ['main', 'Oh'], 'text': 'Is this the best new item? ⚡'}]},
 'oprevolver': {**base, 'src': 'op_infpistol.mp4', 'music': ['goodbye', 40],
    'top': 'Ohnepixel finds the INFINITE revolver in new Fortnite', 'hl': {'INFINITE': '#58EE28'},
    'tints': [[['main_b', 'Gold'], 'G'], [['main_c', 'Powerful'], 'G']],
    'punch': [['hook', 'Caedrel'], ['hook', 'have'], ['main', 'Infinity'], ['main', 'tower'], ['main_b', 'Gold'], ['main_b', 'god'], ['main_b', 'purple'],
              ['main_b', 'never'], ['main_c', 'Infinity'], ['main_c', 'Powerful'], ['main_c', 'revolver']],
    'blowouts': [['main_c', 'Powerful']], 'blackFlash': [['main_b']], 'streaks': [['main_b', 'Wait'], ['main_c']],
    'extras': [
        {'at': ['hook', 'have'], 'off': 3, 'kind': 'sfx', 'file': 'r_ayo.mp3', 'v': 0.3},
        {'at': ['main_b', 'Gold'], 'kind': 'sfx', 'file': 'r_money.mp3', 'v': 0.3},
        {'at': ['main_b', 'purple'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['main_c', 'Powerful'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_c', 'Infinity'], 'text': 'Would YOU give it to Caedrel? 🤔'}]},
 'oplan': {**base, 'src': 'op_where.mp4', 'music': ['goodbye', 80],
    'top': 'Ohnepixel roasts campers in the new Fortnite chapter', 'hl': {'roasts': '#FF2A2A'},
    'tints': [[['hook', 'LAN'], 'R'], [['main_c', 'Wait'], 'R']],
    'punch': [['hook', 'LAN'], ['hook', 'chicken'], ['hook', 'mum'], ['main', 'F'], ['main_b', 'two'], ['main_b', 'Ping'], ['main_c', 'Upstairs'],
              ['main_c', 'upstairs', 1], ['main_c', 'Wait'], ['main_d', 'camping']],
    'blowouts': [['hook', 'mum']], 'blackFlash': [['main_b']], 'streaks': [['main_c'], ['main_d']],
    'extras': [
        {'at': ['hook', 'nuggets'], 'kind': 'png', 'file': 'e_laugh.png', 'dur': 28, 'x': 820, 'y': 700, 'size': 170, 'sfx': 'r_huh.mp3', 'sv': 0.3},
        {'at': ['main_b', 'Ping'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.3},
        {'at': ['main_d', 'camping'], 'kind': 'sfx', 'file': 'r_awk.mp3', 'v': 0.3}],
    'ask': [{'at': ['main_c', 'Wait'], 'text': 'Do YOU camp in Fortnite? 😂'}]},
}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: round(sum(s['durationInFrames'] for s in v) / 30, 1) for k, v in gen.items()}, 's')
for k, v in gen.items():
    for s in v: print(k, s['id'], ' '.join(w['word'] for w in s['words']))
