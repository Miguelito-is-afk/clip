// Covers / thumbnails for the Aspire 3:4 clips (1080x1440). Frame = still from the graded 4K excerpt (public/res/th_<clip>.png,
// made by tools/thumbs.sh), crop in 1920x1080 source px (zoom relative to cover-fit), 2-line title (white + yellow), Aspire logo.
import {loadFont} from '@remotion/fonts';
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import T from './thumbs.json';

loadFont({family: 'Montserrat', url: staticFile('res/Montserrat-Black.woff2'), weight: '800'});
export const TH = T as Record<string, {t: number; cx: number; cy: number; z: number; l1: string; l2: string}>;
const W = 1080, H = 1440, S0 = H / 1080;
const TXT: React.CSSProperties = {fontFamily: 'Montserrat', fontWeight: 800, fontStyle: 'italic', textTransform: 'uppercase', lineHeight: 1.02, letterSpacing: '-0.01em'};

export const Thumb: React.FC<{clip: string}> = ({clip}) => {
  const c = TH[clip], vw = 1920 * S0 * c.z, vh = 1080 * S0 * c.z;
  const left = Math.min(0, Math.max(W - vw, W / 2 - c.cx * S0 * c.z)), top = Math.min(0, Math.max(H - vh, H * 0.3 - c.cy * S0 * c.z));
  const size = (s: string) => Math.min(150, Math.floor(980 / (s.length * 0.72)));
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <Img src={staticFile(`res/th_${clip}.png`)} style={{position: 'absolute', left, top, width: vw, height: vh, filter: 'contrast(1.06) saturate(1.08)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, transparent 45%, rgba(0,0,0,0.55) 68%, rgba(0,0,0,0.85) 100%)'}} />
    <div style={{position: 'absolute', left: 40, width: 1000, bottom: 250, textAlign: 'center'}}>
      <div style={{...TXT, fontSize: size(c.l1), color: '#fff', textShadow: '0 6px 18px rgba(0,0,0,0.9), 0 0 3px #000'}}>{c.l1}</div>
      <div style={{...TXT, fontSize: size(c.l2), color: '#FFE14A', textShadow: '0 0 14px rgba(255,225,74,0.55), 0 6px 18px rgba(0,0,0,0.9), 0 0 3px #000'}}>{c.l2}</div>
    </div>
    <Img src={staticFile('res/wm_aspire.png')} style={{position: 'absolute', left: W / 2 - 170, bottom: 90, width: 340}} />
  </AbsoluteFill>;
};
