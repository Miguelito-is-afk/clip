"""Mumford & Sons x Chris Stapleton "Here" (CMA Awards 2026) clips, VverPaldo box look, campaign rules:
live audio only (origAudio: no music, no SFX), lowercase on-screen hook, no word captions (song), >= 8 s.
Source: public/cma.mp4 (approved-folder CMA video, NO grade: grade.sh made the dark red stage muddy). Scenes split on the broadcast's own camera cuts.
Shot = (start_sec, cx, label); label C/M = close-up (gets a tight 1.18x hold mid-shot), W = wide."""
import json
FPS = 30
CLIPS = {
    'cmachris': dict(t=(69.7, 88.0), shots=[(69.7, 1000, 'C'), (75.8, 1030, 'W'), (81.6, 850, 'C')],
                     top='chris stapleton and mumford on one stage is unfair to everyone else', hl={'unfair': '#58EE28'},
                     ask='rate this voice 1-10 🔥', punch=[2]),
    'cmadebut': dict(t=(88.1, 113.3), shots=[(88.1, 900, 'W'), (106.4, 1250, 'M'), (109.0, 950, 'C')],
                     top='they did NOT have to go this hard on their CMAS debut', hl={'NOT': '#FF2A2A'},
                     ask='who else got chills? 🥶', punch=[1, 2]),
    'cmabrit': dict(t=(117.0, 145.0), shots=[(117.0, 940, 'W'), (121.3, 1080, 'W'), (128.4, 1380, 'M'), (137.0, 1200, 'M')],
                    top='the british invasion of nashville was not on my 2026 bingo card', hl={'nashville': '#58EE28'},
                    ask='would you see them live? 🎟️', punch=[2]),
    'cmaopen': dict(t=(13.5, 38.2), shots=[(13.5, 855, 'W'), (25.0, 1300, 'M'), (31.5, 1300, 'M')],
                    top='mumford & sons at the CMAS. i repeat. mumford & sons at the CMAS', hl={'CMAS.': '#58EE28', 'CMAS': '#58EE28'},
                    ask='did you catch this live? 👀', punch=[1]),
    'cmamapleton': dict(t=(175.6, 190.9), shots=[(175.6, 1300, 'M'), (178.3, 1050, 'C'), (180.6, 925, 'W'), (182.9, 960, 'W'), (187.2, 930, 'W')],
                        top="i'm officially naming the marcus mumford & chris stapleton duo, mapleton", hl={'mapleton': '#58EE28'},
                        ask='rate this collab 1-10 🔥', punch=[1, 4]),
}
gen, cfg = {}, {}
for cid, c in CLIPS.items():
    a, b = c['t']; scenes = []
    for i, (s, cx, kind) in enumerate(c['shots']):
        e = c['shots'][i + 1][0] if i + 1 < len(c['shots']) else b
        n = round(e * FPS) - round(s * FPS)
        crops = [[0, cx, 1.0, 540]]
        if kind in 'CM' and n > 4 * FPS: crops.append([n // 2, cx, 1.18, 470])   # wide/tight change about every 3 s
        if kind == 'W' and n > 6 * FPS: crops.append([n // 2, cx, 1.12, 560])
        scenes.append({'id': f's{i}', 'videoStartSec': s, 'durationInFrames': n, 'cropX': cx, 'crops': crops, 'words': []})
    gen[cid] = scenes
    cfg[cid] = {'top': c['top'], 'hl': c['hl'], 'cta': '', 'music': ['goodbye', 0], 'intro': True, 'hardcut': True, 'origAudio': True, 'capY': 1330,
                'src': 'cma.mp4', 'ctaAt': None, 'track': '', 'calls': [], 'tints': [], 'rizz': [],
                'punch': [[f's{i}'] for i in c['punch']], 'blowouts': [], 'blackFlash': [], 'streaks': [],
                'extras': [], 'ask': [{'at': [f's{len(scenes) - 1}'], 'text': c['ask']}]}
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(cfg, open('src/vp.cfg.json', 'w'), indent=1)
for k, v in gen.items(): print(k, round(sum(s['durationInFrames'] for s in v) / FPS, 1), 's')
