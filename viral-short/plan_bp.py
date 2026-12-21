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
 'bpwemby': dict(n='wemby', sw=1080, sh=1920,
   scenes=[('hook', 12.82, 15.55, (540, 900, 1650)), ('hook_b', 15.55, 20.15, (540, 960, 1650)), ('main', 0.00, 4.95, (540, 900, 1650)),
           ('main_b', 4.95, 12.80, (540, 960, 1080))],
   fix={(0.0, 'Dr.'): '', (0.38, "Wembley's"): '', (0.7, 'on'): '', (0.8, 'planet'): '', (1.18, 'Earth'): '', (1.48, 'is'): '', (2.08, 'here.'): ''},
   rep={'Wembley.': 'Wemby.'},
   top="$170,000+ Victor Wembanyama 1/1 pulled LIVE", hl={'$170,000+': '#3BE83B'},
   ask=[('main_b', 'banana'), 'Spurs fans, would YOU sell it? 🏀'],
   punch=[('hook', 'sexiest'), ('hook', 'championship'), ('hook_b', 'One'), ('main', 'Oh'), ('main_b', 'What'), ('main_b', 'banana')],
   blow=[('hook', 'championship')], green=[('hook_b', 'One')], money=[('hook', 'championship'), ('main', 'Oh')]),
 'bpkon': dict(n='kon', sw=1080, sh=1920,
   scenes=[('hook', 55.90, 62.60, (540, 825, 1650)), ('main', 16.05, 21.35, (540, 825, 1650)), ('main_b', 21.35, 28.45, (540, 825, 1650)),
           ('main_c', 46.40, 52.45, (540, 825, 1650))],
   fix={(23.0, "How's"): '', (23.38, 'your'): '', (23.5, 'day?'): ''},
   rep={'conned!': 'cooked!', 'Otto!': 'auto!', 'Owl,': '', 'Baker': 'banker'},
   top="$100,000 Kon Knueppel Papa 1/1 pulled LIVE", hl={'$100,000': '#3BE83B'},
   ask=[('main_b', 'cooked'), 'Hornets fans, hold it or take the $100K? 🐝'],
   punch=[('hook', '100K'), ('hook', 'racks'), ('main', 'again'), ('main', 'Can'), ('main_b', 'Papa'), ('main_b', 'cooked'), ('main_c', 'six'), ('main_c', 'banker')],
   blow=[('hook', '100K')], green=[('main_b', 'Papa')], money=[('hook', '100K'), ('main_b', 'Papa')]),
 'bpohtani': dict(n='oht80', sw=1080, sh=1920,
   scenes=[('hook', 22.30, 27.95, ('V', 0, 525, 750)), ('main', 6.00, 10.10, ('V', 0, 525, 750)), ('main_b', 11.20, 22.30, ('V', 0, 525, 750))],
   fix={(14.2, 'Come'): '', (14.8, 'on,'): '', (15.28, 'dad!'): '', (17.76, 'for'): '', (20.32, 'In'): '', (20.54, 'the'): '', (20.78, 'dunk'): '', (21.06, 'game!'): ''},
   rep={'Joey': 'Shohei', 'Superado!': 'Super auto!', '101.': '1/1.', 'best': 'Best'},
   top="$80,000 Shohei Ohtani Superfractor 1/1 pulled LIVE", hl={'$80,000': '#3BE83B'},
   ask=[('main_b', 'kidding'), 'Dodgers fans, would YOU sell it? ⚾'],
   punch=[('hook', 'Shohei'), ('hook', 'Super'), ('main', 'Superfractor'), ('main', '1/1'), ('main_b', 'Oh'), ('main_b', 'kidding'), ('main_b', 'god')],
   blow=[('hook', 'Shohei')], green=[('main_b', 'Are')], money=[('hook', 'Shohei'), ('main_b', 'Are')]),
 'bpmahgreen': dict(n='mahgreen', sw=1080, sh=1920,
   scenes=[('hook', 23.70, 32.00, ('V', 0, 450, 700)), ('main', 0.00, 3.30, ('V', 0, 450, 700)), ('main_b', 12.20, 18.30, ('V', 0, 450, 700)),
           ('main_c', 18.30, 23.70, ('V', 0, 450, 700))],
   fix={}, rep={'Perky!': ''},
   top="$60,000+ Patrick Mahomes Kaboom 1/1 pulled LIVE", hl={'$60,000+': '#3BE83B'},
   ask=[('main_b', 'record'), 'Chiefs fans, would YOU sell it? 🏈'],
   punch=[('hook', 'What'), ('hook', 'gosh'), ('main', 'record'), ('main', 'gentlemen'), ('main_b', 'Yo'), ('main_b', 'record')],
   blow=[('hook', 'What')], green=[('hook', 'gosh')], money=[('hook', 'What'), ('hook', 'gosh')]),
 'bpdartsuper': dict(n='dartsuper', sw=720, sh=1280,
   scenes=[('hook', 29.13, 33.23, ('V', 0, 280, 360)), ('main', 13.85, 21.03, ('V', 0, 280, 360)), ('main_b', 21.03, 22.70, ('V', 0, 280, 360)),
           ('main_c', 33.23, 36.90, (360, 640, 1100))],
   fix={}, rep={},
   top="$100,000+ Jaxson Dart Superfractor 1/1 pulled LIVE", hl={'$100,000+': '#3BE83B'},
   ask=[('main_c', 'two'), 'He hit it TWICE in one hour 🤯 Giants fans, sell or keep?'],
   punch=[('hook', 'What'), ('hook', 'can'), ('main', 'Shut'), ('main', 'way'), ('main_c', 'two')],
   blow=[('hook', 'What')], green=[('main', 'way')], money=[('hook', 'What'), ('main', 'way')]),
 'bplbjtag': dict(n='lbjtag', sw=720, sh=1280,
   scenes=[('hook', 24.70, 34.00, ('V', 0, 280, 430)), ('main', 1.50, 6.10, ('V', 0, 280, 430)), ('main_b', 9.20, 13.70, ('V', 0, 280, 430)),
           ('main_c', 13.70, 24.70, ('V', 0, 280, 430))],
   fix={(13.82, 'To'): '', (13.92, 'two!'): ''}, rep={'duke!': 'nuke!', 'Lebron': 'LeBron', 'huge': ''},
   top="$25,000+ LeBron Logoman Laundry Tag pulled LIVE", hl={'$25,000+': '#3BE83B'},
   ask=[('main_c', 'nuke'), 'Lakers & Cavs fans, would YOU sell it? 👑'],
   punch=[('hook', 'LeBron'), ('hook', 'Cavs'), ('main', 'please'), ('main', 'foil'), ('main_b', 'Every'), ('main_c', 'No'), ('main_c', 'nuke')],
   blow=[('hook', 'LeBron')], green=[('main_c', 'No')], money=[('hook', 'LeBron'), ('main_c', 'No')]),
 'bplamar': dict(n='lamar', sw=720, sh=1280,
   scenes=[('hook', 11.50, 21.30, (360, 640, 1100)), ('main', 0.00, 4.10, (360, 640, 1100)), ('main_b', 8.30, 11.50, (360, 640, 1100))],
   fix={}, rep={},
   top="$20,000+ Lamar Jackson rookie auto 1/1 pulled LIVE", hl={'$20,000+': '#3BE83B'},
   ask=[('main_b', 'Rated'), 'Ravens fans, would YOU sell it? 🐦‍⬛'],
   punch=[('hook', 'Lamar'), ('hook', 'One'), ('hook', 'Holy'), ('main', 'explain'), ('main', 'expecting'), ('main_b', 'Rated')],
   blow=[('hook', 'Lamar')], green=[('hook', 'One')], money=[('hook', 'Lamar'), ('hook', 'Holy')]),
 'bpcamward': dict(n='camward', sw=1080, sh=1920,
   scenes=[('hook', 65.90, 72.95, (540, 825, 1650)), ('main', 19.90, 29.20, (540, 825, 1650)), ('main_b', 41.40, 50.30, (540, 825, 1650))],
   fix={}, rep={'camboard': 'Cam Ward', 'Jackson': 'Jaxson', '101': '1/1', 'cam': 'Cam'},
   top="$20,000+ Cam Ward Papa 1/1 pulled LIVE", hl={'$20,000+': '#3BE83B'},
   ask=[('main_b', 'quarterback'), '2 Papa 1/1s in 3 cases 🤯 Titans fans, sell or keep?'],
   punch=[('hook', 'Dart'), ('hook', 'Cam'), ('main', 'way'), ('main', 'auto'), ('main', 'maddening'), ('main_b', 'quarterback'), ('main_b', 'God'), ('main_b', 'allegations')],
   blow=[('hook', 'Cam')], green=[('main_b', 'God')], money=[('hook', 'Cam'), ('main_b', 'God')]),
 'bpohtbest': dict(n='ohtbest', sw=1080, sh=1920,
   scenes=[('hook', 16.20, 25.40, ('V', 0, 530, 730)), ('main', 3.05, 11.20, ('V', 0, 530, 730)), ('main_b', 11.20, 16.20, ('V', 0, 530, 730))],
   fix={(5.54, 'one'): '1/1.', (5.62, '-on'): '', (5.7, '-one'): '', (8.84, 'a'): '', (9.14, 'one'): '1/1.', (9.88, '-of'): '', (10.0, '-one.'): '', (19.78, 'an'): 'in an',
        (22.52, 'The'): '', (23.0, 'best'): '', (23.22, 'new'): '', (23.46, 'show'): '', (23.68, "isn't"): '', (23.9, 'a'): '', (24.02, 'product'): ''},
   rep={'Show': 'Shohei'},
   top="$15,000 Shohei Ohtani 1/1 pulled LIVE", hl={'$15,000': '#3BE83B'},
   ask=[('main', 'Yo'), 'Back-to-back Ohtani 1/1s 🤯 Dodgers fans, sell or keep?'],
   punch=[('hook', 'possible'), ('hook', 'again'), ('hook', 'back'), ('main', 'wrong'), ('main', '1/1'), ('main', 'Shohei'), ('main', 'Yo')],
   blow=[('hook', 'again')], green=[('main', 'Shohei')], money=[('hook', 'possible'), ('main', 'Shohei')]),
 'bpiverson': dict(n='iverson', sw=1080, sh=1920,
   scenes=[('hook', 42.40, 47.60, (540, 825, 1650)), ('main', 5.50, 8.20, (540, 825, 1650)), ('main_b', 26.60, 42.40, (540, 825, 1650))],
   fix={(42.84, 'super'): 'Superfractor!', (43.0, 'factor.'): ''}, rep={},
   top="$8,000+ Allen Iverson Superfractor 1/1 pulled for FREE", hl={'$8,000+': '#3BE83B', 'FREE': '#3BE83B'},
   ask=[('main_b', 'giving'), 'Would YOU give this box away? 🎁'],
   punch=[('hook', 'Superfractor'), ('hook', 'disgusting'), ('main', 'Darren'), ('main_b', 'zero'), ('main_b', 'prism'), ('main_b', 'giving'), ('main_b', 'cost')],
   blow=[('hook', 'Superfractor')], green=[('main_b', 'zero')], money=[('hook', 'Superfractor'), ('main_b', 'zero')]),
 'bpcurry': dict(n='curry', sw=1080, sh=1920,
   scenes=[('hook', 42.75, 51.40, (540, 900, 1650)), ('main', 12.50, 20.95, (540, 900, 1650)), ('main_b', 27.20, 32.10, (540, 900, 1650))],
   fix={(27.28, "How's"): '', (27.84, 'your'): '', (27.98, 'curry'): '', (28.26, 'way'): '', (31.52, 'comb'): 'Edgecombe', (31.32, 'edge'): '', (48.02, 'edge'): '', (48.36, 'comb'): 'Edgecombe',
        (49.2, 'back'): 'back-to-back', (49.54, '-to'): '', (49.7, '-back'): '', (43.32, 'one'): '1/1', (43.82, 'of'): '', (44.04, 'one'): ''},
   rep={'101': '1/1', 'finishers': 'Finishers'},
   top="$10,000+ Steph Curry 1/1 pulled LIVE", hl={'$10,000+': '#3BE83B'},
   ask=[('main', 'disgusting'), 'Back-to-back 1/1s 😳 Warriors fans, sell or keep?'],
   punch=[('hook', 'Steph'), ('hook', 'VJ'), ('hook', 'same'), ('main', 'Black'), ('main', 'nasty'), ('main', 'back'), ('main_b', 'Steph'), ('main_b', 'Edgecombe')],
   blow=[('hook', 'Steph')], green=[('main_b', 'Steph')], money=[('hook', 'Steph'), ('main_b', 'Steph')]),
 'bpcade': dict(n='cade', sw=808, sh=1432,
   scenes=[('hook', 114.87, 125.90, (404, 716, 1234)), ('main', 88.70, 90.70, (404, 716, 1234)), ('main_b', 102.80, 114.87, (404, 716, 1234))],
   fix={(117.86, 'for'): 'on'}, rep={'Matt,': '', 'Mac!': '', 'Mac,': '', 'Chet!': 'chat!', 'Busting': 'Put some'},
   top="$27,000 Cade Cunningham rookie Logoman 1/1 pulled LIVE", hl={'$27,000': '#3BE83B'},
   ask=[('main_b', 'did'), 'Pistons fans, would YOU sell it? 🏀'],
   punch=[('hook', 'Come'), ('hook', 'respect'), ('hook', 'did'), ('main', 'god'), ('main_b', 'did'), ('main_b', 'Come')],
   blow=[('hook', 'respect')], green=[('main_b', 'did')], money=[('hook', 'Come'), ('main_b', 'did')]),
 'bpjokic': dict(n='jokic', sw=720, sh=1280,
   scenes=[('hook', 17.90, 24.60, (360, 640, 1100)), ('main', 0.00, 11.30, (360, 640, 1100)), ('main_b', 11.30, 17.90, (360, 640, 1100))],
   fix={(5.0, 'Holy'): '', (5.3, 'guys'): '', (5.72, 'Sunday'): '', (6.34, 'PYT'): '', (7.8, 'Spectacular'): '', (8.34, 'stand'): '', (9.06, 'off'): '',
        (9.68, 'in'): '', (10.22, 'the'): '', (10.38, 'free'): '', (10.7, 'break'): '', (11.04, 'finish.'): ''}, rep={},
   top="$15,000+ Nikola Jokic 1/1 pulled in a FREE break", hl={'$15,000+': '#3BE83B', 'FREE': '#3BE83B'},
   ask=[('main_b', 'whoa'), 'Nuggets fans, would YOU sell it? ⛏️'],
   punch=[('hook', 'No'), ('main', 'way'), ('main', 'back'), ('main', 'free'), ('main_b', 'Come'), ('main_b', 'whoa')],
   blow=[('hook', 'No')], green=[('hook', 'No')], money=[('hook', 'No'), ('main_b', 'whoa')]),
 'bpyama': dict(n='yama', sw=720, sh=1280,
   scenes=[('hook', 18.83, 28.30, (360, 600, 1100)), ('main', 12.40, 18.83, (360, 600, 1100)), ('main_b', 35.07, 39.53, (360, 600, 1100))],
   fix={(35.29, 'One'): '1/1', (35.49, 'on'): '', (35.61, 'one'): ''}, rep={'Yamato!': 'Yamamoto!', 'Yamato': 'Yamamoto', '101!': '1/1!', 'work.': 'worn.', 'collection': 'Collection'},
   top="$15,000+ Yoshinobu Yamamoto patch auto 1/1 pulled LIVE", hl={'$15,000+': '#3BE83B'},
   ask=[('main_b', 'Yamamoto'), 'World Series MVP 1/1 😳 Dodgers fans, sell or keep?'],
   punch=[('hook', 'case'), ('hook', 'What'), ('hook', 'ballistic'), ('main', 'god'), ('main', 'Yamamoto'), ('main', 'serious'), ('main', '1/1'), ('main_b', 'Patch')],
   blow=[('main', 'Yamamoto')], green=[('main', '1/1')], money=[('hook', 'ballistic'), ('main', 'Yamamoto')]),
 'bprickea': dict(n='rickea', sw=1080, sh=1920,
   scenes=[('hook', 19.60, 26.80, (540, 900, 1650)), ('main', 5.53, 19.60, (540, 900, 1650)), ('main_b', 26.80, 33.73, (540, 900, 1650))],
   fix={}, rep={'Rokane': 'Rickea', 'kaboom': 'Kaboom', 'kaboom!': 'Kaboom!', 'kaboom.': 'Kaboom.'},
   top="$10,000+ Rickea Jackson Kaboom 1/1 pulled for FREE", hl={'$10,000+': '#3BE83B', 'FREE': '#3BE83B'},
   ask=[('main_b', 'offer'), 'Would YOU take the $5K or keep it? 🤔'],
   punch=[('hook', 'Rickea'), ('hook', 'free'), ('hook', 'Crazy'), ('main', 'Kaboom'), ('main', 'only'), ('main', 'planet'), ('main_b', '5K')],
   blow=[('hook', 'Rickea')], green=[('main', 'planet')], money=[('hook', 'Rickea'), ('main_b', '5K')]),
}

gen = json.load(open('src/edits.gen.json')); CFG = json.load(open('src/sb.cfg.json'))
for eid, d in CL.items():
    if ONLY and eid not in ONLY: continue   # keep the stored gen/cfg of edits not rebuilt (their footage may be gone)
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
            elif c[0] == 'V':   # vertical stack from a 1080-wide source: host cam rows c[1]..c[2] over card cam from c[3], skipping the burned-in banner
                tsrc = c[2] - c[1]; th = round(bw * tsrc / d['sw']); bsrc = round((1080 - th) * d['sw'] / bw)
                fc.append(f'[{i}:v]fps=30,setpts=PTS-STARTPTS,split[sa{i}][sb{i}];[sa{i}]crop={d["sw"]}:{tsrc}:0:{c[1]},scale={bw}:{th}:flags=lanczos[st{i}];'
                          f'[sb{i}]crop={d["sw"]}:{bsrc}:0:{c[3]},scale={bw}:{1080 - th}:flags=lanczos[sc{i}];[st{i}][sc{i}]vstack[sv{i}]')
                pre = f'[sv{i}]'
            else:
                cx, cy, h = c; w, h, x, y = box(cx, cy, h, d['sw'], d['sh'])
                pre = f'[{i}:v]fps=30,setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale={bw}:1080:flags=lanczos,'
            fc.append((pre if c[0] not in ('S', 'V') else pre + 'null,')
                      + GRADE.replace('[ga]', f'[ga{i}]').replace('[gb]', f'[gb{i}]').replace('[gg]', f'[gg{i}]')
                      + f',format=yuv420p,pad=1920:1080:{(1920 - bw) // 2}:0:color=black,setsar=1,trim=duration={dd:.4f}[v{i}]')
            fc.append(f'[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dd:.4f}[a{i}]')
        k = len(d['scenes']); fc.append(''.join(f'[v{i}][a{i}]' for i in range(k)) + f'concat=n={k}:v=1:a=1[cv][ca]')
        subprocess.run(cmd + ['-filter_complex', ';'.join(fc), '-map', '[cv]', '-map', '[ca]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-g', '15',
                              '-c:a', 'aac', '-b:a', '192k', '-map_metadata', '-1', f'public/bp_{eid}.mp4'], check=True)
    sc = {s['id']: [w['word'].lower() for w in s['words']] for s in scenes}
    def ref(r):
        r = list(r); assert r[0] in sc, (eid, r)
        assert any(w.startswith(r[1].lower()) for w in sc[r[0]]), (eid, r, sc[r[0]])
        return r
    ex = [dict(at=[s['id']], kind='sfx', file='r_swoosh.mp3', v=0.45, off=0) for s in scenes[2:]]
    for r in d['money']: ex += [dict(at=ref(r), kind='ov', file='r_gflash.mp4', dur=34, op=0.6, off=0), dict(at=ref(r), kind='sfx', file='r_money.mp3', v=0.5, off=0),
                                dict(at=ref(r), kind='sfx', file='r_ding.mp3', v=0.45, off=0)]
    ex.append(dict(at=[scenes[-1]['id']], kind='sfx', file='r_riser.mp3', v=0.4, off=max(0, scenes[-1]['durationInFrames'] - 50)))
    CFG[eid] = dict(top=d['top'], hl=d['hl'], src=f'bp_{eid}.mp4', cta='', ask=[{'at': ref(d['ask'][0]), 'text': d['ask'][1]}], track='none', calls=[], trackData={},
                    music=['goodbye', 80], musicVol=0.40, tints=[[ref(r), 'G'] for r in d['green']], rizz=[], punch=[ref(r) for r in d['punch']],
                    blowouts=[ref(r) for r in d['blow']], blackFlash=[], streaks=[[scenes[2]['id']]], intro=True, hardcut=True, cutSfx='flash.mp3',
                    sat=1.0, noFocus=True, loop=True, progress=False, srcVol=1, origAudio=False, extras=ex, vo=None, boxTop=BOXT, boxBottom=BOXB, capY=860)
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(CFG, open('src/sb.cfg.json', 'w'), indent=1); print('cfg ok')
