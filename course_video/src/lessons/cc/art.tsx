import React from "react";
import { useCurrentFrame } from "remotion";
import { theme } from "../../theme";

// Drawing kit for the Concorde lesson: our own vector aircraft, runway, strip.
// No airline livery, no traced footage. Every tone is mixed from theme.ts.

export const C = theme.colors;
const rgb = (h: string) => { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
export const mix = (a: string, b: string, t: number) => {
  const x = rgb(a), y = rgb(b);
  return "#" + x.map((v, i) => Math.round(v + (y[i] - v) * t).toString(16).padStart(2, "0")).join("");
};
export const K = {
  hull: mix(C.text, C.textDim, 0.22),
  hullMid: mix(C.textDim, C.text, 0.25),
  hullDark: mix(C.textDim, C.panelBorder, 0.5),
  steel: mix(C.textDim, C.panelBorder, 0.25),
  dark: mix(C.panelBorder, C.bg, 0.45),
  tarmac: mix(C.panel, C.panelBorder, 0.5),
  tarmacLine: mix(C.textDim, C.panelBorder, 0.35),
  skyLow: mix(C.bg, C.accent2, 0.34),
  skyMid: mix(C.bg, C.accent2, 0.13),
  ember: mix(C.danger, C.text, 0.35),
};

const useId = (p: string) => p + React.useId().replace(/:/g, "");

// A few faint motes of light drifting up behind the scene, so a still moment never looks frozen
const MOTES = Array.from({ length: 18 }, (_, i) => { const r = (k: number) => { const v = Math.sin((i + 1) * 127.1 + k * 311.7) * 43758.5453; return v - Math.floor(v); }; return { x: 740 + r(1) * 1160, y: r(2) * 1080, s: 2 + r(3) * 3.4, v: 0.22 + r(4) * 0.38, w: 30 + r(5) * 40, o: 0.12 + r(6) * 0.24 }; });
export const Motes: React.FC<{ to?: number }> = ({ to = 1080 }) => {
  const f = useCurrentFrame();
  return <g>{MOTES.map((m, i) => { const y = ((((m.y - f * m.v) % to) + to) % to), edge = Math.min(1, y / 90, (to - y) / 90); return <circle key={i} cx={m.x + Math.sin(f / m.w + i) * 14} cy={y} r={m.s} fill={C.accentSoft} opacity={m.o * edge} />; })}</g>;
};

// ---------- sky + ground, full frame ----------
// motes={false} where the 113 lights show: nothing else may look like one of them
export const Sky: React.FC<{ horizon: number; glow?: number; o?: number; motes?: boolean }> = ({ horizon, glow = 1, o = 1, motes = true }) => {
  const id = useId("sky");
  return (
    <g opacity={o}>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={C.bgGradientBottom} />
          <stop offset="55%" stopColor={K.skyMid} />
          <stop offset="100%" stopColor={mix(K.skyMid, K.skyLow, glow)} />
        </linearGradient>
        <radialGradient id={`${id}g`} cx="0.68" cy="1" r="0.62">
          <stop offset="0%" stopColor={C.accentSoft} stopOpacity={0.3 * glow} />
          <stop offset="100%" stopColor={C.accentSoft} stopOpacity={0} />
        </radialGradient>
      </defs>
      <rect x={0} y={0} width={1920} height={horizon} fill={`url(#${id})`} />
      <rect x={0} y={0} width={1920} height={horizon} fill={`url(#${id}g)`} />
      {motes && <Motes to={horizon} />}
    </g>
  );
};

// A low skyline: trees and airport buildings, drifting by `shift` pixels
export const Skyline: React.FC<{ y: number; shift?: number; o?: number }> = ({ y, shift = 0, o = 1 }) => {
  const items = Array.from({ length: 34 }, (_, i) => {
    const r = Math.abs(Math.sin(i * 12.9898) * 43758.5453) % 1;
    const span = 34 * 90;
    const x = (((i * 90 - shift) % span) + span) % span - 200;
    return { x, r, i };
  });
  return (
    <g opacity={o} fill={mix(K.skyMid, C.bg, 0.55)}>
      {items.map(({ x, r, i }) => i % 11 === 5
        ? <g key={i}><rect x={x + 30} y={y - 120} width={12} height={120} /><path d={`M ${x + 8} ${y - 150} h 56 l -10 34 h -36 z`} /></g>
        : i % 5 === 2 ? <rect key={i} x={x} y={y - 26 - r * 30} width={120} height={30 + r * 30} />
          : <ellipse key={i} cx={x + 40} cy={y} rx={60 + r * 30} ry={16 + r * 22} />)}
    </g>
  );
};

// Runway seen from the side: a strip of tarmac with a streaming centre line
export const SideRunway: React.FC<{ y: number; shift?: number }> = ({ y, shift = 0 }) => {
  const n = 12, gap = 230;
  return (
    <g>
      <rect x={0} y={y} width={1920} height={1080 - y} fill={K.dark} />
      <rect x={0} y={y} width={1920} height={96} fill={K.tarmac} />
      <rect x={0} y={y} width={1920} height={3} fill={K.tarmacLine} opacity={0.7} />
      {Array.from({ length: n }, (_, i) => {
        const x = (((i * gap - shift) % (n * gap)) + n * gap) % (n * gap) - gap;
        return <rect key={i} x={x} y={y + 52} width={130} height={7} rx={3} fill={C.textDim} opacity={0.55} />;
      })}
    </g>
  );
};

// Runway seen from its centre line, running away to the horizon
export const DeepRunway: React.FC<{ horizon: number; cx?: number; flow?: number }> = ({ horizon, cx = 960, flow = 0 }) => {
  const H = 1080 - horizon;
  const py = (z: number) => horizon + H / z;              // z = 1 at the camera
  const dashes = Array.from({ length: 16 }, (_, i) => 1 + ((i * 1.1 - flow) % 17.6 + 17.6) % 17.6);
  return (
    <g>
      <rect x={0} y={horizon} width={1920} height={H} fill={K.dark} />
      <path d={`M ${cx - 14} ${horizon} L ${cx + 14} ${horizon} L ${cx + 1150} 1080 L ${cx - 1150} 1080 Z`} fill={K.tarmac} />
      <path d={`M ${cx - 13} ${horizon} L ${cx - 1040} 1080 M ${cx + 13} ${horizon} L ${cx + 1040} 1080`} stroke={C.textDim} strokeWidth={5} opacity={0.5} />
      {dashes.map((z, i) => {
        const y1 = py(z), y2 = py(z + 0.45), w1 = 34 / z, w2 = 34 / (z + 0.45);
        return <path key={i} d={`M ${cx - w1} ${y1} L ${cx + w1} ${y1} L ${cx + w2} ${y2} L ${cx - w2} ${y2} Z`} fill={C.textDim} opacity={0.5} />;
      })}
      {Array.from({ length: 11 }, (_, i) => 1.1 + i * 1.5).map((z, i) => (
        <g key={i} fill={C.accentSoft} opacity={0.8}>
          <circle cx={cx - 1120 / z} cy={py(z)} r={9 / z + 1} /><circle cx={cx + 1120 / z} cy={py(z)} r={9 / z + 1} />
        </g>
      ))}
    </g>
  );
};

// ---------- Concorde, side view, facing right ----------
// Origin = the ground under the main wheels. 14.5 units per metre: 900 long.
export const ConcordeSide: React.FC<{
  x: number; y: number; s?: number; pitch?: number; gear?: number; heat?: number; windows?: number; o?: number; spin?: number;
}> = ({ x, y, s = 1, pitch = 0, gear = 1, heat = 0, windows = 1, o = 1, spin = 0 }) => {
  const id = useId("cs");
  const wheel = (cx: number, cy: number, r: number) => (
    <g key={`${cx}`}>
      <circle cx={cx} cy={cy} r={r} fill={C.bgGradientBottom} stroke={K.steel} strokeWidth={1.6} />
      <g transform={`rotate(${spin} ${cx} ${cy})`}><path d={`M ${cx - r * 0.5} ${cy} H ${cx + r * 0.5} M ${cx} ${cy - r * 0.5} V ${cy + r * 0.5}`} stroke={K.hullMid} strokeWidth={1.4} /></g>
    </g>
  );
  return (
    <g transform={`translate(${x} ${y}) scale(${s}) rotate(${-pitch}) translate(-349 -64)`} opacity={o}>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={C.text} /><stop offset="55%" stopColor={K.hull} /><stop offset="100%" stopColor={K.hullDark} />
        </linearGradient>
        <linearGradient id={`${id}h`} x1="1" y1="0" x2="0" y2="0">
          <stop offset="0%" stopColor={C.text} stopOpacity={0.95} /><stop offset="35%" stopColor={C.accent2} stopOpacity={0.6} /><stop offset="100%" stopColor={C.accent2} stopOpacity={0} />
        </linearGradient>
      </defs>
      {heat > 0 && <path d={`M 118 32 L ${118 - 150 * heat} 40 L 118 49 Z`} fill={`url(#${id}h)`} />}
      {/* landing gear */}
      {gear > 0 && (
        <g opacity={gear}>
          <path d="M 604 18 L 612 52" stroke={K.steel} strokeWidth={5} /><path d="M 349 28 L 349 52" stroke={K.steel} strokeWidth={8} />
          {wheel(612, 56, 7)}{wheel(338, 55, 9)}{wheel(360, 55, 9)}
        </g>
      )}
      {/* fin */}
      <path d="M 268 -18 C 210 -52 168 -92 134 -121 L 92 -121 L 50 -10 Z" fill={K.hull} stroke={K.hullDark} strokeWidth={1.5} />
      <path d="M 92 -121 L 82 -94 L 66 -18" fill="none" stroke={K.hullDark} strokeWidth={1.5} />
      {/* fuselage with its pointed nose */}
      <path d="M 0 -6 C 60 -16 120 -21 190 -22 L 706 -22 C 762 -22 796 -18 828 -9 C 858 -1 882 7 902 14 C 878 16 842 18 806 19 C 764 21 734 21 700 21 L 200 21 C 130 20 60 8 0 -6 Z"
        fill={`url(#${id})`} stroke={K.hullDark} strokeWidth={1.5} />
      <path d="M 806 -15 L 838 -5 L 826 -2 L 800 -7 Z" fill={K.dark} />
      <path d="M 836 -6 C 834 4 832 12 834 17" fill="none" stroke={K.hullDark} strokeWidth={1.2} />
      {Array.from({ length: 34 }, (_, i) => (
        <rect key={i} x={292 + i * 14} y={-9} width={5} height={6} rx={2} fill={mix(K.dark, C.accentSoft, windows * 0.85)} />
      ))}
      {/* delta wing edge + engines */}
      <path d="M 650 15 C 520 18 320 20 110 20 L 88 27 L 420 33 C 530 31 612 24 650 15 Z" fill={K.hullMid} stroke={K.hullDark} strokeWidth={1.2} />
      <path d="M 334 29 L 322 51 L 150 51 L 118 46 L 118 30 Z" fill={K.hullDark} stroke={K.dark} strokeWidth={1.4} />
      <path d="M 226 30 V 51" stroke={K.dark} strokeWidth={2} /><path d="M 334 29 L 322 51 L 312 51 L 322 29 Z" fill={K.dark} />
    </g>
  );
};

// ---------- Concorde from the front (origin = ground on the centre line) ----------
export const ConcordeFront: React.FC<{ x: number; y: number; s?: number; lights?: number; o?: number }> = ({ x, y, s = 1, lights = 1, o = 1 }) => {
  const id = useId("cf");
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}>
      <defs><radialGradient id={id}><stop offset="0%" stopColor={C.text} /><stop offset="25%" stopColor={C.accentSoft} stopOpacity={0.6} /><stop offset="100%" stopColor={C.accentSoft} stopOpacity={0} /></radialGradient></defs>
      <ellipse cx={0} cy={2} rx={150} ry={7} fill={C.bgGradientBottom} opacity={0.6} />
      <path d="M -4 -80 L -2 -172 L 2 -172 L 4 -80 Z" fill={K.hullMid} />
      <path d="M -12 -62 C -60 -56 -120 -46 -184 -36 L -184 -33 C -120 -38 -60 -42 -12 -44 Z M 12 -62 C 60 -56 120 -46 184 -36 L 184 -33 C 120 -38 60 -42 12 -44 Z" fill={K.hull} />
      {[-94, 58].map((ex) => (
        <g key={ex}><rect x={ex} y={-48} width={36} height={22} rx={3} fill={K.hullDark} /><rect x={ex + 3} y={-45} width={14} height={16} fill={C.bgGradientBottom} /><rect x={ex + 19} y={-45} width={14} height={16} fill={C.bgGradientBottom} /></g>
      ))}
      <path d="M -54 -40 V -10 M 54 -40 V -10 M 0 -44 V -8" stroke={K.steel} strokeWidth={5} />
      {[-54, 54].map((g) => <g key={g}><rect x={g - 11} y={-18} width={8} height={18} rx={3} fill={C.bgGradientBottom} stroke={K.steel} /><rect x={g + 3} y={-18} width={8} height={18} rx={3} fill={C.bgGradientBottom} stroke={K.steel} /></g>)}
      <rect x={-5} y={-13} width={10} height={13} rx={3} fill={C.bgGradientBottom} stroke={K.steel} />
      <ellipse cx={0} cy={-62} rx={20} ry={22} fill={K.hull} stroke={K.hullDark} strokeWidth={1.5} />
      <path d="M -13 -74 Q 0 -84 13 -74 L 10 -66 Q 0 -71 -10 -66 Z" fill={K.dark} />
      <circle cx={0} cy={-52} r={6} fill={K.hullMid} stroke={K.hullDark} />
      {[-50, 0, 50].map((l, i) => <circle key={i} cx={l} cy={l === 0 ? -26 : -40} r={34} fill={`url(#${id})`} opacity={lights} />)}
    </g>
  );
};

// ---------- a wide-body jet from the side, facing right ----------
// tailEngine = the three-engined jet that lost the strip; hump = the other jet.
export const JetSide: React.FC<{ x: number; y: number; s?: number; pitch?: number; tailEngine?: boolean; hump?: boolean; o?: number; mark?: number }> = ({
  x, y, s = 1, pitch = 0, tailEngine, hump, o = 1, mark = 0,
}) => {
  const id = useId("js");
  return (
    <g transform={`translate(${x} ${y}) scale(${s}) rotate(${-pitch}) translate(-280 -104)`} opacity={o}>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.text} /><stop offset="55%" stopColor={K.hull} /><stop offset="100%" stopColor={K.hullDark} /></linearGradient></defs>
      <path d="M 280 40 V 86 M 548 30 V 88" stroke={K.steel} strokeWidth={8} />
      {[264, 292, 548].map((cx) => <circle key={cx} cx={cx} cy={92} r={12} fill={C.bgGradientBottom} stroke={K.steel} strokeWidth={2} />)}
      <path d="M 38 -28 L 6 -140 L 62 -140 L 138 -34 Z" fill={K.hull} stroke={K.hullDark} strokeWidth={1.5} />
      {tailEngine && <g><rect x={-6} y={-86} width={132} height={34} rx={15} fill={K.hullMid} stroke={K.hullDark} strokeWidth={1.5} /><path d="M 126 -82 v 26" stroke={K.dark} strokeWidth={6} /></g>}
      <path d={hump
        ? "M 0 -20 C 60 -34 120 -37 160 -37 L 396 -37 C 424 -46 446 -61 488 -62 L 572 -61 C 606 -56 642 -24 662 6 C 646 27 610 36 560 36 L 200 36 C 120 34 40 4 0 -20 Z"
        : "M 0 -20 C 60 -34 120 -37 160 -37 L 560 -37 C 612 -36 646 -18 660 4 C 645 26 610 36 560 36 L 200 36 C 120 34 40 4 0 -20 Z"}
        fill={`url(#${id})`} stroke={K.hullDark} strokeWidth={1.5} />
      <path d={hump ? "M 582 -54 L 607 -41 L 592 -38 L 574 -44 Z" : "M 622 -22 L 646 -10 L 630 -8 L 612 -14 Z"} fill={K.dark} />
      {hump && Array.from({ length: 6 }, (_, i) => <rect key={i} x={468 + i * 16} y={-47} width={6} height={7} rx={2} fill={mix(K.dark, C.accentSoft, 0.7)} />)}
      {hump && <g><rect x={222} y={34} width={84} height={30} rx={13} fill={K.hullDark} stroke={K.dark} strokeWidth={2} /><path d="M 303 38 v 22" stroke={C.bgGradientBottom} strokeWidth={6} /></g>}
      {Array.from({ length: 26 }, (_, i) => <rect key={i} x={150 + i * 17} y={-12} width={7} height={8} rx={2} fill={mix(K.dark, C.accentSoft, 0.7)} />)}
      <path d="M 430 12 L 262 46 L 206 46 L 270 12 Z" fill={K.hullMid} stroke={K.hullDark} strokeWidth={1.5} />
      <g>
        <rect x={318} y={38} width={104} height={38} rx={16} fill={K.hullDark} stroke={mark > 0 ? mix(K.dark, C.danger, mark) : K.dark} strokeWidth={2 + 2 * mark} />
        <path d="M 352 38 V 76" stroke={K.dark} strokeWidth={3} /><path d="M 418 42 v 30" stroke={C.bgGradientBottom} strokeWidth={7} />
      </g>
    </g>
  );
};

// ---------- the strip ----------
// 43.5 cm long, about 3 cm wide, slightly bent, 12 uneven holes. Origin = centre, L = length.
const HOLES: [number, number][] = [[0.04, 0], [0.11, 0.18], [0.2, -0.1], [0.255, 0.05], [0.37, 0.2], [0.45, -0.16], [0.52, 0.02], [0.63, 0.16], [0.675, -0.05], [0.79, 0.12], [0.88, -0.2], [0.96, 0.05]];
export const Strip: React.FC<{ x: number; y: number; L: number; rot?: number; glow?: number; tone?: string; o?: number; tilt?: number; sheen?: number }> = ({
  x, y, L, rot = 0, glow = 0, tone = C.accentSoft, o = 1, tilt = 1, sheen,
}) => {
  const id = useId("st");
  const f = useCurrentFrame();
  const h = L * 0.075 * tilt;
  const b = L * 0.035;                                     // how much it bends
  const cy = (t: number) => -b * 4 * t * (1 - t) + b / 2;
  const p = sheen ?? (f % 120) / 120;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot})`} opacity={o} style={glow ? { filter: `drop-shadow(0 0 ${14 * glow}px ${tone})` } : undefined}>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="1" y2="0.2">
          <stop offset="0%" stopColor={K.hullMid} />
          <stop offset={`${Math.max(0, p * 130 - 18)}%`} stopColor={K.hullMid} />
          <stop offset={`${Math.min(100, p * 130)}%`} stopColor={C.text} />
          <stop offset={`${Math.min(100, p * 130 + 18)}%`} stopColor={K.hullMid} />
          <stop offset="100%" stopColor={K.steel} />
        </linearGradient>
      </defs>
      <path d={`M ${-L / 2} ${b / 2 - h / 2} Q 0 ${-b * 1.5 - h / 2} ${L / 2} ${b / 2 - h / 2} L ${L / 2} ${b / 2 + h / 2} Q 0 ${-b * 1.5 + h / 2} ${-L / 2} ${b / 2 + h / 2} Z`}
        fill={`url(#${id})`} stroke={K.hullDark} strokeWidth={Math.max(1, L / 320)} />
      {L > 150 && HOLES.map(([t, dy], i) => (
        <ellipse key={i} cx={-L / 2 + L * t} cy={cy(t) + dy * h} rx={L * 0.0085} ry={L * 0.0085 * Math.min(1, tilt + 0.1)} fill={C.bgGradientBottom} stroke={K.hullDark} strokeWidth={L / 600} />
      ))}
    </g>
  );
};

// ---------- text ----------
export const Txt: React.FC<{ x: number; y: number; s?: number; c?: string; w?: number; a?: "start" | "middle" | "end"; o?: number; head?: boolean; ls?: number; children: React.ReactNode }> = ({
  x, y, s = 28, c = C.text, w = 500, a = "middle", o = 1, head, ls, children,
}) => (
  <text x={x} y={y} fontSize={s} fill={c} fontWeight={w} textAnchor={a} opacity={o} letterSpacing={ls}
    fontFamily={head ? theme.font.heading : theme.font.body} dominantBaseline="middle">{children}</text>
);

// ---------- 113 small lights: a quiet way to show 113 people ----------
export const Lights: React.FC<{ from: number; o?: number; x0?: number; w?: number; y0?: number; h?: number }> = ({ from, o = 1, x0 = 260, w = 1400, y0 = 190, h = 420 }) => {
  const f = useCurrentFrame();
  const r = (n: number) => { const v = Math.sin(n * 78.233 + 11.7) * 43758.5453; return v - Math.floor(v); };
  return (
    <g opacity={o}>
      {Array.from({ length: 113 }, (_, i) => {
        const col = i % 19, row = Math.floor(i / 19);
        const x = x0 + ((col + 0.5 + (r(i) - 0.5) * 0.7) / 19) * w;
        const y = y0 + ((row + 0.5 + (r(i + 200) - 0.5) * 0.7) / 6) * h;
        const p = Math.max(0, Math.min(1, (f - from - r(i + 400) * 70) / 30));
        const tw = 0.75 + 0.25 * Math.sin(f / 22 + i);
        return <g key={i} opacity={p * tw}><circle cx={x} cy={y} r={11} fill={C.accentSoft} opacity={0.16} /><circle cx={x} cy={y} r={3.6} fill={C.text} /></g>;
      })}
    </g>
  );
};
