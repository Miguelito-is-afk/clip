// "Guess the fake millionaire" clip template (same look as ViralShort v4, data-driven): black frame, video box y 417–1494
// opening from a blown-out horizontal smear, Montserrat top line + 💀, one white word at a time (campaign rule), flat
// green/red tints, white blow-out, motion-streak cut, tracked red circle + italic name call-out, italic CTA, punch-ins.
// Black flash 2 v2: ~0.4 s of hard 2-frame steps (black / hard B&W / black / inverted / B&W) + 1.2× punch and shake —
// long enough to actually read on a phone (v1 was 6 single frames = 0.2 s and got lost).
import {loadFont} from '@remotion/fonts';
import React from 'react';
import {AbsoluteFill, Audio, Img, Loop, OffthreadVideo, Sequence, Series, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import GEN from './edits.gen.json';    // scene data per edit (planners write this)
import VP from './vp.cfg.json';          // VverPaldo edits
import SB from './sb.cfg.json';          // plan_sb2.py (vertical box) output
import JO from './jo.cfg.json';          // plan_jo.py / fulltrack.py output
import type {SceneConfig} from './clipData';

const MONT = 'Montserrat';
loadFont({family: MONT, url: staticFile('res/Montserrat-Black.woff2'), weight: '800'});
loadFont({family: 'Inter', url: staticFile('res/Inter-Bold.woff2'), weight: '700'});
loadFont({family: 'LemonMilk', url: staticFile('res/LEMONMILK-Bold.otf'), weight: '700'});
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BOX_TOP0 = 417, BOX_BOTTOM0 = 1494;
const GREEN = 'rgb(167,234,4)', RED = 'rgb(244,3,5)';
type Ref = [string, string?, number?];   // [scene] = scene start, [scene, word, nth] = that word
type Cfg = {style?: 'deadzzz'; capHl?: Record<string, string>; top: string; cta: string; label: string; track: Record<string, number[]>; calls: [number, number, string?][]; tints: [Ref, string][]; rizz: Ref[];
  punch: Ref[]; blowouts: Ref[]; blackFlash: Ref[]; streaks: Ref[]; music: number; loop?: boolean; ctaAt?: Ref; musicVol?: number; subBand?: [number, number]; blurOff?: [number, number][]; musicFile?: string; hl?: Record<string, string>; pushIn?: boolean; src?: string;
  teaser?: {a: number; b: number; x: number; z: number; y: number; until: Ref}; hardcut?: boolean;
  stamp?: {text: string; sub?: string; dur?: number; y?: number};   // batch 4 (analytics: 62% swiped in sec 1): huge price on frame 0, visible from the very first frame
  extras?: {at: Ref; kind: 'png' | 'ov' | 'sfx' | 'txt'; file: string; off?: number; color?: string; op?: number; v?: number; dur?: number; x?: number; y?: number; size?: number; sfx?: string; sv?: number}[]; cutSfx?: string;
  focus?: {x: number; y: number; r: number; dur: number}; sat?: number; raw?: boolean; ask?: {at: Ref; text: string}[]; progress?: boolean; popMid?: boolean; sub?: string; ctaEnd?: boolean;
  wm?: {file: string; x: number; y: number; w: number}; topY?: number; topStatic?: boolean; bg?: string; topColor?: string; topFont?: string; capSize?: number; fadeWhite?: number; capChunk?: number; capPill?: boolean; topFade?: number; top2?: {text: string; at: number; dur: number}; steady?: boolean; noFocus?: boolean; topPop?: Ref; topSize?: number; full?: boolean; bf?: number; capY?: number; srcVol?: number; noSkull?: boolean; fxOff?: boolean; origAudio?: boolean; whip?: boolean; capCycle?: boolean; vo?: {file: string; vol?: number}; sfxSwap?: Record<string, string>; boxTop?: number; boxBottom?: number};

export const EDITS: Record<string, Cfg> = {};
const V5_TRACKS: Record<string, Record<string, number[]>> = {};
Object.entries({...SB, ...JO, ...VP} as unknown as Record<string, {top: string; hl: Record<string, string>; cta: string; music: [string, number]; ctaAt: Ref; track: string; calls: [number, number, string][];
  tints: [Ref, string][]; rizz: Ref[]; punch: Ref[]; blowouts: Ref[]; blackFlash: Ref[]; streaks: Ref[]; src?: string; teaser?: Cfg['teaser']; hardcut?: boolean; extras?: Cfg['extras']; cutSfx?: string; wm?: Cfg['wm']; topY?: number; topStatic?: boolean; bg?: string; topColor?: string; topFont?: string; capSize?: number; fadeWhite?: number; capChunk?: number; capPill?: boolean; topFade?: number; top2?: {text: string; at: number; dur: number}; steady?: boolean; noFocus?: boolean; topPop?: Ref; topSize?: number; full?: boolean; bf?: number; capY?: number; srcVol?: number; noSkull?: boolean; fxOff?: boolean; trackData?: Record<string, number[]>; sat?: number; raw?: boolean; ask?: Cfg['ask']; progress?: boolean; popMid?: boolean; sub?: string; ctaEnd?: boolean; focus?: Cfg['focus']; origAudio?: boolean; whip?: boolean; capCycle?: boolean; vo?: Cfg['vo']; sfxSwap?: Record<string, string>; boxTop?: number; boxBottom?: number; stamp?: Cfg['stamp']}>).forEach(([id, a]) => {
  EDITS[id] = {stamp: a.stamp, style: (a as {style?: 'deadzzz'}).style, capHl: (a as {capHl?: Record<string, string>}).capHl, boxTop: a.boxTop, boxBottom: a.boxBottom, sfxSwap: a.sfxSwap, origAudio: a.origAudio, whip: a.whip, capCycle: a.capCycle, vo: a.vo, focus: a.focus, ctaEnd: a.ctaEnd, sub: a.sub, sat: a.sat, raw: a.raw, full: a.full, steady: a.steady, capChunk: a.capChunk, topStatic: a.topStatic, bg: a.bg, topColor: a.topColor, topFont: a.topFont, capSize: a.capSize, fadeWhite: a.fadeWhite, capPill: a.capPill, topFade: a.topFade, top2: a.top2, noFocus: a.noFocus, topPop: a.topPop, topSize: a.topSize, bf: a.bf, capY: a.capY, ask: a.ask, progress: a.progress, popMid: a.popMid, wm: a.wm, topY: a.topY, srcVol: a.srcVol, noSkull: a.noSkull, fxOff: a.fxOff, extras: a.extras, cutSfx: a.cutSfx, hardcut: a.hardcut, teaser: a.teaser, src: a.src, subBand: a.src ? [1, 0] : undefined, top: a.top, hl: a.hl, cta: a.cta, label: '', track: a.trackData ?? V5_TRACKS[a.track] ?? {}, music: a.music[1], musicFile: a.music[0], musicVol: (a as {musicVol?: number}).musicVol ?? 0.53, loop: !(a as {intro?: boolean}).intro, pushIn: true,
    ctaAt: a.ctaAt, calls: a.calls, tints: a.tints.map(([r, c]) => [r, c === 'G' ? GREEN : RED] as [Ref, string]), rizz: a.rizz, punch: a.punch,
    blowouts: a.blowouts, blackFlash: a.blackFlash, streaks: a.streaks};
});
export const framesOf = (id: string) => (GEN as unknown as Record<string, SceneConfig[]>)[id].reduce((a, s) => a + s.durationInFrames, 0);

const TINT = [0.21, 0.42, 0.62, 0.62, 0.62, 0.53, 0.35, 0.17];
// 0 black, 1 hard B&W, 2 inverted hard B&W, 3 colour (punch/shake settles) — 2 frames per step
const BF = [0, 0, 1, 1, 0, 0, 2, 2, 0, 1, 1, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3];
const WB = ['brightness(1.75) contrast(1.45) saturate(1.25)', 'brightness(1.85) contrast(1.5) saturate(1.25)', 'brightness(1.85) contrast(1.5) saturate(1.2)',
  'brightness(1.8) contrast(1.45) saturate(1.2)', 'brightness(1.7) contrast(1.4) saturate(1.2)', 'brightness(1.6) contrast(1.35) saturate(1.15)', '',
  'brightness(2.6) contrast(2.4) saturate(1.4)', 'brightness(2.6) contrast(2.4) saturate(1.4)', 'brightness(2.4) contrast(2.2) saturate(1.3)'];
const SWEAR = /^(fuck|shit|bitch|ass|asshole|damn|dick|pussy|cunt|nigg|bastard|motherfuck|bullshit)/i;
const star = (w: string) => w.replace(/[A-Za-z']+/g, (m) => SWEAR.test(m) ? m[0] + '*'.repeat(m.length - 1) : m);
// Deadzzz style (vipfx / SE presets): Lemon Milk Bold caps, same-colour neon glow, dark drop shadow, elastic pop-in per word.
const DZ = 'LemonMilk';
const dzGlow = (c: string) => `0 0 3px ${c}, 0 0 10px ${c}, 0 0 22px ${c}, 4px 3px 5px rgba(0,0,0,0.7)`;
const dzKey = (w: string) => w.toLowerCase().replace(/[^a-z0-9$%']/g, '');
const dzPop = (k: number) => interpolate(k, [0, 3, 6, 9], [1.39, 0.97, 1.03, 1], clamp);
const near = (list: number[], f: number, len: number) => list.map((t) => f - t).find((d) => d >= 0 && d < len);

const Callout: React.FC<{x: number; y: number; r: number; k: number; label: string}> = ({x, y, r, k, label}) => {
  const W = (r / 435) * 1920, lab = y - r - 95 > 45 ? y - r - 95 : y + r + 12;
  return <>
    <Img src={staticFile('res/arrow.png')} style={{position: 'absolute', left: x - (W * 749) / 1920, top: y - (W * 1120) / 1920, width: W, opacity: k, transform: `scale(${0.75 + 0.25 * k})`, transformOrigin: `${(749 / 1920) * 100}% ${(1120 / 1861) * 100}%`,
      filter: 'brightness(0) saturate(100%) invert(18%) sepia(98%) saturate(7000%) hue-rotate(355deg) drop-shadow(0 0 3px #fff)'}} />
    <div style={{position: 'absolute', left: Math.min(1080 - 300, Math.max(10, x - 130)), top: lab, fontFamily: MONT, fontWeight: 800, fontStyle: 'italic', fontSize: 50, color: '#FF2020', WebkitTextStroke: '6px #fff', paintOrder: 'stroke fill', opacity: k}}>{label}</div>
  </>;
};

export const Guess: React.FC<{edit: string}> = ({edit}) => {
  const cfg = EDITS[edit], SCENES = (GEN as unknown as Record<string, SceneConfig[]>)[edit];
  // full = whole 1080x1920 frame is video (no black bars); otherwise the boxed 16:9 layout
  const BOX_TOP = cfg.full ? 0 : cfg.boxTop ?? BOX_TOP0, BOX_BOTTOM = cfg.full ? 1920 : cfg.boxBottom ?? BOX_BOTTOM0, BOX_H = BOX_BOTTOM - BOX_TOP, K = BOX_H / 1080;
  const START = SCENES.reduce<Record<string, number>>((m, s, i) => { m[s.id] = i ? m[SCENES[i - 1].id] + SCENES[i - 1].durationInFrames : 0; return m; }, {});
  const END = SCENES.reduce((a, s) => a + s.durationInFrames, 0);
  const CUT = SCENES.find((s, i) => i > 0 && !s.id.startsWith('hook'));   // hard cut = first scene after the (possibly multi-part) hook
  const xat = (e: {at: Ref; off?: number}) => at(e.at) + (e.off ?? 0);
  const at = ([id, word, nth = 0]: Ref) => {
    if (!word) return START[id];
    const w = SCENES.find((s) => s.id === id)!.words.filter((x) => x.word.toLowerCase().startsWith(word.toLowerCase()))[nth];
    if (!w) throw new Error(`no word ${id}/${word}/${nth}`);
    return START[id] + w.startFrame;
  };
  const TINTS = cfg.tints.map(([r, c]) => [at(r), c] as const), RIZZ = cfg.rizz.map(at), PUNCH = cfg.punch.map(at), BLOW = cfg.blowouts.map(at),
    BLACK = cfg.blackFlash.map(at), STREAKS = cfg.streaks.map(at);
  const TK = Object.keys(cfg.track).map(Number);
  const track = (t: number) => { let best = -1, bd = 0.02; TK.forEach((k) => { const d = Math.abs(k - t); if (d < bd) { bd = d; best = k; } }); return best < 0 ? null : cfg.track[best.toFixed(2)]; };
  const callStarts = SCENES.flatMap((s) => cfg.calls.filter(([a]) => a >= s.videoStartSec - 0.01 && a < s.videoStartSec + s.durationInFrames / 30).map(([a]) => START[s.id] + Math.max(0, Math.round((a - s.videoStartSec) * 30)) + 2));

  // 60 fps renders (user 2026-11-23): all edit timing stays on a 30 fps grid (f), only playback/Sequences use real frames (x R)
  const {fps} = useVideoConfig(), R = fps / 30, f = Math.floor(useCurrentFrame() / R);
  // Black flash 2 on EVERY music beat for the whole video (goodbye.mp3: 89.1 BPM, first beat 0.139 s — scratchpad beats.py):
  // beat frame = pure black, +1 = hard B&W, then a 1.08x punch that settles in 6 frames. Big 22-frame version on key moments.
  // Black flash 2 (v3, per user): a see-through black flash every 0.2 s (6 frames) for the whole video, no zoom/shake.
  // Key moments (old big flash spots) get a slightly darker one.
  const bd = f % 3, big = near(BLACK, f, 18) !== undefined;
  const bfa = bd === 0 ? (cfg.bf ?? 0.04) : 0;   // constant 4 % every 0.1 s (user)

  const fi = cfg.loop ? 999 : f;   // loop edits skip the intro so the restart is invisible
  // whip transition on every cut (user: whoosh needs a visual): zoom punch + horizontal motion blur, -2..+5 frames around the cut
  const WHD = cfg.whip ? SCENES.slice(1).filter((s) => !s.id.includes('_')).map((s) => f - START[s.id]).find((d) => d >= -2 && d < 6) : undefined;
  const WBL = [24, 44, 64, 44, 26, 12, 5, 0], WZM = [1.03, 1.07, 1.12, 1.08, 1.04, 1.02, 1.01, 1];
  const hblur0 = fi < 16 && !cfg.noFocus ? interpolate(f, [0, 16], [46, 0], clamp) : (() => { const d = near(STREAKS, f, 4); return d === undefined ? 0 : [70, 48, 26, 8][d]; })();
  const hblur = Math.max(hblur0, WHD === undefined ? 0 : WBL[WHD + 2]);
  const filter = (() => {
    const p = cfg.raw ? [] as string[] : [`saturate(${cfg.sat ?? 1.3}) contrast(1.06)`];  // raw = no colour filters (effects only)
    if (hblur > 0) p.push('url(#hblur)');
    if (fi < 16 && !cfg.topStatic) p.push(`brightness(${interpolate(f, [0, 5, 10, 16], [2.5, 1.9, 1.3, 1], clamp)}) contrast(${interpolate(f, [0, 16], [0.75, 1], clamp)})`);
    const s = near(STREAKS, f, 4); if (s !== undefined) p.push(`brightness(${[1.5, 1.3, 1.15, 1.05][s]})`);
    const w = near(BLOW, f, WB.length); if (w !== undefined && WB[w]) p.push(WB[w]);
    if (cfg.hardcut && CUT) { const d = f - START[CUT.id]; if (d >= 0 && d < 3) p.push(['brightness(2.4) contrast(0.9)', 'brightness(1.6)', 'brightness(1.15)'][d]); }
    return p.join(' ');
  })();
  const pu = near(PUNCH, f, 12), punch = pu === undefined ? 1 : interpolate(pu, [0, 2, 12], [1.13, 1.11, 1], clamp);
  const bfZoom = 1;
  // constant slow push-in that restarts on every camera cut (never a still frame)
  const si0 = SCENES.findIndex((s) => f >= START[s.id] && f < START[s.id] + s.durationInFrames), sc0 = SCENES[Math.max(0, si0)], lf0 = f - START[sc0.id];
  const cr0 = sc0.crops ?? [[0, 0]], ci = cr0.filter(([t]) => t <= lf0).length - 1, shotA = cr0[Math.max(0, ci)][0], shotB = cr0[ci + 1]?.[0] ?? sc0.durationInFrames;
  const push = cfg.pushIn ? 1 + 0.06 * Math.min(1, (lf0 - shotA) / Math.max(1, shotB - shotA)) : 1;
  // steady (user 2026-11-22: "it keeps zooming in and out… never let that happen"): no whip/intro/punch/push zoom, no shake
  const zoom = cfg.steady ? 1 : (WHD === undefined ? 1 : WZM[WHD + 2]) * (fi < 19 ? interpolate(f, [0, 18], [1.14, 1], clamp) : 1) * Math.max(punch, bfZoom) * push;
  // hook text pops (1.12x -> 1, stays inside the frame) on frame 0 and again on the hook's audio peak word (cfg.topPop)
  const T2 = cfg.top2 ? Math.round(cfg.top2.at * fps) : -1, T2E = cfg.top2 ? T2 + Math.round(cfg.top2.dur * fps) : -1;
  const TOP = cfg.top2 && f >= T2 && f < T2E ? cfg.top2.text : cfg.top;
  const TP = [...(cfg.topStatic ? [] : [0]), ...(cfg.topPop ? [at(cfg.topPop)] : []), ...(cfg.top2 ? [T2, T2E] : [])], tpd = TP.map((t) => f - t).filter((d) => d >= 0 && d < 9).pop();
  const topPopK = tpd === undefined ? 1 : interpolate(tpd, [0, 3, 6, 8], [1.12, 0.98, 1.01, 1], clamp);
  const shake = cfg.steady ? 0 : pu === 0 ? 8 : pu === 1 ? -5 : 0;
  const IK = cfg.boxTop != null ? (BOX_BOTTOM - BOX_TOP) / 1077 : 1, IM = (BOX_TOP + BOX_BOTTOM) / 2, IO = (v: number) => cfg.boxTop != null ? IM + (v - 955.5) * IK : v;
  const top = cfg.full ? 0 : interpolate(fi, [0, 3, 6, 9, 12, 15, 18, 21, 24], [609, 573, 537, 504, 474, 450, 432, 420].map(IO).concat([BOX_TOP]), clamp);
  const bot = cfg.full ? 1920 : interpolate(fi, [0, 3, 6, 9, 12, 15, 18, 21, 24], [1308, 1341, 1377, 1410, 1434, 1458, 1479, 1491].map(IO).concat([BOX_BOTTOM]), clamp);
  const tint = TINTS.map(([t, c]) => [TINT[f - t], c] as const).find(([a]) => a !== undefined);

  // current scene (for crop + tracked call-out)
  const si = SCENES.findIndex((s) => f >= START[s.id] && f < START[s.id] + s.durationInFrames), sc = SCENES[Math.max(0, si)], lf = f - START[sc.id];
  // crop = [frame, centre x] or [frame, centre x, zoom, centre y] (speaker push-in on static multi-person shots)
  const crop = (sc.crops ?? [[0, sc.cropX]]).filter(([t]) => t <= lf).pop()! as number[];
  const cx = crop[1], cz = crop[2] ?? 1, cy = crop[3] ?? 540;
  const left = Math.min(0, Math.max(1080 - 1920 * K * cz, 540 - cx * K * cz)), vtop = Math.min(0, Math.max(BOX_H - BOX_H * cz, BOX_H / 2 - cy * K * cz)), tSrc = sc.videoStartSec + lf / fps;
  const call = cfg.calls.find(([a, b]) => tSrc >= a + 1 / 30 && tSrc < b), cp = call && track(tSrc);

  // caption word
  const words = SCENES.flatMap((s) => s.words.map((w) => ({...w, at: START[s.id] + w.startFrame, end: START[s.id] + w.endFrame, sceneEnd: START[s.id] + s.durationInFrames})));
  let wi = -1; words.forEach((w, j) => { if (f >= w.at) wi = j; });
  const word = wi >= 0 && f < words[wi].sceneEnd && f < Math.max(words[wi].end + (cfg.style === 'deadzzz' ? 8 : 0), words[wi].at + 2) ? words[wi] : null;
  // capChunk (viral refs 2026-11-22): 2-4 word phrase captions, the word being said in colour; chunk breaks at punctuation / scene change
  const CH: number[] = []; { let c = 0, n = 0; words.forEach((w, j) => { if (j > 0 && (n >= (cfg.capChunk ?? 1) || /[.,?!…]$/.test(words[j - 1].word) || words[j - 1].sceneEnd !== w.sceneEnd)) { c++; n = 0; } CH.push(c); n++; }); }
  const chunk = word && cfg.capChunk ? words.map((w, j) => ({...w, j})).filter((w) => CH[w.j] === CH[wi]) : null;
  const wk = word ? f - (chunk ? chunk[0].at : word.at) : 9;
  const ctaFrom = cfg.ctaEnd ? END - 45 : cfg.ctaAt ? at(cfg.ctaAt) : END - 75, ctaTo = cfg.ctaEnd ? END : cfg.ctaAt ? ctaFrom + 75 : END;

  // every effect carries the SFX the reference Shorts pair with it (sfxmatch on refs): call-out/rewind/white blow-out -> flash,
  // green tint -> rizz (riser 10 frames before), red tint / big black flash -> shock, punch-in -> pop. One sound per 5-frame window.
  const RAW: [string, number, number][] = [
    ...SCENES.filter((s) => (s as SceneConfig & {rewind?: unknown}).rewind).map((s): [string, number, number] => ['flash.mp3', START[s.id], 0.45]),
    ...callStarts.map((t): [string, number, number] => ['flash.mp3', t, 0.4]),
    ...(cfg.teaser ? [['shock.mp3', at(cfg.teaser.until), 0.55] as [string, number, number]] : []),
    ...(cfg.hardcut && CUT ? [[cfg.cutSfx ?? 'flash.mp3', START[CUT.id], 0.45] as [string, number, number]] : []),
    ...BLACK.map((t): [string, number, number] => ['shock.mp3', t, 0.5]),
    ...TINTS.filter(([, c]) => c === GREEN).map(([t]): [string, number, number] => ['rizz.mp3', t, 0.42]),
    ...RIZZ.map((t): [string, number, number] => ['rizz.mp3', t, 0.42]),
    ...TINTS.filter(([, c]) => c === RED).map(([t]): [string, number, number] => ['shock.mp3', t, 0.4]),
    ...BLOW.map((t): [string, number, number] => ['flash.mp3', t, 0.38]),
    ...TINTS.filter(([, c]) => c === GREEN).slice(0, 1).map(([t]): [string, number, number] => ['riser.mp3', t - 10, 0.3]),
    ...PUNCH.map((t): [string, number, number] => ['pop.mp3', t, 0.22]),
    ...(cfg.popMid ? STREAKS.map((t): [string, number, number] => ['s_whoosh.mp3', t, 0.4]) : []),
  ];
  const FX: [string, number, number][] = [];
  if (!cfg.fxOff) RAW.forEach((x) => { if (x[1] >= 0 && !FX.some((y) => Math.abs(y[1] - x[1]) < 5)) FX.push(x); });
  (cfg.extras ?? []).filter((e) => e.kind === 'sfx').forEach((e) => FX.push([e.file, xat(e), e.v ?? 0.45]));
  // every visual extra carries its own SFX; centre emoji pops always get the echo-pop
  (cfg.extras ?? []).filter((e) => e.kind !== 'sfx' && e.sfx).forEach((e) => FX.push([e.sfx!, xat(e), e.sv ?? 0.45]));
  // per-edit SFX swap (Jorho look: green tint -> swish, red tint silent, cut flash -> camera flash); '' drops the sound
  if (cfg.sfxSwap) for (let i = FX.length - 1; i >= 0; i--) { const m = cfg.sfxSwap[FX[i][0]]; if (m === '') FX.splice(i, 1); else if (m) FX[i] = [m, FX[i][1], FX[i][2]]; }
  if (cfg.popMid) (cfg.extras ?? []).filter((e) => e.kind === 'png' || e.kind === 'txt').forEach((e) => FX.push(['s_popecho.mp3', xat(e), 0.5]));
  const ASKS = (cfg.ask ?? []).map((q) => ({t: at(q.at), text: q.text})); ASKS.forEach((q) => FX.push(['s_ask.mp3', q.t, 0.5]));
  const askI = ASKS.map((q) => q.t).filter((t) => t <= f).length - 1, askAt = askI >= 0 ? ASKS[askI].t : -1;
  return <AbsoluteFill style={{backgroundColor: cfg.bg ?? '#000'}}>
    <svg width="0" height="0" style={{position: 'absolute'}}><filter id="hblur" x="-10%" y="0" width="120%" height="100%"><feGaussianBlur stdDeviation={`${hblur} 1.5`} /></filter></svg>
    <div style={{position: 'absolute', left: 0, top: BOX_TOP, width: 1080, height: BOX_H, overflow: 'hidden', clipPath: `inset(${top - BOX_TOP}px 0 ${BOX_BOTTOM - bot}px 0)`}}>
      <AbsoluteFill style={{transform: `translateX(${shake}px) scale(${zoom})`, filter}}>
        <Series>{SCENES.map((s) => <Series.Sequence key={s.id} durationInFrames={s.durationInFrames * R}>
          {(s as SceneConfig & {rewind?: [number, number]}).rewind ? Array.from({length: s.durationInFrames}, (_, i) => {
            // rewind scrub: one frame per output frame, sampled backwards from the hook's end to the story's start
            const [ra, rb] = (s as SceneConfig & {rewind: [number, number]}).rewind, t = ra + (rb - ra) * (i / Math.max(1, s.durationInFrames - 1));
            return <Sequence key={i} from={i} durationInFrames={1}><OffthreadVideo src={staticFile(cfg.src ?? 'source.mp4')} muted startFrom={Math.round(t * fps)} style={{position: 'absolute', top: 0, left: 540 - 960 * K, width: 1920 * K, height: BOX_H}} /></Sequence>;
          }) : (s as SceneConfig & {insert?: string}).insert ? <OffthreadVideo src={staticFile(`res/${(s as SceneConfig & {insert: string}).insert}`)} volume={0.9} style={{position: 'absolute', top: 0, left: 0, width: 1080, height: BOX_H, objectFit: 'contain', background: '#000'}} />
          : <OffthreadVideo src={staticFile(cfg.src ?? 'source.mp4')} volume={cfg.srcVol ?? 1} startFrom={Math.round(s.videoStartSec * fps)} style={{position: 'absolute', top: s === sc ? vtop : 0, left: s === sc ? left : 0, width: 1920 * K * (s === sc ? cz : 1), height: BOX_H * (s === sc ? cz : 1)}} />}
        </Series.Sequence>)}</Series>
        {!cfg.full && !(cfg.blurOff ?? []).some(([a, b]) => tSrc >= a && tSrc < b) && <div style={{position: 'absolute', left: -60, right: -60, maskImage: 'linear-gradient(to bottom, transparent, #000 18%)', WebkitMaskImage: 'linear-gradient(to bottom, transparent, #000 18%)', top: BOX_H * (cfg.subBand?.[0] ?? 0.9), height: BOX_H * (cfg.subBand?.[1] ?? 0.12), backdropFilter: 'blur(22px)', WebkitBackdropFilter: 'blur(22px)', background: 'rgba(0,0,0,0.08)'}} />}
        {call && cp && left + cp[0] * K < 1000 && <Callout x={left + cp[0] * K} y={cp[1] * K} r={Math.max(48, cp[2] * K * 1.35)} k={Math.min(1, (tSrc - call[0]) * 6)} label={call[2] ?? cfg.label} />}
      </AbsoluteFill>
      {cfg.focus && !cfg.noFocus && f < cfg.focus.dur && (() => { const F = cfg.focus!, k = interpolate(f, [0, F.dur - 8, F.dur], [1, 1, 0], clamp);
        const m = `radial-gradient(circle at ${F.x}px ${F.y}px, transparent ${F.r}px, #000 ${F.r + 90}px)`;
        return <AbsoluteFill style={{backdropFilter: `blur(${14 * k}px) brightness(${1 - 0.25 * k})`, WebkitBackdropFilter: `blur(${14 * k}px) brightness(${1 - 0.25 * k})`, maskImage: m, WebkitMaskImage: m}} />; })()}
      {tint && <AbsoluteFill style={{background: tint[1], opacity: tint[0], mixBlendMode: 'multiply'}} />}
      {bfa > 0 && <AbsoluteFill style={{background: '#000', opacity: bfa}} />}
      {(cfg.extras ?? []).filter((e) => e.kind === 'ov').map((e, i) => { const t0 = xat(e), d = e.dur ?? 34; return f >= t0 && f < t0 + d ?
        <AbsoluteFill key={'ov' + i} style={{mixBlendMode: 'screen', opacity: e.op ?? 1}}><Sequence from={t0 * R} durationInFrames={d * R} layout="none"><OffthreadVideo src={staticFile(`res/${e.file}`)} muted style={{width: 1080, height: BOX_H, objectFit: (e as {fit?: 'cover' | 'contain'}).fit ?? 'cover'}} /></Sequence></AbsoluteFill> : null; })}
      {/* "WAIT FOR IT" teaser (replaces hook+rewind): payoff loops muted in a PiP from frame 0, then blasts full-screen into the real moment */}
      {cfg.teaser && (() => {
        const T = cfg.teaser!, until = at(T.until), len = Math.max(6, Math.round((T.b - T.a) * fps));
        if (f >= until + 8) return null;
        const k = f < until ? 0 : (f - until) / 8, W = 330, H = 400, sc = 1 + k * 2.2;
        const vw = 1920 * (H / 1080) * T.z, vl = W / 2 - T.x * (H / 1080) * T.z, vt = H / 2 - T.y * (H / 1080) * T.z;
        const pop = f < 6 ? interpolate(f, [0, 6], [0.4, 1], clamp) : 1;
        return <div style={{position: 'absolute', right: 26, top: 26, width: W, height: H, transform: `scale(${sc * pop}) translate(${-k * 120}px, ${k * 160}px)`, transformOrigin: '70% 30%', opacity: 1 - k}}>
          <div style={{position: 'absolute', inset: 0, borderRadius: 22, overflow: 'hidden', border: '6px solid #FF2A2A', boxShadow: '0 8px 30px rgba(0,0,0,0.6)', background: '#000'}}>
            <Loop durationInFrames={len}><OffthreadVideo src={staticFile(cfg.src ?? 'source.mp4')} muted startFrom={Math.round(T.a * fps)} style={{position: 'absolute', left: Math.min(0, Math.max(W - vw, vl)), top: Math.min(0, Math.max(H - H * T.z, vt)), width: vw, height: H * T.z}} /></Loop>
          </div>
          <div style={{position: 'absolute', left: -20, right: -20, bottom: -54, textAlign: 'center', fontFamily: MONT, fontWeight: 800, fontStyle: 'italic', fontSize: 38, color: '#FFE14A', WebkitTextStroke: '6px #000', paintOrder: 'stroke fill', transform: `rotate(-3deg) scale(${1 + 0.06 * Math.sin(f / 4)})`}}>WAIT FOR IT 👀</div>
        </div>;
      })()}
      {/* thin progress bar (finish-the-video pull) */}
      {(cfg.teaser || cfg.progress) && <div style={{position: 'absolute', left: 0, bottom: 0, height: 9, width: `${(100 * f) / END}%`, background: '#FF2A2A', boxShadow: '0 0 8px rgba(255,42,42,0.8)'}} />}
      {(sc as SceneConfig & {rewind?: [number, number]}).rewind && <AbsoluteFill style={{background: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.28) 0 3px, transparent 3px 7px)', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 170, color: '#fff', WebkitTextStroke: '8px #000', paintOrder: 'stroke fill', transform: `translateX(${-lf * 6}px)`, opacity: 0.92}}>◀◀</div>
      </AbsoluteFill>}
    </div>
    {cfg.style !== 'deadzzz' && !(cfg.stamp && f < (cfg.stamp.dur ?? 42)) && <div style={{position: 'absolute', left: 0, width: 1080, opacity: cfg.topFade ? interpolate(f, [cfg.topFade * 30 - 9, cfg.topFade * 30], [1, 0], clamp) : 1, ...(cfg.topY ? {top: cfg.topY} : {bottom: 1920 - top + 3}), display: 'flex', justifyContent: 'center'}}>
      <div style={{fontFamily: cfg.topFont ?? MONT, fontWeight: 700, fontSize: cfg.topSize ?? 58, lineHeight: `${Math.round((cfg.topSize ?? 58) * 1.12)}px`, color: 'white', textAlign: 'center', maxWidth: 940, transform: `scale(${topPopK})`, ...(cfg.topY ? {WebkitTextStroke: '7px #000', paintOrder: 'stroke fill', textShadow: '0 3px 8px rgba(0,0,0,0.7)'} : {})}}>
        {TOP.split(' ').slice(0, -1).map((w, i) => <span key={i} style={{color: cfg.hl?.[w] ?? (TOP === cfg.top ? (cfg.topColor ?? 'white') : '#FFE14A')}}>{w} </span>)}<span style={{whiteSpace: 'nowrap', color: cfg.hl?.[TOP.split(' ').pop()!] ?? (TOP === cfg.top ? (cfg.topColor ?? 'white') : '#FFE14A')}}>{TOP.split(' ').pop()}{!cfg.noSkull && <Img src={staticFile('res/skull.png')} style={{width: 50, height: 50, verticalAlign: '-6px', marginLeft: 4}} />}</span>
      </div>
    </div>}
    {cfg.style === 'deadzzz' && <div style={{position: 'absolute', left: 40, width: 1000, bottom: 1920 - top + 14, display: 'flex', justifyContent: 'center', transform: `scale(${dzPop(f) * topPopK})`}}>
      <div style={{fontFamily: DZ, fontWeight: 700, fontSize: cfg.topSize ?? 50, lineHeight: 1.18, letterSpacing: '0.05em', textTransform: 'uppercase', textAlign: 'center', color: '#fff'}}>
        {TOP.split(' ').map((w, i) => { const c = cfg.hl?.[w] ?? '#FFFFFF'; return <span key={i} style={{color: c, textShadow: dzGlow(c === '#FFFFFF' ? 'rgba(255,255,255,0.75)' : c)}}>{w} </span>; })}
      </div>
    </div>}
    {cfg.popMid && (cfg.extras ?? []).filter((e) => e.kind === 'png' || e.kind === 'txt').map((e, i) => { const t0 = xat(e), d = e.dur ?? 30, k = f - t0; if (k < 0 || k >= d) return null;
      // small -> big pop in the middle of the box, a little see-through, with 3 expanding echo rings of the same emoji
      const grow = (q: number) => interpolate(q, [0, 7, 10, 13], [0.15, 1.12, 0.96, 1], clamp), sz = e.size ?? 300, fade = k > d - 7 ? (d - k) / 7 : 1;
      const cx = e.x ?? 540, cy = e.y ?? (e.kind === 'txt' ? 800 : 1280);
      const img = (q: number, s: number, o: number, key: string) => e.kind === 'txt'
        ? <div key={key} style={{position: 'absolute', left: (e as {flat?: boolean}).flat ? 90 : 0, width: (e as {flat?: boolean}).flat ? 840 : 1080, top: cy - (e.size ?? 150) / 2, textAlign: 'center', fontFamily: MONT, fontWeight: 900, fontSize: e.size ?? 150, lineHeight: 1, color: e.color ?? '#58EE28', WebkitTextStroke: '10px #000', paintOrder: 'stroke fill', opacity: key === 'm' ? 1 : o, transform: (e as {flat?: boolean}).flat ? `scale(${Math.min(1, s)})` : `scale(${s}) rotate(-4deg)`, ...((e as {flat?: boolean}).flat ? {lineHeight: 1.15, WebkitTextStroke: '8px #000'} : {}), ...((e as {italic?: boolean}).italic ? {fontStyle: 'italic', fontWeight: 800} : {})}}>{e.file}</div>
        : <Img key={key} src={staticFile(`res/${e.file}`)} style={{position: 'absolute', left: cx - sz / 2, top: cy - sz / 2, width: sz, height: sz, objectFit: 'contain', opacity: o, transform: `scale(${s})`}} />;
      return <React.Fragment key={'pm' + i}>{((e as {flat?: boolean}).flat ? [] : [3, 2, 1]).map((j) => { const q = k - 2 * j; if (q < 0) return null; const ek = Math.min(1, (k - 2 * j) / 12);
        return img(q, grow(q) * (1 + 0.3 * j * ek), [0, 0.6, 0.42, 0.28][j] * (1 - ek) * fade, 'e' + j); })}
        {img(k, grow(k) * (1 + 0.03 * Math.sin(k / 2.5)), 0.82 * fade, 'm')}</React.Fragment>; })}
    {!cfg.popMid && (cfg.extras ?? []).filter((e) => e.kind === 'png').map((e, i) => { const t0 = xat(e), d = e.dur ?? 36, k = f - t0; if (k < 0 || k >= d) return null;
      const sc = k < 6 ? interpolate(k, [0, 3, 6], [0.2, 1.25, 1], clamp) : 1, op = k > d - 6 ? (d - k) / 6 : 1, sz = e.size ?? 210;
      return <Img key={'png' + i} src={staticFile(`res/${e.file}`)} style={{position: 'absolute', left: (e.x ?? 800) - sz / 2, top: (e.y ?? 880) - sz / 2, width: sz, height: sz, objectFit: 'contain', opacity: op, transform: `scale(${sc}) rotate(${8 * Math.sin(k / 3)}deg)`, filter: 'drop-shadow(0 6px 10px rgba(0,0,0,0.5))'}} />; })}
    {word && (word as {spk?: string}).spk && <div style={{position: 'absolute', left: 0, width: 1080, top: 985, textAlign: 'center'}}><span style={{fontFamily: MONT, fontWeight: 800, fontSize: 34, color: '#fff', background: (word as {spk?: string}).spk === 'HER' ? '#FF4F9A' : (word as {spk?: string}).spk === 'HIM' ? '#2F8CFF' : '#F28C28', borderRadius: 10, padding: '2px 14px'}}>{(word as {spk?: string}).spk}</span></div>}
    {word && cfg.style === 'deadzzz' && <div style={{position: 'absolute', left: 50, width: 980, top: (cfg.capY ?? 1060) - 10, textAlign: 'center', fontFamily: DZ, fontWeight: 700, fontSize: cfg.capSize ?? 58, lineHeight: 1.2, letterSpacing: '0.05em', textTransform: 'uppercase'}}>
      {(chunk ?? [{...word, j: wi}]).filter((w) => w.j <= wi).map((w) => { const k = f - w.at, c = cfg.capHl?.[dzKey(w.word)] ?? '#FFFFFF';
        return <span key={w.j} style={{display: 'inline-block', margin: '0 0.22em', color: c, textShadow: dzGlow(c === '#FFFFFF' ? 'rgba(255,255,255,0.75)' : c), transform: `scale(${dzPop(k)})`, opacity: Math.min(1, (k + 1) / 2), filter: k < 2 ? 'blur(2px)' : undefined}}>{star(w.word)}</span>; })}
    </div>}
    {word && cfg.style !== 'deadzzz' && <div style={{position: 'absolute', left: 0, width: 1080, top: cfg.capY ?? 1060, textAlign: 'center', ...(wk < 2 ? {transform: `scaleX(${wk === 0 ? 1.35 : 1.15})`, filter: `blur(${wk === 0 ? 5 : 2.5}px)`, opacity: 0.85} : {})}}>
      <span style={cfg.capCycle ? {fontFamily: MONT, fontWeight: 900, fontSize: cfg.capSize ?? (cfg.capChunk ? 64 : 80), ...(cfg.capChunk ? {display: 'inline-block', maxWidth: 900, lineHeight: 1.15} : {}), ...(cfg.capPill ? {background: 'rgba(0,0,0,0.62)', borderRadius: 22, padding: '8px 26px 12px', WebkitTextStroke: '12px #000'} : {}), color: ['#2EE8F2', '#3BE83B', '#FFE14A', '#FFFFFF'][wi % 4], WebkitTextStroke: '10px #000', paintOrder: 'stroke fill', textShadow: '0 4px 10px rgba(0,0,0,0.75)', textTransform: 'uppercase'} : {fontFamily: MONT, fontWeight: 800, fontSize: 68, color: '#FFFFFF', WebkitTextStroke: '7px #000', paintOrder: 'stroke fill', textShadow: '0 3px 8px rgba(0,0,0,0.7)'}}>{chunk ? chunk.map((w) => <span key={w.j} style={{color: w.j === wi ? '#3BE83B' : '#FFFFFF'}}>{star(w.word)} </span>) : star(word.word)}</span>
    </div>}
    {(cfg.ctaEnd || (f >= ctaFrom && f < ctaTo)) && <div style={{position: 'absolute', left: 0, width: 1080, top: cfg.ctaEnd ? 1745 : 1250, textAlign: 'center', fontFamily: MONT, fontWeight: 800, fontStyle: 'italic', fontSize: 42, color: '#fff', WebkitTextStroke: '5px #000', paintOrder: 'stroke fill', opacity: cfg.ctaEnd ? 0.8 : Math.min(1, (f - ctaFrom) / 5), ...(cfg.ctaEnd ? {fontSize: 34} : {})}}>{cfg.cta}</div>}
    {cfg.sub && <div style={{position: 'absolute', left: 30, right: 30, top: 1512, textAlign: 'center', fontFamily: MONT, fontWeight: 800, fontStyle: 'italic', fontSize: 40, lineHeight: '48px', color: '#FFE14A', WebkitTextStroke: '6px #000', paintOrder: 'stroke fill'}}>{cfg.sub}</div>}
    {askI >= 0 && (() => { const k = f - askAt, s = (askAt === 0 ? 1 : interpolate(k, [0, 5, 8, 11], [0.3, 1.12, 0.97, 1], clamp)) * (1 + 0.025 * Math.sin(k / 5));
      return <div style={{position: 'absolute', left: 0, width: 1080, top: (cfg.capY ?? 1060) - 150, display: 'flex', justifyContent: 'center', transform: `scale(${s})`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 18, background: '#fff', borderRadius: 26, padding: '16px 30px', boxShadow: '0 8px 24px rgba(0,0,0,0.6)', fontFamily: MONT, fontWeight: 800, fontSize: 50, color: '#111'}}>
          {ASKS[askI].text}
        </div></div>; })()}
    {cfg.stamp && f < (cfg.stamp.dur ?? 42) && (() => { const d = cfg.stamp!.dur ?? 42, k = f, out = k > d - 5 ? (d - k) / 5 : 1;
      // SOP 10 "Two lines max. Do not cover the card.": the price sits in the black band above the box and REPLACES the top line while it shows
      // (2 lines total), full size on frame 0, gentle pulse, then the normal top line takes over
      const s = 1 + 0.03 * Math.sin(k / 2.2), fs = Math.min(132, Math.round(1250 / cfg.stamp!.text.length));
      return <div style={{position: 'absolute', left: 0, width: 1080, top: 0, height: BOX_TOP, display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', opacity: out, transform: `scale(${s})`}}>
        <div style={{fontFamily: MONT, fontWeight: 900, fontSize: fs, lineHeight: 1, color: '#3BE83B', WebkitTextStroke: '10px #000', paintOrder: 'stroke fill', textShadow: '0 0 34px rgba(59,232,59,0.5)'}}>{cfg.stamp!.text}</div>
        {cfg.stamp!.sub && <div style={{fontFamily: MONT, fontWeight: 900, fontSize: 54, lineHeight: 1.1, marginTop: 6, color: '#FFE14A', WebkitTextStroke: '8px #000', paintOrder: 'stroke fill'}}>{cfg.stamp!.sub}</div>}
      </div>; })()}
    {/* campaign watermark: whole video, drawn last so nothing ever covers it */}
    {cfg.wm && <Img src={staticFile(`res/${cfg.wm.file}`)} style={{position: 'absolute', left: cfg.wm.x, top: cfg.wm.y, width: cfg.wm.w}} />}
    {cfg.fadeWhite && f < cfg.fadeWhite && <AbsoluteFill style={{background: '#fff', opacity: interpolate(f, [0, cfg.fadeWhite], [0.9, 0], clamp)}} />}
    {/* origAudio: campaign allows original audio only (no music, no SFX) */}
    {!cfg.origAudio && <Audio src={staticFile(`res/${cfg.musicFile ?? 'goodbye'}.mp3`)} startFrom={cfg.music * fps} volume={cfg.musicVol ?? 0.09} loop />}
    {cfg.vo && <Audio src={staticFile(`res/${cfg.vo.file}`)} volume={cfg.vo.vol ?? 1} />}
    {!cfg.origAudio && FX.map(([file, t, v], i) => <Sequence key={i} from={Math.max(0, t) * R}><Audio src={staticFile(`res/${file}`)} volume={v} /></Sequence>)}
  </AbsoluteFill>;
};
