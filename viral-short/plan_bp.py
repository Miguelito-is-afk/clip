# Backyard Breaks "Historical Big Pulls" tab (tracker priority #1). Default (VverPaldo) look on the vertical box (sb2 layout):
# payoff hook + hard cut, story in order, ends right before the hook so it loops. Price ONLY from the tracker's Card Value column.
# Sources: footage/bp/<n>.mp4 (gdown from the tracker links), words from footage/bp/<n>.v.json (faster-whisper beam 5, no VAD).
# Each clip's scenes are pre-cut (crop + Default grade) into public/bp_<id>.mp4; Guess plays them back to back.
# usage: python3 plan_bp.py [--only=id,id] [--no-excerpts]
import json, subprocess, sys
ONLY = [x for a in sys.argv if a.startswith('--only=') for x in a[7:].split(',')]
BOXT, BOXB = 250, 1900
AR = 1080 / (BOXB - BOXT)                     # box aspect w/h = 0.6545
GRADE = ("format=gbrp,split[ga][gb];[gb]gblur=sigma=14[gg];[ga][gg]blend=all_mode=softlight:all_opacity=0.245,unsharp=5:5:1.2,"
         "eq=contrast=1.11:saturation=1.26,curves=all='0/0 0.25/0.23 0.75/0.77 1/1',colortemperature=temperature=8000")

def box(cx, cy, h, sw, sh):
    """crop (w, h, x, y) with the box aspect, centred on (cx, cy), clamped to the source"""
    h = min(h, sh, round(sw / AR)); w = round(h * AR)
    return w, h, int(min(sw - w, max(0, cx - w / 2))), int(min(sh - h, max(0, cy - h / 2)))

# scenes: (id, a, b, (cx, cy, h))   fix: {(t, word): new}  ('' drops the word from the captions)
CL = {
 'bpclark': dict(n='clark', sw=720, sh=1280,
   scenes=[('hook', 19.70, 25.90, (455, 300, 600)), ('main', 0.00, 4.00, (360, 640, 1100)), ('main_b', 5.00, 12.10, (360, 550, 1100)),
           ('main_c', 16.90, 19.70, (400, 300, 600))],
   fix={(10.36, 'if'): '', (10.52, "it's"): '', (10.70, 'hurt.'): ''},
   top="$234,000 Caitlin Clark 1/1 pulled LIVE", hl={'$234,000': '#3BE83B'},
   ask=[('main_b', 'trash'), 'Would YOU sell it for $234K? 🤔'],
   punch=[('hook', 'No'), ('main', 'one'), ('main', 'gold'), ('main', 'rookie'), ('main_b', 'God'), ('main_b', 'possible'), ('main_b', 'trash'), ('main_b', 'way')],
   blow=[('main', 'gold')], green=[('main', 'gold')], money=[('hook', 'No'), ('main', 'gold')]),
 'bplbj': dict(n='lbjlogo', sw=1080, sh=1920,
   scenes=[('hook', 24.80, 29.90, (540, 825, 1650)), ('main', 9.00, 11.95, (540, 825, 1650)), ('main_b', 12.05, 17.95, (540, 825, 1650)),
           ('main_c', 20.40, 24.80, (540, 825, 1650))],
   fix={(14.48, '101?'): '1/1?', (17.58, '101.'): '1/1.', (28.40, 'You'): '', (28.50, 'sure?'): ''},
   top="$350,000+ LeBron Logoman pulled LIVE", hl={'$350,000+': '#3BE83B'},
   ask=[('main_b', 'Oh'), 'Would YOU sell it? 🤔'],
   punch=[('hook', 'LeBron'), ('main', 'headband'), ('main', 'hand'), ('main_b', 'red'), ('main_b', 'understand'), ('main_b', '1/1?'), ('main_b', '1/1.'), ('main_c', 'Mom')],
   blow=[('main_b', '1/1.')], green=[('main_b', '1/1.')], money=[('hook', 'LeBron'), ('main_b', '1/1.')]),
 'bpsw': dict(n='starwars', sw=1080, sh=1920,
   scenes=[('hook', 83.85, 88.30, (540, 1280, 1150)), ('main', 56.20, 62.20, (540, 825, 1650)), ('main_b', 67.95, 72.95, (540, 600, 1250)),
           ('main_c', 73.45, 83.85, (540, 825, 1650))],
   fix={(84.42, 'OB'): 'Obi-Wan,', (84.92, 'bad'): 'Padme,', (85.30, 'mate'): '', (75.78, 'Bosch'): 'Bosh,', (78.16, 'Bosch'): 'Bosh,',
        (75.58, 'Wade'): 'Wade,', (78.08, 'Wade'): 'Wade,', (60.34, 'Obi,'): 'Obi-Wan,', (81.60, 'Yo,'): '', (82.14, 'that'): '', (76.34, 'Lebron!'): 'LeBron!', (78.72, 'Lebron!'): 'LeBron!'},
   top="$12,000+ Star Wars 1/1 triple auto pulled LIVE", hl={'$12,000+': '#3BE83B'},
   ask=[('main_c', 'Literally'), 'Would YOU sell it? 🤔'],
   punch=[('hook', 'One'), ('hook', 'triple'), ('main', 'Anakin'), ('main', 'Padme'), ('main_b', 'way'), ('main_b', 'fat'), ('main_c', 'LeBron'),
          ('main_c', 'major'), ('main_c', 'crazy')],
   blow=[('hook', 'triple')], green=[('hook', 'One')], money=[('hook', 'One'), ('main_c', 'major')]),
 'bpdart': dict(n='dartpapa', sw=1080, sh=1920,
   scenes=[('hook', 121.50, 124.55, (540, 900, 1650)), ('main', 9.00, 14.35, (540, 825, 1650)), ('main_b', 55.50, 61.50, (600, 1180, 1000)),
           ('main_c', 86.30, 94.60, (540, 825, 1650)), ('main_d', 118.15, 121.50, (540, 825, 1650))],
   fix={}, rep={'Jackson': 'Jaxson', 'dark': 'Dart', '101': '1/1.', 'Koopa?': ''},
   top="$200,000+ Jaxson Dart Papa 1/1 pulled LIVE", hl={'$200,000+': '#3BE83B'},
   ask=[('main_c', 'leaving'), 'Did he call it or what? 🤯'],
   punch=[('hook', 'Pink'), ('hook', 'auto'), ('main', 'Jaxson'), ('main', 'Papa'), ('main_c', 'walked'), ('main_c', 'leaving'), ('main_c', 'Papa'), ('main_d', 'Superfractor')],
   blow=[('hook', 'Papa')], green=[('main', 'Papa')], money=[('hook', 'auto'), ('main_d', 'Superfractor')]),
 'bpflagg': dict(n='flagg', sw=1080, sh=1920,
   scenes=[('hook', 64.90, 73.00, (700, 360, 720)), ('main', 29.50, 36.10, (540, 420, 900)), ('main_b', 49.50, 57.00, (540, 825, 1650)),
           ('main_c', 58.90, 64.90, (540, 825, 1650))],
   fix={}, rep={'360.': '360!', 'life': 'life-changing', '-changing': ''},
   top="$100,000+ Cooper Flagg Papa 1/1 pulled LIVE", hl={'$100,000+': '#3BE83B'},
   ask=[('main_b', 'goodness'), 'Would YOU sell it? 🤔'],
   punch=[('hook', '360'), ('hook', 'X'), ('main', 'Papa'), ('main', 'One'), ('main', 'life'), ('main_b', 'We'), ('main_b', 'goodness'), ('main_c', 'Why')],
   blow=[('hook', '360')], green=[('main', 'Papa')], money=[('hook', '360'), ('main', 'life')]),
 'bplbj3': dict(n='lbj3logo', sw=1920, sh=1080,
   scenes=[('hook', 481.40, 487.40, ('S', 0, 285, 1360, 420)), ('main', 428.50, 436.30, ('S', 0, 285, 1520, 360)), ('main_b', 446.00, 454.00, ('S', 0, 285, 1520, 360)),
           ('main_c', 465.20, 474.30, ('S', 0, 285, 1520, 360))],
   fix={}, rep={'lame': 'Logo!', '-o!': '', 'king': 'King', 'logo': 'Logoman!', 'man!': ''},
   top="$2.4 MILLION LeBron triple Logoman pulled LIVE", hl={'$2.4': '#3BE83B', 'MILLION': '#3BE83B'},
   ask=[('main_c', 'told'), 'What would YOU do with it? 🤯'],
   punch=[('hook', 'King'), ('hook', 'pulls'), ('hook', 'Logo'), ('main', 'cameras'), ('main', 'heart'), ('main', 'clip'), ('main_c', 'Logo'), ('main_c', 'told')],
   blow=[('hook', 'Logo')], green=[('main_c', 'Logo')], money=[('hook', 'pulls'), ('main_c', 'Logo')]),
 'bpwarriors': dict(n='warriors', sw=1920, sh=1080,
   scenes=[('hook', 490.00, 497.00, ('S', 200, 245)), ('main', 441.00, 448.00, ('S', 200, 245)), ('main_b', 451.40, 459.30, ('S', 200, 245)),
           ('main_c', 466.00, 472.00, ('S', 200, 245))],
   fix={}, rep={},
   top="$350,000 Warriors triple Logoman pulled LIVE", hl={'$350,000': '#3BE83B'},
   ask=[('main_b', 'way'), 'Curry, Klay AND Draymond 😳 sell or keep?'],
   punch=[('hook', 'No'), ('hook', 'Stop'), ('main', 'Stop'), ('main', 'tearing'), ('main_b', 'Stop'), ('main_b', 'way'), ('main_b', 'god')],
   blow=[('hook', 'No')], green=[('main_b', 'way')], money=[('hook', 'No'), ('main_b', 'way')]),
 'bptlshield': dict(n='tlshield', sw=720, sh=1280,
   scenes=[('hook', 48.50, 54.25, (360, 550, 1100)), ('main', 17.30, 22.10, (360, 550, 1100)), ('main_b', 27.30, 33.20, (360, 550, 1100)),
           ('main_c', 40.40, 48.50, (360, 550, 1100))],
   fix={(42.83, 'no'): '', (43.21, 'D'): '', (43.81, ".W's,"): '', (40.47, 'No,'): ''}, rep={},
   top="$40,000+ Trevor Lawrence NFL Shield pulled LIVE", hl={'$40,000+': '#3BE83B'},
   ask=[('main_b', 'God'), 'Jaguars fans, would YOU sell it? 🐆'],
   punch=[('hook', 'did'), ('hook', 'god'), ('main', 'No'), ('main_b', 'Whoa'), ('main_b', 'God'), ('main_c', 'go'), ('main_c', 'sign')],
   blow=[('hook', 'did')], green=[('main_b', 'Whoa')], money=[('hook', 'did'), ('main_b', 'Whoa')]),
 'bpcaleb': dict(n='caleb', sw=1080, sh=1920,
   scenes=[('hook', 13.60, 19.10, (540, 825, 1650)), ('main', 26.50, 35.00, (540, 825, 1650)), ('main_b', 36.30, 47.30, (540, 825, 1650))],
   fix={(44.36, 'of'): ''}, rep={'pop': 'Papa', 'eric': 'Eric'},
   top="$20,000+ Caleb Williams Papa 1/1 pulled LIVE", hl={'$20,000+': '#3BE83B'},
   ask=[('main', 'understand'), 'Bears fans, would YOU sell it? 🐻'],
   punch=[('hook', 'way'), ('hook', 'both'), ('main', 'Eric'), ('main', 'gosh'), ('main', 'understand'), ('main_b', 'Papa'), ('main_b', 'crazy')],
   blow=[('hook', 'both')], green=[('main_b', 'Papa')], money=[('hook', 'way'), ('main_b', 'Papa')]),
 'bpmahomes': dict(n='mahomes', sw=1080, sh=1920,
   scenes=[('hook', 23.20, 29.95, (540, 825, 1650)), ('main', 0.00, 4.15, (540, 825, 1650)), ('main_b', 7.40, 9.65, (540, 825, 1650)),
           ('main_c', 12.00, 23.20, (540, 825, 1650))],
   fix={}, rep={},
   top="$40,000+ Patrick Mahomes Kaboom pulled LIVE", hl={'$40,000+': '#3BE83B'},
   ask=[('main_b', 'coming'), 'Chiefs fans, would YOU sell it? 🏈'],
   punch=[('hook', 'dead'), ('hook', 'insane'), ('hook', 'WILD'), ('main', 'four'), ('main_b', 'coming')],
   blow=[('hook', 'WILD')], green=[('hook', 'insane')], money=[('hook', 'case'), ('hook', 'WILD')]),
 # ---- batch 4 (2026-12-18, analytics: Trevor Shield 37% stayed, 62.6% swiped): frame 0 = card close-up + huge tracker price stamp,
 # curiosity top line, 17-20 s, dead setup cut. stamp = {text, sub}
 'bpshields': dict(n='twoshields', sw=1080, sh=1920,
   scenes=[('hook', 47.50, 48.40, (470, 1210, 900)), ('hook_b', 48.40, 56.00, (540, 825, 1650)), ('main', 13.90, 17.90, (400, 1190, 1000)),
           ('main_b', 44.50, 47.50, (540, 825, 1650))],
   fix={(44.84, 'Antonio'): '', (45.74, 'slab'): '', (46.34, 'yum'): '', (43.72, 'slob'): '', (44.06, 'it'): ''}, rep={},
   top="2 NFL Shields in ONE pack… $5K-$12K+ EACH 😳", hl={'$5K-$12K+': '#3BE83B', 'ONE': '#FFE14A'},
   stamp={'text': '$5K-$12K+', 'sub': 'EACH… SAME PACK'},
   ask=[('main',), 'Bills or 49ers… which one you keeping? 🏈'],
   punch=[('main',), ('main_b',)],
   blow=[('main',)], green=[('main',)], money=[('hook_b',), ('main',)]),
 'bphunter': dict(n='hunter', sw=1080, sh=1920,
   scenes=[('hook', 21.30, 28.90, (480, 1190, 1000)), ('main', 3.70, 6.20, (540, 825, 1650)), ('main_b', 9.80, 15.00, (540, 825, 1650)),
           ('main_c', 16.80, 21.30, (540, 825, 1650))],
   fix={(25.80, 'On'): '', (26.24, 'guard.'): '', (3.68, '-Aid.'): '', (5.00, 'Band'): 'Band-Aid', (5.18, '-Aid'): ''}, rep={},
   top="He almost skipped it… $10,000+ Travis Hunter 1/1", hl={'$10,000+': '#3BE83B', '1/1': '#FFE14A'},
   stamp={'text': '$10,000+', 'sub': '1 OF 1 KABOOM'},
   ask=[('main_b', 'actually'), 'Jaguars fans, keep or sell? 🐆'],
   punch=[('hook', 'Travis'), ('hook', 'One'), ('hook', 'Kaboom'), ('main', 'ripping'), ('main_b', 'actually'), ('main_b', 'scream')],
   blow=[('hook', 'Kaboom')], green=[('hook', 'One')], money=[('hook', 'Travis'), ('hook', 'Kaboom')]),
 'bpmurray': dict(n='murray', sw=1080, sh=1920,
   scenes=[('hook', 17.40, 18.60, (340, 1240, 1000)), ('hook_b', 18.60, 23.20, (540, 960, 1650)), ('main', 6.80, 13.90, (540, 960, 1650)), ('main_b', 26.00, 31.50, (540, 960, 1650))],
   fix={(17.10, 'I'): "I'M", (19.58, 'I'): "I'M", (20.62, 'What'): '', (20.62, 'a'): '', (20.86, 'call!'): ''},
   rep={"'M": '', 'BOGSEED!': 'BUGZY!', 'PRODUCE!': 'PRODUCT!', '-Papa': 'Papa'},
   top="He CALLED it… $4,000+ Jamal Murray 1/1 FOR FREE", hl={'CALLED': '#FFE14A', '$4,000+': '#3BE83B'},
   stamp={'text': '$4,000+', 'sub': 'FOR FREE'},
   ask=[('main', 'call'), 'Nuggets fans, keep or sell? ⛏️'],
   punch=[('hook', 'BUGZY'), ('hook_b', 'KNOW'), ('hook_b', 'FREE'), ('main', 'colors'), ('main', 'Murray'), ('main', 'Papa'), ('main_b', 'never'), ('main_b', 'one')],
   blow=[('hook_b', 'FREE')], green=[('main', 'Papa')], money=[('hook_b', 'FREE'), ('main_b', 'one')]),
 'bpiverson': dict(n='iverson', sw=1080, sh=1920,
   scenes=[('hook', 45.60, 48.80, (555, 1080, 1000)), ('hook_b', 48.80, 53.30, (540, 825, 1650)), ('main', 6.30, 8.20, (540, 825, 1650)),
           ('main_b', 26.60, 28.70, (540, 825, 1650)), ('main_c', 36.60, 41.00, (540, 825, 1650)), ('main_d', 41.90, 45.60, (540, 825, 1650))],
   fix={(38.58, 'slapped'): '', (39.02, 'up'): '', (42.84, 'super'): 'Superfractor.', (43.00, 'factor.'): ''}, rep={},
   top="FREE box… $8,000+ Allen Iverson 1/1 Superfractor", hl={'FREE': '#FFE14A', '$8,000+': '#3BE83B'},
   stamp={'text': '$8,000+', 'sub': 'FOR FREE'},
   ask=[('main_c', 'giving'), 'Would YOU sell it or keep it? 🤔'],
   punch=[('hook', 'disgusting'), ('hook_b', 'disgusting'), ('hook_b', 'God'), ('main', 'Darren'), ('main_b', 'zero'), ('main_c', 'giving'), ('main_d', 'Super')],
   blow=[('main_d', 'Super')], green=[('main_b', 'zero')], money=[('hook', 'disgusting'), ('main_d', 'Super')]),
 'bpjordan': dict(n='jordan', sw=1080, sh=1920,
   scenes=[('hook', 57.60, 60.00, (540, 950, 1000)), ('hook_b', 60.00, 64.00, (540, 825, 1650)), ('main', 7.60, 10.80, (540, 825, 1650)),
           ('main_b', 15.30, 18.90, (540, 825, 1650)), ('main_c', 46.00, 48.10, (540, 825, 1650)), ('main_d', 52.30, 57.00, (540, 825, 1650))],
   fix={(55.32, 'Uh'): 'Uh-oh,', (55.48, '-oh,'): ''}, rep={},
   top="Did he just pull a $3K-$5K Michael Jordan ROOKIE?!", hl={'$3K-$5K': '#3BE83B', 'ROOKIE?!': '#FFE14A'},
   stamp={'text': '$3K-$5K', 'sub': 'MJ ROOKIE CARD'},
   ask=[('main_b', 'sweat'), 'Bulls fans, keep or sell? 🐂'],
   punch=[('hook', 'Let'), ('hook_b', 'Graham'), ('main', 'slow'), ('main_b', 'sweating'), ('main_b', 'lifetime'), ('main_c', "MJ's"), ('main_d', 'saw')],
   blow=[('main_d', 'saw')], green=[('main_c', "MJ's")], money=[('hook', 'Let'), ('main_d', 'saw')]),
 # ---- batch 5 (2026-12-21): same retention format (frame-0 card + price band, price in the top line, no ask pill)
 'bpmahomes1': dict(n='mahomesgreen', sw=1080, sh=1920,
   scenes=[('hook', 28.90, 36.00, (540, 1350, 1300)), ('main', 0.00, 3.00, (540, 1000, 1650)), ('main_b', 12.20, 14.70, (540, 1000, 1650)),
           ('main_c', 16.30, 23.60, (540, 1000, 1650))],
   fix={}, rep={'Perky!': ''},
   top="'Record this'… $60K-$100K Mahomes 1/1", hl={'$60K-$100K': '#3BE83B', '1/1': '#FFE14A'},
   stamp={'text': '$60K-$100K', 'sub': '1 OF 1 KABOOM AUTO'},
   ask=[('main',), ''],
   punch=[('hook', 'We'), ('hook', 'it'), ('main', 'record'), ('main_b', 'record'), ('main_c', 'record'), ('main_c',)],
   blow=[('hook', 'did')], green=[('main_c', 'record')], money=[('hook',), ('hook', 'did')]),
 'bpcade': dict(n='cade', sw=808, sh=1432,
   scenes=[('hook', 109.00, 111.00, (560, 750, 800)), ('hook_b', 115.00, 122.30, (404, 716, 1234)), ('main', 203.90, 214.80, (404, 716, 1234))],
   fix={}, rep={'Chad!': 'chat!', 'Chad.': 'chat.', 'Kate': 'Cade', 'Lebron': 'LeBron', 'Warrior': 'Warriors'},
   top="Only ONE exists… $27,000 Cade Cunningham Logoman", hl={'$27,000': '#3BE83B', 'ONE': '#FFE14A'},
   stamp={'text': '$27,000', 'sub': 'LOGOMAN 1 OF 1'},
   ask=[('main',), ''],
   punch=[('hook', 'Mac'), ('hook_b', 'respect'), ('hook_b', 'name'), ('hook_b', 'did'), ('main', 'Triple'), ('main', 'Cunningham'), ('main', 'one'), ('main', 'done')],
   blow=[('hook_b', 'did')], green=[('main', 'Cunningham')], money=[('hook',), ('main', 'Cunningham')]),
 'bprickea': dict(n='rickea', sw=1080, sh=1920,
   scenes=[('hook', 26.80, 28.00, (450, 720, 1250)), ('hook_b', 3.60, 9.00, (540, 960, 1650)), ('main', 0.00, 2.30, (540, 960, 1650)),
           ('main_b', 11.00, 16.00, (540, 960, 1650)), ('main_c', 19.30, 21.85, (540, 960, 1650))],
   fix={(27.10, 'will'): '', (27.30, 'offer.'): '', (25.38, 'offer'): '', (24.68, 'will'): ''}, rep={'Rakei': 'Rickea', 'kaboom': 'Kaboom'},
   top="Only ONE exists… $10K-$50K+ Rickea Jackson", hl={'$10K-$50K+': '#3BE83B', 'ONE': '#FFE14A'},
   stamp={'text': '$10K-$50K+', 'sub': '1 OF 1 KABOOM'},
   ask=[('main',), ''],
   punch=[('hook_b', 'green'), ('hook_b', 'free'), ('main', 'saw'), ('main_b', 'only'), ('main_b', 'planet'), ('main_c', 'Rickea'), ('main_c', 'free')],
   blow=[('hook_b', 'free')], green=[('main_b', 'only')], money=[('hook',), ('main_b', 'planet')]),
}

gen = json.load(open('src/edits.gen.json')); CFG = json.load(open('src/sb.cfg.json'))
for eid, d in CL.items():
    W = sorted((w for s in json.load(open(f"../footage/bp/{d['n']}.v.json")) for w in s['w']), key=lambda w: w[0])
    scenes, t = [], 0.0
    for sid, a, b, c in d['scenes']:
        n = round((b - a) * 30); words = []
        for ws, we, tx in W:
            tx = d['fix'].get((round(ws, 2), tx.strip()), d.get('rep', {}).get(tx.strip(), tx.strip()))
            if a - 0.05 <= ws < b - 0.05 and tx:
                f0 = max(0, round((ws - a) * 30)); words.append({'word': tx.strip(','), 'startFrame': f0, 'endFrame': min(n, max(f0 + 6, round((we - a) * 30) + 4))})
        for k in range(len(words) - 1): words[k]['endFrame'] = min(words[k]['endFrame'], words[k + 1]['startFrame'])
        scenes.append({'id': sid, 'videoStartSec': round(t, 3), 'durationInFrames': n, 'cropX': 960, 'crops': [[0, 960]], 'words': words}); t += n / 30
    gen[eid] = scenes
    print(eid, round(t, 1), 's |', ' / '.join(s['id'] + ': ' + ' '.join(w['word'] for w in s['words']) for s in scenes))
    if '--no-excerpts' not in sys.argv and (not ONLY or eid in ONLY):
        cmd = ['ffmpeg', '-v', 'error', '-y']; fc = []; bw = round(1080 * AR)
        for i, (sid, a, b, c) in enumerate(d['scenes']):
            dd = round((b - a) * 30) / 30
            cmd += ['-ss', f'{a:.3f}', '-t', f'{dd:.4f}', '-i', f"../footage/bp/{d['n']}.mp4"]
            if c[0] == 'S':   # stack: host cam (top, src 1340x780 at y=c[1]) over the phone/card pane (src 1340+580x548 at y=c[2])
                th = round(bw * 780 / 1340); fc.append(f'[{i}:v]fps=30,setpts=PTS-STARTPTS,split[sa{i}][sb{i}];[sa{i}]crop=1340:780:0:{c[1]},scale={bw}:{th}:flags=lanczos[st{i}];'
                                                     f'[sb{i}]crop={c[4] if len(c) > 4 else 580}:{round((c[4] if len(c) > 4 else 580) * 548 / 580)}:{c[3] if len(c) > 3 else 1340}:{c[2]},scale={bw}:{1080 - th}:flags=lanczos[sc{i}];[st{i}][sc{i}]vstack[sv{i}]')
                pre = f'[sv{i}]'
            else:
                cx, cy, h = c; w, h, x, y = box(cx, cy, h, d['sw'], d['sh'])
                pre = f'[{i}:v]fps=30,setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale={bw}:1080:flags=lanczos,'
            fc.append((pre if c[0] != 'S' else pre + 'null,')
                      + GRADE.replace('[ga]', f'[ga{i}]').replace('[gb]', f'[gb{i}]').replace('[gg]', f'[gg{i}]')
                      + f',format=yuv420p,pad=1920:1080:{(1920 - bw) // 2}:0:color=black,setsar=1,trim=duration={dd:.4f}[v{i}]')
            fc.append(f'[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dd:.4f}[a{i}]')
        k = len(d['scenes']); fc.append(''.join(f'[v{i}][a{i}]' for i in range(k)) + f'concat=n={k}:v=1:a=1[cv][ca]')
        subprocess.run(cmd + ['-filter_complex', ';'.join(fc), '-map', '[cv]', '-map', '[ca]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-g', '15',
                              '-c:a', 'aac', '-b:a', '192k', '-map_metadata', '-1', f'public/bp_{eid}.mp4'], check=True)
    sc = {s['id']: [w['word'].lower() for w in s['words']] for s in scenes}
    def ref(r):
        r = list(r); assert r[0] in sc, (eid, r)
        assert len(r) == 1 or any(w.startswith(r[1].lower()) for w in sc[r[0]]), (eid, r, sc[r[0]])
        return r
    ex = [dict(at=[s['id']], kind='sfx', file='r_swoosh.mp3', v=0.45, off=0) for s in scenes[2:]]
    for r in d['money']: ex += [dict(at=ref(r), kind='ov', file='r_gflash.mp4', dur=34, op=0.6, off=0), dict(at=ref(r), kind='sfx', file='r_money.mp3', v=0.5, off=0),
                                dict(at=ref(r), kind='sfx', file='r_ding.mp3', v=0.45, off=0)]
    ex.append(dict(at=[scenes[-1]['id']], kind='sfx', file='r_riser.mp3', v=0.4, off=max(0, scenes[-1]['durationInFrames'] - 50)))
    CFG[eid] = dict(top=d['top'], hl=d['hl'], src=f'bp_{eid}.mp4', cta='', ask=[] if 'stamp' in d else [{'at': ref(d['ask'][0]), 'text': d['ask'][1]}], track='none', calls=[], trackData={},
                    music=['goodbye', 80], musicVol=0.40, tints=[[ref(r), 'G'] for r in d['green']], rizz=[], punch=[ref(r) for r in d['punch']],
                    blowouts=[ref(r) for r in d['blow']], blackFlash=[], streaks=[[scenes[2]['id']]], intro='stamp' not in d, hardcut=True, cutSfx='flash.mp3',
                    sat=1.0, noFocus=True, loop=True, progress=False, srcVol=1, origAudio=False, extras=ex, vo=None, boxTop=BOXT, boxBottom=BOXB, capY=860, **({'stamp': d['stamp']} if 'stamp' in d else {}))
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(CFG, open('src/sb.cfg.json', 'w'), indent=1); print('cfg ok')
