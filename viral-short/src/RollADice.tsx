import {loadFont} from '@remotion/fonts';
import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const MONT = 'Montserrat';
loadFont({family: MONT, url: staticFile('res/Montserrat-Black.woff2'), weight: '800'});
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

const FPS = 30;
const DUR = 25 * FPS; // 25 seconds total

const CAPTIONS: {text: string; start: number; dur: number; color?: string; size?: number}[] = [
  {text: 'I FOUND THE MOST', start: 0, dur: 30, size: 72},
  {text: 'ADDICTIVE', start: 30, dur: 25, color: '#FF2A2A', size: 85},
  {text: 'ROBLOX GAME', start: 55, dur: 25, size: 72},
  // gameplay captions
  {text: 'TRAIN', start: 100, dur: 20, size: 80},
  {text: 'TO THROW', start: 120, dur: 25, size: 72},
  {text: 'FARTHER', start: 145, dur: 25, color: '#58EE28', size: 80},
  // upgrade section
  {text: 'UPGRADE', start: 210, dur: 25, color: '#FFE14A', size: 80},
  {text: 'YOUR DICE', start: 235, dur: 25, size: 72},
  // enchant
  {text: 'ENCHANT THEM', start: 310, dur: 30, color: '#2EE8F2', size: 72},
  // new world
  {text: 'UNLOCK', start: 420, dur: 20, size: 80},
  {text: 'NEW WORLDS', start: 440, dur: 30, color: '#C77DFF', size: 80},
  // 80+ pets
  {text: '80+ PETS', start: 520, dur: 35, color: '#FFE14A', size: 85},
  // CTA
  {text: 'PLAY', start: 620, dur: 20, size: 80},
  {text: 'ROLL A DICE', start: 640, dur: 30, color: '#FF2A2A', size: 85},
  {text: 'ON ROBLOX', start: 670, dur: 25, size: 72},
  {text: 'LINK IN BIO!', start: 700, dur: 50, color: '#58EE28', size: 80},
];

const FLASHES = [80, 200, 300, 410, 510, 610]; // white flash frames
const PUNCHES: {start: number; dur: number; scale: number}[] = [
  {start: 30, dur: 15, scale: 1.15},
  {start: 145, dur: 12, scale: 1.12},
  {start: 310, dur: 12, scale: 1.1},
  {start: 420, dur: 15, scale: 1.15},
  {start: 520, dur: 12, scale: 1.12},
  {start: 640, dur: 15, scale: 1.15},
];

const Caption: React.FC<{text: string; color: string; size: number; frame: number; dur: number}> = ({text, color, size, frame, dur}) => {
  const entryK = interpolate(frame, [0, 4], [0, 1], clamp);
  const exitK = interpolate(frame, [dur - 3, dur], [1, 0], clamp);
  const k = Math.min(entryK, exitK);
  const scale = interpolate(frame, [0, 3, 5], [1.4, 0.95, 1], clamp);
  const y = interpolate(frame, [0, 4], [30, 0], clamp);
  return (
    <div style={{
      position: 'absolute', bottom: 580, left: 0, right: 0,
      display: 'flex', justifyContent: 'center', alignItems: 'center',
      fontFamily: MONT, fontWeight: 800, fontSize: size,
      color, textAlign: 'center',
      WebkitTextStroke: '5px rgba(0,0,0,0.9)', paintOrder: 'stroke fill',
      textShadow: `0 4px 20px rgba(0,0,0,0.6), 0 0 40px rgba(0,0,0,0.3)`,
      opacity: k, transform: `scale(${scale}) translateY(${y}px)`,
      letterSpacing: '3px', lineHeight: 1.1,
    }}>
      {text}
    </div>
  );
};

const HookBanner: React.FC<{frame: number}> = ({frame}) => {
  const k = interpolate(frame, [0, 8], [0, 1], clamp);
  const scale = interpolate(frame, [0, 5, 8], [0.5, 1.05, 1], clamp);
  return (
    <div style={{
      position: 'absolute', top: 60, left: 40, right: 40,
      display: 'flex', flexDirection: 'column', alignItems: 'center',
      fontFamily: MONT, fontWeight: 800, fontSize: 44,
      color: '#fff', textAlign: 'center',
      textShadow: '0 2px 12px rgba(0,0,0,0.8)',
      opacity: k, transform: `scale(${scale})`,
      background: 'linear-gradient(135deg, rgba(255,42,42,0.85), rgba(200,20,20,0.85))',
      borderRadius: 16, padding: '14px 20px',
      border: '3px solid rgba(255,255,255,0.3)',
    }}>
      ROLL A DICE
      <span style={{fontSize: 22, fontWeight: 700, opacity: 0.9, marginTop: 4}}>
        on Roblox
      </span>
    </div>
  );
};

const CTAPopup: React.FC<{frame: number}> = ({frame}) => {
  const k = interpolate(frame, [0, 6], [0, 1], clamp);
  const bounce = interpolate(frame, [0, 4, 7, 10], [1.3, 0.92, 1.05, 1], clamp);
  const pulse = 1 + 0.03 * Math.sin(frame * 0.3);
  return (
    <div style={{
      position: 'absolute', bottom: 320, left: 60, right: 60,
      fontFamily: MONT, fontWeight: 800, fontSize: 36,
      color: '#fff', textAlign: 'center',
      background: 'linear-gradient(135deg, #58EE28, #2ECC71)',
      borderRadius: 20, padding: '18px 24px',
      border: '3px solid rgba(255,255,255,0.5)',
      boxShadow: '0 8px 30px rgba(88,238,40,0.4)',
      opacity: k, transform: `scale(${bounce * pulse})`,
    }}>
      LINK IN MY BIO!
    </div>
  );
};

export const RollADice: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();

  // find current caption
  const currentCap = CAPTIONS.find(c => frame >= c.start && frame < c.start + c.dur);

  // punch-in scale
  let videoScale = 1;
  for (const p of PUNCHES) {
    if (frame >= p.start && frame < p.start + p.dur) {
      const k = interpolate(frame, [p.start, p.start + 3, p.start + p.dur], [1, p.scale, 1], clamp);
      videoScale = k;
    }
  }

  // white flash
  let flashOpacity = 0;
  for (const f of FLASHES) {
    if (frame >= f && frame < f + 4) {
      flashOpacity = interpolate(frame, [f, f + 1, f + 4], [0, 0.9, 0], clamp);
    }
  }

  // vignette fade in
  const vigK = interpolate(frame, [0, 15], [0.6, 0.3], clamp);

  // intro zoom
  const introScale = interpolate(frame, [0, 20], [1.3, 1], clamp);
  const introBright = interpolate(frame, [0, 8], [2.5, 1], clamp);

  const totalScale = videoScale * introScale;

  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      {/* Video */}
      <div style={{
        position: 'absolute', inset: 0, overflow: 'hidden',
        display: 'flex', justifyContent: 'center', alignItems: 'center',
      }}>
        <OffthreadVideo
          src={staticFile('res/source.mp4')}
          style={{
            width: 1080, height: 1920,
            objectFit: 'cover',
            transform: `scale(${totalScale})`,
            filter: `brightness(${introBright})`,
          }}
          volume={0.15}
        />
      </div>

      {/* Vignette */}
      <div style={{
        position: 'absolute', inset: 0,
        background: `radial-gradient(ellipse at center, transparent 50%, rgba(0,0,0,${vigK}) 100%)`,
        pointerEvents: 'none',
      }} />

      {/* White flash */}
      {flashOpacity > 0 && (
        <div style={{
          position: 'absolute', inset: 0,
          backgroundColor: '#fff', opacity: flashOpacity,
        }} />
      )}

      {/* Game name banner (first 4 seconds) */}
      {frame < 120 && <HookBanner frame={frame} />}

      {/* Captions */}
      {currentCap && (
        <Caption
          key={currentCap.start}
          text={currentCap.text}
          color={currentCap.color ?? '#fff'}
          size={currentCap.size ?? 72}
          frame={frame - currentCap.start}
          dur={currentCap.dur}
        />
      )}

      {/* CTA popup at the end */}
      {frame >= DUR - 90 && <CTAPopup frame={frame - (DUR - 90)} />}

      {/* Music */}
      <Audio src={staticFile('res/music.mp3')} volume={0.25} />
    </AbsoluteFill>
  );
};
