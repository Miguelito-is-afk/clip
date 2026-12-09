// Deagzzz-shorts edit template (user's reference: gm2_please_v5.mp4, the Ohnepixel "please" clip).
// Split screen: facecam panel on top, gameplay panel below, thin white seam; captions sit on the seam in rotating deagzzz styles.
// Moments: full-cam zoom with a typed *callout*, B&W freeze of the game panel with *NO CONTEXT*-type slam, pixel hearts that drain,
// emoji pops, speed lines, punches, shakes, white flashes. Timeline + effects come from dg.gen.json (plan_dg.py).
import React from 'react';
import {AbsoluteFill, Audio, Freeze, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {DText, DStyle} from './deag/DText';
import GEN from './dg.gen.json';

// Lemon Milk is loaded in Guess.tsx (family 'LemonMilk')
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
type Crop = [number, number, number];   // centre x, centre y (1920x1080 source space), visible source width
type Seg = {src?: string; a: number; d: number; mode: 'split' | 'cam' | 'game'; cam?: Crop; game?: Crop; bw?: boolean; freeze?: boolean; push?: number};
type Cap = {f: number; d: number; style: DStyle; words: {text: string; at?: number}[]; accent?: number[]; y?: number; scale?: number};
type Fx = {f: number; kind: 'emoji' | 'lines' | 'shake' | 'flash' | 'punch' | 'hearts'; d?: number; file?: string; x?: number; y?: number; size?: number; n?: number; lose?: number[]};
type Edit = {src: string; srcVol?: number; seam?: number; music?: {file: string; from: number; vol: number}; segs: Seg[]; caps: Cap[]; fx: Fx[]; sfx: [string, number, number][]};
export const DG = GEN as unknown as Record<string, Edit>;
export const dgFrames = (id: string) => DG[id].segs.reduce((a, s) => a + s.d, 0);
const CAM: Crop = [215, 462, 372], GAME: Crop = [1010, 560, 1120];

const rnd = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// source video cropped into a W x H panel; zoom > 1 pushes in around the crop centre
const Panel: React.FC<{src: string; a: number; crop: Crop; W: number; H: number; zoom: number; bw?: boolean; freeze?: boolean}> = ({src, a, crop, W, H, zoom, bw, freeze}) => {
  const [cx, cy, vw0] = crop, vw = vw0 / zoom, k = W / vw;
  const vh = H / k, x0 = Math.min(Math.max(cx - vw / 2, 0), 1920 - vw), y0 = Math.min(Math.max(cy - vh / 2, 0), 1080 - vh);
  const v = <OffthreadVideo src={staticFile(src)} muted startFrom={Math.round(a * 30)} style={{position: 'absolute', left: -x0 * k, top: -y0 * k, width: 1920 * k, height: 1080 * k,
    filter: bw ? 'grayscale(1) contrast(1.45) brightness(1.08)' : undefined}} />;
  return <div style={{position: 'absolute', width: W, height: H, overflow: 'hidden'}}>{freeze ? <Freeze frame={0}>{v}</Freeze> : v}</div>;
};

// 7x6 pixel heart
const HEART = ['0110110', '1111111', '1111111', '0111110', '0011100', '0001000'];
const Heart: React.FC<{x: number; y: number; px: number; full: boolean}> = ({x, y, px, full}) => <g transform={`translate(${x} ${y})`}>
  {HEART.flatMap((r, j) => [...r].map((c, i) => c === '1' ? <rect key={`${i}-${j}`} x={i * px} y={j * px} width={px + 0.5} height={px + 0.5}
    fill={full ? (j === 1 && i === 1 ? '#ffb3b3' : j > 3 ? '#a00000' : '#ff1c1c') : (j > 3 ? '#262626' : '#3a3a3a')} /> : null))}
</g>;

const SpeedLines: React.FC<{x: number; y: number; f: number}> = ({x, y, f}) => {
  const s = Math.floor(f / 2);
  return <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>{[...Array(22)].map((_, i) => {
    const ang = (i / 22) * Math.PI * 2 + rnd(s * 7 + i) * 0.25, r0 = 170 + rnd(s * 13 + i) * 90, r1 = r0 + 70 + rnd(s * 3 + i) * 120;
    return <line key={i} x1={x + Math.cos(ang) * r0} y1={y + Math.sin(ang) * r0} x2={x + Math.cos(ang) * r1} y2={y + Math.sin(ang) * r1}
      stroke="#fff" strokeWidth={3 + rnd(s + i) * 5} strokeLinecap="round" opacity={0.85} style={{filter: 'drop-shadow(0 0 4px rgba(255,255,255,0.8))'}} />;
  })}</svg>;
};

export const Deag: React.FC<{edit: string}> = ({edit}) => {
  const e = DG[edit], f = useCurrentFrame(), SEAM = e.seam ?? 860;
  const starts = e.segs.reduce<number[]>((m, s, i) => [...m, i ? m[i - 1] + e.segs[i - 1].d : 0], []);
  const near = (kind: Fx['kind'], len: number) => e.fx.filter((x) => x.kind === kind).map((x) => f - x.f).find((d) => d >= 0 && d < len);
  const pd = near('punch', 9), punch = pd === undefined ? 1 : interpolate(pd, [0, 2, 8], [1.14, 1.1, 1], clamp);
  const shk = e.fx.find((x) => x.kind === 'shake' && f >= x.f && f < x.f + (x.d ?? 8));
  const sx = shk ? (rnd(f) - 0.5) * 26 : 0, sy = shk ? (rnd(f + 99) - 0.5) * 20 : 0;
  const fl = near('flash', 5), flash = fl === undefined ? 0 : [0.9, 0.6, 0.35, 0.15, 0.05][fl];
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${sx}px, ${sy}px)`}}>
      {e.segs.map((s, i) => {
        const lf = f - starts[i], z = punch * (1 + (s.push ?? 0.05) * interpolate(lf, [0, s.d], [0, 1], clamp));
        return <Sequence key={i} from={starts[i]} durationInFrames={s.d} layout="none">
          {s.mode === 'split' ? <>
            <div style={{position: 'absolute', top: 0}}><Panel src={s.src ?? e.src} a={s.a} crop={s.cam ?? CAM} W={1080} H={SEAM} zoom={z} /></div>
            <div style={{position: 'absolute', top: SEAM}}><Panel src={s.src ?? e.src} a={s.a} crop={s.game ?? GAME} W={1080} H={1920 - SEAM} zoom={z} bw={s.bw} freeze={s.freeze} /></div>
            <div style={{position: 'absolute', left: 0, top: SEAM - 3, width: 1080, height: 6, background: '#fff', boxShadow: '0 0 10px rgba(255,255,255,0.7)'}} />
          </> : <Panel src={s.src ?? e.src} a={s.a} crop={s.mode === 'cam' ? (s.cam ?? [205, 455, 172]) : (s.game ?? [960, 540, 608])} W={1080} H={1920} zoom={z} bw={s.bw} freeze={s.freeze} />}
        </Sequence>;
      })}
    </AbsoluteFill>
    {e.fx.filter((x) => x.kind === 'lines' && f >= x.f && f < x.f + (x.d ?? 20)).map((x, i) => <SpeedLines key={i} x={x.x ?? 540} y={x.y ?? 1300} f={f} />)}
    {e.fx.filter((x) => x.kind === 'hearts' && f >= x.f && f < x.f + (x.d ?? 60)).map((x, i) => {
      const n = x.n ?? 4, lost = (x.lose ?? []).filter((l) => f - x.f >= l).length, px = 9, w = 7 * px + 14;
      return <svg key={i} width={1080} height={200} style={{position: 'absolute', left: 0, top: 24}}>
        {[...Array(n)].map((_, j) => <Heart key={j} x={540 - (n * w) / 2 + j * w} y={10} px={px} full={j < n - lost} />)}
      </svg>;
    })}
    {e.fx.filter((x) => x.kind === 'emoji' && f >= x.f && f < x.f + (x.d ?? 40)).map((x, i) => {
      const k = f - x.f, sc = interpolate(k, [0, 3, 6, 9], [0.2, 1.25, 0.94, 1], clamp), bob = 6 * Math.sin(k / 4), sz = x.size ?? 150;
      const op = interpolate(k, [(x.d ?? 40) - 5, x.d ?? 40], [1, 0], clamp);
      return <Img key={i} src={staticFile(`res/${x.file}`)} style={{position: 'absolute', left: (x.x ?? 540) - sz / 2, top: (x.y ?? 760) - sz / 2 + bob, width: sz, height: sz, opacity: op,
        transform: `scale(${sc}) rotate(${6 * Math.sin(k / 5)}deg)`, filter: 'drop-shadow(0 6px 10px rgba(0,0,0,0.55))'}} />;
    })}
    {e.caps.map((c, ci) => [c, ci] as const).filter(([c]) => f >= c.f && f < c.f + c.d).map(([c, ci]) => {
      const seg = e.segs[starts.filter((s) => s <= f).length - 1];
      return <DText key={ci} id={`c${ci}`} style={c.style} words={c.words} accent={c.accent} t={f - c.f} dur={c.d} scale={c.scale ?? 1}
        y={c.y ?? (seg?.mode === 'split' ? SEAM : 806)} />;
    })}
    <AbsoluteFill style={{background: '#fff', opacity: flash}} />
    {e.segs.map((s, i) => <Sequence key={'a' + i} from={starts[i]} durationInFrames={s.d}><Audio src={staticFile(s.src ?? e.src)} startFrom={Math.round(s.a * 30)} volume={e.srcVol ?? 1} /></Sequence>)}
    {e.music && <Audio src={staticFile(`res/${e.music.file}`)} startFrom={Math.round(e.music.from * 30)} volume={e.music.vol} />}
    {e.sfx.map(([file, t, v], i) => <Sequence key={'s' + i} from={Math.max(0, t)}><Audio src={staticFile(`res/${file}`)} volume={v} /></Sequence>)}
  </AbsoluteFill>;
};
