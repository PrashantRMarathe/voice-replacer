import React from "react";
import { useCurrentFrame } from "remotion";
import { VisualIcon } from "../../components/visualIcons";
import { C, K, mix, Txt } from "../cc/art";
import { ease, lerp, ramp } from "../cc/film";
import { F, Glow, recPt, uid } from "./art";

type P2 = [number, number];
export const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const lin = (f: number, a: number, b: number) => cl((f - a) / Math.max(1e-6, b - a));
// smooth curve through [frame, value] points without stopping at each one (monotone cubic)
export const sp = (f: number, ...k: P2[]) => {
  const n = k.length; if (f <= k[0][0]) return k[0][1]; if (f >= k[n - 1][0]) return k[n - 1][1];
  const d = k.slice(1).map((q, i) => (q[1] - k[i][1]) / (q[0] - k[i][0]));
  const m = k.map((_, i) => (i === 0 || i === n - 1 ? 0 : d[i - 1] * d[i] <= 0 ? 0 : (2 * d[i - 1] * d[i]) / (d[i - 1] + d[i])));
  const i = k.findIndex((q, j) => j < n - 1 && f <= k[j + 1][0]), h = k[i + 1][0] - k[i][0], t = (f - k[i][0]) / h, t2 = t * t, t3 = t2 * t;
  return (2 * t3 - 3 * t2 + 1) * k[i][1] + (t3 - 2 * t2 + t) * h * m[i] + (-2 * t3 + 3 * t2) * k[i + 1][1] + (t3 - t2) * h * m[i + 1];
};
export const pop = (f: number, at: number) => { const t = lin(f, at, at + 12); return t <= 0 ? 0 : 1 + Math.sin(t * Math.PI) * 0.16 * (1 - t) - (1 - t) ** 3; };
// ---------- small parts ----------
export const Ic : React.FC<{ name: string; x: number; y: number; s: number; c: string; p?: number }> = ({ name, x, y, s, c, p = 1 }) => (
  <g transform={`translate(${x - s / 2} ${y - s / 2})`}>{name === "plug" ? <svg width={s} height={s} viewBox="0 0 48 48" fill="none" stroke={c} strokeWidth={2.8} strokeLinecap="round" strokeLinejoin="round"><path d="M13 16 H35 V30 H13 Z M19 30 V38 M29 30 V38 M24 16 V6" /></svg> : <VisualIcon name={name} color={c} size={s} progress={p} />}</g>
);
export const Badge : React.FC<{ x: number; y: number; name: string; c: string; p: number; r?: number; label?: string }> = ({ x, y, name, c, p, r = 50, label }) => p <= 0 ? null : (
  <g transform={`translate(${x} ${y}) scale(${p})`}>
    <circle r={r * 1.22} fill={c} opacity={0.18} /><circle r={r} fill={C.bg} stroke={c} strokeWidth={r * 0.1} /><Ic name={name} x={0} y={0} s={r * 1.2} c={c} />
    {label && <g transform={`translate(0 ${-r * 1.75})`}><rect x={-r * 1.7} y={-r * 0.44} width={r * 3.4} height={r * 0.88} rx={r * 0.44} fill={c} /><Txt x={0} y={r * 0.03} s={r * 0.62} w={700} head c={C.bg}>{label}</Txt></g>}
  </g>
);
// the loose lid, same shape as the recorder's own
export const Lid : React.FC<{ x: number; y: number; w: number; lift: number }> = ({ x, y, w, lift }) => {
  const q = (u: number, v: number, d = 0) => { const [a, b] = recPt(w, u, v, lift); return `${a} ${b + d}`; };
  return <g transform={`translate(${x} ${y})`}><path d={`M ${q(0, 0)} L ${q(1, 0)} L ${q(1, 0, 9)} L ${q(0, 0, 9)} Z`} fill={K.hullDark} /><path d={`M ${q(0, 0)} L ${q(1, 0)} L ${q(1, 1)} L ${q(0, 1)} Z`} fill={mix(F.lid, F.lidHi, 0.5)} stroke={F.edge} strokeWidth={2} strokeLinejoin="round" /><path d={`M ${q(0.12, 0.8)} L ${q(0.5, 0.8)}`} stroke={C.text} strokeWidth={4} opacity={0.35} strokeLinecap="round" />{Array.from({ length: 6 }, (_, i) => <path key={i} d={`M ${q(0.3 + i * 0.075, 0.38)} L ${q(0.31 + i * 0.073, 0.62)}`} stroke={F.lidLo} strokeWidth={w * 0.012} strokeLinecap="round" />)}</g>;
};
// plug and socket on the board: blue goes to blue, white to white. (x, y) = the socket's middle
const BLU = C.accent2, WHT = C.text;
export const Sock : React.FC<{ x: number; y: number; key1: number }> = ({ x, y, key1 }) => (
  <g transform={`translate(${x} ${y})`}><path d="M -44 20 L -39 -20 H 39 L 44 20 Z" fill={K.hullDark} stroke={F.edge} strokeWidth={2} /><path d="M -36 14 L -32 -14 H -2 V 14 Z" fill={BLU} opacity={0.85} /><path d="M 36 14 L 32 -14 H 2 V 14 Z" fill={WHT} opacity={0.85} />{key1 > 0 && <path d="M 44 20 L 40 -12 H 54 L 59 20 Z" fill={C.bgGradientBottom} stroke={C.accent} strokeWidth={3} opacity={key1} />}</g>
);
export const Plug2 : React.FC<{ x: number; y: number; flip: number; key1: number; glow?: string; wire?: number }> = ({ x, y, flip, key1, glow, wire = 1 }) => {
  const s = Math.abs(flip) < 0.12 ? 0.12 * Math.sign(flip || 1) : flip;
  return (
    <g transform={`translate(${x} ${y})`} style={glow ? { filter: `drop-shadow(0 0 12px ${glow})` } : undefined}>
      <path d={`M ${-17 * s} -30 C ${-20 * s} -74 60 -86 84 ${8 * wire}`} fill="none" stroke={BLU} strokeWidth={7} strokeLinecap="round" /><path d={`M ${17 * s} -30 C ${20 * s} -66 66 -74 98 ${12 * wire}`} fill="none" stroke={mix(WHT, C.textDim, 0.2)} strokeWidth={7} strokeLinecap="round" />
      <g transform={`scale(${s} 1)`}>
        {key1 > 0 && <path d="M 36 14 V -18 H 50 V 14 Z" fill={C.accent} stroke={C.bgGradientBottom} strokeWidth={2} opacity={key1} />}
        <path d="M -36 -18 L -31 -34 H 31 L 36 -18 Z" fill={mix(K.steel, C.text, 0.35)} stroke={C.bgGradientBottom} strokeWidth={2} /><rect x={-36} y={-18} width={72} height={32} rx={3} fill={K.steel} stroke={C.bgGradientBottom} strokeWidth={2} />
        <rect x={-31} y={-12} width={29} height={20} rx={2} fill={BLU} /><rect x={2} y={-12} width={29} height={20} rx={2} fill={WHT} />
      </g>
    </g>
  );
};
// dark shapes out of focus, close to the camera: they slide past faster than the line
export const Fore : React.FC<{ cx: number; z: number }> = ({ cx, z }) => {
  const o = lin(z, 0.7, 1); if (o <= 0) return null;
  const X = (w: number) => 1130 + z * (w - cx) * 1.75;
  return (
    <g opacity={o * 0.92} style={{ filter: "blur(9px)" }}>
      {[390, 1160, 1900].map((w, i) => { const x = X(w); return x < -500 || x > 2400 ? null : <g key={i} fill={mix(C.bgGradientBottom, K.dark, 0.5)}><rect x={x - 46} y={-40} width={92} height={1200} /><rect x={x - 46} y={-40} width={14} height={1200} fill={K.steel} opacity={0.5} /><path d={`M ${x} 90 C ${x + 160} 300 ${x + 330} 250 ${x + 470} -30`} fill="none" stroke={C.bgGradientBottom} strokeWidth={26} /><rect x={x - 120} y={910} width={250} height={220} rx={10} /></g>; })}
    </g>
  );
};
// ---------- outside, at dusk; the loading door is exactly 16:9 so the hall fits in it ----------
export const DX = 1130, DY = 735, DW = 288, DH = 162;
export const Outside : React.FC<{ f: number; open: number }> = ({ f, open }) => {
  const id = uid("ou");
  return (
    <g>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.bgGradientBottom} /><stop offset="62%" stopColor={K.skyLow} /><stop offset="100%" stopColor={mix(K.skyLow, K.ember, 0.45)} /></linearGradient></defs>
      <rect x={-600} y={-600} width={3200} height={1420} fill={`url(#${id})`} />
      {Array.from({ length: 46 }, (_, i) => <circle key={i} cx={(i * 397) % 2100 - 60} cy={(i * 211) % 430} r={1 + (i % 3) * 0.7} fill={C.text} opacity={0.25 + 0.3 * Math.sin(f / 14 + i * 1.7) ** 2} />)}
      <circle cx={1800} cy={330} r={46} fill={C.text} opacity={0.85} /><circle cx={1784} cy={320} r={9} fill={C.textDim} opacity={0.3} /><circle cx={1814} cy={344} r={13} fill={C.textDim} opacity={0.25} /><Glow x={1800} y={330} r={200} c={C.accentSoft} o={0.4} />
      {[0, 1, 2].map((i) => <ellipse key={i} cx={((i * 760 + f * (0.5 + i * 0.2)) % 2400) - 200} cy={300 + i * 88} rx={250 + i * 40} ry={16 + i * 5} fill={C.textDim} opacity={0.1} />)}
      {/* hills and a far town */}
      <path d="M -100 820 V 700 Q 200 620 480 690 T 1000 680 T 1560 670 T 2100 700 V 820 Z" fill={mix(K.skyLow, C.bg, 0.35)} />
      {Array.from({ length: 26 }, (_, i) => <circle key={i} cx={20 + i * 27} cy={738 + ((i * 37) % 44)} r={2.4} fill={K.ember} opacity={0.6} />)}
      {/* chimneys with smoke, then the saw-tooth factory */}
      <path d="M 1610 820 V 350 h 44 V 820 Z M 1676 820 V 420 h 38 V 820 Z" fill={F.far} />
      {[0, 1, 2, 3].map((i) => { const q = ((f * 0.8 + i * 40) % 160) / 160; return <circle key={i} cx={1632 + q * 150 + Math.sin(q * 6) * 12} cy={340 - q * 200} r={16 + q * 52} fill={C.textDim} opacity={0.16 * (1 - q)} />; })}
      <path d={`M 690 820 V 540 ${[0, 1, 2, 3, 4].map((i) => `L ${690 + i * 176} 540 L ${710 + i * 176} 430 L ${690 + (i + 1) * 176} 540`).join(" ")} V 820 Z`} fill={mix(F.far, C.panelBorder, 0.55)} stroke={K.steel} strokeWidth={3} />
      {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M ${720 + i * 176} 452 L ${840 + i * 176} 528 H ${720 + i * 176} Z`} fill={C.accentSoft} opacity={0.15 + 0.55 * ramp(f, 14 + i * 7, 20)} />)}
      {Array.from({ length: 10 }, (_, i) => <rect key={i} x={722 + i * 85} y={572} width={54} height={50} rx={3} fill={mix(C.accentSoft, C.text, 0.55)} opacity={0.1 + 0.72 * ramp(f, 22 + ((i * 7) % 10) * 7, 14)} />)}
      <rect x={-600} y={816} width={3200} height={900} fill={mix(K.dark, C.bg, 0.3)} /><rect x={-600} y={816} width={3200} height={3} fill={C.accentSoft} opacity={0.3} />
      {/* the light that falls out of the door */}
      <path d={`M ${DX - DW / 2} 816 H ${DX + DW / 2} L ${DX + 330} 1080 H ${DX - 330} Z`} fill={C.accentSoft} opacity={0.16 * open} />
      <rect x={DX - DW / 2 - 10} y={DY - DH / 2 - 12} width={DW + 20} height={DH + 12} fill={K.steel} />
      {[-1, 1].map((s) => <g key={s}><path d={`M ${DX + s * 190} 640 h ${s * 26} v 10`} stroke={K.steel} strokeWidth={5} fill="none" /><Glow x={DX + s * 216} y={656} r={70} c={K.ember} o={0.8} /></g>)}
    </g>
  );
};
// the tip of the driver as it goes from screw to screw: down, turn, up, across
export const tipPath = (f: number, stops: [number, P2][], rest: P2): { at: P2; run: number } => {
  let from: P2 = rest, start = -1e6;
  for (const [t, p] of stops) {
    if (f < t) {
      const q = ease(f, Math.max(start, t - 12), t - 1);
      return { at: [lerp(from[0], p[0], q), lerp(from[1], p[1], q) - Math.sin(q * Math.PI) * 34], run: 0 };
    }
    if (f < t + 10) return { at: [p[0], p[1] + lin(f, t, t + 9) * 3], run: 1 };
    from = p; start = t + 10;
  }
  const q = ease(f, start, start + 22);
  return { at: [lerp(from[0], rest[0], q), lerp(from[1], rest[1], q)], run: 0 };
};
// ================= page 1: a sticker warns, a key prevents =================
export const Pcb: React.FC<{ y: number; tone: string; live: number }> = ({ y, tone, live }) => {
  const f = useCurrentFrame(), id = uid("pb");
  const pts: [number, number][] = [[-120, -980], [-84, -560], [-48, -230], [-14, -40], [14, 60], [48, 250], [84, 420], [120, 560]];
  return (
    <g>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={F.pcb} /><stop offset="100%" stopColor={mix(F.pcb, C.bg, 0.6)} /></linearGradient></defs>
      <path d={`M 560 ${y} H 1960 L 2240 1080 H 200 Z`} fill={`url(#${id})`} /><path d={`M 560 ${y} H 1960`} stroke={F.pcbHi} strokeWidth={5} />
      {([[1590, 26, 170, 62], [1790, 60, 130, 50], [1010, 44, 120, 56], [880, 120, 170, 70], [1640, 150, 210, 80]] as const).map(([x, dy, w, h], i) => <g key={i}><path d={`M ${x} ${y + dy} h ${w} l 16 ${h} h ${-w - 32} z`} fill={K.dark} stroke={K.steel} strokeWidth={2} /><path d={`M ${x - 16} ${y + dy + h} h ${w + 32} v 14 h ${-w - 32} z`} fill={C.bgGradientBottom} /></g>)}
      {pts.map(([a, b], i) => {
        const d = `M ${1330 + a} ${y + 12} L ${1330 + a * 1.25} ${y + 70} L ${1330 + b} ${y + 170} L ${1330 + b * 1.4} 1090`;
        return <g key={i} fill="none"><path d={d} stroke={mix(F.pcbHi, C.bg, 0.25)} strokeWidth={9} />{live > 0 && <path d={d} stroke={tone} strokeWidth={6} opacity={live} strokeDasharray="40 26" strokeDashoffset={-f * 6} style={{ filter: `drop-shadow(0 0 9px ${tone})` }} />}</g>;
      })}
    </g>
  );
};
// ================= page 8: the fixture that counts every screw =================
export const Clamp: React.FC<{ x: number; y: number; side: 1 | -1; open: number; tone: string }> = ({ x, y, side, open, tone }) => (
  <g transform={`translate(${x + side * open * 74} ${y}) scale(${side} 1)`}>
    <rect x={14} y={-168} width={74} height={178} rx={10} fill={K.hullDark} stroke={K.steel} strokeWidth={4} /><rect x={28} y={-150} width={12} height={142} rx={6} fill={tone} style={{ filter: `drop-shadow(0 0 12px ${tone})` }} />
    <g transform={`rotate(${open * 48} 50 -160)`}><path d="M 60 -186 H -34 L -44 -166 V -146 H -20 L -14 -160 H 60 Z" fill={K.steel} stroke={C.bgGradientBottom} strokeWidth={3} /></g>
  </g>
);
// the driver goes from screw to screw: { tip, run }
export const drive = (f: number, stops: [number, P2][], rest: P2): { t: P2; run: number } => {
  let from = rest, s0 = -1e6;
  for (const [t, p] of stops) {
    if (f < t) { const q = ease(f, Math.max(s0, t - 10), t - 1); return { t: [lerp(from[0], p[0], q), lerp(from[1], p[1], q) - Math.sin(q * Math.PI) * 26], run: 0 }; }
    if (f < t + 8) return { t: p, run: 1 }; from = p; s0 = t + 8;
  }
  const q = ease(f, s0, s0 + 18); return { t: [lerp(from[0], rest[0], q), lerp(from[1], rest[1], q)], run: 0 };
};
