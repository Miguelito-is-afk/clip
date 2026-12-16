"""Split-screen edits (reference style): writes src/split.gen.json + copies sources/stills into public/.
Each scene: top view (a) + bottom view (b), audio from one of them, captions from that source's transcript.
Multi-cam: b = another creator's camera of the same moment, synced by audio cross-correlation (sync.py).
Usage: python3 plan_split.py [id ...]"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(ROOT, '..', 'footage')
PUB = os.path.join(ROOT, 'public')
FPS = 30

LACY_CONVO = 'Lacy/Lacy_03-04-08_1444_translation'
MARLON_CONVO = 'Marlon/Marlon_00-58-05_1444_translation'
CONVO_OFF = 2.98  # Marlon time = Lacy time + 2.98 (audio xcorr, checked on "conversation" / "handsome")
SPANISH = 'Lacy/Lacy_03-06-37_1446_gemini_edited'
NUTS = 'Lacy/Lacy_02-51-26_1431_translation'

RFAST = 'StableRonaldo/StableRonaldo_03-13-00_1428_translation'
RACC = 'StableRonaldo/StableRonaldo_03-05-15_1420_gemini'
LFR = 'Lacy/Lacy_02-42-03_1422_translation'
LCHAT = 'Lacy/Lacy_02-25-26_1405_gemini'
RNUTS = 'StableRonaldo/StableRonaldo_02-53-13_1408_translation'

SMAPS = 'Silky/Silky_01-35-50_1509_gemini'
SMAG = 'Silky/Silky_01-15-50_1449_reaction'
SCAL = 'Silky/Silky_01-46-54_1520_gemini'
SFIRST = 'Silky/Silky_00-33-35_1407_firstlook'
LWEATH = 'Lacy/Lacy_02-18-09_1358_gemini'
LMUSIC = 'Lacy/Lacy_02-27-16_1407_gemini'
LDADDY = 'Lacy/Lacy_03-07-52_1448_translation'
LTAROT1 = 'Lacy/Lacy_02-43-22_1423_gemini'
LTAROT2 = 'Lacy/Lacy_02-44-54_1425_gemini'
LTAROT3 = 'Lacy/Lacy_02-45-24_1425_gemini'
ALIVE = 'Adapt/Adapt_00-45-22_1431_translation'
JDAD = 'JasonTheWeen/JasonTheWeen_01-29-04_1422_translation'


def V(src, t, end, x=960, **kw):   # one-camera box scene (view b mirrors a; unused in box mode)
    return dict(a=(src, t, x, None, 1.0), b=(src, t, x, None, 1.0), end=end, **kw)

G, W, R, Y, P, C = '#3BE83B', '#FFFFFF', '#FF2A2A', '#FFE14A', '#FF3BD4', '#2EE8F2'

CLIPS = {
  # Lacy's camera on top, Marlon's camera of the same moment below (Lacy in the hoodie, glasses on)
  'lsconvo': dict(top="talking across languages with Gentle Monster's intelligent eyewear", music=('goodbye.mp3', 0.12),
    scenes=[
      dict(a=(LACY_CONVO, 35.9, 960, None, 1.0), b=(MARLON_CONVO, 35.9 + CONVO_OFF, 820, None, 1.0), end=38.25, hl={'sexy,': R, 'gorgeous.': P},
           fx=[('tint', 0, '#FF3030'), ('punch', 8), ('sfx', 2, 'r_ayo.mp3', 0.35)]),
      dict(a=(LACY_CONVO, 2.9, 600, None, 1.0), b=(MARLON_CONVO, 2.9 + CONVO_OFF, 700, None, 1.0), end=5.95,
           fix={4.19: 'You', 4.23: 'speak', 4.35: 'Swedish,'}, hl={'swedish,': G, 'vietnamese.': Y}),
      dict(a=(LACY_CONVO, 30.2, 960, None, 1.0), b=(MARLON_CONVO, 30.2 + CONVO_OFF, 820, None, 1.0), end=34.6,
           hl={'handsome.': P}, fx=[('punch', 'handsome'), ('emoji', 'handsome', 'e_heart.png', 820, 1380, 200), ('sfx', 'handsome', 'r_aww.mp3', 0.3)]),
      dict(a=(LACY_CONVO, 35.9, 960, None, 1.15), b=(MARLON_CONVO, 35.9 + CONVO_OFF, 820, None, 1.2), end=38.25,
           hl={'sexy,': R, 'gorgeous.': P}, fx=[('tint', 'sexy', '#FF3BD4'), ('punch', 'gorgeous'), ('emoji', 'gorgeous', 'e_skull.png', 820, 1380, 200), ('sfx', 'gorgeous', 'r_fah.mp3', 0.3)]),
      dict(a=(LACY_CONVO, 45.3, 1000, None, 1.0), b=(MARLON_CONVO, 45.3 + CONVO_OFF, 760, None, 1.0), end=49.1,
           hl={'jason.': C, 'lacy.': G}, fix={48.29: 'Lacy.'}, fx=[('tint', 'Wow', '#3BE83B'), ('punch', 'Lacy')]),
      dict(a=(LACY_CONVO, 51.6, 960, None, 1.0), b=(MARLON_CONVO, 51.6 + CONVO_OFF, 600, None, 1.0), end=54.55,
           hl={'english.': Y, 'translation': G}, fx=[('punch', 'translation'), ('emoji', 'translation', 'e_laugh.png', 820, 1380, 200), ('sfx', 'English', 'r_huh.mp3', 0.3)]),
    ],
    end=dict(img=(LACY_CONVO, 1.0), x=1035, ax=335, ay=700, ex=880, ey=470, rot=0)),
  # one camera: tight face on top, wide below
  'lsspanish': dict(top="Lacy asked Gemini through Gentle Monster eyewear", music=('goodbye.mp3', 0.12),
    scenes=[
      dict(a=(SPANISH, 19.1, 720, 380, 1.7), b=(SPANISH, 19.1, 720, None, 1.0), end=20.6, atrack={20.0: 640}, btrack={20.0: 640},
           hl={'papi.': R}, fx=[('tint', 0, '#FF3030'), ('punch', 'papi'), ('sfx', 0, 'r_ayo.mp3', 0.35)]),
      dict(a=(SPANISH, 10.7, 900, 400, 1.7), b=(SPANISH, 10.7, 900, None, 1.0), end=16.6, atrack={15.0: 560}, btrack={15.0: 560},
           hl={'daddy': R, 'glasses?': G}, fx=[('punch', 'daddy'), ('sfx', 'daddy', 'r_huh.mp3', 0.3)]),
      dict(a=(SPANISH, 16.7, 560, 380, 1.6), b=(SPANISH, 16.7, 560, None, 1.0), end=18.95,
           hl={'dipping': Y, 'cutscene.': C}, fx=[('tint', 'dipping', '#FFE14A')]),
      dict(a=(SPANISH, 19.1, 720, 380, 1.7), b=(SPANISH, 19.1, 720, None, 1.0), end=21.95, atrack={20.0: 640, 21.0: 900}, btrack={20.0: 640, 21.0: 900},
           hl={'papi.': R, 'jesus.': P}, fx=[('punch', 'papi'), ('tint', 'No', '#3BE83B'), ('emoji', 'Jesus', 'e_skull.png', 820, 1380, 200), ('sfx', 'Jesus', 'r_fah.mp3', 0.3)]),
      dict(a=(SPANISH, 23.1, 840, 380, 1.6), b=(SPANISH, 23.1, 840, None, 1.0), end=24.6,
           hl={'papi.': R, 'yeah.': G}, fx=[('punch', 'Yeah'), ('emoji', 'Yeah', 'e_laugh.png', 820, 1380, 200)]),
    ],
    end=dict(img=(SPANISH, 1.0), x=945, ax=300, ay=800, ex=880, ey=520, rot=0)),
  'lsnuts': dict(top="Gentle Monster's intelligent eyewear did the translating for him", music=('goodbye.mp3', 0.12),
    scenes=[
      dict(a=(NUTS, 5.75, 760, 300, 2.2), b=(NUTS, 5.75, 760, None, 1.0), end=7.75, atrack={7.0: 720}, btrack={7.0: 720},
           hl={'nuts.': R}, fx=[('tint', 0, '#FF3030'), ('punch', 'nuts', 1), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      dict(a=(NUTS, 7.85, 640, 330, 1.6), b=(NUTS, 7.85, 640, None, 1.0), end=13.2, atrack={9.0: 780, 10.0: 720, 12.0: 820}, btrack={9.0: 780, 10.0: 720, 12.0: 820},
           hl={'fluent': G, 'conversation': G, 'two': Y, 'languages.': C}, fx=[('punch', 'fluent'), ('punch', 'languages'), ('sfx', 'fluent', 'r_correct.mp3', 0.3)]),
      dict(a=(NUTS, 17.25, 1000, 380, 1.5), b=(NUTS, 17.25, 1000, None, 1.0), end=18.3,
           hl={'what?': R}, fx=[('tint', 0, '#FFE14A'), ('punch', 'What'), ('sfx', 0, 'r_huh.mp3', 0.3)]),
      dict(a=(NUTS, 21.55, 700, 380, 1.5), b=(NUTS, 21.55, 700, None, 1.0), end=22.7,
           hl={'gosh.': P}, fx=[('punch', 'gosh'), ('emoji', 'gosh', 'e_laugh.png', 820, 1380, 200)]),
      dict(a=(NUTS, 28.05, 600, 330, 1.5), b=(NUTS, 28.05, 600, None, 1.0), end=29.4,
           hl={'mind': G, 'blowing.': G}, fx=[('tint', 0, '#3BE83B'), ('punch', 'blowing'), ('sfx', 0, 'r_shock.mp3', 0.3)]),
    ],
    end=dict(img=(NUTS, 0.8), x=765, ax=335, ay=650, ex=880, ey=430, rot=0)),
  'rsfast': dict(top="the translation on Gentle Monster's intelligent eyewear is crazy", music=('goodbye.mp3', 0.12),
    scenes=[
      dict(a=(RFAST, 16.45, 1260, 360, 1.8), b=(RFAST, 16.45, 1260, None, 1.0), end=18.5, atrack={17.0: 1200}, btrack={17.0: 1200},
           hl={'fast,': R, 'everything.': G}, fx=[('tint', 0, '#FF3030'), ('punch', 'everything'), ('sfx', 'everything', 'r_wow.mp3', 0.3)]),
      dict(a=(RFAST, 2.05, 1080, 360, 1.8), b=(RFAST, 2.05, 1080, None, 1.0), end=6.5,
           hl={'translates': G, 'cool': C, 'wait': Y}, fx=[('punch', 'wait'), ('sfx', 'wait', 'r_huh.mp3', 0.3), ('punch', 'cool')]),
      dict(a=(RFAST, 9.6, 1200, 330, 1.8), b=(RFAST, 9.6, 1200, None, 1.0), end=10.75,
           fix={9.74: 'Deadass,', 10.06: ''}, hl={'insane.': R}, fx=[('tint', 0, '#FFE14A'), ('punch', 'insane'), ('emoji', 'insane', 'e_skull.png', 820, 1380, 200), ('sfx', 'insane', 'r_fah.mp3', 0.3)]),
      dict(a=(RFAST, 10.9, 1260, 330, 1.8), b=(RFAST, 10.9, 1260, None, 1.0), end=14.5, atrack={13.0: 1320}, btrack={13.0: 1320},
           hl={'learn': G, 'new': G, 'languages': C}, fx=[('punch', 'learn'), ('sfx', 'learn', 'r_correct.mp3', 0.3)]),
      dict(a=(RFAST, 19.1, 1080, 360, 1.8), b=(RFAST, 19.1, 1080, None, 1.0), end=20.4, atrack={20.0: 1140}, btrack={20.0: 1140},
           hl={'god': P}, fx=[('tint', 0, '#3BE83B'), ('punch', 'god'), ('emoji', 'god', 'e_laugh.png', 820, 1380, 200)]),
    ],
    end=dict(img=(RFAST, 10.3), x=1230, ax=335, ay=720, ex=880, ey=490, rot=0)),
  'rsacc': dict(top="Gentle Monster's intelligent eyewear reads the room. literally.", music=('goodbye.mp3', 0.12),
    scenes=[
      dict(a=(RACC, 16.85, 1100, 330, 1.7), b=(RACC, 16.85, 1100, None, 1.0), end=19.45, atrack={18.0: 1020}, btrack={18.0: 1020},
           hl={'smart.': Y, 'intelligent.': G}, fx=[('tint', 0, '#FF3030'), ('punch', 'smart'), ('punch', 'intelligent'), ('sfx', 'intelligent', 'r_wow.mp3', 0.3)]),
      dict(a=(RACC, 2.1, 960, 330, 1.7), b=(RACC, 2.1, 960, None, 1.0), end=4.25,
           hl={'accurate': R}, fx=[('punch', 'accurate'), ('sfx', 'accurate', 'r_huh.mp3', 0.3)]),
      dict(a=(RACC, 9.0, 1500, 400, 1.3), b=(RACC, 9.0, 1300, None, 1.0), end=12.85, atrack={11.0: 1080}, btrack={11.0: 1080},
           hl={'strings': C, 'attached': C, 'caught': R}, fx=[('tint', 'caught', '#FFE14A'), ('punch', 'caught'), ('emoji', 'caught', 'e_skull.png', 820, 1380, 200), ('sfx', 'caught', 'r_fah.mp3', 0.3)]),
      dict(a=(RACC, 19.5, 1080, 330, 1.4), b=(RACC, 19.5, 1080, None, 1.0), end=21.2,
           hl={'crazy.': P, 'wow.': G}, fx=[('tint', 0, '#3BE83B'), ('punch', 'Wow')]),
    ],
    end=dict(img=(RACC, 28.0), x=690, ax=335, ay=400, ex=870, ey=640, rot=0)),
  'lsfrench': dict(top="Gentle Monster's intelligent eyewear heard French and translated it live", music=('goodbye.mp3', 0.12),
    scenes=[
      dict(a=(LFR, 11.85, 600, 360, 1.6), b=(LFR, 11.85, 600, None, 1.0), end=12.75, atrack={12.0: 520}, btrack={12.0: 520},
           hl={'also': Y, 'english.': R}, fx=[('tint', 0, '#FF3030'), ('punch', 'English'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      dict(a=(LFR, 6.5, 960, 360, 1.5), b=(LFR, 6.5, 960, None, 1.0), end=9.1, atrack={8.0: 600, 9.0: 900}, btrack={8.0: 600, 9.0: 900},
           hl={'english!': R, 'english.': Y}, fx=[('punch', 'English'), ('sfx', 'English', 'r_huh.mp3', 0.3)]),
      dict(a=(LFR, 9.8, 780, 360, 1.5), b=(LFR, 9.8, 780, None, 1.0), end=12.7, atrack={12.0: 520}, btrack={12.0: 520},
           hl={'french!': C, 'also': Y, 'english.': R}, fx=[('punch', 'French'), ('tint', 'also', '#FFE14A'), ('emoji', 'English', 'e_laugh.png', 820, 1380, 200), ('sfx', 'English', 'r_ayo.mp3', 0.3)]),
      dict(a=(LFR, 14.0, 520, 360, 1.5), b=(LFR, 14.0, 520, None, 1.0), end=16.9, atrack={15.0: 1080, 16.0: 960}, btrack={15.0: 1080, 16.0: 960},
           hl={'crazy?': P, 'crazy': P}, fx=[('punch', 'Crazy'), ('tint', 'really', '#3BE83B'), ('sfx', 'really', 'r_wow.mp3', 0.3)]),
    ],
    end=dict(img=(LFR, 15.3), x=960, ax=335, ay=693, ex=880, ey=463, rot=0)),
  'lschat': dict(top="Gemini answering through Gentle Monster eyewear", music=('goodbye.mp3', 0.12),
    scenes=[
      dict(a=(LCHAT, 24.05, 960, 360, 1.5), b=(LCHAT, 24.05, 960, None, 1.0), end=25.4,
           hl={'heard': G, 'chat?': R}, fx=[('tint', 0, '#FF3030'), ('punch', 'chat'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      dict(a=(LCHAT, 2.05, 840, 300, 1.5), b=(LCHAT, 2.05, 840, None, 1.0), end=6.95, atrack={4.0: 1020, 5.0: 1150, 6.0: 1080}, btrack={4.0: 1020, 5.0: 1150, 6.0: 1080},
           hl={'gemini,': G, 'twitch': P, 'hi': Y, 'chat?': R}, fx=[('punch', 'Twitch'), ('punch', 'hi'), ('sfx', 'hi', 'r_suspense.mp3', 0.3)]),
      dict(a=(LCHAT, 18.95, 840, 330, 1.5), b=(LCHAT, 18.95, 840, None, 1.0), end=21.9,
           hl={'heard': G, 'hi.': Y}, fx=[('tint', 'heard', '#3BE83B'), ('punch', 'hi'), ('emoji', 'hi', 'e_heart.png', 820, 1380, 200), ('sfx', 'hi', 'r_correct.mp3', 0.3)]),
      dict(a=(LCHAT, 26.3, 800, 360, 1.5), b=(LCHAT, 26.3, 800, None, 1.0), end=27.2,
           hl={'cool.': C}, fx=[('punch', 'cool'), ('emoji', 'cool', 'e_laugh.png', 820, 1380, 200)]),
    ],
    end=dict(img=(LCHAT, 20.0), x=840, ax=335, ay=827, ex=880, ey=597, rot=0)),
  'rsnuts': dict(top="no translator app needed with Gentle Monster's intelligent eyewear", music=('goodbye.mp3', 0.12),
    scenes=[
      dict(a=(RNUTS, 14.6, 960, 360, 1.7), b=(RNUTS, 14.6, 960, None, 1.0), end=15.75,
           hl={'nuts.': R}, fx=[('tint', 0, '#FF3030'), ('punch', 'nuts'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      dict(a=(RNUTS, 1.2, 1020, 360, 1.7), b=(RNUTS, 1.2, 1020, None, 1.0), end=2.05,
           hl={'god.': P}, fx=[('punch', 'god')]),
      dict(a=(RNUTS, 4.1, 960, 360, 1.7), b=(RNUTS, 4.1, 960, None, 1.0), end=7.2,
           fix={6.51: "It's", 6.57: ''}, hl={'language.': G, 'every': Y}, fx=[('punch', 'language'), ('sfx', 'language', 'r_huh.mp3', 0.3)]),
      dict(a=(RNUTS, 7.6, 960, 360, 1.7), b=(RNUTS, 7.6, 960, None, 1.0), end=8.8,
           hl={'chat': C, 'hear': C}, fx=[('tint', 'chat', '#FFE14A')]),
      dict(a=(RNUTS, 10.1, 1080, 360, 1.7), b=(RNUTS, 10.1, 1080, None, 1.0), end=14.25, atrack={12.0: 960, 13.0: 1080, 14.0: 960}, btrack={12.0: 960, 13.0: 1080, 14.0: 960},
           hl={'doing': G, 'says': R}, fx=[('punch', 'doing'), ('punch', 'says'), ('tint', 'says', '#3BE83B'), ('emoji', 'says', 'e_skull.png', 820, 1380, 200), ('sfx', 'says', 'r_correct.mp3', 0.3)]),
      dict(a=(RNUTS, 14.6, 960, 360, 1.9), b=(RNUTS, 14.6, 960, None, 1.1), end=15.75,
           hl={'nuts.': R}, fx=[('punch', 'nuts'), ('emoji', 'nuts', 'e_laugh.png', 820, 1380, 200)]),
    ],
    end=dict(img=(RNUTS, 30.5), x=930, ax=335, ay=853, ex=880, ey=620, rot=0)),
  # ---- batch 2026-12-14: 10 new box-mode clips (one camera each, same view a/b) ----
  'slmaps': dict(jc=True, top="Gentle Monster's intelligent eyewear does way more than look good", music=('goodbye.mp3', 0.12),
    scenes=[
      V(SMAPS, 28.85, 31.0, hl={'crazy': R, 'actually': Y}, fx=[('tint', 0, '#FF3030'), ('punch', 'crazy'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      V(SMAPS, 15.55, 18.36, hl={'navigation': G, 'maps': C}, fx=[('punch', 'navigation')]),
      V(SMAPS, 18.36, 22.3, fix={20.74: "it'll"}, hl={'directions': Y, 'glasses': G}, fx=[('punch', 'glasses'), ('sfx', 'glasses', 'r_correct.mp3', 0.3)]),
      V(SMAPS, 22.3, 24.25, hl={'phone': R}, fx=[('punch', 'phone')]),
      V(SMAPS, 24.5, 27.9, hl={'left': C, 'right': P}, fx=[('punch', 'left'), ('punch', 'right'), ('tint', 'right', '#3BE83B')]),
      V(SMAPS, 38.5, 40.95, fix={40.16: '', 40.5: ''}, hl={'imagine': Y, 'left': G}, fx=[('punch', 'left'), ('emoji', 'left', 'e_laugh.png', 820, 1300, 200), ('sfx', 'left', 'r_huh.mp3', 0.3)]),
    ], end=dict(img=(SMAPS, 30.2), g=(988, 373))),
  'slmag': dict(jc=True, top="Silky can't get over Gentle Monster's intelligent eyewear", music=('goodbye.mp3', 0.12),
    scenes=[
      V(SMAG, 48.9, 51.45, hl={'immediately': R, 'these': G}, fx=[('tint', 0, '#FF3030'), ('punch', 'immediately'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      V(SMAG, 5.65, 9.05, hl={'magazine': C, 'says': Y}, fx=[('punch', 'magazine')]),
      V(SMAG, 32.35, 35.45, hl={'goodness': P, 'crazy': R}, fx=[('punch', 'crazy'), ('sfx', 'crazy', 'r_shock.mp3', 0.3)]),
      V(SMAG, 36.1, 38.0, hl={'trolling': Y, 'insane': R}, fx=[('punch', 'insane'), ('tint', 'insane', '#FFE14A')]),
      V(SMAG, 39.25, 41.7, hl={'never': G, 'life': P}, fx=[('punch', 'life'), ('emoji', 'life', 'e_skull.png', 820, 1300, 200), ('sfx', 'life', 'r_fah.mp3', 0.3)]),
      V(SMAG, 53.4, 55.2, hl={'everywhere': G}, fx=[('punch', 'everywhere'), ('tint', 'everywhere', '#3BE83B')]),
    ], end=dict(img=(SMAG, 51.0), g=(1044, 448))),
  'slcal': dict(jc=True, top="Gentle Monster and Google built eyewear that helps you", music=('goodbye.mp3', 0.12),
    scenes=[
      V(SCAL, 10.7, 13.95, hl={'crazy': R}, fx=[('tint', 0, '#FF3030'), ('punch', 'crazy'), ('sfx', 'crazy', 'r_wow.mp3', 0.3)]),
      V(SCAL, 0.0, 2.15, hl={'gemini': C}, fx=[('punch', 'Gemini')]),
      V(SCAL, 2.15, 6.15, hl={'thursday': Y, 'meeting': G}, fx=[('punch', 'meeting')]),
      V(SCAL, 6.15, 8.65, hl={'calendar': G, 'phone': R}, fx=[('punch', 'calendar'), ('sfx', 'calendar', 'r_correct.mp3', 0.3)]),
      V(SCAL, 9.3, 10.45, hl={'wow': P}, fx=[('punch', 'Wow'), ('tint', 0, '#3BE83B'), ('emoji', 'Wow', 'e_laugh.png', 820, 1300, 200)]),
    ], end=dict(img=(SCAL, 12.0), g=(1305, 280))),
  'slfirst': dict(jc=True, top="Silky tried Gentle Monster's intelligent eyewear for the first time", music=('goodbye.mp3', 0.12),
    scenes=[
      V(SFIRST, 12.15, 13.85, hl={'intelligent': G}, fx=[('tint', 0, '#3BE83B'), ('punch', 'intelligent'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      V(SFIRST, 30.2, 32.7, hl={'blue': C, 'frame': Y}, fx=[('punch', 'blue')]),
      V(SFIRST, 37.45, 40.1, fix={39.4: 'tint'}, hl={'never': R, 'tint': C}, fx=[('punch', 'tint')]),
      V(SFIRST, 44.7, 46.45, hl={'indoor': G, 'outdoor': Y, 'off': R}, fx=[('punch', 'outdoor'), ('sfx', 'off', 'r_correct.mp3', 0.3)]),
      V(SFIRST, 47.9, 49.0, hl={'like': P}, fx=[('punch', 'like'), ('tint', 'like', '#FF3BD4'), ('emoji', 'like', 'e_heart.png', 820, 1300, 200)]),
    ], end=dict(img=(SFIRST, 44.0), g=(1320, 405))),
  'lsweather': dict(jc=True, top="Lacy asked Gemini a question and Gentle Monster eyewear answered", music=('goodbye.mp3', 0.12),
    scenes=[
      V(LWEATH, 12.45, 14.95, hl={'sick': R, 'actually': Y}, fx=[('tint', 0, '#FF3030'), ('punch', 'sick'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      V(LWEATH, 2.05, 5.85, hl={'gemini': C, 'weather': Y}, fx=[('punch', 'weather')]),
      V(LWEATH, 10.3, 12.35, hl={'sunny': Y, '74': G}, fx=[('punch', '74'), ('sfx', '74', 'r_correct.mp3', 0.3)]),
      V(LWEATH, 15.0, 17.6, hl={'side': G}, fx=[('punch', 'side')]),
      V(LWEATH, 17.6, 19.9, hl={'date': Y, 'gemini': C}, fx=[('punch', 'date')]),
      V(LWEATH, 20.35, 22.5, hl={'stable': P}, fx=[('punch', 'stable'), ('tint', 'stable', '#FFE14A'), ('emoji', 'stable', 'e_laugh.png', 820, 1300, 200), ('sfx', 'stable', 'r_huh.mp3', 0.3)]),
    ], end=dict(img=(LWEATH, 13.5), g=(1268, 317))),
  'lsmusic': dict(jc=True, top="Lacy testing Gentle Monster's intelligent eyewear live", music=('goodbye.mp3', 0.12),
    scenes=[
      V(LMUSIC, 10.85, 12.85, hl={'headphones': G}, fx=[('tint', 0, '#3BE83B'), ('punch', 'headphones'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      V(LMUSIC, 4.4, 7.4, hl={'gosh': P, "can't": R}, fx=[('punch', 'hear')]),
      V(LMUSIC, 25.5, 29.25, hl={'music': C, 'talking': Y}, fx=[('punch', 'music')]),
      V(LMUSIC, 29.7, 31.05, hl={'pause': R, 'touch': G}, fx=[('punch', 'pause'), ('sfx', 'pause', 'r_correct.mp3', 0.3)]),
      V(LMUSIC, 31.3, 32.95, hl={'anymore': R}, fx=[('punch', 'anymore'), ('tint', 'anymore', '#FF3030'), ('emoji', 'anymore', 'e_skull.png', 820, 1300, 200), ('sfx', 'anymore', 'r_fah.mp3', 0.3)]),
    ], end=dict(img=(LMUSIC, 12.0), g=(914, 336))),
  'lsdaddy': dict(jc=True, top="Gentle Monster's intelligent eyewear made two languages feel like one", music=('goodbye.mp3', 0.12),
    scenes=[
      V(LDADDY, 24.45, 26.3, hl={'insane': R, 'crazy': P}, fx=[('tint', 0, '#FF3030'), ('punch', 'insane'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      V(LDADDY, 18.3, 20.35, hl={'xin': Y, 'zhao': Y}, fx=[('punch', 'Xin', 1)]),
      V(LDADDY, 23.03, 24.45, fix={23.02: ''}, hl={'full': G, 'conversation': G}, fx=[('punch', 'conversation'), ('sfx', 'conversation', 'r_correct.mp3', 0.3)]),
      V(LDADDY, 26.45, 28.98, hl={'puppy': P, 'saying': Y}, fx=[('punch', 'puppy', 1), ('tint', 'What', '#FFE14A'), ('sfx', 'What', 'r_huh.mp3', 0.3)]),
      V(LDADDY, 34.0, 38.0, hl={'daddy': R, 'works': G}, fx=[('punch', 'daddy'), ('emoji', 'daddy', 'e_skull.png', 820, 1300, 200), ('sfx', 'daddy', 'r_fah.mp3', 0.3), ('punch', 'works', 1)]),
    ], end=dict(img=(LDADDY, 24.0), g=(270, 315))),
  'lstarot': dict(jc=True, top="Lacy testing Gemini in Gentle Monster's intelligent eyewear", music=('goodbye.mp3', 0.12),
    scenes=[
      V(LTAROT2, 3.15, 6.75, hl={'opportunities': G, 'reevaluating': R}, fx=[('tint', 0, '#FF3030'), ('punch', 'reevaluating'), ('sfx', 0, 'r_huh.mp3', 0.3)]),
      V(LTAROT1, 4.35, 6.38, hl={'gemini': C, 'bad': Y}, fx=[('punch', 'gang')]),
      V(LTAROT1, 6.38, 9.72, hl={'cards': Y, 'x': R, '-ray': R, 'vision': R}, fx=[('punch', 'vision'), ('emoji', 'vision', 'e_laugh.png', 820, 1300, 200), ('sfx', 'vision', 'r_ayo.mp3', 0.3)]),
      V(LTAROT1, 16.0, 17.6, hl={'future': P}, fx=[('punch', 'future'), ('tint', 'future', '#FF3BD4')]),
      V(LTAROT3, 44.25, 47.1, hl={'deep': R, 'gemini': C}, fx=[('punch', 'deep'), ('punch', 'deep', 1), ('emoji', 'deep', 'e_skull.png', 820, 1300, 200), ('sfx', 'deep', 'r_fah.mp3', 0.3)]),
    ], end=dict(img=(LTAROT3, 45.5), g=(970, 261))),
  'adlive': dict(jc=True, top="Gentle Monster's intelligent eyewear just broke the language barrier", music=('goodbye.mp3', 0.12),
    scenes=[
      V(ALIVE, 33.82, 36.1, hl={'game': G, 'changing': G}, fx=[('tint', 0, '#3BE83B'), ('punch', 'changing'), ('sfx', 0, 'r_wow.mp3', 0.3)]),
      V(ALIVE, 23.5, 24.65, hl={'cool': C}, fx=[('punch', 'cool')]),
      V(ALIVE, 24.65, 28.45, hl={'live': Y, 'translation': G, 'sick': R}, fx=[('punch', 'sick'), ('sfx', 'sick', 'r_correct.mp3', 0.3)]),
      V(ALIVE, 28.45, 33.82, hl={'conversation': C, 'real': Y, 'time': Y, 'understand': G}, fx=[('punch', 'real'), ('punch', 'understand')]),
      V(ALIVE, 41.2, 42.4, hl={'dope': P}, fx=[('punch', 'dope', 1), ('tint', 'dope', '#FF3BD4'), ('emoji', 'dope', 'e_laugh.png', 820, 1300, 200)]),
    ], end=dict(img=(ALIVE, 35.0), g=(951, 306))),
  'jwdad': dict(jc=True, top="Jason hyping up Gentle Monster's intelligent eyewear", music=('goodbye.mp3', 0.12),
    scenes=[
      V(JDAD, 32.38, 33.45, hl={'dad': R}, fx=[('tint', 0, '#FF3030'), ('punch', 'dad'), ('sfx', 0, 'r_aww.mp3', 0.3)]),
      V(JDAD, 34.75, 35.5, hl={'trolling': Y}, fx=[('punch', 'trolling')]),
      V(JDAD, 36.05, 38.65, hl={'friend': G, 'any': C, 'time': C}, fx=[('punch', 'friend'), ('emoji', 'friend', 'e_heart.png', 820, 1300, 200), ('sfx', 'friend', 'r_correct.mp3', 0.3)]),
      V(JDAD, 41.15, 42.05, hl={'dad': R, 'call': G}, fx=[('punch', 'call'), ('tint', 'call', '#3BE83B')]),
      V(JDAD, 32.38, 35.5, hl={'dad': R, 'trolling': Y}, fx=[('punch', 'dad'), ('emoji', 'trolling', 'e_laugh.png', 820, 1300, 200)]),
    ], end=dict(img=(JDAD, 37.0), g=(895, 429))),
}


def words(src, a, b, fix):
    tx = json.load(open(os.path.join(FOOT, 'tx', os.path.basename(src) + '.json')))
    out = []
    for s in tx['segs']:
        for w0, w1, t in s['w']:
            if a - 0.05 <= w0 < b:
                t = fix.get(round(w0, 2), t.strip())
                if t:
                    out.append(dict(w=t, s=round((w0 - a) * FPS), e=round((max(w1, w0 + 0.2) - a) * FPS)))
    return out


# HQ (user 2026-12-13 "make the vids high quality"): the single view crops a 608 px strip of the 1080p source and
# blows it up 1.78x. Pre-scale the source to 3414x1920 with lanczos + a light luma-only sharpen (chroma untouched,
# so colours / saturation stay original) so the browser never upscales.
HQV = 'scale=3414:1920:flags=lanczos,unsharp=5:5:0.55:5:5:0.0,fps=30,format=yuv420p'


def pub(src, hq=False):
    name = ('lshq_' if hq else 'ls_') + os.path.basename(src) + '.mp4'
    dst = os.path.join(PUB, name)
    if not os.path.exists(dst):
        vid = ['-vf', HQV, '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-c:a', 'copy'] if hq else ['-c', 'copy']
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(FOOT, src + '.mp4'), *vid, dst], check=True)
    return name



def jumpcut(c):
    """user 2026-12-16 "better editing for virality": cut the dead air inside every scene (gap > 0.32 s between words),
    alternate 1.0 / 1.14 zoom on each jump cut so it reads as a punch, and send each fx to the sub-scene holding its word."""
    out = []
    for sc in c['scenes']:
        (src, t, x, y, z), b = sc['a'], sc['b']
        fix = sc.get('fix', {})
        tx = json.load(open(os.path.join(FOOT, 'tx', os.path.basename(src) + '.json')))
        ws = [(w0, w1, fix.get(round(w0, 2), tt.strip())) for sg in tx['segs'] for w0, w1, tt in sg['w'] if t - 0.05 <= w0 < sc['end']]
        ws = [w for w in ws if w[2]]
        groups = [[ws[0]]] if ws else []
        for w in ws[1:]:
            if w[0] - min(groups[-1][-1][1], w[0]) > 0.32: groups.append([w])
            else: groups[-1].append(w)
        if len(groups) < 2:
            out.append(sc); continue
        cuts = []
        for j, g in enumerate(groups):
            a0 = t if j == 0 else max(g[0][0] - 0.06, groups[j - 1][-1][1])
            a1 = sc['end'] if j == len(groups) - 1 else min(g[-1][1] + 0.10, groups[j + 1][0][0] - 0.04)
            cuts.append((a0, a1, [w[2].lower() for w in g]))
        def where(word, nth=0):   # sub-scene index holding the nth word starting with `word`
            k = 0
            for j, (_, _, wl) in enumerate(cuts):
                for w in wl:
                    if w.startswith(word.lower()):
                        if k == nth: return j, sum(1 for v in wl[:wl.index(w)] if v.startswith(word.lower()))
                        k += 1
            return 0, 0
        subs = [dict(sc, fx=[], end=a1, a=(src, a0, x, (430 if j % 2 else y), (1.14 if j % 2 else z)), b=(b[0], a0) + tuple(b[2:]), jc=j > 0) for j, (a0, a1, _) in enumerate(cuts)]
        for f in sc.get('fx', []):
            if isinstance(f[1], str):
                nth = f[2] if f[0] == 'punch' and len(f) > 2 else 0
                j, n2 = where(f[1], nth)
                subs[j]['fx'].append((f[0], f[1], n2) + tuple(f[3:]) if f[0] == 'punch' and len(f) > 2 else f)
            else:
                subs[0]['fx'].append(f)
        for sb in subs:
            sb.pop('atrack', None); sb.pop('btrack', None)
        out += subs
    return dict(c, scenes=out)


def main(ids):
    p = os.path.join(ROOT, 'src', 'split.gen.json')
    gen = json.load(open(p)) if os.path.exists(p) else {}
    for k in ids:
        c = CLIPS[k]
        if c.get('jc'):   # bake the per-scene framing in before splitting into jump cuts
            t0 = json.load(open(os.path.join(ROOT, 'split_track.json'))).get(k) if os.path.exists(os.path.join(ROOT, 'split_track.json')) else None
            if t0 and len(t0) == len(c['scenes']):
                c = dict(c, scenes=[dict(sc, a=(sc['a'][0], sc['a'][1], t[0][1]) + tuple(sc['a'][3:])) for sc, t in zip(c['scenes'], t0)])
            c = jumpcut(c)
        scenes = []
        for s in c['scenes']:
            (asrc, at, ax, ay, az), (bsrc, bt, bx, by, bz) = s['a'], s['b']
            dur = round((s['end'] - at) * FPS)
            ws = words(asrc, at, s['end'], s.get('fix', {}))
            for w in ws:
                hl = s.get('hl', {}); lw = w['w'].lower()
                col = hl.get(lw) or hl.get(''.join(ch for ch in lw if ch.isalnum() or ch == "'"))
                if col:
                    w['c'] = col
            def ref(r):
                if isinstance(r, int):
                    return r
                hits = [w for w in ws if w['w'].lower().startswith(r.lower())]
                return hits[0]['s'] if hits else 0
            fx = []
            for f in s.get('fx', []):
                kind, r = f[0], f[1]
                if kind == 'punch' and len(f) > 2:  # ('punch', word, nth)
                    hits = [w for w in ws if w['w'].lower().startswith(r.lower())]
                    fx.append(dict(kind='punch', at=hits[min(f[2], len(hits) - 1)]['s']))
                    continue
                d = dict(kind=kind, at=ref(r))
                if kind == 'tint': d['color'] = f[2]
                if kind == 'sfx': d.update(file=f[2], v=f[3])
                if kind == 'emoji': d.update(file=f[2], x=f[3], y=f[4], size=f[5])
                if kind == 'circle': d.update(x=f[2], y=f[3], r=f[4], dur=f[5])
                fx.append(d)
            tr = lambda m, t0: [[round((t - t0) * FPS), x] for t, x in sorted(m.items())] if m else None
            sc = dict(a=dict(src=pub(asrc, c.get('single', True) and not c.get('box', True)), t=at, x=ax, z=az, **({'y': ay} if ay else {})),
                      b=dict(src=pub(bsrc), t=bt, x=bx, z=bz, **({'y': by} if by else {})),
                      dur=dur, audio='a', words=ws, fx=fx)
            if s.get('jc'): sc['jc'] = True
            if tr(s.get('atrack'), at): sc['aTrack'] = tr(s['atrack'], at)
            if tr(s.get('btrack'), bt): sc['bTrack'] = tr(s['btrack'], bt)
            scenes.append(sc)
        e = c['end']
        img = f"ls_{k}_end.jpg"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(e['img'][1]), '-i', os.path.join(FOOT, e['img'][0] + '.mp4'), '-frames:v', '1', '-vf', 'scale=3414:1920:flags=lanczos,unsharp=5:5:0.55:5:5:0.0', '-q:v', '1', os.path.join(PUB, img)], check=True)
        if 'g' in e:   # glasses at source (gx, gy): aim crop on them, arrow tip just left, sob emoji above-right
            gx, gy = e['g']; K = 1920 / 1080; xc = int(min(1379, max(541, gx)))
            gxf, gyf = 540 + (gx - xc) * K, gy * K
            e = dict(e, x=xc, ax=int(gxf - 190 - 105), ay=int(gyf + 48), ex=int(gxf + 300), ey=int(gyf - 230), rot=0)
        elif 'ax' not in e:   # auto: glasses ~40 % down the biggest face; arrow tip just left of them, emoji above-right
            import cv2
            im = cv2.imread(os.path.join(PUB, img)); g = cv2.cvtColor(cv2.resize(im, (1920, 1080)), cv2.COLOR_BGR2GRAY)
            cc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            fs = sorted(cc.detectMultiScale(g, 1.1, 5, minSize=(60, 60)), key=lambda r: -r[2])
            fx_, fy_, fw_, fh_ = fs[0] if len(fs) else (e.get('x', 960) - 100, 300, 200, 200)
            K = 1920 / 1080; gy = (fy_ + 0.42 * fh_) * K
            e = dict(e, x=e.get('x', int(fx_ + fw_ / 2)), ax=int(540 - 0.5 * fw_ * K - 105), ay=int(gy + 48), ex=880, ey=int(max(300, gy - 230)), rot=0)
            print(k, 'end face', fs[0] if len(fs) else None)
        trk = json.load(open(os.path.join(ROOT, 'split_track.json'))).get(k) if os.path.exists(os.path.join(ROOT, 'split_track.json')) else None
        if trk and c.get('single', True) and len(trk) == len(scenes):  # single screen: face-tracked aim (haar every 0.5 s, smoothed)
            for sc, t in zip(scenes, trk):
                sc['a']['x'] = t[0][1]
                sc['aTrack'] = t[1:] or None
                if not sc['aTrack']: sc.pop('aTrack')
        style = c.get('style', 'deadzzz')   # user 2026-12-13: presets_used (Deadzzz) look, no grade / no saturation change
        if style == 'deadzzz':   # vipfx key-word colours
            DZC = {G: '#3BE83B', R: '#FF1A1A', Y: '#FFB020', P: '#E81CE8', C: '#2E9BFF'}
            for sc in scenes:
                for w in sc['words']:
                    if w.get('c'): w['c'] = DZC.get(w['c'], w['c'])
        gen[k] = dict(top=c['top'], scenes=scenes, music=list(c['music']), single=c.get('single', True), style=style, box=c.get('box', True),
                      end=dict(img=img, x=e['x'], ax=e['ax'], ay=e['ay'], ex=e['ex'], ey=e['ey'], rot=e['rot']))
        print(k, round(sum(s['dur'] for s in scenes) / FPS, 1), 's +2.2 end |', ' / '.join(' '.join(w['w'] for w in s['words']) for s in scenes))
    json.dump(gen, open(p, 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1:] or list(CLIPS))
