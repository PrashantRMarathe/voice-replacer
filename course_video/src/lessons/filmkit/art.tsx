import React from "react";
import { Easing, useCurrentFrame } from "remotion";
import { C, K, mix, Txt } from "../cc/art";
import { lerp } from "../cc/film";

// Drawing kit for the factory "film" scenes: a hall in evening light, a belt,
// the video recorder with its six screws, a screwdriver, a plug and socket, and
// people whose arms reach for what they work on. Every tone is mixed from theme.ts.

export const uid = (p: string) => p + React.useId().replace(/:/g, "");
const io = Easing.inOut(Easing.cubic);
type P2 = [number, number];
// value along keyframes [frame, value], eased between each pair
export const kf = (f: number, ...k: P2[]) => {
  if (f <= k[0][0]) return k[0][1];
  for (let i = 0; i < k.length - 1; i++) if (f <= k[i + 1][0]) return lerp(k[i][1], k[i + 1][1], io((f - k[i][0]) / Math.max(1, k[i + 1][0] - k[i][0])));
  return k[k.length - 1][1];
};
const rnd = (n: number) => { const v = Math.sin(n * 12.9898 + 4.1) * 43758.5453; return v - Math.floor(v); };
export const F = {
  lidHi: mix(C.textDim, C.text, 0.12),
  lid: mix(C.textDim, C.panelBorder, 0.42),
  lidLo: mix(C.textDim, C.panelBorder, 0.66),
  front: mix(C.panelBorder, C.textDim, 0.16),
  frontLo: mix(C.panelBorder, C.bg, 0.5),
  edge: mix(C.textDim, C.text, 0.3),
  pcb: mix(C.bg, C.accent, 0.24),
  pcbHi: mix(C.bg, C.accent, 0.42),
  glove: mix(C.accent2, C.text, 0.62),
  gloveLo: mix(C.accent2, C.panelBorder, 0.35),
  coat: mix(C.text, C.textDim, 0.14),
  coatLo: mix(C.textDim, C.text, 0.35),
  paper: mix(C.text, C.textDim, 0.1),
  far: mix(K.skyMid, C.bg, 0.45),
};
// ---------- the hall ----------
export const Hall: React.FC<{ floor?: number; shift?: number; glow?: number; lamps?: boolean; o?: number }> = ({ floor = 800, shift = 0, glow = 1, lamps = true, o = 1 }) => {
  const id = uid("hl");
  const f = useCurrentFrame();
  const rep = (gap: number, n: number, par: number) => Array.from({ length: n }, (_, i) => ({ i, x: ((((i * gap - shift * par) % (gap * n)) + gap * n) % (gap * n)) - gap }));
  return (
    <g opacity={o}>
      <defs>
        <linearGradient id={`${id}w`} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.bgGradientBottom} /><stop offset="100%" stopColor={mix(K.skyMid, K.skyLow, 0.35 * glow)} /></linearGradient>
        <linearGradient id={`${id}g`} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={mix(K.skyLow, C.accentSoft, 0.18)} /><stop offset="100%" stopColor={mix(K.skyLow, C.accentSoft, 0.42)} /></linearGradient>
        <linearGradient id={`${id}c`} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.text} stopOpacity={0.26 * glow} /><stop offset="100%" stopColor={C.accentSoft} stopOpacity={0} /></linearGradient>
        <linearGradient id={`${id}f`} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={mix(K.dark, K.skyLow, 0.45)} /><stop offset="100%" stopColor={C.bgGradientBottom} /></linearGradient>
      </defs>
      <rect width={1920} height={floor + 2} fill={`url(#${id}w)`} />
      {rep(430, 6, 0.22).map(({ i, x }) => (
        <g key={i}>
          <rect x={x} y={150} width={330} height={330} rx={4} fill={`url(#${id}g)`} opacity={0.62 * glow} />
          <path d={`M ${x + 82} 150 V 480 M ${x + 165} 150 V 480 M ${x + 248} 150 V 480 M ${x} 232 H ${x + 330} M ${x} 315 H ${x + 330} M ${x} 398 H ${x + 330}`} stroke={F.far} strokeWidth={7} />
          <rect x={x} y={150} width={330} height={330} rx={4} fill="none" stroke={F.far} strokeWidth={14} />
          <path d={`M ${x} 480 H ${x + 330} L ${x + 60} ${floor} H ${x - 270} Z`} fill={C.accentSoft} opacity={0.045 * glow} />
        </g>
      ))}
      {/* roof trusses */}
      <g stroke={F.far} strokeWidth={9} fill="none">
        <path d="M 0 40 H 1920 M 0 112 H 1920" strokeWidth={12} />
        {rep(160, 14, 0.22).map(({ i, x }) => <path key={i} d={`M ${x} 112 L ${x + 80} 40 L ${x + 160} 112`} />)}
      </g>
      {/* racks and machines at the back */}
      {rep(330, 8, 0.42).map(({ i, x }) => {
        const h = 120 + rnd(i) * 120, w = 150 + rnd(i + 9) * 90;
        return (
          <g key={i} fill={mix(F.far, C.bg, 0.35)}>
            <rect x={x} y={floor - h} width={w} height={h} rx={6} />
            {i % 2 ? [0.3, 0.62].map((k) => <rect key={k} x={x + 12} y={floor - h * k - 16} width={w - 24} height={6} fill={F.far} />) : <rect x={x + w * 0.2} y={floor - h - 46} width={w * 0.34} height={48} />}
            <circle cx={x + w - 22} cy={floor - h + 22} r={5} fill={i % 3 ? C.accent : C.accentSoft} opacity={0.5 + 0.35 * Math.sin(f / 16 + i * 2)} />
          </g>
        );
      })}
      <rect y={floor} width={1920} height={1080 - floor} fill={`url(#${id}f)`} />
      <rect y={floor} width={1920} height={2} fill={C.accentSoft} opacity={0.25} />
      {lamps && rep(660, 4, 0.8).map(({ i, x }) => (
        <g key={i}>
          <path d={`M ${x + 300} 0 V 196`} stroke={K.steel} strokeWidth={4} />
          <path d={`M ${x + 262} 226 L ${x - 10} ${floor + 60} H ${x + 610} L ${x + 338} 226 Z`} fill={`url(#${id}c)`} />
          <path d={`M ${x + 282} 194 H ${x + 318} L ${x + 352} 228 H ${x + 248} Z`} fill={K.hullDark} /><ellipse cx={x + 300} cy={229} rx={50} ry={7} fill={C.text} opacity={0.85 * glow} />
        </g>
      ))}
      {/* dust in the light */}
      {Array.from({ length: 34 }, (_, i) => <circle key={i} cx={(rnd(i) * 2100 + f * (0.15 + rnd(i + 50) * 0.3) - shift * 0.6 + 21000) % 2000 - 40} cy={210 + rnd(i + 90) * (floor - 230) + Math.sin(f / 40 + i) * 14} r={1.2 + rnd(i + 30) * 1.8} fill={C.text} opacity={0.1 + 0.16 * rnd(i + 70)} />)}
    </g>
  );
};
export const Vignette: React.FC<{ k?: number }> = ({ k = 0.72 }) => {
  const id = uid("vg");
  return <g><defs><radialGradient id={id} cx="0.56" cy="0.5" r="0.72"><stop offset="52%" stopColor={C.bgGradientBottom} stopOpacity={0} /><stop offset="100%" stopColor={C.bgGradientBottom} stopOpacity={k} /></radialGradient></defs><rect width={1920} height={1080} fill={`url(#${id})`} /></g>;
};
export const Spot: React.FC<{ x: number; y: number; r: number; p: number; k?: number }> = ({ x, y, r, p, k = 0.86 }) => {
  const id = uid("sp");
  if (p <= 0) return null;
  return <g opacity={p}><defs><radialGradient id={id} gradientUnits="userSpaceOnUse" cx={x} cy={y} r={r}><stop offset="26%" stopColor={C.bgGradientBottom} stopOpacity={0} /><stop offset="100%" stopColor={C.bgGradientBottom} stopOpacity={k} /></radialGradient></defs><rect x={-4000} y={-3000} width={10000} height={8000} fill={`url(#${id})`} /></g>;
};
export const Glow: React.FC<{ x: number; y: number; r: number; c: string; o?: number }> = ({ x, y, r, c, o = 1 }) => {
  const id = uid("gl");
  return <g opacity={o}><defs><radialGradient id={id}><stop offset="0%" stopColor={c} stopOpacity={0.75} /><stop offset="45%" stopColor={c} stopOpacity={0.24} /><stop offset="100%" stopColor={c} stopOpacity={0} /></radialGradient></defs><circle cx={x} cy={y} r={r} fill={`url(#${id})`} /></g>;
};
// zoom z that brings the point (fx, fy) to (sx, sy) on the screen as p goes 0 -> 1
export const cam = (z: number, fx: number, fy: number, sx: number, sy: number, p: number) =>
  `translate(${lerp(fx, sx, p) - z * fx} ${lerp(fy, sy, p) - z * fy}) scale(${z})`;
// ---------- belt and bench ----------
export const Belt: React.FC<{ y: number; shift?: number; x0?: number; x1?: number }> = ({ y, shift = 0, x0 = -60, x1 = 1980 }) => {
  const n = Math.ceil((x1 - x0) / 74) + 1;
  return (
    <g>
      <path d={`M ${x0} ${y - 34} H ${x1} V ${y + 12} H ${x0} Z`} fill={mix(K.dark, C.textDim, 0.16)} />
      <path d={`M ${x0} ${y - 34} H ${x1}`} stroke={C.accentSoft} strokeWidth={2} opacity={0.35} />
      {Array.from({ length: n }, (_, i) => { const x = x0 + ((((i * 74 + shift) % (n * 74)) + n * 74) % (n * 74)); return <path key={i} d={`M ${x} ${y + 12} L ${x + 12} ${y - 34}`} stroke={C.bgGradientBottom} strokeWidth={4} opacity={0.5} />; })}
      <rect x={x0} y={y + 12} width={x1 - x0} height={44} fill={K.hullDark} /><rect x={x0} y={y + 12} width={x1 - x0} height={3} fill={F.edge} opacity={0.6} />
      {Array.from({ length: n }, (_, i) => <g key={i}><circle cx={x0 + 30 + i * 74} cy={y + 35} r={13} fill={K.dark} stroke={K.steel} strokeWidth={3} /><path d={`M ${x0 + 30 + i * 74} ${y + 35} l ${10 * Math.cos((shift + i) / 13)} ${10 * Math.sin((shift + i) / 13)}`} stroke={K.steel} strokeWidth={3} /></g>)}
      <rect x={x0} y={y + 56} width={x1 - x0} height={1080 - y} fill={mix(C.bg, C.panelBorder, 0.35)} />
      <rect x={x0} y={y + 56} width={x1 - x0} height={12} fill={C.bgGradientBottom} opacity={0.6} />
    </g>
  );
};
export const Bench: React.FC<{ y: number }> = ({ y }) => {
  const id = uid("bn");
  return (
    <g>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={mix(K.dark, C.textDim, 0.34)} /><stop offset="100%" stopColor={mix(K.dark, C.textDim, 0.18)} /></linearGradient></defs>
      <rect y={y} width={1920} height={128} fill={`url(#${id})`} /><rect y={y} width={1920} height={2} fill={C.accentSoft} opacity={0.4} />
      <rect y={y + 128} width={1920} height={18} fill={F.edge} opacity={0.55} /><rect y={y + 146} width={1920} height={1080 - y} fill={mix(C.bg, C.panelBorder, 0.4)} />
    </g>
  );
};
// ---------- the video recorder (NVR) ----------
// Origin = the middle of its front bottom edge. Six screws: 0-2 front row, 3-5 back row.
export const SCREWS: P2[] = [[0.06, 0.15], [0.5, 0.15], [0.94, 0.15], [0.06, 0.85], [0.5, 0.85], [0.94, 0.85]];
const KB = 0.84;
export const recPt = (w: number, u: number, v: number, lift = 0): P2 => [lerp(-w / 2, w / 2, u) * lerp(1, KB, v), -w * 0.24 - w * 0.3 * v - lift];
export const Screw: React.FC<{ x: number; y: number; r: number; p: number; miss?: number; good?: number }> = ({ x, y, r, p, miss = 0, good = 0 }) => {
  const f = useCurrentFrame();
  return (
    <g transform={`translate(${x} ${y})`}>
      <ellipse rx={r * 1.1} ry={r * 0.66} fill={C.bgGradientBottom} stroke={miss > 0 ? C.danger : F.lidLo} strokeWidth={r * (0.16 + 0.16 * miss)} />
      {miss > 0 && [0, 1].map((i) => { const q = ((f + i * 22) % 44) / 44; return <ellipse key={i} rx={r * (1.2 + 2.6 * q)} ry={r * (0.72 + 1.6 * q)} fill="none" stroke={C.danger} strokeWidth={r * 0.16} opacity={miss * (1 - q)} />; })}
      {p > 0 && (
        <g transform={`translate(0 ${-(1 - p) * r * 3})`} opacity={Math.min(1, p * 3)}>
          <ellipse cy={r * 0.16} rx={r} ry={r * 0.6} fill={K.hullDark} /><ellipse rx={r} ry={r * 0.6} fill={mix(F.lidHi, C.text, 0.45)} />
          <g transform={`rotate(${(1 - p) * 700 + 24}) scale(1 0.62)`}><path d={`M ${-r * 0.55} 0 H ${r * 0.55} M 0 ${-r * 0.55} V ${r * 0.55}`} stroke={K.dark} strokeWidth={r * 0.2} /></g>
        </g>
      )}
      {good > 0 && <ellipse rx={r * 1.5} ry={r * 0.92} fill="none" stroke={C.good} strokeWidth={r * 0.26} opacity={good} />}
    </g>
  );
};
export const Recorder: React.FC<{
  x: number; y: number; w?: number; screws?: number[]; miss?: [number, number]; good?: number; lift?: number; xray?: number; led?: string;
  sick?: number;          // red glow from inside: the hidden wrong connector
  plug?: number; plugC?: string; gasket?: number; lidO?: number; o?: number; ringScrews?: number[];
}> = ({ x, y, w = 420, screws = [1, 1, 1, 1, 1, 1], miss, good = 0, lift = 0, xray = 0, led = C.accent, sick = 0, plug = 1, plugC = C.accentSoft, gasket = 0, lidO = 1, o = 1, ringScrews }) => {
  const id = uid("rc");
  const f = useCurrentFrame();
  const H = w * 0.24, pt = (u: number, v: number, l = 0) => recPt(w, u, v, l).join(" ");
  const quad = (a: number, b: number, c: number, d: number, l = 0) => `M ${pt(a, b, l)} L ${pt(c, b, l)} L ${pt(c, d, l)} L ${pt(a, d, l)} Z`;
  const inside = lift > 0.5 || xray > 0;
  const trace = sick > 0.4 ? C.danger : C.accentSoft;
  return (
    <g transform={`translate(${x} ${y})`} opacity={o}>
      <defs>
        <linearGradient id={`${id}t`} x1="0" y1="0" x2="1" y2="0.5"><stop offset="0%" stopColor={F.lid} /><stop offset="42%" stopColor={F.lidHi} /><stop offset="58%" stopColor={F.lid} /><stop offset="100%" stopColor={F.lidLo} /></linearGradient>
        <linearGradient id={`${id}f`} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={F.front} /><stop offset="100%" stopColor={F.frontLo} /></linearGradient>
      </defs>
      <ellipse cx={0} cy={2} rx={w * 0.56} ry={w * 0.035} fill={C.bgGradientBottom} opacity={0.7} />
      {inside && (
        <g>
          <path d={quad(0, 0, 1, 1)} fill={C.bgGradientBottom} stroke={F.lidLo} strokeWidth={3} />
          <path d={quad(0.05, 0.08, 0.95, 0.93)} fill={F.pcb} stroke={F.pcbHi} strokeWidth={2} />
          {[[0.62, 0.45, 0.8, 0.8], [0.36, 0.52, 0.5, 0.78], [0.84, 0.18, 0.91, 0.5]].map((q, i) => <path key={i} d={quad(q[0], q[1], q[2], q[3])} fill={K.dark} stroke={K.steel} strokeWidth={1.5} />)}
          {[[0.24, 0.3, 0.62, 0.55], [0.24, 0.38, 0.43, 0.6], [0.24, 0.24, 0.86, 0.3], [0.5, 0.65, 0.62, 0.65], [0.7, 0.45, 0.7, 0.14], [0.42, 0.52, 0.42, 0.14]].map((q, i) => (
            <path key={i} d={`M ${pt(q[0], q[1])} L ${pt((q[0] + q[2]) / 2, q[1])} L ${pt((q[0] + q[2]) / 2, q[3])} L ${pt(q[2], q[3])}`} fill="none" stroke={trace} strokeWidth={w * 0.006} opacity={0.35 + 0.55 * Math.max(xray, sick)} strokeDasharray={`${w * 0.05} ${w * 0.02}`} strokeDashoffset={-f * w * 0.004} />
          ))}
          {/* the connector */}
          <path d={quad(0.11, 0.2, 0.24, 0.46)} fill={K.hullDark} stroke={F.edge} strokeWidth={2} />
          {plug > 0 && <g transform={`translate(0 ${-(1 - plug) * w * 0.3})`} opacity={Math.min(1, plug * 2)}><path d={quad(0.125, 0.24, 0.225, 0.42, w * 0.045)} fill={plugC} /><path d={`M ${pt(0.125, 0.24, w * 0.045)} L ${pt(0.225, 0.24, w * 0.045)} L ${pt(0.225, 0.24)} L ${pt(0.125, 0.24)} Z`} fill={mix(plugC, C.bg, 0.4)} /></g>}
          {gasket > 0 && <path d={quad(0.02, 0.03, 0.98, 0.97)} fill="none" stroke={C.good} strokeWidth={w * 0.012} opacity={gasket} />}
        </g>
      )}
      {sick > 0 && <Glow x={recPt(w, 0.18, 0.33)[0]} y={recPt(w, 0.18, 0.33)[1]} r={w * 0.2 * (1 + 0.08 * Math.sin(f / 5))} c={C.danger} o={sick} />}
      {/* front */}
      <rect x={-w / 2} y={-H} width={w} height={H} rx={w * 0.012} fill={`url(#${id}f)`} stroke={C.bgGradientBottom} strokeWidth={2} />
      <rect x={-w / 2 + 2} y={-H} width={w - 4} height={2.5} fill={F.edge} opacity={0.8} />
      {Array.from({ length: 7 }, (_, i) => <rect key={i} x={w * (0.22 + i * 0.033)} y={-H * 0.72} width={w * 0.013} height={H * 0.44} rx={2} fill={C.bgGradientBottom} />)}
      <rect x={-w * 0.2} y={-H * 0.74} width={w * 0.34} height={H * 0.48} rx={4} fill={C.bgGradientBottom} stroke={F.lidLo} strokeWidth={1.5} /><path d={`M ${-w * 0.2} ${-H * 0.5} h ${w * 0.34}`} stroke={F.lidLo} strokeWidth={1.5} />
      <Txt x={-w * 0.37} y={-H * 0.36} s={w * 0.05} w={700} c={C.textDim}>NVR</Txt>
      {[0, 1, 2].map((i) => <circle key={i} cx={-w * (0.42 - i * 0.05)} cy={-H * 0.7} r={w * 0.009} fill={led} opacity={0.55 + 0.45 * Math.sin(f / (6 + i * 3) + i)} />)}
      {/* lid */}
      <g opacity={lidO * (1 - 0.9 * xray)}>
        {lift > 0.5 && <path d={`M ${pt(0, 0, lift)} L ${pt(1, 0, lift)} l 0 ${w * 0.022} L ${-w / 2} ${-H - lift + w * 0.022} Z`} fill={K.hullDark} />}
        <path d={quad(0, 0, 1, 1, lift)} fill={`url(#${id}t)`} stroke={F.edge} strokeWidth={2} strokeLinejoin="round" />
        {Array.from({ length: 6 }, (_, i) => <path key={i} d={`M ${pt(0.3 + i * 0.075, 0.38, lift)} L ${pt(0.31 + i * 0.073, 0.62, lift)}`} stroke={F.lidLo} strokeWidth={w * 0.012} strokeLinecap="round" />)}
        {SCREWS.map(([u, v], i) => { const [sx, sy] = recPt(w, u, v, lift); return <Screw key={i} x={sx} y={sy} r={w * 0.021} p={screws[i]} miss={miss && miss[0] === i ? miss[1] : 0} good={Math.max(good, ringScrews?.[i] ?? 0)} />; })}
      </g>
    </g>
  );
};
// where screw i sits on the screen for a recorder at (x, y)
export const screwAt = (x: number, y: number, w: number, i: number): P2 => { const [a, b] = recPt(w, SCREWS[i][0], SCREWS[i][1]); return [x + a, y + b]; };
// ---------- the electric screwdriver; (x, y) = tip of the bit ----------
export const Driver: React.FC<{ x: number; y: number; s?: number; run?: number; lead?: P2; signal?: number; only?: "cord" | "tool" }> = ({ x, y, s = 1, run = 0, lead, signal = 0, only }) => {
  const f = useCurrentFrame();
  const jit = run > 0 ? Math.sin(f * 2.6) * 1.6 : 0, topY = y - 236 * s;
  const [lx, ly] = lead ?? [x + 60, -40];
  const cord = `M ${x} ${topY + 8} C ${x} ${topY - 120 * s} ${lx - 30} ${ly + 280} ${lx} ${ly}`;
  return (
    <g>
      {only !== "tool" && <path d={cord} fill="none" stroke={K.hullDark} strokeWidth={9 * s} />}
      {signal > 0 && only !== "tool" && <path d={cord} fill="none" stroke={C.accent} strokeWidth={5 * s} opacity={signal} strokeDasharray={`${26 * s} ${22 * s}`} strokeDashoffset={-f * 5} style={{ filter: `drop-shadow(0 0 8px ${C.accent})` }} />}
      {only !== "cord" && <g transform={`translate(${x + jit} ${y}) scale(${s})`}>
        <rect x={-3.5} y={-54} width={7} height={54} fill={F.edge} />{run > 0 && <rect x={-7} y={-50} width={14} height={44} fill={C.text} opacity={0.22} />}
        <path d="M -9 -54 H 9 L 15 -84 H -15 Z" fill={K.steel} /><rect x={-19} y={-98} width={38} height={16} rx={5} fill={run > 0 ? C.accent : K.hullDark} />
        <path d="M -21 -98 H 21 L 25 -200 C 25 -226 14 -236 0 -236 C -14 -236 -25 -226 -25 -200 Z" fill={mix(C.accent, C.bg, 0.42)} stroke={C.bgGradientBottom} strokeWidth={2} />
        <path d="M -14 -104 L -17 -204" stroke={C.accentSoft} strokeWidth={5} opacity={0.5} strokeLinecap="round" /><rect x={10} y={-190} width={9} height={40} rx={4} fill={K.dark} />
      </g>}
    </g>
  );
};
// ---------- plug and socket, close up ----------
// Socket: (x, y) = middle of its opening. Plug: (x, y) = middle of its bottom edge.
// fx = 1 the right way round, -1 reversed. key = 0..1 the rib and its slot.
const W1 = C.accent2, W2 = C.text;
export const Socket: React.FC<{ x: number; y: number; s?: number; key1?: number; light?: string; part: "back" | "front"; line?: number }> = ({ x, y, s = 1, key1 = 0, light, part, line = 0 }) => {
  const id = uid("so");
  const slot = `M -124 0 V 176 H 124 V 0 Z`, ks = 34 * key1;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      {part === "back" ? (
        <g>
          <path d="M -168 0 L -140 -34 H 176 L 168 0 Z" fill={K.steel} />
          <path d={slot} fill={C.bgGradientBottom} />{ks > 0 && <rect x={123} y={0} width={ks} height={176} fill={C.bgGradientBottom} />}
          {[-58, 58].map((px, i) => <g key={px}><rect x={px - 15} y={70} width={30} height={106} rx={5} fill={[W1, W2][i]} /><rect x={px - 15} y={70} width={9} height={106} rx={4} fill={C.bg} opacity={0.25} /></g>)}
        </g>
      ) : (
        <g>
          <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={K.hullMid} /><stop offset="100%" stopColor={K.hullDark} /></linearGradient></defs>
          <path d={`M -168 0 H -124 V 150 H 124 ${ks > 0 ? `V 118 H ${124 + ks}` : ""} V 0 H 168 V 214 H -168 Z`} fill={`url(#${id})`} stroke={C.bgGradientBottom} strokeWidth={3} />
          {ks > 0 && <path d={`M ${124 + ks} 0 V 118 H 124`} fill="none" stroke={C.accent} strokeWidth={5 * key1} />}
          <rect x={-124} y={6} width={248} height={144} fill={K.dark} opacity={0.34} /><path d="M -112 14 L -60 14 L -96 142 L -112 142 Z" fill={C.text} opacity={0.08} />
          <path d="M -168 1.5 H -124 M 124 1.5 H 168" stroke={F.edge} strokeWidth={4} opacity={key1 > 0.5 ? 0.6 : 1} />
          {light && <circle cx={0} cy={184} r={11} fill={light} style={{ filter: `drop-shadow(0 0 12px ${light})` }} />}
          {line > 0 && <path d="M -124 0 V 150 H 124 V 118 H 158 V 0" fill="none" stroke={C.accent} strokeWidth={6} pathLength={100} strokeDasharray="100" strokeDashoffset={100 - 100 * line} style={{ filter: `drop-shadow(0 0 10px ${C.accent})` }} />}
        </g>
      )}
    </g>
  );
};
export const Plug: React.FC<{ x: number; y: number; s?: number; fx?: number; key1?: number; ghost?: boolean; tone?: string; cable?: boolean; o?: number }> = ({ x, y, s = 1, fx = 1, key1 = 0, ghost, tone, cable = true, o = 1 }) => {
  const id = uid("pl");
  const sx = Math.abs(fx) < 0.14 ? 0.14 * (fx < 0 ? -1 : 1) : fx;
  if (ghost) return (
    <g transform={`translate(${x} ${y}) scale(${s * sx} ${s})`} opacity={o} fill="none" stroke={tone ?? C.accent} strokeWidth={5} strokeDasharray="14 10" strokeLinejoin="round">
      <path d={`M -112 -220 H 112 V -112 ${key1 > 0 ? `H ${112 + 32 * key1} V -2 ` : ""}H 112 V 0 H -112 Z`} /><path d="M -58 -220 V -360 M 58 -220 V -360" />
    </g>
  );
  return (
    <g transform={`translate(${x} ${y}) scale(${s * sx} ${s})`} opacity={o}>
      <defs><linearGradient id={id} x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor={K.hullDark} /><stop offset="35%" stopColor={K.hullMid} /><stop offset="100%" stopColor={K.steel} /></linearGradient></defs>
      {cable && [-58, 58].map((px, i) => <g key={px}><path d={`M ${px} -210 C ${px} -420 ${px * 0.5} -520 ${px * 0.4} -900`} fill="none" stroke={mix([W1, W2][i], C.bg, 0.45)} strokeWidth={34} /><path d={`M ${px} -210 C ${px} -420 ${px * 0.5} -520 ${px * 0.4} -900`} fill="none" stroke={[W1, W2][i]} strokeWidth={24} /></g>)}
      {key1 > 0 && <rect x={108} y={-112} width={34 * key1} height={110} rx={4} fill={C.accent} style={{ filter: `drop-shadow(0 0 10px ${C.accent})` }} />}
      <rect x={-112} y={-220} width={224} height={220} rx={10} fill={`url(#${id})`} stroke={C.bgGradientBottom} strokeWidth={3} />
      {[-58, 58].map((px, i) => <g key={px}><rect x={px - 24} y={-92} width={48} height={92} rx={5} fill={C.bgGradientBottom} /><rect x={px - 24} y={-120} width={48} height={16} rx={4} fill={[W1, W2][i]} /></g>)}
      <path d="M -100 -210 V -12" stroke={C.text} strokeWidth={5} opacity={0.25} />
    </g>
  );
};
// A gloved hand holding the plug from the right; (x, y) = the plug's bottom middle
export const Hand: React.FC<{ x: number; y: number; s?: number; o?: number }> = ({ x, y, s = 1, o = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}>
    <path d="M 190 -186 C 330 -196 520 -190 900 -120" fill="none" stroke={C.bgGradientBottom} strokeWidth={150} opacity={0.4} />
    <path d="M 222 -190 C 350 -200 520 -190 900 -120" fill="none" stroke={F.coat} strokeWidth={132} /><path d="M 226 -238 C 350 -248 520 -238 900 -168" fill="none" stroke={C.text} strokeWidth={16} opacity={0.5} />
    <path d="M 226 -262 L 230 -118" stroke={F.coatLo} strokeWidth={26} strokeLinecap="round" />
    <path d="M 60 -262 C 100 -286 190 -272 222 -220 C 240 -180 214 -122 160 -116 L 70 -122 Z" fill={F.glove} />
    {[0, 1, 2, 3].map((i) => <g key={i}><rect x={-46 + [10, 0, 4, 18][i]} y={-258 + i * 34} width={176} height={36} rx={18} fill={F.glove} stroke={F.gloveLo} strokeWidth={3} /><rect x={-34 + [10, 0, 4, 18][i]} y={-251 + i * 34} width={60} height={7} rx={3} fill={C.text} opacity={0.5} /></g>)}
  </g>
);
// A short circuit: jagged light around a point
export const Zap: React.FC<{ x: number; y: number; r: number; p: number }> = ({ x, y, r, p }) => {
  const f = useCurrentFrame();
  if (p <= 0) return null;
  return (
    <g opacity={p} transform={`translate(${x} ${y})`}>
      <Glow x={0} y={0} r={r * 1.7} c={C.danger} />
      {Array.from({ length: 7 }, (_, i) => {
        const a = (i / 7) * Math.PI * 2 + Math.floor(f / 3) * 0.7, n = Math.floor(f / 3);
        let d = "M 0 0"; for (let j = 1; j <= 4; j++) { const q = a + (rnd(i * 9 + j + n) - 0.5) * 0.7; d += ` L ${Math.cos(q) * r * j * 0.3} ${Math.sin(q) * r * j * 0.26}`; }
        return <path key={i} d={d} fill="none" stroke={i % 2 ? C.text : K.ember} strokeWidth={5} strokeLinejoin="round" />;
      })}
    </g>
  );
};
export const Coins: React.FC<{ x: number; y: number; n: number; c?: string; s?: number }> = ({ x, y, n, c = K.ember, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {Array.from({ length: Math.ceil(n) }, (_, i) => { const p = Math.min(1, n - i); return <g key={i} transform={`translate(${(rnd(i) - 0.5) * 6} ${-i * 15 - (1 - p) * 60})`} opacity={p}><path d="M -42 0 v 12 a 42 13 0 0 0 84 0 v -12" fill={mix(c, C.bg, 0.45)} /><ellipse rx={42} ry={13} fill={c} stroke={mix(c, C.text, 0.4)} strokeWidth={2} /></g>; })}
  </g>
);
export const Pill: React.FC<{ x: number; y: number; w: number; c?: string; o?: number; s?: number; children: React.ReactNode }> = ({ x, y, w, c = C.accent, o = 1, s = 30, children }) => (
  <g opacity={o} transform={`translate(0 ${(1 - o) * 14})`}><rect x={x - w / 2} y={y - 32} width={w} height={64} rx={32} fill={C.bg} fillOpacity={0.92} stroke={c} strokeWidth={3} /><Txt x={x} y={y + 1} s={s} w={700} head c={c}>{children}</Txt></g>
);
