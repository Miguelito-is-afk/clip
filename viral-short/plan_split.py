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


def pub(src):
    name = 'ls_' + os.path.basename(src) + '.mp4'
    dst = os.path.join(PUB, name)
    if not os.path.exists(dst):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(FOOT, src + '.mp4'), '-c', 'copy', dst], check=True)
    return name


def main(ids):
    p = os.path.join(ROOT, 'src', 'split.gen.json')
    gen = json.load(open(p)) if os.path.exists(p) else {}
    for k in ids:
        c = CLIPS[k]
        scenes = []
        for s in c['scenes']:
            (asrc, at, ax, ay, az), (bsrc, bt, bx, by, bz) = s['a'], s['b']
            dur = round((s['end'] - at) * FPS)
            ws = words(asrc, at, s['end'], s.get('fix', {}))
            for w in ws:
                col = s.get('hl', {}).get(w['w'].lower())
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
            sc = dict(a=dict(src=pub(asrc), t=at, x=ax, z=az, **({'y': ay} if ay else {})),
                      b=dict(src=pub(bsrc), t=bt, x=bx, z=bz, **({'y': by} if by else {})),
                      dur=dur, audio='a', words=ws, fx=fx)
            if tr(s.get('atrack'), at): sc['aTrack'] = tr(s['atrack'], at)
            if tr(s.get('btrack'), bt): sc['bTrack'] = tr(s['btrack'], bt)
            scenes.append(sc)
        e = c['end']
        img = f"ls_{k}_end.jpg"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(e['img'][1]), '-i', os.path.join(FOOT, e['img'][0] + '.mp4'), '-frames:v', '1', '-q:v', '2', os.path.join(PUB, img)], check=True)
        gen[k] = dict(top=c['top'], scenes=scenes, music=list(c['music']),
                      end=dict(img=img, x=e['x'], ax=e['ax'], ay=e['ay'], ex=e['ex'], ey=e['ey'], rot=e['rot']))
        print(k, round(sum(s['dur'] for s in scenes) / FPS, 1), 's +2.2 end |', ' / '.join(' '.join(w['w'] for w in s['words']) for s in scenes))
    json.dump(gen, open(p, 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1:] or list(CLIPS))
