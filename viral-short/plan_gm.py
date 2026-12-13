# Gentle Monster x Google intelligent eyewear campaign (Clipfarm brief v2, Coreboys LA stream, Dec 2026).
# VverPaldo box style with the brief's rules: on-screen top line = an APPROVED line verbatim (big white, black outline,
# no skull, no colour), no comment-ask pill / CTA (off-list text gets rejected), word captions = subtitles of what is said.
# Never write "AI" / "smart glasses". Eyewear (use or reaction) in every clip.
# Sources: footage/<creator>/<clip>.mp4 (pre-cut 1080p60 stream moments), transcripts footage/tx/<clip>.json (tools: tx_all).
# Writes: public/gm_<id>.mp4 (graded source), src/vp.cfg.json + src/edits.gen.json entries.
# usage: python3 plan_gm.py [ids...] [--no-grade]
import json, os, subprocess, sys
import cv2, numpy as np
ROOT = os.path.dirname(os.path.abspath(__file__)); FOOT = os.path.join(ROOT, '..', 'footage')
FPS = 30

# scenes: (id, start, end) in source seconds. 'hook' scenes = payoff line first, then hard cut into the story.
# fix: {word start time: replacement ('' drops the word)}
CLIPS = {
  'gmron': dict(src='StableRonaldo/StableRonaldo_02-43-16_1358_gemini', name='Ronaldo',
    top="Gentle Monster eyewear, powered by Gemini, answered instantly",
    track={3: 1350, 4: 1250, 5: 1000, 6: 750, 7: 850, 10: 1200, 11: 850},
    scenes=[('hook', 6.55, 9.95), ('main', 3.25, 5.8), ('main_b', 6.55, 15.0)],
    fix={8.71: 'Oh', 8.97: 'my God'}, punch=[('hook', 'works'), ('hook', 'works', 1), ('main', 'Gemini'), ('main_b', '74'), ('main_b', 'sick')],
    green=('main_b', 'sick'), blow=('hook', 'No'), wow=('main_b', 'Sunny')),
  'gmadapt': dict(src='Adapt/Adapt_01-01-52_1448_translation_edited', name='Adapt',
    top="two languages, one conversation, zero translators",
    track={0: 1100, 2: 1200, 3: 1300, 4: 1380, 5.5: 850, 8: 1000, 10: 1080, 11: 1280, 12: 1250, 13: 1150, 14.5: 1040},
    scenes=[('hook', 0.45, 2.0), ('hook_b', 2.95, 7.45), ('main', 7.7, 10.35), ('main_b', 12.95, 15.65)],
    fix={}, punch=[('hook', 'insane'), ('hook_b', 'conversation'), ('hook_b', 'crazy'), ('main', 'insane'), ('main_b', 'Clip', 1)],
    green=('hook_b', 'conversation'), blow=('hook', 'That'), wow=('main', 'Yo')),
  'gmlacy': dict(src='Lacy/Lacy_02-40-45_1420_translation', name='Lacy',
    top="Gentle Monster's intelligent eyewear just translated a whole conversation", topY=112,
    track={0: 1400, 2: 880, 4.2: 1500, 6: 540, 8: 600, 9: 700, 10: 1000, 12: 880},
    scenes=[('hook', 12.25, 15.6), ('main', 0.2, 1.35), ('main_b', 2.95, 11.85)],
    fix={}, punch=[('hook', 'conversation'), ('main', 'nuts'), ('main_b', 'English'), ('main_b', 'revolutionary')],
    green=('main_b', 'revolutionary'), blow=('hook', 'He'), wow=('main_b', 'revolutionary')),
  'gmmarlon': dict(src='Marlon/Marlon_00-25-43_1411_translation', name='Marlon',
    top="Marlon's face when Gemini answered through Gentle Monster eyewear",
    track={0: 920}, zoom={'hook': 1.3, 'main': 1.0, 'main_b': 1.25},
    scenes=[('hook', 18.3, 22.95), ('main', 5.25, 10.4), ('main_b', 15.0, 18.3)],
    fix={}, punch=[('hook', 'what'), ('hook', 'surprised'), ('hook', 'crazy'), ('main', 'Swedish')],
    green=('hook', 'crazy'), blow=('hook', 'Yo'), wow=('hook', 'surprised')),
  'gmsilky': dict(src='Silky/Silky_01-14-08_1447_reaction', name='Silky',
    top="he asked Gemini about the painting and lost it",
    scenes=[('hook', 27.15, 29.45), ('main', 6.2, 11.35), ('main_b', 11.65, 16.3), ('main_c', 21.5, 25.45)],
    track={6: 540, 11: 960, 24: 840, 25: 960, 27.5: 880, 28.5: 700},
    fix={}, punch=[('hook', 'insane'), ('main', 'control'), ('main_b', 'pink'), ('main_c', 'know')],
    green=('main_b', 'pink'), blow=('hook', 'Wait'), wow=('main_b', 'pink')),
  # batch 2 (user: "same prompt, 3 more")
  'gmron2': dict(src='StableRonaldo/StableRonaldo_02-43-16_1358_gemini', name='Ronaldo',
    top="Ronaldo asked Gemini through Gentle Monster eyewear", topY=180,
    scenes=[('hook', 54.45, 55.65), ('main', 33.5, 38.15), ('main_b', 47.1, 54.45)],
    track={33: 760, 36: 1000, 37: 880, 46.5: 1380, 47.6: 940, 52.5: 1050},
    fix={36.35: 'Stable', 36.61: 'Ronaldo?', 36.79: '', 36.87: '', 48.43: 'It', 48.65: '', 48.85: '', 49.23: '', 52.69: '', 52.89: ''},
    punch=[('hook', 'best'), ('main', 'Gemini'), ('main', 'Ronaldo'), ('main_b', 'entertainer'), ('main_b', 'energy')],
    green=('hook', 'best'), blow=('hook', 'also'), wow=('main_b', 'online')),
  'gmswede': dict(src='StableRonaldo/StableRonaldo_02-51-14_1406_translation', name='Ronaldo',
    top="Gentle Monster's intelligent eyewear translated that instantly", topY=180,
    scenes=[('hook', 18.95, 24.0), ('main', 4.45, 8.1), ('main_b', 9.2, 10.8), ('main_c', 13.2, 18.95)],
    track={4: 870, 5: 990, 6: 700, 9.5: 850, 11: 1030, 14: 935, 15.5: 1030, 19.5: 1060, 20.5: 850, 22: 1050, 23.5: 1130},
    fix={**{t: '' for t in (9.96, 10.08, 10.16, 10.3, 10.46, 13.34, 13.52, 13.86, 14.5, 14.68, 15.0, 15.94, 16.26, 16.46, 16.74, 16.94, 17.24, 17.4, 17.58, 18.0, 18.2, 18.28, 18.54, 18.62)}, 23.0: 'Malmö,'},
    punch=[('hook', 'Marlon'), ('hook', 'LA'), ('hook', 'Sweden'), ('main', 'longer'), ('main', 'Sweden')],
    green=('hook', 'Sweden'), blow=('hook', 'Hey'), wow=('hook', 'Marlon')),
  'gmjason': dict(src='JasonTheWeen/JasonTheWeen_01-45-52_1439_translation', name='Jason',
    top="Gentle Monster's intelligent eyewear is next level", topY=180,
    scenes=[('hook', 41.95, 44.4), ('main', 2.0, 6.85), ('main_b', 35.8, 41.95)],
    track={2: 1160, 2.9: 600, 3.9: 915, 4.9: 1300, 36: 1250, 39: 1000, 40: 1230, 42: 1100, 43: 800},
    fix={}, punch=[('hook', 'insane'), ('hook', 'pair'), ('main', 'works'), ('main', 'works', 1), ('main_b', 'tech')],
    green=('hook', 'pair'), blow=('hook', 'Yeah'), wow=('main_b', 'good')),
  # batch 3 (user: "new clips, use the presets_used for the vids") -> Deadzzz style
  'dzmarlon': dict(style='deadzzz', raw=True, src='Marlon/Marlon_00-33-23_1419_gemini', name='Marlon',
    top="Gentle Monster's intelligent eyewear knew exactly what he was looking at",
    scenes=[('hook', 26.2, 29.8), ('main', 5.6, 9.25), ('main_b', 16.9, 22.6)],
    track={5: 700, 6: 900, 7: 990, 16: 900, 17.5: 1000, 19: 1100, 26: 960, 27: 540, 28: 600},
    fix={16.19: '', 17.21: '', 19.07: ''},
    capHl={'gemini': '#2E9BFF', 'attitude': '#FF1A1A', 'korean': '#FFB020', 'japanese': '#3BE83B', 'corrected': '#E81CE8', 'right': '#3BE83B'},
    punch=[('hook', 'attitude'), ('hook', 'going'), ('main', 'Korean'), ('main_b', 'Japanese'), ('main_b', 'corrected')],
    green=('main_b', 'corrected'), blow=('hook', 'She'), wow=('main_b', 'Japanese'),
    extras=[dict(at=['hook', 'attitude'], kind='png', file='e_laugh.png', dur=26, x=880, y=1330, size=160, sfx='r_huh.mp3', sv=0.3)]),
  'dzsilky': dict(style='deadzzz', raw=True, src='Silky/Silky_00-59-55_1433_translation_edited', name='Silky',
    top="Gentle Monster's intelligent eyewear can tell you what you're looking at",
    scenes=[('hook', 43.0, 45.25), ('main', 13.0, 14.9), ('main_b', 29.1, 30.25), ('main_c', 36.3, 42.15)],
    track={13: 1150, 14: 1050, 29: 700, 36: 540, 40: 960, 43: 1000, 44: 1250, 45: 1380},
    fix={},
    capHl={'smart': '#2E9BFF', 'insane': '#FF1A1A', 'bengali': '#FFB020', 'chinese': '#3BE83B', 'goodness': '#E81CE8', 'language': '#2E9BFF'},
    punch=[('hook', 'smart'), ('hook', 'insane'), ('main_c', 'Bengali'), ('main_c', 'Chinese'), ('main_c', 'goodness')],
    green=('main_c', 'Chinese'), blow=('hook', 'This'), wow=('main_c', 'goodness'),
    extras=[dict(at=['main_c', 'goodness'], kind='png', file='e_think.png', dur=26, x=830, y=640, size=160)]),
  'dzadapt': dict(style='deadzzz', raw=True, src='Adapt/Adapt_00-29-04_1415_gemini', name='Adapt',
    top="POV: you can ask Gentle Monster eyewear anything",
    scenes=[('hook', 20.45, 22.45), ('main', 5.25, 7.4), ('main_b', 17.15, 19.0), ('main_c', 23.9, 28.1)],
    track={5: 1210, 6: 900, 17: 960, 20.4: 700, 21.5: 750, 23.8: 960, 27.8: 700},
    fix={},
    capHl={'gemini': '#2E9BFF', 'bermuda': '#3BE83B', 'triangle': '#3BE83B', 'dangerous': '#FF1A1A', 'alien': '#E81CE8', 'witchcraft': '#E81CE8', 'ufo': '#FFB020'},
    punch=[('hook', 'dangerous'), ('main', 'alien'), ('main_b', 'Bermuda'), ('main_c', 'witchcraft'), ('main_c', 'UFO')],
    green=('main_b', 'Bermuda'), blow=('hook', 'Is'), wow=('main_c', 'UFO'),
    extras=[dict(at=['main_c', 'UFO'], kind='png', file='e_skull.png', dur=26, x=830, y=640, size=160, sfx='r_suspense.mp3', sv=0.3)]),
  # batch 4 (user: "more clips of marlon ... make the edit entertaining"): Deadzzz, original colours, extra boosters:
  # wide/tight zoom per scene, centre echo emoji pops (popMid), more reaction SFX, green-flash overlay on the payoff, black flash.
  'dzkiss': dict(style='deadzzz', raw=True, src='Marlon/Marlon_00-47-34_1433_translation', name='Marlon',
    top="Marlon's reaction to Gentle Monster's intelligent eyewear",
    scenes=[('hook', 49.55, 52.35), ('main', 30.95, 33.0), ('main_b', 37.25, 38.75), ('main_c', 45.85, 48.3), ('main_d', 52.4, 56.15), ('main_e', 57.15, 59.4)],
    track={30: 1140, 31: 780, 32: 960, 34: 1080, 35: 900, 37: 990, 47: 1080, 48.5: 1080, 50.5: 1050, 53: 720, 54: 960, 55: 700, 56: 900, 57: 900},
    zoom={'hook': 1.25, 'main': 1.0, 'main_b': 1.0, 'main_c': 1.0, 'main_d': 1.2, 'main_e': 1.0},
    fix={53.12: 'Jack,'},
    capHl={'kiss': '#FF1A1A', 'lips': '#E81CE8', 'nice': '#E81CE8', 'incredible': '#3BE83B', 'accent': '#2E9BFF', 'cute': '#E81CE8', 'work': '#3BE83B'},
    punch=[('hook', 'kiss'), ('hook', 'kiss', 1), ('main', 'talking'), ('main_b', 'lips'), ('main_c', 'nice'), ('main_c', 'Incredible'), ('main_d', 'accent'), ('main_e', 'cute')],
    green=('main_c', 'Incredible'), blow=('hook', 'Are'), wow=('main_c', 'nice'),
    extras=[dict(at=['hook', 'kiss'], kind='sfx', file='r_ayo.mp3', v=0.4, off=4),
            dict(at=['main_c', 'nice'], kind='png', file='e_heart.png', dur=28, y=1250, size=260, sfx='r_aww.mp3', sv=0.3),
            dict(at=['main_d', 'accent'], kind='png', file='e_laugh.png', dur=28, y=1250, size=260, sfx='r_huh.mp3', sv=0.3),
            dict(at=['main_e', 'cute'], kind='sfx', file='r_fah.mp3', v=0.3)],
    more=dict(popMid=True, blackFlash=[['hook', 'kiss', 1]], tints=[[['main_d', 'accent'], 'R']])),
  'dztarot': dict(style='deadzzz', raw=True, src='Marlon/Marlon_00-45-47_1432_gemini', name='Marlon',
    top="Marlon testing Gemini in Gentle Monster's intelligent eyewear",
    scenes=[('hook', 42.0, 44.6), ('main', 0.85, 6.2), ('main_b', 9.0, 10.5), ('main_c', 15.9, 18.3), ('main_d', 22.35, 23.8)],
    track={0: 720, 3: 640, 8: 860, 40: 760},
    zoom={'hook': 1.3, 'main': 1.0, 'main_b': 1.3, 'main_c': 1.0, 'main_d': 1.35},
    fix={2.36: 'Gemini,'},
    capHl={'cool': '#3BE83B', 'slower': '#2E9BFF', 'viewers': '#FFB020', 'ace': '#FFB020', 'swords': '#FFB020', 'breakthrough': '#3BE83B', 'ideas': '#2E9BFF', 'clarity': '#E81CE8'},
    punch=[('hook', 'cool'), ('hook', 'got'), ('main', 'slower'), ('main', 'viewers'), ('main_b', 'ace'), ('main_c', 'breakthrough'), ('main_d', 'clarity')],
    green=('main_c', 'breakthrough'), blow=('hook', 'Yo'), wow=('main_b', 'ace'),
    extras=[dict(at=['main', 'wait', 1], kind='sfx', file='r_huh.mp3', v=0.3),
            dict(at=['main_b', 'swords'], kind='png', file='e_think.png', dur=28, y=1250, size=260, sfx='r_suspense.mp3', sv=0.3),
            dict(at=['main_d', 'clarity'], kind='ov', file='r_gflash.mp4', dur=34, op=0.6, sfx='r_correct.mp3'),
            dict(at=['hook', 'cool'], kind='sfx', file='r_wow.mp3', v=0.3)],
    more=dict(popMid=True, blackFlash=[['main_b']])),
  'dzswede2': dict(style='deadzzz', raw=True, src='Marlon/Marlon_00-20-10_1406_translation', name='Marlon',
    top="Marlon vs the language barrier with Gentle Monster eyewear",
    scenes=[('hook', 33.25, 36.05), ('main', 4.5, 8.2), ('main_b', 9.0, 10.8), ('main_c', 13.4, 24.6), ('main_d', 29.4, 30.75)],
    track={4: 1150, 5: 1200, 6: 1000, 8: 990, 10: 840, 11: 810, 12: 900, 14: 1080, 15: 990, 16: 930, 17: 870, 19: 960, 20: 850, 21: 940, 23: 1320, 29: 840, 31: 700, 32: 960, 34: 950},
    zoom={'hook': 1.0, 'main': 1.0, 'main_b': 1.0, 'main_c': 1.0, 'main_d': 1.25},
    fix={**{t: '' for t in (10.1, 10.18, 10.28, 13.5, 13.86, 14.52, 14.8, 14.92, 15.96, 16.44, 16.46, 16.98, 17.42, 17.62, 17.98, 18.18, 18.46)}, 5.08: 'sentence.', 6.98: '', 20.02: 'Marlon.', 21.1: 'LA', 21.22: '', 23.08: 'Malmö,'},
    capHl={'sweden': '#3BE83B', 'marlon': '#2E9BFF', 'la': '#FFB020', 'malmö': '#3BE83B', 'craziest': '#FF1A1A', 'shot': '#FF1A1A', 'longer': '#E81CE8'},
    punch=[('hook', 'craziest'), ('main', 'longer'), ('main', 'Sweden'), ('main_c', 'Marlon'), ('main_c', 'LA'), ('main_c', 'Sweden'), ('main_d', 'shot')],
    green=('main_c', 'Sweden'), blow=('hook', 'That'), wow=('main_c', 'Marlon'),
    extras=[dict(at=['main_b', 'talk'], kind='sfx', file='r_suspense.mp3', v=0.3, off=6),
            dict(at=['main_c', 'Sweden'], kind='ov', file='r_gflash.mp4', dur=34, op=0.6, sfx='r_correct.mp3'),
            dict(at=['main_d', 'shot'], kind='png', file='e_skull.png', dur=28, y=1250, size=260, sfx='r_fah.mp3', sv=0.3)],
    more=dict(popMid=True, blackFlash=[['main_c', 'Hey']])),
  'dzocean': dict(style='deadzzz', raw=True, src='StableRonaldo/StableRonaldo_03-06-03_1421_gemini', name='Ronaldo',
    top="Ronaldo didn't expect Gentle Monster eyewear to know that",
    scenes=[('hook', 1.12, 4.1), ('main', 5.0, 9.2), ('main_b', 15.2, 19.0), ('main_c', 20.3, 23.5)],
    track={0: 1000, 1: 820, 2: 960, 4: 960, 6: 1020, 7: 1080, 8: 1140, 9: 960, 10: 1080, 11: 1140, 12: 1300, 13: 1200, 16: 960, 18: 900, 19: 960, 20: 1080, 21: 760, 22: 900, 23: 1080},
    zoom={'hook': 1.0, 'main': 1.15, 'main_b': 1.0, 'main_c': 1.3},
    fix={},
    capHl={'ocean': '#2E9BFF', 'trick': '#FF1A1A', 'wall': '#FFB020', 'exhibit': '#3BE83B', 'still': '#E81CE8', 'intelligent': '#3BE83B', 'wow': '#FF1A1A'},
    punch=[('hook', 'ocean'), ('hook', 'trick'), ('main', 'ocean'), ('main', 'wall'), ('main_b', 'still'), ('main_b', 'wall'), ('main_c', 'intelligent'), ('main_c', 'Wow')],
    green=('main_b', 'exhibit'), blow=('hook', 'what'), wow=('main_c', 'intelligent'),
    extras=[dict(at=['hook', 'trick'], kind='png', file='e_think.png', dur=28, y=1250, size=260, sfx='r_suspense.mp3', sv=0.3),
            dict(at=['main', 'wall'], kind='sfx', file='r_huh.mp3', v=0.3),
            dict(at=['main_b', 'wall'], kind='ov', file='r_gflash.mp4', dur=34, op=0.6, sfx='r_correct.mp3'),
            dict(at=['main_c', 'Wow'], kind='png', file='e_skull.png', dur=28, y=1250, size=260, sfx='r_wow.mp3', sv=0.3)],
    more=dict(popMid=True, blackFlash=[['main_b']])),
  'dzwhois': dict(style='deadzzz', raw=True, src='StableRonaldo/StableRonaldo_02-44-12_1359_gemini', name='Ronaldo',
    top="he did not expect Gemini to know that",
    scenes=[('hook', 27.3, 28.95), ('main', 3.2, 5.4), ('main_b', 11.0, 13.6), ('main_c', 23.3, 29.0)],
    track={3: 840, 6: 840, 11: 1140, 12: 960, 13: 1020, 23: 700, 24: 640, 26: 600, 27: 560, 29: 560},
    zoom={'hook': 1.3, 'main': 1.15, 'main_b': 1.0, 'main_c': 1.0},
    fix={},
    capHl={'swedish': '#3BE83B', 'model': '#E81CE8', 'marlon': '#2E9BFF', 'garcia': '#2E9BFF', 'god': '#FF1A1A', 'cut': '#FFB020'},
    punch=[('hook', 'Swedish'), ('hook', 'model'), ('main', 'Marlon'), ('main_b', 'god'), ('main_b', 'cut'), ('main_c', 'What'), ('main_c', 'Swedish')],
    green=('main_c', 'Swedish'), blow=('hook', 'Oh'), wow=('main_c', 'model'),
    extras=[dict(at=['main', 'who'], kind='sfx', file='r_suspense.mp3', v=0.3),
            dict(at=['main_b', 'god'], kind='png', file='e_laugh.png', dur=28, y=1250, size=260, sfx='r_huh.mp3', sv=0.3),
            dict(at=['main_c', 'Swedish'], kind='ov', file='r_gflash.mp4', dur=34, op=0.6, sfx='r_correct.mp3'),
            dict(at=['main_c', 'model'], kind='png', file='e_skull.png', dur=28, y=1250, size=260, sfx='r_fah.mp3', sv=0.3)],
    more=dict(popMid=True, blackFlash=[['main_c', 'Oh', 1]])),
  'dzmozart': dict(style='deadzzz', raw=True, src='Lacy/Lacy_02-24-22_1404_gemini', name='Lacy',
    top="Lacy asked Gemini a question and Gentle Monster eyewear answered",
    scenes=[('hook', 32.6, 35.6), ('main', 6.9, 10.8), ('main_b', 15.5, 18.4), ('main_c', 27.1, 28.8), ('main_d', 32.6, 35.6)],
    track={6: 1260, 8: 1300, 9: 960, 12: 1000, 15: 1140, 16: 1200, 17: 1080, 18: 1140, 27: 1050, 35: 1050},
    zoom={'hook': 1.2, 'main': 1.0, 'main_b': 1.15, 'main_c': 1.0, 'main_d': 1.0},
    fix={27.22: 'Eine', 27.56: 'Kleine', 28.14: 'Nachtmusik', 28.38: '', 34.2: 'Amadeus'},
    capHl={'mozart': '#FFB020', 'wolfgang': '#FFB020', 'amadeus': '#FFB020', 'translate': '#3BE83B', 'english': '#2E9BFF', 'scan': '#E81CE8', 'nachtmusik': '#3BE83B', 'artist': '#2E9BFF'},
    punch=[('hook', 'Mozart'), ('main', 'scan'), ('main', 'English'), ('main_b', 'artist'), ('main_c', 'Nachtmusik'), ('main_d', 'Mozart')],
    green=('main_c', 'Eine'), blow=('hook', 'from'), wow=('main_d', 'Mozart'),
    extras=[dict(at=['main', 'scan'], kind='sfx', file='r_huh.mp3', v=0.3),
            dict(at=['main_b', 'artist'], kind='png', file='e_think.png', dur=28, y=1250, size=260, sfx='r_suspense.mp3', sv=0.3),
            dict(at=['main_c', 'Eine'], kind='ov', file='r_gflash.mp4', dur=34, op=0.6, sfx='r_correct.mp3'),
            dict(at=['main_d', 'Mozart'], kind='sfx', file='r_wow.mp3', v=0.3)],
    more=dict(popMid=True, blackFlash=[['main_c']])),
}

def words_in(tx, a, b, fix):
    out = []
    for s in tx['segs']:
        for w0, w1, t in s['w']:
            if w0 >= a - 0.05 and w0 < b - 0.05:
                t = fix.get(round(w0, 2), t.strip())
                if t: out.append(dict(word=t, startFrame=max(0, round((w0 - a) * FPS)), endFrame=min(round((b - a) * FPS), round((w1 - a) * FPS) + 1)))
    return out

CASC = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
def face_track(path, a, b):
    """face centre x (1920 px source) every 0.25 s -> list of (t, x or None); biggest face wins"""
    cap = cv2.VideoCapture(path); res = []
    for t in np.arange(a, b, 0.25):
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, fr = cap.read()
        if not ok: res.append((t, None)); continue
        g = cv2.cvtColor(cv2.resize(fr, (640, 360)), cv2.COLOR_BGR2GRAY)
        fs = CASC.detectMultiScale(g, 1.1, 5, minSize=(30, 30))
        res.append((t, None if len(fs) == 0 else (max(fs, key=lambda f: f[2] * f[3])[0] + max(fs, key=lambda f: f[2] * f[3])[2] / 2) * 3))
    return res

def crops_manual(track, a, b, z):
    keys = sorted(track); out = []
    for t in keys:
        fr = max(0, round((t - a) * FPS))
        if fr >= round((b - a) * FPS): continue
        x = track[t]
        if out and fr - out[-1][0] < 15: out[-1] = [out[-1][0], x]   # hold each framing >= 0.5 s
        elif not out or out[-1][1] != x: out.append([fr, x])
    if not out or out[0][0] > 0:
        prev = [track[t] for t in keys if t <= a]; out.insert(0, [0, prev[-1] if prev else track[keys[0]]])
    return [[t, max(540, min(1380, x)), z, 400] for t, x in out]

def crops_for(path, a, b):
    tr = face_track(path, a, b); xs = [x for _, x in tr]
    # fill gaps, median smooth
    last = next((x for x in xs if x is not None), 960); f = []
    for x in xs: last = x if x is not None else last; f.append(last)
    f = [float(np.median(f[max(0, i - 2):i + 3])) for i in range(len(f))]
    out = [[0, round(f[0])]]; held = 0
    for i, x in enumerate(f):
        fr = round(i * 0.25 * FPS)
        if abs(x - out[-1][1]) > 180 and fr - out[-1][0] >= 36: out.append([fr, round(x)])
    return [[t, max(540, min(1380, x)), 1.12, 520] for t, x in out]

G67 = ("[0:v]format=gbrp,split[a][b];[b]gblur=sigma=14[g];[a][g]blend=all_mode=softlight:all_opacity=0.245,unsharp=5:5:1.74,unsharp=5:5:0.79,"
       "eq=contrast=1.11:saturation=1.26,curves=all='0/0 0.25/0.23 0.75/0.77 1/1',colortemperature=temperature=8000,format=yuv420p[v]")

def main():
    ids = [a for a in sys.argv[1:] if not a.startswith('--')] or list(CLIPS)
    VP = json.load(open(f'{ROOT}/src/vp.cfg.json')); GEN = json.load(open(f'{ROOT}/src/edits.gen.json'))
    for k in ids:
        c = CLIPS[k]; path = f"{FOOT}/{c['src']}.mp4"; tx = json.load(open(f"{FOOT}/tx/{os.path.basename(c['src'])}.json"))
        out = f'{ROOT}/public/gm_{k}.mp4'
        dz = c.get('style') == 'deadzzz'
        raw = c.get('raw') or '--raw' in sys.argv   # user 2026-12-12: original colours, no grade, no template saturation
        if raw:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-c', 'copy', out], check=True)
        elif dz and ('--no-grade' not in sys.argv or not os.path.exists(out)):
            subprocess.run([f'{ROOT}/../tools/grade_se.sh', path, out, '14'], check=True)   # SE Speed Edits CC (deadzzz presets)
        elif '--no-grade' not in sys.argv or not os.path.exists(out):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-filter_complex', G67, '-map', '[v]', '-map', '0:a', '-r', '30',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-c:a', 'aac', '-b:a', '192k', out], check=True)
        scenes = []
        for sid, a, b in c['scenes']:
            scenes.append(dict(id=sid, videoStartSec=a, durationInFrames=round((b - a) * FPS), cropX=960, crops=crops_manual(c['track'], a, b, c.get('zoom', {}).get(sid, 1.0)) if 'track' in c else crops_for(path, a, b), words=words_in(tx, a, b, c['fix'])))
        GEN[k] = scenes
        later = [s for s, _, _ in c['scenes'] if not s.startswith('hook')]
        VP[k] = dict(top=c['top'], hl={}, cta='', music=['goodbye', 35], musicVol=0.32, intro=True, hardcut=True, cutSfx='flash.mp3', src=f'gm_{k}.mp4',
                     ctaAt=None, track='', calls=[], noSkull=True, topY=c.get('topY', max(40, 405 - 72 * -(-len(c['top']) // 26))), topSize=64,
                     tints=[[list(c['green']), 'G']], rizz=[], punch=[list(p) for p in c['punch']], blowouts=[list(c['blow'])], blackFlash=[],
                     streaks=[[s] for s in later[1:]],
                     extras=[dict(at=list(c['wow']), kind='sfx', file='r_wow.mp3', v=0.3, off=3)])
        if dz:   # Deadzzz look (presets_used packs): Lemon Milk caps + neon glow, 3-word captions with coloured key words.
            # Top line stays white (brief: big white text, black outline) -> topStroke instead of coloured hook words.
            VP[k].update(style='deadzzz', capChunk=3, capSize=60, topSize=50, topStroke=6, capHl=c.get('capHl', {}), hl={})
            VP[k].pop('topY')
            VP[k]['extras'] += c.get('extras', [])
        if raw: VP[k]['raw'] = True
        for kk, vv in c.get('more', {}).items():   # extra template keys (popMid, blackFlash, tints, whip...)
            VP[k][kk] = vv if kk not in ('tints',) else VP[k]['tints'] + vv
        print(k, sum(s['durationInFrames'] for s in scenes) / FPS, 's', [(s['id'], len(s['words']), s['crops']) for s in scenes])
    json.dump(VP, open(f'{ROOT}/src/vp.cfg.json', 'w'), indent=1); json.dump(GEN, open(f'{ROOT}/src/edits.gen.json', 'w'))

if __name__ == '__main__': main()
