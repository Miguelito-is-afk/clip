"""Face-follow crops for plan_gm.py edits (box layout, ~1080 of 1915 px visible): YuNet face detection at 15 fps on
public/gm_<id>.mp4, largest face (or the one nearest the last pick), lazy camera with a dead zone, written as per-frame
[frame, cx] crops into src/edits.gen.json. Scenes with fixed 'crops' in the spec can be skipped with --keep <scene>.
usage: python3 gm_track.py <id> [--keep scene1,scene2] [--bias x]"""
import json, subprocess, sys, numpy as np, cv2
W, H, FPS, S = 480, 270, 15, 4.0; HALF = 541 / 1.0
eid = sys.argv[1]; keep = sys.argv[sys.argv.index('--keep') + 1].split(',') if '--keep' in sys.argv else []
gen = json.load(open('src/edits.gen.json')); cfg = json.load(open('src/gm.cfg.json'))
src = f'public/{cfg[eid]["src"]}'
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps={FPS},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); T = len(fr)
yn = cv2.FaceDetectorYN.create('models/yunet.onnx', '', (W, H), 0.6)   # opencv_zoo YuNet (models/ is gitignored)
det = []; last = 960.0
for im in fr:
    _, F = yn.detect(np.ascontiguousarray(im)); fs = [] if F is None else [f[:4] for f in F]
    fs = [f for f in fs if f[1] < H * 0.7]
    if fs:
        # biggest face wins, unless a similar-size face is close to the current pick (avoid ping-pong)
        big = max(f[2] for f in fs); cand = [f for f in fs if f[2] >= 0.7 * big]
        f = min(cand, key=lambda f: abs((f[0] + f[2] / 2) * S - last)); last = (f[0] + f[2] / 2) * S; det.append(last)
    else: det.append(np.nan)
xs = np.array(det); idx = np.arange(T); good = ~np.isnan(xs)
xs = np.interp(idx, idx[good], xs[good]) if good.any() else np.full(T, 960.0)
xs = np.array([np.median(xs[max(0, i - 4):i + 5]) for i in range(T)])
p = xs[0]; X = []; dz = 0.35 * HALF
for x in xs:
    if abs(x - p) > 0.85 * HALF: p = x                       # whip pan: jump
    elif abs(x - p) > dz: p += 0.2 * (x - p - np.sign(x - p) * dz)
    X.append(min(1920 - HALF, max(HALF, p)))
for s in gen[eid]:
    if s['id'] in keep: continue
    f0, n = round(s['videoStartSec'] * 30), s['durationInFrames']; crops = []
    for k in range(n):
        i = min(T - 1, round((f0 + k) * FPS / 30)); c = [k, int(X[i])]
        if not crops or abs(crops[-1][1] - c[1]) >= 4: crops.append(c)
    s['crops'] = crops; s['cropX'] = crops[0][1]
print(eid, 'frames', T, 'found', round(float(good.mean()), 2))
json.dump(gen, open('src/edits.gen.json', 'w'))
