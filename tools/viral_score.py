"""Virality score (0-100) for a finished short, from the clip-picking rules in CLONE_PROMPT.md section 4.
A heuristic, not a prediction: it rewards what our refs do (payoff in the first second, hype/reaction words, loud peaks,
something new every ~2 s, 10-20 s length) and nothing else.
usage: python3 tools/viral_score.py <video> [more videos...]   (uses faster-whisper small.en for the words)
"""
import json, re, subprocess, sys
import numpy as np

HYPE = set('''oh god wait what bro no yo bang clip insane crazy never infinite worthy random nice knocked dead help please
lan nuggets mum hammer lightning slam bubble placed left heals drop whoa wow yes yeah f*** fuck damn'''.split())

def loudness(path):
    err = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    pts = [(float(t), float(m)) for t, m in re.findall(r't:\s*([0-9.]+).*?M:\s*(-?[0-9.]+)', err)]
    return np.array([p[0] for p in pts]), np.array([max(p[1], -70) for p in pts])

def cuts(path):
    err = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-vf', "select='gt(scene,0.28)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return [float(t) for t in re.findall(r'pts_time:([0-9.]+)', err)]

_model = None
def words(path):
    global _model
    from faster_whisper import WhisperModel
    if _model is None: _model = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4)
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    segs, _ = _model.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, word_timestamps=True, language='en', vad_filter=True)
    return [(w.start, w.word.strip().lower().strip('.,!?')) for s in segs for w in s.words]

def score(path):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout)
    t, m = loudness(path); med = np.median(m)
    ws = words(path); cs = cuts(path)
    # 1 hook (25): speech + a loud moment inside the first 1.5 s
    first = [w for s, w in ws if s < 1.5]
    hook = 10 * min(1, len(first) / 3) + 15 * float(np.clip((m[t < 1.5].max(initial=-70) - med) / 6, 0, 1))
    # 2 hype words (20): hype words per 10 s, 6+ = full
    hype = 20 * min(1, sum(w in HYPE for _, w in ws) / dur * 10 / 6)
    # 3 energy (20): loud peaks (>= median + 5 LU, 1 s apart) per 10 s, 4+ = full
    pk, last = 0, -9
    for tt, mm in zip(t, m):
        if mm >= med + 5 and tt - last > 1: pk += 1; last = tt
    energy = 20 * min(1, pk / dur * 10 / 4)
    # 4 pace (20): visual change about every 2 s (cuts per 10 s, 5 = full), plus talking density
    pace = 12 * min(1, len(cs) / dur * 10 / 5) + 8 * min(1, len(ws) / dur / 2.2)
    # 5 length (15): 10-20 s sweet spot
    length = 15 if 10 <= dur <= 20 else 15 * max(0, 1 - (dur - 20) / 20) if dur > 20 else 15 * dur / 10
    tot = hook + hype + energy + pace + length
    return {'file': path.split('/')[-1], 'score': round(tot), 'hook': round(hook), 'hype': round(hype), 'energy': round(energy),
            'pace': round(pace), 'length': round(length), 'dur': round(dur, 1)}

if __name__ == '__main__':
    res = [score(p) for p in sys.argv[1:]]
    for r in sorted(res, key=lambda r: -r['score']): print(json.dumps(r))
