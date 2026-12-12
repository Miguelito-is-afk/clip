# Trevor Lawrence / Backyard Breaks: how to rip National Treasures (second cut of the "nt" video, 7-33 s - tlnt used 0-4 + 94-133 s).
# Default (VverPaldo) style. Hook = Grant: "So if we hit a Trevor here, we go electric."
# Hard cut, then in order: patch cards ("That's like a napkin, right?" / "That's a swoosh.") / "I'm going to show you how because you can't
# risk your hands on this" / "you want to sweat it like this" / "That's a nice box. They call it National Treasures." -> loops into the hook.
# No price said -> no price. Hosts only teach/hype; nobody is roasted.
import json
TX = json.load(open('../footage/tl/nt.json'))
W = [(a, b, w.strip()) for s in TX for a, b, w in s['w']]
GROUP, GSTAND, T, GSEAT = (920, 1.33, 520), (700, 1.45, 430), (1000, 1.6, 560), (520, 1.45, 500)
T2 = (1000, 1.6, 640)   # Trevor raised above the ask pop-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'tlntrip': [
    scene('hook', 29.05, 32.70, [(29.05, GSEAT), (31.40, T)]),
    scene('main', 6.85, 14.05, [(6.85, GROUP), (9.20, T), (10.90, GROUP)]),
    scene('main_b', 15.60, 19.30, [(15.60, GSTAND), (17.90, T)]),
    scene('main_c', 20.40, 23.85, [(20.40, GROUP)]),
    scene('main_d', 24.95, 28.95, [(24.95, GSEAT), (27.40, T2)]),
]}
cfg = {'tlntrip': {
    'top': "Grant teaches Trevor how to rip National Treasures", 'hl': {'National': '#FFD400', 'Treasures': '#FFD400'},
    'cta': '', 'music': ['goodbye', 15], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'tl_nt.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook', 'electric'], 'G'], [['main_d', 'National'], 'G']], 'rizz': [],
    'punch': [['hook', 'hit'], ['hook', 'Trevor'], ['hook', 'electric'], ['main', 'napkin'], ['main', 'nicer'], ['main', 'swoosh'],
              ['main_b', 'show'], ['main_b', 'risk'], ['main_b', 'hands'], ['main_c', 'sweat'], ['main_d', 'boxes'], ['main_d', 'nice'], ['main_d', 'National']],
    'blowouts': [['hook', 'electric']], 'blackFlash': [['main_b']], 'streaks': [['main_c'], ['main_d']],
    'extras': [
        {'at': ['hook', 'electric'], 'kind': 'ov', 'file': 'r_gflash.mp4', 'dur': 30, 'op': 0.9},
        {'at': ['hook', 'electric'], 'off': 2, 'kind': 'sfx', 'file': 'r_shock.mp3', 'v': 0.35},
        {'at': ['main', 'napkin'], 'kind': 'png', 'file': 'e_laugh.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 180, 'sfx': 'r_huh.mp3', 'sv': 0.3},
        {'at': ['main_b', 'risk'], 'kind': 'sfx', 'file': 'r_suspense.mp3', 'v': 0.3},
        {'at': ['main_d', 'National'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.35}],
    'ask': [{'at': ['main_d', 'nice'], 'text': 'Would YOU rip NT? 💎'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['tlntrip']: print(s['id'], ' '.join(w['word'] for w in s['words']))
