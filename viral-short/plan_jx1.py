# Jynxzi Fortnite stream, Dec 11 (Reach $15K campaign, Post Malone skins). Default (VverPaldo) style.
# Hook = "Shirtless Post Malone? Are those his nipples? ... can you tattoo your nipples, chat, or no?"
# Hard cut, then in order: trailer "Whoa, Post Malone." / "Gotta be peak." / "Where's Post Malone at?" / shop bundle / "Oh my god."
# -> loops into "Shirtless Post Malone?". Source = VOD 2955962691 from 2:42:10 (public/jx_post.mp4, graded).
import json
J = '../footage/jx/'
W = []
for f, off in [('b_seg.json', 0), ('a_seg.json', 125)]:
    for s in json.load(open(J + f)):
        for a, b, w in s['w']:
            w = w.strip()
            if w[:1] == '-' and W: W[-1] = (W[-1][0], b + off, W[-1][2] + w)
            else: W.append((a + off, b + off, w))
FIX = {'post': 'Post', 'Malone.': 'Malone!'}
W = [(a, b, FIX.get(w, w)) for a, b, w in W]
F = (300, 1.7, 800)      # Jynxzi face cam (bottom-left)
S = (1170, 1.3, 540)     # skin on the locker stage
B = (1300, 1.25, 560)    # shop bundle art
T = (1150, 1.2, 480)     # trailer close-up
def scene(id, a, b, shots):
    fr = lambda t: round((t - a) * 30)
    words = [{'word': w, 'startFrame': fr(s), 'endFrame': fr(e)} for s, e, w in W if s >= a - 0.01 and s < b]
    return {'id': id, 'videoStartSec': a, 'durationInFrames': round((b - a) * 30), 'cropX': 960,
            'crops': [[fr(t), f[0], f[1], f[2]] for t, f in shots], 'words': words}
gen = {'jxpost': [
    scene('hook_a', 148.15, 149.45, [(148.15, S)]),
    scene('hook_b', 152.00, 156.70, [(152.00, S), (153.35, F), (155.75, S)]),
    scene('hook_c', 157.35, 159.70, [(157.35, F)]),
    scene('st_b', 134.45, 135.55, [(134.45, F)]),
    scene('st_c', 139.44, 140.55, [(139.44, F)]),
    scene('st_d', 141.90, 142.90, [(141.90, B)]),
    scene('st_e', 145.60, 148.15, [(145.60, S), (146.15, F)]),
]}
cfg = {'jxpost': {
    'top': "Jynxzi wasn't ready for shirtless Post Malone in Fortnite", 'hl': {'shirtless': '#FF2A2A'},
    'cta': '', 'music': ['goodbye', 45], 'musicVol': 0.40,
    'intro': True, 'hardcut': True, 'cutSfx': 'flash.mp3', 'src': 'jx_post.mp4', 'ctaAt': None, 'track': '', 'calls': [],
    'tints': [[['hook_c', 'tattoo'], '#FF3030'], [['st_d'], '#58EE28']], 'rizz': [],
    'punch': [['hook_a', 'Shirtless'], ['hook_b', 'nipples'], ['hook_b', 'look'], ['hook_c', 'tattoo'],
              ['st_c', 'where'], ['st_e', 'god']],
    'blowouts': [['hook_a', 'Shirtless']], 'blackFlash': [], 'streaks': [['st_c'], ['st_e']],
    'extras': [
        {'at': ['hook_b', 'nipples'], 'kind': 'sfx', 'file': 'r_huh.mp3', 'v': 0.4},
        {'at': ['hook_c', 'tattoo'], 'kind': 'sfx', 'file': 'r_ayo.mp3', 'v': 0.35},
        {'at': ['st_d'], 'kind': 'sfx', 'file': 'r_ding.mp3', 'v': 0.3},
        {'at': ['hook_b', 'look'], 'kind': 'png', 'file': 'e_laugh.png', 'dur': 30, 'x': 820, 'y': 700, 'size': 170}],
    'ask': [{'at': ['st_c', 'where'], 'text': 'Rate the shirtless Post skin 1-10 🤔'}]}}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
print({k: sum(s['durationInFrames'] for s in v) / 30 for k, v in gen.items()}, 's')
for s in gen['jxpost']: print(s['id'], ' '.join(w['word'] for w in s['words']))
