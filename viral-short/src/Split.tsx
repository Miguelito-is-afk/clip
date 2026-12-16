// Split-screen meme edit (from the user's reference): two views stacked, white glow divider in the middle,
// captions sitting on the divider (heavy italic caps, coloured with same-colour glow, word-by-word build),
// approved line on top in green, hard colour tint flashes, white flashes on cuts, punch-ins, red circle call-outs,
// and the ending: spin/zoom-blur whip into a frozen, cooled-down frame with a red arrow + crying emoji.
import {loadFont} from '@remotion/fonts';
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import GEN from './split.gen.json';

loadFont({family: 'Montserrat', url: staticFile('res/Montserrat-Black.woff2'), weight: '800'});
loadFont({family: 'LemonMilk', url: staticFile('res/LEMONMILK-Bold.otf'), weight: '700'});
// Deadzzz (presets_used: vipfx texts / SE text_anim): Lemon Milk caps, 5 % spacing, same-colour neon glow, dark drop shadow, elastic pop 1.39 -> 1.
const dzGlow = (c: string) => `0 0 3px ${c}, 0 0 10px ${c}, 0 0 22px ${c}, 4px 3px 5px rgba(0,0,0,0.7)`;
const dzPop = (k: number) => interpolate(k, [0, 3, 6, 9], [1.39, 0.97, 1.03, 1], clamp);
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const MID = 960, GAP = 6, HALF = MID - GAP / 2;  // each half is 1080 x 957

type View = {src: string; t: number; x: number; y?: number; z?: number};
type Word = {w: string; s: number; e: number; c?: string};
type Fx = {at: number; kind: 'tint' | 'flash' | 'punch' | 'circle' | 'sfx' | 'emoji'; color?: string; file?: string; v?: number; x?: number; y?: number; r?: number; dur?: number; size?: number};
type Scene = {jc?: boolean; a: View; b: View; dur: number; audio: 'a' | 'b'; words: Word[]; fx?: Fx[]; aTrack?: [number, number][]; bTrack?: [number, number][]};
type Edit = {top: string; scenes: Scene[]; end: {img: string; x: number; y?: number; ax: number; ay: number; ex: number; ey: number; rot?: number}; music?: [string, number]; endSfx?: string; single?: boolean; style?: 'deadzzz'; box?: boolean};
const EDITS = GEN as unknown as Record<string, Edit>;
export const SPLIT_IDS = Object.keys(EDITS);
const WHIP = 9, END = 48;  // ending 1.6 s (was 2.2): fewer swipes before the end
// box mode (user ref: black bars top + bottom, video box in the middle): source shown ~1:1 (1077/1080), sharpest possible
const BT = 417, BB = 1494, BH = BB - BT, BK = BH / 1080;
// ending coords are authored for the full-height still (scale 1920/1080); map a point into the box
const bmap = (x: number, y: number): [number, number] => [540 + (x - 540) * BK / (1920 / 1080), BT + y * BK / (1920 / 1080)];
export const splitFrames = (id: string) => EDITS[id].scenes.reduce((n, s) => n + s.dur, 0) + END;

const PAL = ['#3BE83B', '#FFFFFF', '#FF2A2A', '#FFE14A', '#FF3BD4', '#2EE8F2'];

const Half: React.FC<{v: View; top: number; f: number; track?: [number, number][]; muted: boolean; h?: number; zz?: number}> = ({v, top, f, track, muted, h = HALF, zz}) => {
  let x = v.x;
  if (track) for (const [t, tx] of track) if (f >= t) x = tx;
  const z = zz ?? v.z ?? 1, S = (h / 1080) * z, W = 1920 * S, H = 1080 * S;
  const left = Math.min(0, Math.max(1080 - W, 540 - x * S));
  const tp = Math.min(0, Math.max(h - H, h / 2 - (h === 1920 ? 540 : v.y ?? 540) * S));
  return <div style={{position: 'absolute', top, left: 0, width: 1080, height: h, overflow: 'hidden', background: '#000'}}>
    <OffthreadVideo src={staticFile(v.src)} muted={muted} startFrom={Math.round(v.t * 30)} style={{position: 'absolute', left, top: tp, width: W, height: H}} />
  </div>;
};

const Caption: React.FC<{words: Word[]; f: number; ci: number; y?: number; dz?: boolean}> = ({words, f, ci, y = MID, dz}) => {
  // chunks of up to 3 words; a chunk shows from its first word until the next chunk starts
  const chunks: Word[][] = [];
  words.forEach((w, i) => { if (i % 3 === 0) chunks.push([]); chunks[chunks.length - 1].push(w); });
  const k = chunks.findIndex((c, i) => f >= c[0].s && (i === chunks.length - 1 ? f < c[c.length - 1].e + 12 : f < chunks[i + 1][0].s));
  if (k < 0) return null;
  const base = PAL[(ci + k) % PAL.length];
  if (dz) return <div style={{position: 'absolute', top: y - 40, left: 40, width: 1000, textAlign: 'center', fontFamily: 'LemonMilk', fontWeight: 700, fontSize: 60, lineHeight: 1.2, letterSpacing: '0.05em', textTransform: 'uppercase'}}>
    {chunks[k].filter((w) => f >= w.s).map((w, j) => { const kk = f - w.s, c = w.c ?? '#FFFFFF';
      return <span key={j} style={{display: 'inline-block', margin: '0 0.22em', color: c, textShadow: dzGlow(c === '#FFFFFF' ? 'rgba(255,255,255,0.75)' : c), transform: `scale(${dzPop(kk)})`, opacity: Math.min(1, (kk + 1) / 2), filter: kk < 2 ? 'blur(2px)' : undefined}}>{w.w}</span>; })}
  </div>;
  return <div style={{position: 'absolute', top: y - 46, left: 30, width: 1020, textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 800, fontStyle: 'italic', fontSize: 66, lineHeight: '78px', textTransform: 'uppercase', letterSpacing: '0.01em'}}>
    {chunks[k].filter((w) => f >= w.s).map((w, j) => {
      const col = w.c ?? base, p = interpolate(f - w.s, [0, 3, 6], [1.45, 0.94, 1], clamp);
      return <span key={j} style={{display: 'inline-block', margin: '0 9px', color: col, transform: `scale(${p}) skewX(-6deg)`, WebkitTextStroke: '10px #000', paintOrder: 'stroke fill', textShadow: `0 0 16px ${col}, 0 0 4px ${col}, 0 5px 10px rgba(0,0,0,0.9)`}}>{w.w}</span>;
    })}
  </div>;
};

const Ring: React.FC<{x: number; y: number; r: number; f: number}> = ({x, y, r, f}) => {
  const s = interpolate(f, [0, 5, 8], [1.8, 0.92, 1], clamp);
  return <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: '50%', border: '10px solid #E3121B', boxShadow: '0 0 22px #FF2020, inset 0 0 18px #FF2020', transform: `scale(${s})`}} />;
};

const Arrow: React.FC<{x: number; y: number; rot: number; f: number}> = ({x, y, rot, f}) => {
  const s = interpolate(f, [0, 5, 8], [0, 1.15, 1], clamp);
  return <svg width={240} height={240} viewBox="0 0 240 240" style={{position: 'absolute', left: x - 120, top: y - 120, transform: `rotate(${rot}deg) scale(${s})`, filter: 'drop-shadow(0 0 10px rgba(255,30,30,0.8)) drop-shadow(0 4px 6px rgba(0,0,0,0.7))'}}>
    <path d="M40 200 C 60 110, 120 70, 185 70" stroke="#000" strokeWidth={34} fill="none" strokeLinecap="round" />
    <path d="M40 200 C 60 110, 120 70, 185 70" stroke="#E3121B" strokeWidth={22} fill="none" strokeLinecap="round" />
    <path d="M160 30 L 225 72 L 160 112 Z" fill="#E3121B" stroke="#000" strokeWidth={8} strokeLinejoin="round" />
  </svg>;
};

export const Split: React.FC<{edit: string}> = ({edit}) => {
  const e = EDITS[edit];
  const f = useCurrentFrame();
  const total = e.scenes.reduce((n, s) => n + s.dur, 0);
  let acc = 0;
  const starts = e.scenes.map((s) => { const a = acc; acc += s.dur; return a; });
  const si = Math.max(0, starts.filter((a) => a <= Math.min(f, total - 1)).length - 1);
  const sc = e.scenes[si], lf = Math.min(f, total - 1) - starts[si];
  const fx = sc.fx ?? [];
  // punch-in: last punch within 8 frames
  const pu = fx.filter((x) => x.kind === 'punch' && lf >= x.at && lf < x.at + 8).pop();
  const punch = (pu ? interpolate(lf - pu.at, [0, 2, 8], [1, 1.09, 1.02], clamp) : 1) * (e.box ? 1 + 0.035 * lf / sc.dur : 1);  // + slow push-in per shot
  // ending whip: last WHIP frames of the story spin + zoom + blur
  const wk = interpolate(f, [total - WHIP, total], [0, 1], clamp);
  const ending = f >= total;
  const ef = f - total;
  const dz = e.style === 'deadzzz', bx = !!e.box;
  const vTop = bx ? BT : 0, vH = bx ? BH : 1920;  // video area
  // ending marks: arrow tip sits at (ax+105, ay-48); keep the tip on the glasses after mapping
  const [tx, ty] = bx ? bmap(e.end.ax + 105, e.end.ay - 48) : [e.end.ax + 105, e.end.ay - 48];
  const [ax, ay] = [tx - 105, ty + 48];
  const [ex, ey] = bx ? (([x, y]) => [x, Math.max(BT + 110, y)])(bmap(e.end.ex, e.end.ey)) : [e.end.ex, e.end.ey];
  return <AbsoluteFill style={{background: '#000'}}>
    {!ending && <div style={{position: 'absolute', top: vTop, left: 0, width: 1080, height: vH, overflow: 'hidden'}}><AbsoluteFill style={{transform: `scale(${punch * (1 + wk * 0.7)}) rotate(${wk * 28}deg)`, filter: wk > 0 ? `blur(${wk * 16}px)` : undefined}}>
      {e.scenes.map((s, i) => <Sequence key={i} from={starts[i]} durationInFrames={s.dur}>
        {e.single ? <Half v={s.a} top={0} f={f - starts[i]} track={s.aTrack} muted={false} h={vH} zz={bx ? s.a.z ?? 1 : 1} /> : <>
        <Half v={s.a} top={0} f={f - starts[i]} track={s.aTrack} muted={s.audio !== 'a'} />
        <Half v={s.b} top={MID + GAP / 2} f={f - starts[i]} track={s.bTrack} muted={s.audio !== 'b'} />
        </>}
      </Sequence>)}
      {!e.single && <div style={{position: 'absolute', top: MID - GAP / 2, left: 0, width: 1080, height: GAP, background: '#fff', boxShadow: '0 0 14px 3px rgba(255,255,255,0.9)'}} />}
      {fx.filter((x) => x.kind === 'circle' && lf >= x.at && lf < x.at + (x.dur ?? 30)).map((x, j) => <Ring key={j} x={x.x!} y={x.y!} r={x.r ?? 120} f={lf - x.at} />)}
      {fx.filter((x) => x.kind === 'emoji' && lf >= x.at && lf < x.at + (x.dur ?? 26)).map((x, j) => <Img key={j} src={staticFile(`res/${x.file}`)} style={{position: 'absolute', left: x.x! - (x.size ?? 200) / 2, top: (bx ? x.y! - 100 - BT : e.single ? x.y! - 380 : x.y!) - (x.size ?? 200) / 2, width: x.size ?? 200, transform: `scale(${interpolate(lf - x.at, [0, 4, 7], [0.3, 1.2, 1], clamp)})`}} />)}
    </AbsoluteFill></div>}
    {/* colour tint flashes: hold 4 frames, fade over 8 (clipped to the video area) */}
    <div style={{position: 'absolute', top: 0, left: 0, width: 1080, height: 1920, clipPath: bx ? `inset(${BT}px 0 ${1920 - BB}px 0)` : undefined}}>
    {!ending && fx.filter((x) => x.kind === 'tint' && lf >= x.at && lf < x.at + 12).map((x, j) => dz ? (lf < x.at + 7 ? <AbsoluteFill key={j} style={{background: '#fff', opacity: interpolate(lf - x.at, [0, 7], [0.85, 0], clamp)}} /> : null) : <AbsoluteFill key={j} style={{background: x.color, mixBlendMode: 'multiply', opacity: interpolate(lf - x.at, [0, 4, 12], [0.85, 0.75, 0], clamp)}} />)}
    {!ending && (lf < 6 && si > 0 && !sc.jc ? <AbsoluteFill style={{background: '#fff', opacity: interpolate(lf, [0, 6], [0.85, 0], clamp)}} /> : null)}
    {!ending && fx.filter((x) => x.kind === 'flash' && lf >= x.at && lf < x.at + 7).map((x, j) => <AbsoluteFill key={j} style={{background: '#fff', opacity: interpolate(lf - x.at, [0, 7], [0.9, 0], clamp)}} />)}
    </div>
    {!ending && wk === 0 && <Caption words={sc.words} f={lf} ci={si * 2} y={bx ? 1080 : e.single ? 1300 : MID} dz={dz} />}
    {/* ending: frozen frame, cooled + slow push-in, red arrow and crying emoji */}
    {ending && <div style={{position: 'absolute', top: 0, left: 0, width: 1080, height: 1920, overflow: 'hidden', clipPath: bx ? `inset(${BT}px 0 ${1920 - BB}px 0)` : undefined}}>
      <AbsoluteFill style={{transform: `scale(${interpolate(ef, [0, 8, END], [1.6, 1.04, 1.1], clamp)}) rotate(${interpolate(ef, [0, 8], [-18, 0], clamp)}deg)`, filter: dz ? `blur(${interpolate(ef, [0, 8], [14, 0], clamp)}px)` : `blur(${interpolate(ef, [0, 8], [14, 0], clamp)}px) saturate(0.55) brightness(1.05) contrast(1.05)`}}>
        <Img src={staticFile(e.end.img)} style={{position: 'absolute', height: vH, width: vH * 1920 / 1080, top: vTop, left: Math.min(0, Math.max(1080 - vH * 1920 / 1080, 540 - e.end.x * vH / 1080))}} />
        {!dz && <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(120,170,255,0.28), rgba(60,90,160,0.35))', mixBlendMode: 'soft-light'}} />}
        <div style={{position: 'absolute', top: vTop, left: 0, width: 1080, height: vH, boxShadow: 'inset 0 0 220px 40px rgba(0,0,0,0.55)'}} />
      </AbsoluteFill>
      {ef >= 10 && <Arrow x={ax} y={ay} rot={e.end.rot ?? 0} f={ef - 10} />}
      {ef >= 14 && <Img src={staticFile('res/e_sob.png')} style={{position: 'absolute', left: ex - 120, top: ey - 120, width: 240, transform: `scale(${interpolate(ef - 14, [0, 5, 8], [0.2, 1.2, 1], clamp)}) rotate(${Math.sin(ef / 4) * 6}deg)`}} />}
      {ef < 6 && <AbsoluteFill style={{background: '#fff', opacity: interpolate(ef, [0, 6], [0.8, 0], clamp)}} />}
    </div>}
    {/* progress bar along the bottom of the video box (retention) */}
    {bx && !ending && <div style={{position: 'absolute', top: BB - 8, left: 0, height: 8, width: 1080 * Math.min(1, f / total), background: '#FFFFFF', boxShadow: '0 0 10px rgba(255,255,255,0.9)'}} />}
    {/* approved on-screen line, whole video */}
    {dz ? <div style={{position: 'absolute', ...(bx ? {bottom: 1920 - BT + 16} : {top: 60}), left: 40, width: 1000, textAlign: 'center', fontFamily: 'LemonMilk', fontWeight: 700, fontSize: 46, lineHeight: 1.25, letterSpacing: '0.05em', textTransform: 'uppercase', color: '#FFFFFF', WebkitTextStroke: '6px #000', paintOrder: 'stroke fill', textShadow: dzGlow('rgba(255,255,255,0.75)'), transform: `scale(${dzPop(f)})`}}>{e.top}</div> :
    <div style={{position: 'absolute', top: 54, left: 40, width: 1000, textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 800, fontStyle: 'italic', fontSize: 50, lineHeight: '60px', textTransform: 'uppercase', color: '#3BE83B', WebkitTextStroke: '9px #000', paintOrder: 'stroke fill', textShadow: '0 0 14px #3BE83B, 0 4px 8px rgba(0,0,0,0.9)'}}>{e.top}</div>}
    {/* audio */}
    {e.music && <Audio src={staticFile(`res/${e.music[0]}`)} volume={e.music[1]} />}
    {e.scenes.map((s, i) => <React.Fragment key={'a' + i}>
      {i > 0 && !s.jc && <Sequence from={starts[i]} durationInFrames={20}><Audio src={staticFile('res/s_whoosh.mp3')} volume={0.35} /></Sequence>}
      {(s.fx ?? []).filter((x) => x.kind === 'sfx' || (x.kind !== 'sfx' && x.file?.endsWith('.mp3'))).map((x, j) => <Sequence key={j} from={starts[i] + x.at} durationInFrames={90}><Audio src={staticFile(`res/${x.file}`)} volume={x.v ?? 0.35} /></Sequence>)}
    </React.Fragment>)}
    <Sequence from={total - WHIP} durationInFrames={30}><Audio src={staticFile('res/r_swoosh.mp3')} volume={0.5} /></Sequence>
    <Sequence from={total + 10} durationInFrames={END}><Audio src={staticFile(`res/${e.endSfx ?? 'r_aww.mp3'}`)} volume={0.45} /></Sequence>
  </AbsoluteFill>;
};
