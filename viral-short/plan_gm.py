"""Gentle Monster campaign planner (VverPaldo box, campaign-safe text).
usage: python3 plan_gm.py <spec.json> [--no-grade]
spec: [{id, src, tx, top, scenes: [{id, a, b, crops?: [[t, cx, z?, cy?]], subs?: [[t0, t1, text]]}],
        punch?, tints?, blowouts?, extras?, fix?: {old: new}, music?, musicVol?}]
 - a/b are seconds in the source file; scene ids starting with 'hook' are the payoff shown first.
 - words come from the whisper transcript (tx); subs replace them inside [t0, t1] (translations, misheard lines).
 - banned words (AI, smart/AI glasses) never reach the screen: the campaign rejects them.
Writes public/gm_<id>.mp4 (trimmed + graded source), src/gm.cfg.json and src/edits.gen.json entries."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30
BANNED = re.compile(r"^(a\.?i\.?|ai's|smart|glasses?)$", re.I)   # 'glasses' only dropped next to smart/AI, see below

def words_for(tx, a, b, fix, subs):
    out = []
    ws = [w for s in tx for w in s['w']]
    for i, (s, e, t) in enumerate(ws):
        if s < a - 0.05 or s >= b: continue
        if any(t0 <= s < t1 for t0, t1, _ in subs): continue
        t = t.strip(); k = re.sub(r"[^a-z.']", '', t.lower())
        prev = re.sub(r"[^a-z.']", '', ws[i - 1][2].lower()) if i else ''
        if re.fullmatch(r"a\.?i\.?|ai's", k): continue
        if k.startswith('glass') and prev in ('smart', 'ai', 'a.i.'): continue
        if k == 'smart' and i + 1 < len(ws) and ws[i + 1][2].strip().lower().startswith('glass'): continue
        t = fix.get(t, fix.get(k, t))
        if not t: continue
        out.append({'word': t, 'startFrame': max(0, round((s - a) * FPS)), 'endFrame': max(1, round((min(e, b) - a) * FPS))})
    for t0, t1, text in subs:   # spread the line over its time span, one word at a time
        ws_ = text.split(); n = len(ws_); d = (t1 - t0) / max(1, n)
        for j, w in enumerate(ws_):
            s = t0 + j * d
            if a <= s < b: out.append({'word': w, 'startFrame': round((s - a) * FPS), 'endFrame': round((s + d - a) * FPS)})
    out.sort(key=lambda w: w['startFrame'])
    for j in range(len(out) - 1): out[j]['endFrame'] = min(out[j]['endFrame'], out[j + 1]['startFrame']) or out[j]['startFrame'] + 1
    return out

def main():
    spec = json.load(open(sys.argv[1])); grade = '--no-grade' not in sys.argv
    cfgp, genp = f'{HERE}/src/gm.cfg.json', f'{HERE}/src/edits.gen.json'
    CFG = json.load(open(cfgp)) if os.path.exists(cfgp) else {}
    GEN = json.load(open(genp)) if os.path.getsize(genp) else {}
    for c in spec:
        lo = max(0, min(s['a'] for s in c['scenes']) - 0.5); hi = max(s['b'] for s in c['scenes']) + 0.5
        out = f'{HERE}/public/gm_{c["id"]}.mp4'
        if not os.path.exists(out):
            raw = out[:-4] + '_raw.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(lo), '-to', str(hi), '-i', c['src'], '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-c:a', 'aac', '-b:a', '192k', raw], check=True)
            if grade: subprocess.run([f'{HERE}/../tools/grade.sh', raw, out], check=True); os.remove(raw)
            else: os.rename(raw, out)
        tx = json.load(open(c['tx'])); fix = c.get('fix', {})
        scenes = []
        for s in c['scenes']:
            subs = s.get('subs', [])
            sc = {'id': s['id'], 'videoStartSec': round(s['a'] - lo, 3), 'durationInFrames': round((s['b'] - s['a']) * FPS),
                  'cropX': s.get('crops', [[0, 960]])[0][1], 'words': words_for(tx, s['a'], s['b'], fix, subs)}
            if 'crops' in s: sc['crops'] = s['crops']
            scenes.append(sc)
        GEN[c['id']] = scenes
        CFG[c['id']] = {'top': c['top'], 'hl': c.get('hl', {}), 'cta': '', 'music': [c.get('music', 'goodbye'), c.get('musicAt', 0)],
            'musicVol': c.get('musicVol', 0.1), 'intro': True, 'hardcut': len(scenes) > 1 and scenes[0]['id'].startswith('hook'),
            'cutSfx': 'flash.mp3', 'src': f'gm_{c["id"]}.mp4', 'ctaAt': None, 'track': '', 'calls': [],
            'tints': c.get('tints', []), 'rizz': [], 'punch': c.get('punch', []), 'blowouts': c.get('blowouts', []),
            'blackFlash': c.get('blackFlash', []), 'streaks': c.get('streaks', []), 'extras': c.get('extras', []),
            'noSkull': True, 'topY': c.get('topY', 215 if len(c['top']) <= 44 else 165), 'topSize': c.get('topSize', 64 if len(c['top']) <= 44 else 56), 'blurOff': [[0, 9999]]}
        print(c['id'], sum(s['durationInFrames'] for s in scenes) / FPS, 's')
    json.dump(CFG, open(cfgp, 'w'), indent=1); json.dump(GEN, open(genp, 'w'))

main()
