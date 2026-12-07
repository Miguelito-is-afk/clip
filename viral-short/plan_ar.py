# Aspire reference format (user's example clip): 1080x1440, story in episode order (hook line now plays LAST, as the payoff),
# question hook on top, tight face crops on 4K SE-graded excerpts (public/sp_<clip>_4k.mp4, 2560x1440), outro card.
# Reuses the cuts/captions of plan_sp.py (src/edits.gen.json) -> src/ar.gen.json + src/ar.cfg.json. Run plan_sp.py first.
import json, copy
gen0, cfg0 = json.load(open('src/edits.gen.json')), json.load(open('src/vp.cfg.json'))
Z = 1.25   # old box zoom -> 3:4 full frame face zoom (visible source width 810/zoom px)
B, G, M, R, O, Y = '#2E9BFF', '#3BE83B', '#E81CE8', '#FF2A2A', '#FFB020', '#FFE14A'
AR = {  # hook (white line, yellow line), end card, emoji, music bed, extra colour map, tints
 'mom':    (("What happened when", "Speed's mom found out?"), '*MOM IS THE REASON*', 'e_heart.png'),
 'fame':   (("What does fame", "actually cost Speed?"), "*IT'S JUST ME*", 'e_sob.png'),
 'money':  (("What does Speed actually", "do with his money?"), '*NOT ABOUT MONEY*', 'e_think.png'),
 'subs':   (("How fast did Speed", "hit 1 million subs?"), '*ONE WEEK*', 'e_laugh.png'),
 'fifa':   (("What did Speed think", "when FIFA reached out?"), '*STREAMS FIRST*', 'e_laugh.png'),
 'rules':  (("Speed's rules to", "make it as a creator"), '*SUI*', 'e_laugh.png'),
 'school': (("What happened when Speed", "went back to school?"), '*JUST WANTED FRIENDS*', 'e_sob.png'),
 'boxes':  (("How does Speed pick", "his brand deals?"), '*THREE BOXES*', 'e_think.png'),
 'emma':   (("How do you keep", "the hype going?"), '*PRODUCT + CUSTOMER*', 'e_heart.png'),
}
GRAD = {'reason': f'{M}>{R}', 'million': f'{G}>{Y}', 'sui': f'{G}>{B}', 'cake': f'{M}>{O}', 'friends': f'{G}>{Y}', 'boxes': f'{G}>{Y}'}
# wide two-shots can't fit 3:4: punch in on whoever talks (wide frame: Emma face ~(470,410), Speed ~(1420,400))
SPK, EMW = [1420, 1.75, 430], [480, 1.75, 440]
WIDE = {('fame', 'main_c', 111): SPK, ('subs', 'main', 318): SPK, ('subs', 'hook', 0): EMW, ('emma', 'main_b', 262): EMW}
gen, cfg = {}, {}
for c, (hook, end, emoji) in AR.items():
    k = 'sp' + c
    sc = copy.deepcopy(gen0[k])
    sc = sc[1:] + sc[:1]   # chronological: story, then the payoff line
    for s in sc:
        s['crops'] = [[t] + WIDE.get((c, s['id'], t), [x, round(z * Z, 3), y - 20]) for t, x, z, y in s['crops']]
    c0 = cfg0[k + 'dz']
    hl = {**c0['capHl'], **{w: g for w, g in GRAD.items() if w in c0['capHl']}}
    gen[c] = sc
    cfg[c] = {'src': f'sp_{c}_4k.mp4', 'hook': list(hook), 'capHl': hl,
              'tints': c0['tints'], 'punch': c0['punch'][:6], 'music': c0['music'], 'musicVol': 0.5,
              'end': {'text': end, 'emoji': emoji, 'tail': 75}}
json.dump(gen, open('src/ar.gen.json', 'w')); json.dump(cfg, open('src/ar.cfg.json', 'w'), indent=1)
for k, v in gen.items(): print(k, round((sum(x['durationInFrames'] for x in v) + 75) / 30, 1), 's')
