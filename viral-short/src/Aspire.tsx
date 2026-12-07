// Aspire reference format (user's example clip, Dec 2026): 1080x1440 (3:4), video fills the frame with a tight face crop and a
// slow push-in per shot, the answer plays in order. Two-line question hook at the top for the first ~4 s (white + yellow),
// italic caps captions mid-frame built word by word (1-3 words), key words in colour with same-colour glow (gradients allowed:
// '#a>#b'), flat colour tints on key lines, Aspire logo centred low, and a dark outro card ("*TEXT*" + emoji + snow) after the
// last line. Data: ar.gen.json (scenes, crops in 1920x1080 source px, zoom relative to cover-fit) + ar.cfg.json (plan_ar.py).
import {loadFont} from '@remotion/fonts';
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, Series, interpolate, staticFile, useCurrentFrame} from 'remotion';
import GEN from './ar.gen.json';
import CFG from './ar.cfg.json';
import type {SceneConfig} from './clipData';

loadFont({family: 'Montserrat', url: staticFile('res/Montserrat-Black.woff2'), weight: '800'});
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const W = 1080, H = 1440, S0 = H / 1080;   // cover-fit scale of the 16:9 source
type Ref = [string, string?, number?];
type Scene = Omit<SceneConfig, 'crops'> & {crops: [number, number, number, number][]};
type Cfg = {src: string; hook: [string, string]; hookDur?: number; capHl: Record<string, string>; tints: [Ref, string][]; punch: Ref[];
  music: [string, number]; musicVol: number; end: {text: string; emoji: string; tail: number}; capY?: number};
export const AR = CFG as unknown as Record<string, Cfg>;
const SCN = GEN as unknown as Record<string, Scene[]>;
export const arFrames = (id: string) => SCN[id].reduce((a, s) => a + s.durationInFrames, 0) + AR[id].end.tail;

const TINT = [0.18, 0.36, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.42, 0.3, 0.18, 0.08];
const SWEAR = /^(fuck|shit|bitch|ass|asshole|damn|dick|pussy|cunt|nigg|bastard|motherfuck|bullshit)/i;
const star = (w: string) => w.replace(/[A-Za-z']+/g, (m) => SWEAR.test(m) ? m[0] + '*'.repeat(m.length - 1) : m);
const key = (w: string) => w.toLowerCase().replace(/[^a-z0-9$%'-]/g, '');
const SHADOW = '0 4px 10px rgba(0,0,0,0.85), 0 0 3px rgba(0,0,0,0.6)';

// one caption word: white, or coloured with glow; 'a>b' = horizontal gradient fill
const Word: React.FC<{w: string; c?: string; k: number}> = ({w, c, k}) => {
  const ent = {transform: `scale(${interpolate(k, [0, 2, 4], [1.28, 1.06, 1], clamp)})`, filter: k < 3 ? `blur(${[4, 2, 1][k]}px)` : undefined, opacity: interpolate(k, [0, 2], [0.4, 1], clamp)};
  const base: React.CSSProperties = {display: 'inline-block', margin: '0 0.24em', ...ent};
  if (!c) return <span style={{...base, color: '#fff', textShadow: SHADOW}}>{w}</span>;
  if (c.includes('>')) { const [a, b] = c.split('>');
    return <span style={{...base, filter: `${ent.filter ?? ''} drop-shadow(0 0 8px ${a}) drop-shadow(0 3px 6px rgba(0,0,0,0.8))`}}>
      <span style={{backgroundImage: `linear-gradient(90deg, ${a}, ${b})`, WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent'}}>{w}</span></span>; }
  return <span style={{...base, color: c, textShadow: `0 0 8px ${c}, 0 0 20px ${c}, ${SHADOW}`}}>{w}</span>;
};

export const Aspire: React.FC<{edit: string}> = ({edit}) => {
  const cfg = AR[edit], SC = SCN[edit], f = useCurrentFrame();
  const START: Record<string, number> = {}; SC.reduce((a, s) => { START[s.id] = a; return a + s.durationInFrames; }, 0);
  const BODY = SC.reduce((a, s) => a + s.durationInFrames, 0), END = BODY + cfg.end.tail, tail = f - BODY;
  const at = ([id, word, nth = 0]: Ref) => {
    if (!word) return START[id];
    const w = SC.find((s) => s.id === id)!.words.filter((x) => x.word.toLowerCase().startsWith(word.toLowerCase()))[nth];
    if (!w) throw new Error(`no word ${id}/${word}/${nth}`);
    return START[id] + w.startFrame;
  };
  const TINTS = cfg.tints.map(([r, c]) => [at(r), c === 'G' ? 'rgb(120,230,40)' : c === 'B' ? 'rgb(40,120,255)' : 'rgb(235,20,20)'] as const);
  const PUNCH = cfg.punch.map(at);

  // current scene / shot (the tail keeps the last scene's video running)
  const si = Math.min(SC.length - 1, SC.findIndex((s) => f >= START[s.id] && f < START[s.id] + s.durationInFrames) + (f >= BODY ? SC.length : 0));
  const sc = SC[si < 0 ? SC.length - 1 : si], lf = tail >= 0 ? tail : f - START[sc.id];   // outro replays the last shot from its start
  const shots = sc.crops, ci = shots.filter(([t]) => t <= lf).length - 1, shot = shots[Math.max(0, ci)];
  const shotEnd = tail >= 0 ? cfg.end.tail : shots[ci + 1]?.[0] ?? sc.durationInFrames;
  const [, cx, cz, cy] = shot;
  const push = 1 + 0.07 * Math.min(1, (lf - shot[0]) / Math.max(1, shotEnd - shot[0]));
  const pd = PUNCH.map((t) => f - t).find((d) => d >= 0 && d < 10), punch = pd === undefined ? 1 : interpolate(pd, [0, 2, 10], [1.08, 1.07, 1], clamp);
  const vw = 1920 * S0 * cz, vh = 1080 * S0 * cz;
  const left = Math.min(0, Math.max(W - vw, W / 2 - cx * S0 * cz)), top = Math.min(0, Math.max(H - vh, H * 0.42 - cy * S0 * cz));
  const cutFlash = SC.slice(1).map((s) => f - START[s.id]).find((d) => d >= 0 && d < 3);
  const outro = tail >= 0 ? Math.min(1, tail / 8) : 0;
  const filter = [cutFlash !== undefined ? `brightness(${[1.35, 1.15, 1.05][cutFlash]})` : '', outro ? `brightness(${1 - 0.55 * outro}) blur(${3 * outro}px)` : ''].join(' ');

  // captions: chunks of up to 3 words, break at punctuation / scene change, built word by word
  const words = SC.flatMap((s) => s.words.map((w) => ({...w, at: START[s.id] + w.startFrame, end: START[s.id] + w.endFrame, sEnd: START[s.id] + s.durationInFrames})));
  let wi = -1; words.forEach((w, j) => { if (f >= w.at) wi = j; });
  const CH: number[] = []; { let c = 0, n = 0; words.forEach((w, j) => { if (j > 0 && (n >= 3 || /[.,?!…]$/.test(words[j - 1].word) || words[j - 1].sEnd !== w.sEnd)) { c++; n = 0; } CH.push(c); n++; }); }
  const live = wi >= 0 && f < words[wi].sEnd && f < Math.max(words[wi].end + 6, words[wi].at + 4) && tail < 0;
  const chunk = live ? words.map((w, j) => ({...w, j})).filter((w) => CH[w.j] === CH[wi] && w.j <= wi) : [];

  const tint = TINTS.map(([t, c]) => [TINT[f - t], c] as const).find(([a]) => a !== undefined);
  const HD = cfg.hookDur ?? 120, hk = f < HD ? interpolate(f, [4, 10, HD - 8, HD], [0, 1, 1, 0], clamp) : 0;
  const hs = interpolate(f, [4, 8, 11], [0.7, 1.06, 1], clamp);
  const ek = tail - 6, endS = interpolate(ek, [0, 5, 8, 11], [0.3, 1.12, 0.96, 1], clamp);

  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <AbsoluteFill style={{transform: `scale(${push * punch})`, transformOrigin: `50% 42%`, filter}}>
      <Series>{SC.map((s) => <Series.Sequence key={s.id} durationInFrames={s.durationInFrames}>
        <OffthreadVideo src={staticFile(cfg.src)} startFrom={Math.round(s.videoStartSec * 30)} style={{position: 'absolute', left, top, width: vw, height: vh}} />
      </Series.Sequence>)}
        <Series.Sequence durationInFrames={cfg.end.tail}>
          <OffthreadVideo src={staticFile(cfg.src)} muted startFrom={Math.round(SC[SC.length - 1].videoStartSec * 30)} style={{position: 'absolute', left, top, width: vw, height: vh}} />
        </Series.Sequence></Series>
    </AbsoluteFill>
    {tint && <AbsoluteFill style={{background: tint[1], opacity: tint[0], mixBlendMode: 'multiply'}} />}
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(0,0,0,0.45) 100%)'}} />
    {tail >= 0 && <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.7}}><Sequence from={BODY} layout="none">
      <OffthreadVideo src={staticFile('res/r_snow.mp4')} muted style={{width: W, height: H, objectFit: 'cover'}} /></Sequence></AbsoluteFill>}
    {/* question hook */}
    {hk > 0 && <div style={{position: 'absolute', top: 120, left: 40, width: 1000, textAlign: 'center', opacity: hk, transform: `scale(${hs})`,
      fontFamily: 'Montserrat', fontWeight: 800, fontSize: 62, lineHeight: 1.12, textTransform: 'uppercase', textShadow: '0 4px 12px rgba(0,0,0,0.9), 0 0 2px #000'}}>
      <div style={{color: '#fff'}}>{cfg.hook[0]}</div><div style={{color: '#FFE14A'}}>{cfg.hook[1]}</div></div>}
    {/* captions */}
    {chunk.length > 0 && <div style={{position: 'absolute', left: 70, width: 940, top: (cfg.capY ?? 640) - 40, textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 800,
      fontStyle: 'italic', fontSize: 70, lineHeight: 1.12, textTransform: 'uppercase', letterSpacing: '0.01em'}}>
      {chunk.map((w) => <Word key={w.j} w={star(w.word)} c={cfg.capHl[key(w.word)]} k={f - w.at} />)}</div>}
    {/* outro card */}
    {ek >= 0 && <div style={{position: 'absolute', left: 40, width: 1000, top: 560, textAlign: 'center', transform: `scale(${endS})`}}>
      <Img src={staticFile(`res/${cfg.end.emoji}`)} style={{width: 150, height: 150, objectFit: 'contain', transform: `rotate(${6 * Math.sin(ek / 5)}deg)`, filter: 'drop-shadow(0 6px 12px rgba(0,0,0,0.6))'}} />
      <div style={{marginTop: 18, fontFamily: 'Montserrat', fontWeight: 800, fontStyle: 'italic', fontSize: 74, textTransform: 'uppercase', color: '#3BE83B',
        textShadow: '0 0 10px #3BE83B, 0 0 26px #3BE83B, 0 4px 10px rgba(0,0,0,0.9)'}}>{cfg.end.text}</div></div>}
    {/* Aspire logo (campaign: required, clearly visible) */}
    <Img src={staticFile('res/wm_aspire.png')} style={{position: 'absolute', left: W / 2 - 160, top: 1150, width: 320, opacity: 0.88}} />
    <Audio src={staticFile(`res/${cfg.music[0]}.mp3`)} startFrom={Math.round(cfg.music[1] * 30)} loop
      volume={(fr) => cfg.musicVol * (fr >= BODY ? interpolate(fr - BODY, [0, 8, cfg.end.tail - 12, cfg.end.tail], [1, 1.7, 1.7, 0], clamp) : 1)} />
    {ek >= 0 && <Sequence from={BODY + 6}><Audio src={staticFile('res/r_ding.mp3')} volume={0.35} /></Sequence>}
  </AbsoluteFill>;
};
