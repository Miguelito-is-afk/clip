# Jynxzi Fortnite stream, Dec 11 (Reach Post Malone / First Person campaign). Default (VverPaldo) style. Three clips:
#  jxcowboy: customizing the Post Malone skin -> "Post Malone's a Cowboys fan... I'm so sorry" (Bucs fan ribbing, kept light).
#  jxsiege:  First Person mode, a 13-year-old teammate flexes "1.9 KD champ" on Jynxzi; Jynxzi: "that's not how Siege works".
#  jxswag:   picking a Post Malone style -> "Bro I look swagged out".
# Each: hook = payoff line, hard cut, story in order that ends right before the hook so it loops.
# Merges into vp.cfg.json / edits.gen.json (keeps earlier Jynxzi edits).
import json
J = '../footage/jx/'
def words(f, off, fix):
    W = []
    for s in json.load(open(J + f)):
        for a, b, w in s['w']:
            w = w.strip()
            if w[:1] in '-.' and W and w[1:2].isdigit(): W[-1] = (W[-1][0], b + off, W[-1][2] + w)   # "1" ".9"
            else: W.append((a + off, b + off, w))
    W = [(a, b, fix.get(w, w)) for a, b, w in W]
    return [x for x in W if x[2]]   # '' = drop a misheard filler word
def mk(W, base):   # base = where the graded source file starts (in transcript time)
    def scene(id, a, b, shots):
        fr = lambda t: round((t - a) * 30)
        ws = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
        return {'id': id, 'videoStartSec': round(a - base, 3), 'durationInFrames': round((b - a) * 30), 'cropX': 960,
                'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': ws}
    return scene
F = (300, 1.7, 800)      # face cam (bottom-left)
WD = (620, 1.0, 540)     # locker: face + skin + menu
SK = (500, 1.25, 470)    # skin on the edit-style screen
LB = (860, 1.3, 500)     # skin in the lobby
G = (960, 1.0, 540)      # first-person gameplay (no face cam, no minimap)
base = {'cta': '', 'music': ['goodbye', 45], 'musicVol': 0.40, 'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3',
        'ctaAt': None, 'track': '', 'calls': [], 'rizz': []}

# --- Cowboys fan (cust.json is t-240; source jx_cust.mp4 starts at 275)
sc = mk(words('cust.json', 240, {'post': "Post", 'models': "Malone's", 'box': 'Bucs', 'cowboy': 'Cowboys', 'GG.': 'GG.'}), 275)
gen = {'jxcowboy': [
    sc('hook_a', 290.60, 298.30, [(290.60, SK), (293.50, F), (296.90, SK)]),
    sc('hook_b', 298.95, 301.15, [(298.95, F)]),
    sc('hook_c', 303.30, 306.30, [(303.30, WD), (305.25, F)]),
    sc('st_a', 282.15, 284.10, [(282.15, WD)]),
    sc('st_b', 285.30, 289.30, [(285.30, SK), (287.15, F)]),
]}
cfg = {'jxcowboy': {**base,
    'top': "Jynxzi found out Post Malone's Fortnite skin is a Cowboys fan", 'hl': {'Cowboys': '#FF2A2A'}, 'src': 'jx_cust.mp4',
    'tints': [[['hook_a', 'Cowboys'], '#FF3030']],
    'punch': [['hook_a', 'Cowboys'], ['hook_a', 'sorry', 1], ['hook_b', 'Bucs'], ['hook_c', 'customizable'], ['st_a', 'what'], ['st_b', 'lot', 1]],
    'blowouts': [['hook_a', 'Cowboys']], 'blackFlash': [], 'streaks': [['st_b']],
    'extras': [
        {'at': ['hook_a', 'Cowboys'], 'kind': 'sfx', 'file': 'r_fah.mp3', 'v': 0.3},
        {'at': ['hook_c', 'customizable'], 'kind': 'sfx', 'file': 'r_wow.mp3', 'v': 0.3},
        {'at': ['hook_a', 'sorry', 1], 'kind': 'png', 'file': 'e_sob.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170}],
    'ask': [{'at': ['st_b', 'There'], 'text': 'Cowboys or Bucs? 🏈'}]}}

# --- Siege kid in First Person (fps.json t = source fps.mp4 t; jx_fps.mp4 starts at 205)
sc = mk(words('fps.json', 0, {'luck': 'lock', 'for': '', 'nights': "Fortnite's", 'work.': 'works.', 'proud': 'pro.', 'prone': 'pro in', 'raise': 'raised',
                              'rate': 'raised', 'stomping': 'Stompn', 'stomping.': 'Stompn.', 'stomping?': 'Stompn?',
                              'TD': 'KD', 'seeds': 'Siege', 'siege.': 'Siege.', 'siege': 'Siege', 'rainbow': 'Rainbow', 'six': 'Six',
                              'who': 'who', 'us?': 'is?'}), 205)
gen['jxsiege'] = [
    sc('hook_a', 247.90, 251.25, [(247.90, G)]),
    sc('hook_b', 251.90, 252.70, [(251.90, G)]),
    sc('hook_c', 253.55, 257.90, [(253.55, F)]),
    sc('st_a', 212.80, 215.85, [(212.80, F)]),
    sc('st_b', 216.60, 219.95, [(216.60, G), (218.40, F)]),
    sc('st_c', 236.30, 237.45, [(236.30, F)]),
    sc('st_d', 238.50, 239.90, [(238.50, G)]),
    sc('st_e', 240.60, 242.20, [(240.60, F)]),
    sc('st_f', 242.70, 244.05, [(242.70, G)]),
    sc('st_g', 245.05, 246.20, [(245.05, F)]),
]
cfg['jxsiege'] = {**base,
    'top': "13 year old flexed his Siege rank on Jynxzi in First Person Fortnite", 'hl': {'Siege': '#FF2A2A'}, 'src': 'jx_fps.mp4',
    'tints': [[['hook_a', '1.9'], '#FF3030']],
    'punch': [['hook_a', '1.9'], ['hook_a', 'play'], ['hook_b', 'like'], ['hook_c', 'KD'], ['hook_c', 'Siege'],
              ['st_a', 'Rainbow'], ['st_b', 'really'], ['st_d', 'raised'], ['st_e', 'raised'], ['st_g', 'Who']],
    'blowouts': [['hook_a', '1.9']], 'blackFlash': [['st_c']], 'streaks': [['st_e'], ['st_g']],
    'extras': [
        {'at': ['hook_a', '1.9'], 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.3},
        {'at': ['st_d', 'raised'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.35},
        {'at': ['hook_c', 'Siege'], 'kind': 'png', 'file': 'e_skull.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170}],
    'ask': [{'at': ['st_b', 'really'], 'text': 'Did the kid really raise Stompn? 🤔'}]}

# --- Swagged out (swag.json t = source swag.mp4 t; jx_swag.mp4 starts at 25)
sc = mk(words('swag.json', 0, {}), 25)
gen['jxswag'] = [
    sc('hook_a', 61.05, 63.95, [(61.05, LB), (63.00, F)]),
    sc('hook_b', 65.00, 66.40, [(65.00, LB)]),
    sc('st_a', 28.15, 30.70, [(28.15, F)]),
    sc('st_b', 31.10, 33.40, [(31.10, LB), (32.45, F)]),
    sc('st_c', 45.40, 47.45, [(45.40, SK)]),
    sc('st_d', 48.30, 49.30, [(48.30, F)]),
    sc('st_e', 52.25, 52.90, [(52.25, SK)]),
    sc('st_f', 54.05, 55.40, [(54.05, SK)]),
    sc('st_g', 58.90, 61.05, [(58.90, WD)]),
]
cfg['jxswag'] = {**base,
    'top': "Jynxzi built the cleanest Post Malone fit in Fortnite", 'hl': {'cleanest': '#58EE28'}, 'src': 'jx_swag.mp4',
    'tints': [[['hook_a', 'swagged'], '#58EE28']],
    'punch': [['hook_a', 'swagged'], ['hook_b', 'swagged'], ['st_b', 'shirtless'], ['st_c', 'shirtless'], ['st_f', 'best'], ['st_g', 'swaggy']],
    'blowouts': [['hook_a', 'swagged']], 'blackFlash': [], 'streaks': [['st_c'], ['st_e'], ['st_f']],
    'extras': [
        {'at': ['hook_a', 'swagged'], 'kind': 'sfx', 'file': 'r_rizz.mp3', 'v': 0.35},
        {'at': ['st_f', 'best'], 'kind': 'sfx', 'file': 'r_correct.mp3', 'v': 0.3},
        {'at': ['hook_b', 'swagged'], 'kind': 'png', 'file': 'e_heart.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170}],
    'ask': [{'at': ['st_c', 'shirtless'], 'text': 'Shirtless or denim? 🤔'}]}

G0 = json.load(open('src/edits.gen.json')); C0 = json.load(open('src/vp.cfg.json'))
G0.update(gen); C0.update(cfg)
json.dump(G0, open('src/edits.gen.json', 'w')); json.dump(C0, open('src/vp.cfg.json', 'w'), indent=1)
for k, v in gen.items():
    print(k, sum(s['durationInFrames'] for s in v) / 30, 's')
    for s in v: print('  ', s['id'], ' '.join(w['word'] for w in s['words']))
