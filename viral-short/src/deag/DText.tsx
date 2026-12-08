// deagzzzshorts text styles (vault/02 Style Guide/Deagzzz text styles.md), drawn as SVG text + one SVG filter per text:
// back shadows -> glows (normal / add) -> under-fill shadow -> strokes -> fill (gradient + evolving turbulence + bevel + rim) -> edge soften.
// All style numbers are px at 1440 wide; S scales them to our 1080 frame.
import React from 'react';
import {interpolate} from 'remotion';
import STYLES_RAW from './styles.json';

/* eslint-disable @typescript-eslint/no-explicit-any */
const STYLES = STYLES_RAW as Record<string, any>;
export type DStyle = keyof typeof STYLES_RAW;
export const S = 0.75;
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);

type Slot = {fill?: any; glow_color?: string; glow_scale?: number; stroke?: any; bevel?: any; turbulence?: any};
type Piece = {text: string; slot?: string; at?: number};   // at = frame (relative) the piece appears (word_fade / speech-synced)

const Grad: React.FC<{id: string; fill: any}> = ({id, fill}) => fill?.type === 'linear_gradient'
  ? <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">{fill.stops.map(([p, c]: [number, string], i: number) => <stop key={i} offset={p} stopColor={c} />)}</linearGradient>
  : <linearGradient id={id}><stop offset={0} stopColor={fill?.color ?? '#fff'} /><stop offset={1} stopColor={fill?.color ?? '#fff'} /></linearGradient>;

// the filter for one line of text (slot overrides stroke/bevel/turbulence/glow colour)
const Filter: React.FC<{id: string; st: any; slot?: Slot; t: number; slamBlur: number}> = ({id, st, slot, t, slamBlur}) => {
  const els: React.ReactNode[] = []; let n = 0; const k = (p: string) => `${p}${n++}`;
  const glowColor = slot?.glow_color ?? st.palette.glow_color, gscale = slot?.glow_scale ?? st.palette.glow_scale ?? 1;
  const layer = (src: string, s: any) => {   // blurred / spread / offset copy of the alpha in a colour
    let cur = src;
    if (s.spread) { const r = k('sp'); els.push(<feMorphology key={r} in={cur} operator="dilate" radius={s.spread * S} result={r} />); cur = r; }
    const b = k('b'); els.push(<feGaussianBlur key={b} in={cur} stdDeviation={Math.max(0.01, (s.blur ?? 0) * S * 0.5)} result={b} />); cur = b;
    if (s.dx || s.dy) { const o = k('o'); els.push(<feOffset key={o} in={cur} dx={(s.dx ?? 0) * S} dy={(s.dy ?? 0) * S} result={o} />); cur = o; }
    const fl = k('f'), c = k('c'), a = k('a');
    els.push(<feFlood key={fl} floodColor={s.color} result={fl} />, <feComposite key={c} in={fl} in2={cur} operator="in" result={c} />,
      <feComponentTransfer key={a} in={c} result={a}><feFuncA type="linear" slope={s.opacity ?? 1} /></feComponentTransfer>);
    return a;
  };
  const flick = st.texture?.flicker?.enabled ? 1 - st.texture.flicker.depth * (0.5 + 0.5 * Math.sin(2 * Math.PI * st.texture.flicker.freq_hz * t)) : 1;
  const glow = (g: any) => {   // inherit = blur of the coloured fill itself
    const inherit = g.color === 'inherit', col = inherit ? glowColor : g.color;
    const b = k('gb'); els.push(<feGaussianBlur key={b} in={inherit ? 'SourceGraphic' : 'SourceAlpha'} stdDeviation={Math.max(0.01, g.radius * S * 0.55 * gscale)} result={b} />);
    let cur = b;
    if (!inherit || slot?.glow_color) { const fl = k('gf'), c = k('gc'); els.push(<feFlood key={fl} floodColor={col} result={fl} />, <feComposite key={c} in={fl} in2={b} operator="in" result={c} />); cur = c; }
    const a = k('ga'); els.push(<feComponentTransfer key={a} in={cur} result={a}><feFuncA type="linear" slope={g.opacity * flick} /></feComponentTransfer>);
    return a;
  };
  const shadows: any[] = st.shadow ?? [];
  let acc = '';
  const over = (top: string, mode: 'normal' | 'add' = 'normal') => {
    if (!acc) { acc = top; return; }
    const r = k('m');
    els.push(mode === 'add' ? <feBlend key={r} in={top} in2={acc} mode="screen" result={r} /> : <feMerge key={r} result={r}><feMergeNode in={acc} /><feMergeNode in={top} /></feMerge>);
    acc = r;
  };
  shadows.filter((s) => s.layer === 'back').forEach((s) => over(layer('SourceAlpha', s)));
  (st.glow ?? []).forEach((g: any, i: number) => {
    if (i === 1) shadows.filter((s) => s.layer === 'mid').forEach((s) => over(layer('SourceAlpha', s)));
    over(glow(g), g.blend === 'add' ? 'add' : 'normal');
  });
  shadows.filter((s) => s.layer === 'under_fill').forEach((s) => over(layer('SourceAlpha', s)));
  for (const sk of [st.stroke2, slot?.stroke ?? st.stroke]) if (sk?.enabled) {
    const w = sk.position === 'center' ? sk.width / 2 : sk.position === 'inner' ? 0 : sk.width;
    over(layer('SourceAlpha', {spread: w, blur: sk.softness ?? 0, color: sk.color, opacity: 1}));
  }
  // fill + turbulence (fractal noise that evolves in place: cross-fade between seeds)
  let fill = 'SourceGraphic';
  const tb = slot?.turbulence ?? st.texture?.turbulence;
  if (tb?.enabled) {
    const ph = t * tb.evolution_hz + (tb.phase_offset ?? 0), s0 = Math.floor(ph), fr = ph - s0, bf = 1 / (tb.scale_px * S);
    const dx = (tb.drift_vx ?? 0) * S * t, dy = (tb.drift_vy ?? 0) * S * t;
    const [lo, hi] = [hex(tb.color_lo), hex(tb.color_hi)];
    els.push(<feTurbulence key="t0" type="fractalNoise" baseFrequency={bf} numOctaves={tb.octaves ?? 2} seed={(tb.seed ?? 1) * 31 + s0} result="t0" />,
      <feTurbulence key="t1" type="fractalNoise" baseFrequency={bf} numOctaves={tb.octaves ?? 2} seed={(tb.seed ?? 1) * 31 + s0 + 1} result="t1" />,
      <feComposite key="tm" in="t0" in2="t1" operator="arithmetic" k2={1 - fr} k3={fr} result="tm" />,
      <feOffset key="to" in="tm" dx={dx % 400} dy={dy % 400} result="to" />,
      <feColorMatrix key="tg" in="to" type="matrix" values="1 0 0 0 0  1 0 0 0 0  1 0 0 0 0  0 0 0 0 1" result="tg" />,
      <feComponentTransfer key="tc" in="tg" result="tc">
        <feFuncR type="table" tableValues={`${lo[0]} ${lo[0]} ${hi[0]} ${hi[0]}`} /><feFuncG type="table" tableValues={`${lo[1]} ${lo[1]} ${hi[1]} ${hi[1]}`} />
        <feFuncB type="table" tableValues={`${lo[2]} ${lo[2]} ${hi[2]} ${hi[2]}`} /><feFuncA type="linear" slope={0} intercept={1} />
      </feComponentTransfer>,
      <feComposite key="tx" in="SourceGraphic" in2="tc" operator="arithmetic" k2={1 - tb.strength * 0.6} k3={tb.strength * 0.6} result="tx" />,
      <feComposite key="ti" in="tx" in2="SourceAlpha" operator="in" result="ti" />);
    fill = 'ti';
  }
  const bv = slot?.bevel ?? st.bevel;
  if (bv?.enabled) {   // light from the upper left; highlight on the lit edge, shadow colour on the far edge
    const r = bv.radius * S, az = 225;
    els.push(<feGaussianBlur key="bb" in="SourceAlpha" stdDeviation={Math.max(0.3, r / 2)} result="bb" />,
      <feSpecularLighting key="bs" in="bb" surfaceScale={r} specularConstant={bv.highlight_strength * 1.4} specularExponent={(bv.specular_power ?? 1.6) * 8} lightingColor={bv.highlight_color} result="bs"><feDistantLight azimuth={az} elevation={42} /></feSpecularLighting>,
      <feComposite key="bsi" in="bs" in2="SourceAlpha" operator="in" result="bsi" />,
      <feOffset key="bo" in="bb" dx={-r * 0.7} dy={-r * 0.7} result="bo" />,
      <feComposite key="bse" in="SourceAlpha" in2="bo" operator="out" result="bse" />,
      <feFlood key="bsf" floodColor={bv.shadow_color} floodOpacity={bv.shadow_strength} result="bsf" />,
      <feComposite key="bsc" in="bsf" in2="bse" operator="in" result="bsc" />,
      <feMerge key="bm" result="bm"><feMergeNode in={fill} /><feMergeNode in="bsc" /></feMerge>,
      <feComposite key="bh" in="bsi" in2="bm" operator="arithmetic" k2={1} k3={1} result="bh" />,
      <feComposite key="bhi" in="bh" in2="SourceAlpha" operator="in" result="bhi" />);
    fill = 'bhi';
    if (bv.inner_rim_strength > 0) {
      els.push(<feMorphology key="re" in="SourceAlpha" operator="erode" radius={(bv.inner_rim_width ?? 2) * S} result="re" />,
        <feComposite key="rr" in="SourceAlpha" in2="re" operator="out" result="rr" />,
        <feGaussianBlur key="rb" in="rr" stdDeviation={0.6} result="rb" />,
        <feFlood key="rf" floodColor={bv.inner_rim_color} floodOpacity={Math.min(1, bv.inner_rim_strength)} result="rf" />,
        <feComposite key="rc" in="rf" in2="rb" operator="in" result="rc" />,
        <feMerge key="rm" result="rm"><feMergeNode in={fill} /><feMergeNode in="rc" /></feMerge>);
      fill = 'rm';
    }
  }
  over(fill);
  const soft = (st.finish?.edge_soften_px ?? 0) * S;
  els.push(<feGaussianBlur key="fin" in={acc} stdDeviation={`${soft * 0.5} ${soft * 0.5 + slamBlur}`} />);
  return <filter id={id} x="-40%" y="-150%" width="180%" height="400%" filterUnits="objectBoundingBox" colorInterpolationFilters="sRGB">{els}</filter>;
};

const slotOf = (st: any, mode: string, i: number, n: number, word: string, accentIdx: number[]): string | undefined => {
  if (/^[?!*]+$/.test(word) && st.slots?.punct) return 'punct';
  switch (st.color_mode) {
    case 'accent_last_word': return accentIdx.includes(i) || (!accentIdx.length && i === n - 1) ? 'accent' : 'base';
    case 'split_two': return i < Math.ceil(n * (st.split_ratio ?? 0.5)) ? 'slot_a' : 'slot_b';
    default: return undefined;
  }
};

// one text instance. t = frames since it appeared, dur = frames it lives. words carry their own reveal frame (speech sync).
export const DText: React.FC<{id: string; style: DStyle; words: Piece[]; t: number; dur: number; x?: number; y: number; scale?: number; accent?: number[]; maxW?: number}> =
  ({id, style, words, t, dur, x = 540, y, scale = 1, accent = [], maxW = 1000}) => {
    const st = STYLES[style], an = st.animation, fps = 30, ts = t / fps, life = dur / fps;
    const fs = st.font.size * S * scale, track = st.font.tracking_em;
    const lines: Piece[][] = st.layout.auto_split_lines === 2 && words.length > 1
      ? [words.slice(0, Math.ceil(words.length / 2)), words.slice(Math.ceil(words.length / 2))] : [words];
    // fit: estimate width (Lemon Milk caps ~0.78 em + tracking) and shrink to maxW
    const est = Math.max(...lines.map((l) => l.map((w) => w.text).join(' ').length)) * fs * (0.78 + track) * (st.font.stretch_x ?? 1);
    const fit = Math.min(1, maxW / Math.max(1, est));
    // life: scale_start -> scale_end, float wobble, exit fade, entry
    let sc = interpolate(ts, [0, life], [an.scale_start, an.scale_end], clamp), op = 1, dy = 0, slam = 0;
    if (an.entry === 'pop_scale') sc *= interpolate(t, [0, 3, 6, 9], [0.55, 1.14, 0.97, 1], clamp);
    if (an.entry === 'ending_slam') { const p = interpolate(ts, [0, an.entry_blur_dur_s], [0, 1], clamp); slam = an.entry_blur_y * S * (1 - p); dy = -38 * (1 - p) ** 2; sc *= interpolate(p, [0, 1], [1.25, 1]); op = interpolate(ts, [0, an.fade_in_s ?? 0.06], [0, 1], clamp); }
    if (an.entry === 'fade') op = interpolate(ts, [0, an.fade_in_s ?? 0.13], [0, 1], clamp);
    op *= interpolate(ts, [life - (an.exit_fade_s ?? 0.12), life], [1, 0], clamp);
    const fl = an.float_amp_px * S, fy = fl * Math.sin(2 * Math.PI * ts / 1.7), fx = fl * 0.6 * Math.cos(2 * Math.PI * ts / 2.3), rot = (an.float_rot_deg ?? 0) * Math.sin(2 * Math.PI * ts / 2.1);
    const skew = st.font.italic ? -11 + (st.font.skew_deg ?? 0) * 10 : 0;
    const lh = fs * (st.font.line_height ?? 1.18), y0 = -((lines.length - 1) * lh) / 2;
    let wi = -1, cc = 0;
    return <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible', opacity: op}}>
      <defs>
        <Grad id={`${id}-g`} fill={st.palette.fill} />
        {Object.entries(st.slots ?? {}).map(([k, s]: [string, any]) => <Grad key={k} id={`${id}-g-${k}`} fill={s.fill} />)}
        {lines.map((_, li) => { const sk = st.color_mode === 'two_line_dual' || st.color_mode === 'flag_tricolor_two_line' ? st.slots?.[`line${li}`] : undefined;
          return <Filter key={li} id={`${id}-f${li}`} st={st} slot={sk} t={ts} slamBlur={slam} />; })}
      </defs>
      <g transform={`translate(${x + fx} ${y + dy + fy}) rotate(${rot}) scale(${sc * fit}) skewX(${skew}) scale(${st.font.stretch_x ?? 1} 1)`}>
        {lines.map((l, li) => {
          const lineSlot = st.color_mode === 'two_line_dual' ? `line${li}` : st.color_mode === 'flag_tricolor_two_line' ? (li === 0 ? 'line0' : 'plain') : undefined;
          return <text key={li} y={y0 + li * lh} textAnchor="middle" dominantBaseline="central" filter={`url(#${id}-f${li})`}
            style={{fontFamily: 'LemonMilk', fontWeight: 700, fontSize: fs, letterSpacing: `${track}em`, textTransform: 'uppercase', wordSpacing: `${st.font.word_gap_em ?? 0}em`}}>
            {l.map((w, i) => {
              wi++;
              const slot = lineSlot === 'line0' && st.color_mode === 'flag_tricolor_two_line' ? 'line0'
                : st.color_mode === 'flag_tricolor_two_line' && i === 0 ? null : lineSlot ?? slotOf(st, st.color_mode, wi, words.length, w.text, accent);
              const appear = w.at ?? (an.entry === 'word_fade' ? wi * an.word_stagger_s * fps : 0);
              const fade = an.entry === 'typewriter' ? 1 : interpolate(t - appear, [0, (an.word_fade_s ?? 0.1) * fps], [0, 1], clamp);
              if (st.color_mode === 'split_two') {
                const total = words.map((x) => x.text).join(' ').length, cut = Math.round(total * (st.split_ratio ?? 0.5)), off = words.slice(0, wi).map((x) => x.text.length + 1).reduce((a, b) => a + b, 0);
                return <tspan key={i} opacity={fade}>{[...w.text].map((ch, j) => <tspan key={j} fill={`url(#${id}-g-${off + j < cut ? 'slot_a' : 'slot_b'})`}>{ch}</tspan>)}{i < l.length - 1 ? ' ' : ''}</tspan>;
              }
              if (st.color_mode === 'flag_tricolor_two_line' && slot === null) {   // tricolor accent word: one tspan per letter third
                const cs = [...w.text], third = Math.ceil(cs.length / 3);
                return <tspan key={i} opacity={fade}>{cs.map((ch, j) => <tspan key={j} fill={`url(#${id}-g-tri${Math.min(2, Math.floor(j / third))})`}>{ch}</tspan>)}{' '}</tspan>;
              }
              const fillId = slot && st.slots?.[slot] ? `${id}-g-${slot}` : `${id}-g`;
              if (an.entry === 'typewriter') {   // letters appear one by one (char_stagger_s)
                return <tspan key={i} fill={`url(#${fillId})`}>{[...(w.text + ' ')].map((ch, j) => {
                  const ci = cc++; const a = interpolate(t - ci * an.char_stagger_s * fps, [0, an.char_fade_s * fps], [0, 1], clamp);
                  return <tspan key={j} opacity={a}>{ch}</tspan>; })}</tspan>;
              }
              return <tspan key={i} fill={`url(#${fillId})`} opacity={fade}>{w.text}{i < l.length - 1 ? ' ' : ''}</tspan>;
            })}
          </text>;
        })}
      </g>
    </svg>;
  };
