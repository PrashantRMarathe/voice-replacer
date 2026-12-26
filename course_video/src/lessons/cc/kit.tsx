import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Character } from "../../components/characters";
import { VisualIcon } from "../../components/visualIcons";
import { theme } from "../../theme";
import { C, K, mix, Motes, Strip, Txt } from "./art";
import { lerp, ramp } from "./film";

// Small set pieces shared by the scenes of the Concorde lesson (all drawn here,
// all tones mixed from theme.ts).
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const PAPER = mix(C.text, C.textDim, 0.16);
export const INK = mix(C.bg, C.panelBorder, 0.5);
const uid = (p: string) => p + React.useId().replace(/:/g, "");

export const Icon: React.FC<{ x: number; y: number; name: string; size?: number; c?: string; o?: number }> = ({ x, y, name, size = 60, c = C.accent, o = 1 }) => (
  <foreignObject x={x - size / 2} y={y - size / 2} width={size} height={size} opacity={o}><VisualIcon name={name} color={c} size={size} /></foreignObject>
);
export const Pill: React.FC<{ x: number; y: number; w: number; c?: string; o?: number; children: React.ReactNode }> = ({ x, y, w, c = C.accent, o = 1, children }) => (
  <g opacity={o}><rect x={x - w / 2} y={y - 27} width={w} height={54} rx={27} fill={C.panel} stroke={c} strokeWidth={2} /><Txt x={x} y={y + 1} s={26} w={600} c={c}>{children}</Txt></g>
);
// Everything goes dark except a soft circle
export const Spot: React.FC<{ x: number; y: number; r: number; p: number; k?: number }> = ({ x, y, r, p, k = 0.82 }) => {
  const id = "sp" + React.useId().replace(/:/g, "");
  return (
    <g opacity={p}>
      <defs><radialGradient id={id} gradientUnits="userSpaceOnUse" cx={x} cy={y} r={r}><stop offset="25%" stopColor={C.bgGradientBottom} stopOpacity={0} /><stop offset="100%" stopColor={C.bgGradientBottom} stopOpacity={k} /></radialGradient></defs>
      <rect width={1920} height={1080} fill={`url(#${id})`} />
    </g>
  );
};
// A close-up tyre: tread, rim, and a cut when `cut` > 0
export const Tyre: React.FC<{ x: number; y: number; r: number; rot?: number; cut?: number }> = ({ x, y, r, rot = 0, cut = 0 }) => {
  const id = "ty" + React.useId().replace(/:/g, "");
  const edge = [[-0.3, -1.06], [-0.22, -0.86], [-0.27, -0.78], [-0.12, -0.63], [0.02, -0.7], [0.1, -0.6], [0.24, -0.66], [0.2, -0.8], [0.34, -0.88], [0.36, -1.06]].map(([a, b]) => `${a * r * cut} ${b * r}`).join(" L ");
  return (
  <g transform={`translate(${x} ${y})`}>
    <defs><mask id={id} maskUnits="userSpaceOnUse" x={-r * 1.1} y={-r * 1.1} width={r * 2.2} height={r * 2.2}><rect x={-r * 1.1} y={-r * 1.1} width={r * 2.2} height={r * 2.2} fill="white" />{cut > 0 && <path d={`M ${edge} Z`} fill="black" />}</mask></defs>
    <g transform={`rotate(${rot})`}><g mask={`url(#${id})`}>
      <circle r={r} fill={C.bgGradientBottom} stroke={K.steel} strokeWidth={r * 0.03} />
      {Array.from({ length: 28 }, (_, i) => <rect key={i} x={-r * 0.02} y={-r} width={r * 0.04} height={r * 0.1} fill={K.hullDark} transform={`rotate(${(i * 360) / 28})`} />)}
      <circle r={r * 0.56} fill={K.dark} stroke={K.hullMid} strokeWidth={r * 0.05} />
      {Array.from({ length: 8 }, (_, i) => <circle key={i} cx={r * 0.38 * Math.cos((i * Math.PI) / 4)} cy={r * 0.38 * Math.sin((i * Math.PI) / 4)} r={r * 0.05} fill={K.hullMid} />)}
      <circle r={r * 0.16} fill={K.hullMid} />
    </g>
      {cut > 0 && <path d={`M ${edge}`} fill="none" stroke={C.danger} strokeWidth={r * 0.04} strokeLinejoin="round" opacity={cut} clipPath={`circle(${r}px at 0 0)`} />}
    </g>
  </g>
  );
};
// Soft flame: a few blurred shapes, never graphic
export const Flame: React.FC<{ x: number; y: number; w: number; p: number }> = ({ x, y, w, p }) => {
  const f = useCurrentFrame();
  const tongue = (len: number, h: number, ph: number) => {
    const a = Math.sin(f / 4 + ph) * h * 0.22, b = Math.sin(f / 3 + ph * 2) * h * 0.3;
    return `M ${x} ${y} C ${x - len * 0.06} ${y - h} ${x - len * 0.35} ${y - h + a} ${x - len * 0.62} ${y - h * 0.4 + b} Q ${x - len * 0.82} ${y - h * 0.1 + a} ${x - len} ${y + b} Q ${x - len * 0.8} ${y + h * 0.35 + a} ${x - len * 0.6} ${y + h * 0.45 - b} C ${x - len * 0.35} ${y + h - a} ${x - len * 0.06} ${y + h * 0.9} ${x} ${y} Z`;
  };
  return (
    <g opacity={p}>
      <path d={tongue(w * 1.12, 74, 0)} fill={C.danger} opacity={0.4} style={{ filter: "blur(22px)" }} />
      <path d={tongue(w, 52, 1)} fill={C.danger} opacity={0.9} style={{ filter: "blur(5px)" }} />
      <path d={tongue(w * 0.68, 34, 2.4)} fill={K.ember} opacity={0.95} style={{ filter: "blur(4px)" }} />
      <path d={tongue(w * 0.36, 18, 4)} fill={C.text} opacity={0.9} style={{ filter: "blur(4px)" }} />
    </g>
  );
};
export const Fire: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => {
  const f = useCurrentFrame();
  const k = Math.sin(f / 5) * 3;
  const d = `M ${4 + k} -58 C 10 -30 46 -18 40 22 C 37 46 20 56 0 56 C -22 56 -40 44 -40 18 C -40 0 -28 -8 -24 -26 C -14 -20 -10 -12 -8 -2 C 4 -16 8 -36 ${4 + k} -58 Z`;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <path d={d} fill={C.danger} style={{ filter: `drop-shadow(0 0 14px ${C.danger})` }} />
      <path d={d} fill={K.ember} transform="translate(0 20) scale(0.62)" /><path d={d} fill={C.text} transform="translate(0 34) scale(0.32)" />
    </g>
  );
};

export const Pump: React.FC<{ x: number; y: number; s?: number; leak?: number; k?: number }> = ({ x, y, s = 1, leak = 0, k = 0 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-56} y={-14} width={112} height={14} rx={3} fill={K.hullDark} />
    <circle cx={-10} cy={-52} r={40} fill={K.steel} stroke={K.hullMid} strokeWidth={4} /><circle cx={-10} cy={-52} r={16} fill={K.dark} stroke={K.hullMid} strokeWidth={3} />
    <rect x={24} y={-68} width={46} height={30} rx={5} fill={K.hullDark} stroke={K.hullMid} strokeWidth={3} /><rect x={-26} y={-108} width={32} height={22} rx={4} fill={K.hullDark} stroke={K.hullMid} strokeWidth={3} />
    {leak > 0 && [0, 1].map((i) => { const p = ((k + i * 22) % 44) / 44; return <path key={i} d={`M 34 ${-34 + p * 40} q 7 11 0 15 q -7 -4 0 -15`} fill={C.danger} opacity={leak * (1 - p * 0.6)} />; })}
    {leak > 0 && <ellipse cx={34} cy={4} rx={26 * leak} ry={5 * leak} fill={C.danger} opacity={0.7} />}
  </g>
);

// ---------- people (feet at x, y) ----------
export const Person: React.FC<{ x: number; y: number; size: number; flip?: boolean; o?: number } & Omit<React.ComponentProps<typeof Character>, "size">> = ({ x, y, size, flip, o = 1, ...p }) => (
  <g transform={`translate(${x} ${y}) scale(${flip ? -1 : 1} 1) translate(${-size / 2} ${-size * 1.21})`} opacity={o}><Character size={size} {...p} /></g>
);
export const HAIR = mix(C.panelBorder, C.bg, 0.4);
export const Leela: React.FC<{ x: number; y: number; size?: number; flip?: boolean; o?: number; expr?: "smile" | "neutral" | "concerned" | "surprised"; pose?: "pointing" | "crossed" | "resting" | "carrying" | "reaching" }> = ({ size = 340, ...p }) => (
  <Person {...p} size={size} gender="f" outfit={C.accent2} hairColor={HAIR} top="blazer" />
);
export const Operator: React.FC<{ x: number; y: number; size?: number; flip?: boolean; o?: number; expr?: "smile" | "neutral" | "concerned" | "surprised" | "tired"; pose?: "pointing" | "crossed" | "resting" | "carrying" | "reaching"; g?: "f" | "m" }> = ({ size = 320, g = "m", ...p }) => (
  <Person {...p} size={size} gender={g} hairColor={HAIR} outfit={K.steel} ppe={{ cap: true, glasses: true, coat: true }} />
);

// ---------- rooms and furniture ----------
export const Room: React.FC<{ floor?: number; o?: number }> = ({ floor = 880, o = 1 }) => {
  const id = uid("rm");
  return (
    <g opacity={o}>
      <defs><radialGradient id={id} cx="0.68" cy="0.42" r="0.6"><stop offset="0%" stopColor={mix(C.panel, C.accent2, 0.1)} /><stop offset="100%" stopColor={C.bg} /></radialGradient></defs>
      <rect width={1920} height={1080} fill={`url(#${id})`} />
      {Array.from({ length: 9 }, (_, i) => <path key={i} d={`M ${i * 240} 0 V ${floor}`} stroke={C.panelBorder} strokeWidth={2} opacity={0.35} />)}
      <Motes to={floor} />
      <rect x={0} y={floor} width={1920} height={1080 - floor} fill={mix(C.panel, C.bg, 0.35)} />
      <path d={`M 0 ${floor} H 1920`} stroke={C.panelBorder} strokeWidth={4} />
    </g>
  );
};
export const Bench: React.FC<{ x: number; y: number; w: number; h?: number; o?: number }> = ({ x, y, w, h = 160, o = 1 }) => (
  <g opacity={o}>
    <rect x={x + 24} y={y + 20} width={22} height={h - 20} fill={K.dark} /><rect x={x + w - 46} y={y + 20} width={22} height={h - 20} fill={K.dark} />
    <rect x={x} y={y} width={w} height={24} rx={6} fill={K.hullDark} stroke={K.steel} strokeWidth={2} />
  </g>
);
// A light page or card: draw on it with INK
export const Paper: React.FC<{ x: number; y: number; w: number; h: number; rot?: number; o?: number; fold?: boolean; children?: React.ReactNode }> = ({ x, y, w, h, rot = 0, o = 1, fold = true, children }) => (
  <g opacity={o} transform={`rotate(${rot} ${x + w / 2} ${y + h / 2})`}>
    <rect x={x + 10} y={y + 14} width={w} height={h} rx={8} fill={C.bgGradientBottom} opacity={0.55} />
    <path d={fold ? `M ${x} ${y} H ${x + w - 44} L ${x + w} ${y + 44} V ${y + h} H ${x} Z` : `M ${x} ${y} H ${x + w} V ${y + h} H ${x} Z`} fill={PAPER} />
    {fold && <path d={`M ${x + w - 44} ${y} V ${y + 44} H ${x + w} Z`} fill={mix(PAPER, C.textDim, 0.45)} />}
    {children}
  </g>
);
export const Scribble: React.FC<{ x: number; y: number; w: number; n: number; gap?: number; c?: string; o?: number; h?: number }> = ({ x, y, w, n, gap = 28, c = C.textDim, o = 0.6, h = 8 }) => (
  <g opacity={o}>{Array.from({ length: n }, (_, i) => <rect key={i} x={x} y={y + i * gap} width={w * [1, 0.86, 0.95, 0.7, 0.9, 0.62][i % 6]} height={h} rx={h / 2} fill={c} />)}</g>
);
export const Stamp: React.FC<{ x: number; y: number; w: number; at: number; c?: string; rot?: number; s?: number; children: React.ReactNode }> = ({ x, y, w, at, c = C.danger, rot = -8, s = 40, children }) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [at, at + 7], [0, 1], clamp);
  return p <= 0 ? null : (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${lerp(1.9, 1, p)})`} opacity={p}>
      <rect x={-w / 2} y={-s} width={w} height={s * 2} rx={10} fill={C.bg} fillOpacity={0.9} stroke={c} strokeWidth={6} />
      <Txt x={0} y={2} s={s} w={700} head c={c} ls={2}>{children}</Txt>
    </g>
  );
};
export const Bubble: React.FC<{ x: number; y: number; w: number; h?: number; at: number; until?: number; c?: string; tail?: "left" | "right" | "none"; s?: number; lines: string[] }> = ({ x, y, w, h, at, until = 9e6, c = C.textDim, tail = "left", s = 30, lines }) => {
  const f = useCurrentFrame();
  const H = h ?? 44 + lines.length * s * 1.35, p = ramp(f, at, 12) * (1 - ramp(f, until, 12));
  const tx = tail === "left" ? x - w / 2 + 50 : x + w / 2 - 50, d = tail === "left" ? -1 : 1;
  return p <= 0 ? null : (
    <g opacity={p} transform={`translate(0 ${(1 - p) * 14})`}>
      <rect x={x - w / 2} y={y - H / 2} width={w} height={H} rx={22} fill={C.panel} stroke={c} strokeWidth={3} />
      {tail !== "none" && <path d={`M ${tx - 16} ${y + H / 2 - 2} L ${tx + d * 18} ${y + H / 2 + 30} L ${tx + 16} ${y + H / 2 - 2} Z`} fill={C.panel} stroke={c} strokeWidth={3} />}
      {tail !== "none" && <rect x={tx - 15} y={y + H / 2 - 8} width={30} height={7} fill={C.panel} />}
      {lines.map((l, i) => <Txt key={i} x={x} y={y + (i - (lines.length - 1) / 2) * s * 1.35 + 1} s={s} w={600}>{l}</Txt>)}
    </g>
  );
};

// ---------- parts ----------
// A rubber ring seen from the front. swell 0-1 = soft, fat and wavy.
export const Ring: React.FC<{ x: number; y: number; r: number; c?: string; edge?: string; swell?: number; glow?: number; o?: number; flat?: number; rot?: number }> = ({ x, y, r, c = C.bgGradientBottom, edge = K.steel, swell = 0, glow = 0, o = 1, flat = 1, rot = 0 }) => {
  const t = r * (0.24 + 0.2 * swell), n = 48;
  const path = (R: number, k: number) => "M " + Array.from({ length: n }, (_, i) => { const a = (i / n) * Math.PI * 2, q = R + swell * r * 0.07 * Math.sin(a * 5 + k); return `${(Math.cos(a) * q).toFixed(1)} ${(Math.sin(a) * q).toFixed(1)}`; }).join(" L ") + " Z";
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(1 ${flat})`} opacity={o} style={glow ? { filter: `drop-shadow(0 0 ${16 * glow}px ${edge})` } : undefined}>
      <path d={`${path(r + t / 2, 0)} ${path(r - t / 2, 1.4)}`} fillRule="evenodd" fill={c} stroke={edge} strokeWidth={Math.max(2, r * 0.045)} />
      <path d={`M ${-r * 0.72} ${-r * 0.7} A ${r} ${r} 0 0 1 ${r * 0.2} ${-r * 0.98}`} fill="none" stroke={C.text} strokeWidth={Math.max(2, t * 0.16)} strokeLinecap="round" opacity={0.45} />
    </g>
  );
};
// A shelf bin with rings standing in it
export const Bin: React.FC<{ x: number; y: number; w: number; h?: number; label: string; n: number; c?: string; edge?: string; tone?: string }> = ({ x, y, w, h = 120, label, n, c, edge, tone = C.panelBorder }) => (
  <g>
    <rect x={x} y={y - h} width={w} height={h} rx={8} fill={K.dark} stroke={tone} strokeWidth={3} />
    {Array.from({ length: n }, (_, i) => <Ring key={i} x={x + ((i + 0.7) * w) / (Math.max(n, 3) + 0.4)} y={y - h * 0.62} r={h * 0.25} c={c} edge={edge} />)}
    <path d={`M ${x} ${y - h * 0.46} H ${x + w} V ${y - 8} Q ${x + w} ${y} ${x + w - 8} ${y} H ${x + 8} Q ${x} ${y} ${x} ${y - 8} Z`} fill={mix(C.panel, K.steel, 0.18)} stroke={tone} strokeWidth={3} />
    <Txt x={x + w / 2} y={y - h * 0.22} s={24} w={600}>{label}</Txt>
  </g>
);
// Clock with real hands
export const Clock: React.FC<{ x: number; y: number; r: number; h: number; m: number; c?: string; o?: number }> = ({ x, y, r, h, m, c = C.textDim, o = 1 }) => {
  const hand = (a: number, l: number, w: number, k: string) => <path d={`M ${x} ${y} L ${x + Math.sin(a) * l * r} ${y - Math.cos(a) * l * r}`} stroke={k} strokeWidth={w} strokeLinecap="round" />;
  return (
    <g opacity={o}>
      <circle cx={x} cy={y} r={r} fill={C.panel} stroke={c} strokeWidth={r * 0.07} />
      {Array.from({ length: 12 }, (_, i) => { const a = (i * Math.PI) / 6; return <path key={i} d={`M ${x + Math.sin(a) * r * 0.78} ${y - Math.cos(a) * r * 0.78} L ${x + Math.sin(a) * r * 0.88} ${y - Math.cos(a) * r * 0.88}`} stroke={C.textDim} strokeWidth={i % 3 ? 2 : 5} />; })}
      {hand(((h % 12) + m / 60) * (Math.PI / 6), 0.48, r * 0.075, C.text)}{hand((m * Math.PI) / 30, 0.7, r * 0.05, c)}
      <circle cx={x} cy={y} r={r * 0.06} fill={C.text} />
    </g>
  );
};
// Runway inspection car, facing right, wheels on y
export const Car: React.FC<{ x: number; y: number; s?: number; o?: number }> = ({ x, y, s = 1, o = 1 }) => {
  const f = useCurrentFrame(), on = 0.35 + 0.65 * Math.abs(Math.sin(f / 7));
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}>
      <ellipse cx={0} cy={0} rx={112} ry={7} fill={C.bgGradientBottom} opacity={0.6} />
      <path d="M -104 -18 V -48 Q -104 -56 -94 -57 L -70 -58 L -48 -92 H 22 L 54 -60 L 94 -54 Q 106 -52 106 -40 V -18 Z" fill={C.accent} stroke={mix(C.accent, C.bg, 0.5)} strokeWidth={3} />
      <path d="M -60 -60 L -42 -84 H -14 V -60 Z M -6 -84 H 18 L 40 -60 H -6 Z" fill={K.dark} />
      <rect x={-104} y={-36} width={210} height={9} fill={C.text} opacity={0.85} />
      <rect x={-22} y={-104} width={34} height={12} rx={5} fill={C.accentSoft} opacity={on} style={{ filter: `drop-shadow(0 0 ${16 * on}px ${C.accentSoft})` }} />
      {[-64, 66].map((k) => <g key={k}><circle cx={k} cy={-17} r={18} fill={C.bgGradientBottom} stroke={K.steel} strokeWidth={4} /><circle cx={k} cy={-17} r={6} fill={K.hullMid} /></g>)}
      <path d="M 106 -42 L 320 -14 L 320 2 L 106 -30 Z" fill={C.accentSoft} opacity={0.16} />
    </g>
  );
};
// An engine seen from the side, facing right. Two covers meet at the seam (x = 40).
// shut 0-1 = the front cover slides against the rear one; strip = the wear strip in the seam.
export const Nacelle: React.FC<{ x: number; y: number; s?: number; shut?: number; strip?: number; tone?: string; dim?: number; o?: number }> = ({ x, y, s = 1, shut = 1, strip = 1, tone = C.accentSoft, dim = 0, o = 1 }) => {
  const id = uid("nc"), g = lerp(92, 6, shut);
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={mix(C.text, K.hullDark, dim)} /><stop offset="45%" stopColor={mix(K.hull, K.hullDark, dim)} /><stop offset="100%" stopColor={mix(K.hullDark, K.dark, dim)} /></linearGradient></defs>
      <path d="M -180 -150 L -80 -250 L 230 -250 L 150 -150 Z" fill={K.hullDark} stroke={K.dark} strokeWidth={3} />
      <path d="M -300 -66 L -430 -34 L -470 0 L -430 34 L -300 66 Z" fill={K.dark} stroke={K.steel} strokeWidth={3} />
      <path d={`M ${40 + g} -120 H 20 V 120 H ${40 + g} Z`} fill={K.dark} />
      {g > 12 && Array.from({ length: 5 }, (_, i) => <path key={i} d={`M 40 ${-92 + i * 46} H ${40 + g}`} stroke={K.steel} strokeWidth={6} opacity={0.6} />)}
      <path d="M 40 -152 C -90 -150 -230 -120 -320 -72 L -320 72 C -230 120 -90 150 40 152 Z" fill={`url(#${id})`} stroke={K.hullDark} strokeWidth={3} />
      <path d={`M ${40 + g} -152 C ${160 + g} -152 ${240 + g} -140 ${272 + g} -118 Q ${300 + g} 0 ${272 + g} 118 C ${240 + g} 140 ${160 + g} 152 ${40 + g} 152 Z`} fill={`url(#${id})`} stroke={K.hullDark} strokeWidth={3} />
      <path d={`M ${272 + g} -118 Q ${312 + g} 0 ${272 + g} 118 Q ${236 + g} 0 ${272 + g} -118 Z`} fill={C.bgGradientBottom} stroke={K.hullMid} strokeWidth={6} />
      <path d={`M -250 -30 H 10 M ${90 + g} -30 H ${220 + g}`} stroke={K.hullDark} strokeWidth={2} opacity={0.6} />
      {strip > 0 && <rect x={38} y={16} width={Math.max(9, Math.min(g, 14))} height={122} rx={3} fill={tone} opacity={strip} style={{ filter: `drop-shadow(0 0 12px ${tone})` }} />}
    </g>
  );
};
export const Lens: React.FC<{ x: number; y: number; r: number; p: number; from?: [number, number]; c?: string; children: React.ReactNode }> = ({ x, y, r, p, from, c = C.accentSoft, children }) => {
  const id = uid("ln");
  return p <= 0 ? null : (
    <g opacity={p}>
      {from && <path d={`M ${from[0]} ${from[1]} L ${x + (from[0] - x) * (r / Math.hypot(from[0] - x, from[1] - y))} ${y + (from[1] - y) * (r / Math.hypot(from[0] - x, from[1] - y))}`} stroke={c} strokeWidth={3} strokeDasharray="8 8" />}
      <clipPath id={id}><circle cx={x} cy={y} r={r} /></clipPath>
      <circle cx={x} cy={y} r={r + 3} fill={C.panel} stroke={c} strokeWidth={6} />
      <g clipPath={`url(#${id})`}>{children}</g>
    </g>
  );
};
// Label with a coloured dot, left-aligned
export const Tag: React.FC<{ x: number; y: number; c?: string; o?: number; s?: number; a?: "start" | "middle" | "end"; children: React.ReactNode }> = ({ x, y, c = C.text, o = 1, s = 28, a = "middle", children }) => (
  <text x={x} y={y} fontSize={s} fill={c} fontWeight={600} textAnchor={a} opacity={o} dominantBaseline="middle" fontFamily={theme.font.body} stroke={C.bg} strokeWidth={8} paintOrder="stroke" strokeLinejoin="round">{children}</text>
);
export { Strip };
