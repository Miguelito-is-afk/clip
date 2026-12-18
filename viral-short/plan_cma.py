# Clip Ship brief: Mumford & Sons x Chris Stapleton "Here", live at the CMA Awards 2026 (approved Dropbox folder).
# VverPaldo square box, payoff hook first + hard cut, story in order, ends right before the hook so it loops.
# Brief rules: live audio only (origAudio=True: no music, no SFX), lowercase on-screen text from the brief's bank voice.
# No lyric captions: whisper can't hear the sung words reliably, and wrong lyrics would be misleading.
# Source: footage/cma/here.mp4 (1280x720). Scenes split on the broadcast's own camera cuts (tools/cuts.py 0.08).
# usage: python3 plan_cma.py [--only=id,id] [--no-excerpts]
import json, subprocess, sys
ONLY = [x for a in sys.argv if a.startswith('--only=') for x in a[7:].split(',')]
BOXT, BOXB = 417, 1494
AR = 1080 / (BOXB - BOXT)
SRC, SW, SH = '../footage/cma/here.mp4', 1280, 720
# CapCut 4K look, saturation / warmth eased: the stage is already deep red-orange
GRADE = ("format=gbrp,split[ga][gb];[gb]gblur=sigma=14[gg];[ga][gg]blend=all_mode=softlight:all_opacity=0.245,unsharp=5:5:1.2,"
         "eq=contrast=1.11:saturation=1.08,curves=all='0/0 0.25/0.23 0.75/0.77 1/1'")

# scenes: (id, a, b, crop centre x in source px)
CL = {
 'cmachorus': dict(scenes=[('hook', 106.37, 108.98, 800), ('hook_b', 108.98, 113.41, 700), ('main', 88.09, 96.0, 640), ('main_b', 96.0, 106.37, 600)],
   top="they did not have to go this hard on their cmas debut 😭", noSkull=True, hl={'hard': '#FF2A2A'}, ask="who hit harder, marcus or chris? 👇"),
 'cmachris': dict(scenes=[('hook', 81.65, 88.09, 560), ('main', 62.76, 69.70, 640), ('main_b', 69.70, 75.81, 620), ('main_c', 75.81, 81.65, 830)],
   top="chris stapleton and mumford on one stage is unfair to everyone else 😭", noSkull=True, hl={'unfair': '#FF2A2A'}, ask="rate this voice 1-10 👇"),
 'cmabridge': dict(scenes=[('hook', 128.40, 133.60, 860), ('main', 113.41, 117.05, 640), ('main_b', 117.05, 121.29, 600), ('main_c', 121.29, 128.40, 700)],
   top="the british invasion of nashville was not on my 2026 bingo card 😭", noSkull=True, hl={'nashville': '#58EE28'}, ask="would you go see this live? 🎟️"),
 'cmafinal': dict(scenes=[('hook', 175.58, 178.34, 824), ('hook_b', 178.34, 180.65, 595), ('hook_c', 180.65, 182.92, 600), ('main', 155.09, 158.29, 735),
                          ('main_b', 158.29, 162.80, 640), ('main_c', 162.80, 169.07, 815), ('main_d', 169.07, 172.77, 640), ('main_e', 172.77, 175.58, 810)],
   top="i'm officially naming the marcus mumford & chris stapleton duo mapleton", hl={'mapleton': '#58EE28'}, ask="better name than mapleton? 👇"),
}

gen = json.load(open('src/edits.gen.json')); CFG = json.load(open('src/sb.cfg.json'))
for eid, d in CL.items():
    scenes, t = [], 0.0
    for sid, a, b, cx in d['scenes']:
        n = round((b - a) * 30)
        scenes.append({'id': sid, 'videoStartSec': round(t, 3), 'durationInFrames': n, 'cropX': 960, 'crops': [[0, 960]], 'words': []}); t += n / 30
    gen[eid] = scenes
    print(eid, round(t, 1), 's |', ' / '.join(f"{s[0]} {s[1]}-{s[2]}" for s in d['scenes']))
    if '--no-excerpts' not in sys.argv and (not ONLY or eid in ONLY):
        cmd = ['ffmpeg', '-v', 'error', '-y']; fc = []; bw = round(1080 * AR)
        for i, (sid, a, b, cx) in enumerate(d['scenes']):
            dd = round((b - a) * 30) / 30; h = SH; w = round(h * AR); x = int(min(SW - w, max(0, cx - w / 2)))
            cmd += ['-ss', f'{a:.3f}', '-t', f'{dd:.4f}', '-i', SRC]
            fc.append(f'[{i}:v]fps=30,setpts=PTS-STARTPTS,crop={w}:{h}:{x}:0,scale={bw}:1080:flags=lanczos,'
                      + GRADE.replace('[ga]', f'[ga{i}]').replace('[gb]', f'[gb{i}]').replace('[gg]', f'[gg{i}]')
                      + f',format=yuv420p,pad=1920:1080:{(1920 - bw) // 2}:0:color=black,setsar=1,trim=duration={dd:.4f}[v{i}]')
            fc.append(f'[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dd:.4f}[a{i}]')
        k = len(d['scenes']); fc.append(''.join(f'[v{i}][a{i}]' for i in range(k)) + f'concat=n={k}:v=1:a=1[cv][ca]')
        subprocess.run(cmd + ['-filter_complex', ';'.join(fc), '-map', '[cv]', '-map', '[ca]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-g', '15',
                              '-c:a', 'aac', '-b:a', '256k', '-map_metadata', '-1', f'public/cma_{eid}.mp4'], check=True)
    ids = [s['id'] for s in scenes]; last = [x for x in ids if x.startswith('main')][-1]
    CFG[eid] = dict(top=d['top'], hl=d['hl'], src=f'cma_{eid}.mp4', cta='', ask=[{'at': [last], 'text': d['ask']}], track='none', calls=[], trackData={},
                    music=[], musicVol=0, tints=[], rizz=[], punch=[], blowouts=[], blackFlash=[], streaks=[], intro=True, hardcut=True,
                    sat=1.0, noFocus=True, loop=True, progress=False, srcVol=1, origAudio=True, extras=[], vo=None, capY=1060, noSkull=d.get('noSkull', False))
json.dump(gen, open('src/edits.gen.json', 'w')); json.dump(CFG, open('src/sb.cfg.json', 'w'), indent=1); print('cfg ok')
