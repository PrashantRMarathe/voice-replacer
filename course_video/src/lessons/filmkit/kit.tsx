import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { Sfx, CountdownRing } from "../shared/polish";
import { VisualIcon } from "../../components/visualIcons";
import type { Block, Page } from "../plan";
import { quizRevealFrame } from "../plan";
import { fps, theme } from "../../theme";
import { C, K, mix, Txt } from "../cc/art";
import { ease as ease0, Film, lerp, ramp, ScP, Sound, Svg, useCue } from "../cc/film";
import { Belt, F, Glow, Hall, kf, uid, Vignette } from "./art";
import { Badge, cl, Fore, Ic, lin, pop, sp } from "./parts";
import { CAST, HandPose, ik, Mood, MOOD, moods, PArm, Person } from "./people";

// Everything the full film lesson shares: one camera, one factory, people who walk, stand
// and work, and the props they use. World units: belt front edge y = 812, workers behind it.
// two spoken words can be closer together than a movement planned between them: then it is simply done
export const ease = (f: number, a: number, b: number) => (b > a ? ease0(f, a, b) : f >= a ? 1 : 0);
export type P2 = [number, number];
export type V3 = [number, number, number];
export type Who = keyof typeof CAST;
export type HT = [number, number, HandPose?, number?];      // a hand: x, y, pose, angle
export { Badge, cl, Ic, lin, pop, sp, kf, lerp, ramp, moods, MOOD, Sound, Glow };
export const FX = 1130, FY = 590, BY = 812, WY = 618, WK = 1.7;
const INK = mix(C.bgGradientBottom, C.panel, 0.3);

// ---------- camera and place ----------
export const camera = (f: number, ...k: [number, number, number, number][]): V3 => [sp(f, ...k.map((q): P2 => [q[0], q[1]])) + Math.sin(f / 47) * 5, sp(f, ...k.map((q): P2 => [q[0], q[2]])) + Math.sin(f / 61) * 3, sp(f, ...k.map((q): P2 => [q[0], q[3]]))];
export const World: React.FC<{ v: V3; belt?: number; bx?: P2; back?: React.ReactNode; dark?: number; glow?: number; fore?: boolean; over?: React.ReactNode; children?: React.ReactNode }> = ({ v: [cx, cy, z], belt, bx = [-3400, 6200], back, dark = 0, glow = 1, fore, over, children }) => {
  const id = uid("wd"), fl = FY + z * (704 - cy), see = (x: number) => Math.abs(FX + z * (x - cx) - 960) < 1100 + 200 * z;
  return (
    <Svg>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.accentSoft} stopOpacity={0} /><stop offset="100%" stopColor={C.accentSoft} stopOpacity={0.16} /></linearGradient></defs>
      <Hall shift={600 + cx * 0.5} floor={fl} glow={glow} />
      <rect y={fl - 260} width={1920} height={262} fill={`url(#${id})`} />
      <g transform={`translate(${FX - z * cx} ${FY - z * cy}) scale(${z})`}>
        {back}
        {belt !== undefined && (<>
          <Belt y={BY} shift={belt} x0={bx[0]} x1={bx[1]} />
          <rect x={bx[0]} y={868} width={bx[1] - bx[0]} height={2400} fill={mix(C.bg, C.panelBorder, 0.22)} /><rect x={bx[0]} y={868} width={bx[1] - bx[0]} height={34} fill={mix(K.dark, C.bg, 0.3)} />
          {Array.from({ length: Math.floor((bx[1] - bx[0]) / 380) }, (_, i) => bx[0] + 170 + i * 380).map((x) => see(x) && <g key={x}><rect x={x} y={890} width={26} height={176} fill={K.dark} /><rect x={x - 12} y={1058} width={50} height={14} rx={4} fill={K.steel} opacity={0.6} /></g>)}
          <rect x={bx[0]} y={1210} width={bx[1] - bx[0]} height={16} fill={mix(C.accent, C.bg, 0.55)} />
        </>)}
        {children}
      </g>
      {fore && <Fore cx={cx} z={z} />}
      {dark > 0 && <rect width={1920} height={1080} fill={C.bgGradientBottom} opacity={dark} />}
      <Vignette k={0.6} />
      {over}
    </Svg>
  );
};
export const inView = (v: V3, x: number, pad = 420) => Math.abs(FX + v[2] * (x - v[0]) - 960) < 960 + pad * v[2];
// a work place: lamp, shelf with bins, round picture sign
export const Bay: React.FC<{ x: number; sign?: string; tone?: string; shelf?: boolean; seed?: number; w?: number }> = ({ x, sign, tone = C.accent, shelf = true, seed = 0, w = 246 }) => {
  const id = uid("by");
  return (
    <g>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.text} stopOpacity={0.2} /><stop offset="100%" stopColor={C.accentSoft} stopOpacity={0} /></linearGradient></defs>
      {shelf && <><rect x={x - w} y={566} width={w * 2} height={10} fill={K.hullDark} />{[-w + 20, -w + 76, w - 128, w - 72].map((q, j) => <g key={j}><path d={`M ${x + q} 566 V 518 H ${x + q + 48} V 566 Z`} fill={mix([C.accent2, C.accent, K.steel, C.accentSoft][(j + seed) % 4], C.bg, 0.58)} stroke={C.bgGradientBottom} strokeWidth={2} /><path d={`M ${x + q + 6} 518 q 8 -14 18 -6 q 8 -10 18 6`} fill={mix(K.steel, C.text, 0.1)} /></g>)}</>}
      <rect x={x - w - 16} y={350} width={16} height={462} fill={K.hullDark} /><rect x={x + w} y={350} width={16} height={462} fill={K.hullDark} /><rect x={x - w - 38} y={330} width={w * 2 + 76} height={26} rx={6} fill={K.steel} />
      <rect x={x - 150} y={356} width={300} height={9} rx={4} fill={C.text} opacity={0.9} /><path d={`M ${x - 150} 365 L ${x - w + 11} 806 H ${x + w - 11} L ${x + 150} 365 Z`} fill={`url(#${id})`} />
      {sign && <><circle cx={x} cy={300} r={52} fill={C.panel} stroke={tone} strokeWidth={5} /><Ic name={sign} x={x} y={300} s={62} c={tone} /></>}
    </g>
  );
};
export const Table: React.FC<{ x: number; y?: number; w?: number; foot?: number }> = ({ x, y = 760, w = 420, foot = 900 }) => (
  <g><ellipse cx={x} cy={foot + 4} rx={w * 0.55} ry={12} fill={C.bgGradientBottom} opacity={0.5} />{[-1, 1].map((s) => <rect key={s} x={x + s * (w / 2 - 34) - 9} y={y} width={18} height={foot - y} fill={K.hullDark} />)}<path d={`M ${x - w / 2 + 16} ${y - 22} H ${x + w / 2 - 16} L ${x + w / 2} ${y} H ${x - w / 2} Z`} fill={mix(K.steel, C.text, 0.12)} /><rect x={x - w / 2} y={y} width={w} height={16} rx={3} fill={K.steel} /></g>
);

// ---------- people ----------
// behind the belt or a bench: draw part="body" first, then the work, then part="arms"
type Face = { mood?: Mood; turn?: number; gaze?: P2; nod?: number; tilt?: number; lean?: number };
export const Act: React.FC<Face & { who: Who; x: number; y?: number; k?: number; part: "body" | "arms"; L?: HT; R?: HT; o?: number }> = ({ who, x, y = WY, k = WK, part, L, R, mood = MOOD.calm, turn, gaze, nod, tilt, lean = 0, o = 1 }) => {
  const p = { x, y, k, look: CAST[who], lean }, l = L ?? [x - 64 * k, y + 64 * k, "flat", 165], r = R ?? [x + 64 * k, y + 64 * k, "flat", 12];
  return part === "body" ? <Person {...p} mood={mood} turn={turn} gaze={gaze} nod={nod} tilt={tilt} o={o} />
    : <><PArm {...p} side={-1} to={[l[0], l[1]]} pose={l[2]} ha={l[3]} o={o} /><PArm {...p} side={1} to={[r[0], r[1]]} pose={r[2]} ha={r[3]} o={o} /></>;
};
// whole person on the floor, (x, y) = the feet; walks when x changes (see `go`). sit 0 -> 1 = sits down, seat = height of the chair (0 = on the floor)
export const Folk: React.FC<Face & { who: Who; x: number; y?: number; k?: number; dir?: 1 | -1; step?: number; L?: HT; R?: HT; o?: number; sit?: number; seat?: number; carry?: React.ReactNode }> = ({ who, x, y = 930, k = 1.45, dir = 1, step = 0, sit = 0, seat = 100, L, R, mood = MOOD.calm, turn, gaze, nod, tilt, lean = 0, o = 1, carry }) => {
  const look = CAST[who], ph = (x * dir) / (k * 30), G = lerp(212, seat / k + 100, sit), body = y - G * k - Math.abs(Math.sin(ph)) * 3 * k * step, sw = Math.cos(ph) * 22 * step, P = { x: 0, y: 0, k: 1, look, lean };
  const leg = (s: 1 | -1) => {
    const q = ph + (s === 1 ? 0 : Math.PI), T: P2 = [Math.cos(q) * 30 * dir * step + s * 13 * (1 - step) + dir * 52 * sit, G - 8 - Math.max(0, -Math.sin(q)) * 15 * step], Kn = ik([s * 8, 96], T, 57, 57, -dir as 1 | -1), d = `M ${s * 8} 96 L ${Kn.join(" ")} L ${T.join(" ")}`;
    return <g key={s} fill="none" strokeLinecap="round" strokeLinejoin="round"><path d={d} stroke={INK} strokeWidth={24} /><path d={d} stroke={s === 1 ? K.dark : mix(K.dark, C.bg, 0.4)} strokeWidth={19} /><path d={`M ${T[0] - 6 * (step > 0.2 ? dir : s)} ${T[1] + 5} h ${17 * (step > 0.2 ? dir : s)}`} stroke={INK} strokeWidth={15} /></g>;
  };
  const arm = (s: 1 | -1) => { const t = s === -1 ? L : R, r: P2 = [s * 38 + (s === dir ? -sw : sw) * 1.1, 84]; return t ? <PArm {...P} side={s} to={[(t[0] - x) / k, (t[1] - body) / k]} pose={t[2] ?? "grip"} ha={t[3]} /> : <PArm {...P} side={s} to={r} pose="grip" ha={90} />; };
  const far = -dir as 1 | -1, farFront = !!(far === -1 ? L : R);
  return (
    <g transform={`translate(${x} ${body}) scale(${k})`} opacity={o}>
      <ellipse cx={0} cy={G + 2} rx={46} ry={7} fill={C.bgGradientBottom} opacity={0.5} />
      {!farFront && arm(far)}{leg(-1)}{leg(1)}
      <Person {...P} hem={104} mood={mood} turn={turn ?? dir * 0.75 * step} gaze={gaze ?? [dir * 0.5 * step, 0]} nod={nod} tilt={tilt} />
      {farFront && arm(far)}{carry}{arm(dir)}
    </g>
  );
};
// where somebody is on their way: { x, step, dir } from [frame, x] points
export const go = (f: number, k: number, dir: 1 | -1, ...p: P2[]) => { const x = kf(f, ...p), v = (kf(f + 1.5, ...p) - kf(f - 1.5, ...p)) / 3; return { x, k, step: cl(Math.abs(v) / (k * 2.6)), dir: Math.abs(v) > 0.15 ? (v > 0 ? 1 : -1) as 1 | -1 : dir }; };

// ---------- marks, lamps, screens ----------
export const Mark: React.FC<{ ok: boolean; x: number; y: number; s?: number; p?: number; c?: string; w?: number }> = ({ ok, x, y, s = 40, p = 1, c, w }) => p <= 0 ? null : (
  <path d={ok ? `M ${x - s * 0.5} ${y + s * 0.04} L ${x - s * 0.12} ${y + s * 0.4} L ${x + s * 0.55} ${y - s * 0.4}` : `M ${x - s * 0.4} ${y - s * 0.4} L ${x + s * 0.4} ${y + s * 0.4} M ${x + s * 0.4} ${y - s * 0.4} L ${x - s * 0.4} ${y + s * 0.4}`} fill="none" stroke={c ?? (ok ? C.good : C.danger)} strokeWidth={w ?? s * 0.2} strokeLinecap="round" strokeLinejoin="round" pathLength={100} strokeDasharray="100" strokeDashoffset={100 - 100 * cl(p)} />
);
export const Mon: React.FC<{ x: number; y: number; w?: number; h?: number; tone?: string; stand?: number; off?: boolean; o?: number; children?: React.ReactNode }> = ({ x, y, w = 260, h = 170, tone = C.accent, stand = 0, off, o = 1, children }) => (
  <g transform={`translate(${x} ${y})`} opacity={o}>
    {stand > 0 && <rect x={-9} y={h / 2} width={18} height={stand} fill={K.steel} />}
    <rect x={-w / 2 - 10} y={-h / 2 - 10} width={w + 20} height={h + 20} rx={17} fill={K.hullDark} stroke={C.bgGradientBottom} strokeWidth={3} /><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={9} fill={C.bg} />
    {!off && <><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={9} fill={tone} opacity={0.12} stroke={tone} strokeWidth={4} />{children}</>}
  </g>
);
export const Stack: React.FC<{ x: number; y: number; on?: "good" | "danger" | "warn"; k?: number }> = ({ x, y, on, k = 1 }) => {
  const f = useCurrentFrame(), b = 0.75 + 0.25 * Math.sin(f / 4), seg: [string, string, number][] = [["danger", C.danger, -196], ["warn", K.ember, -154], ["good", C.good, -112]];
  return <g transform={`translate(${x} ${y}) scale(${k})`}><rect x={-6} y={-70} width={12} height={70} fill={K.steel} />{seg.map(([n, c, q]) => <g key={n}><rect x={-23} y={q} width={46} height={40} rx={7} fill={on === n ? c : mix(c, C.bg, 0.8)} stroke={C.bgGradientBottom} strokeWidth={2.5} />{on === n && <Glow x={0} y={q + 20} r={130} c={c} o={b} />}</g>)}<path d="M -20 -198 Q 0 -218 20 -198 Z" fill={K.steel} /></g>;
};
export const Beam: React.FC<{ from: P2; to: P2; w?: number; c?: string; o?: number }> = ({ from, to, w = 60, c = C.accentSoft, o = 1 }) => {
  const f = useCurrentFrame(), a = Math.atan2(to[1] - from[1], to[0] - from[0]) + Math.PI / 2, dx = Math.cos(a) * w, dy = Math.sin(a) * w;
  return o <= 0 ? null : <g opacity={o}><path d={`M ${from.join(" ")} L ${to[0] - dx} ${to[1] - dy} L ${to[0] + dx} ${to[1] + dy} Z`} fill={c} opacity={0.24 + 0.08 * Math.sin(f / 2)} /><path d={`M ${from.join(" ")} L ${to[0] + dx * Math.sin(f / 4)} ${to[1] + dy * Math.sin(f / 4)}`} stroke={c} strokeWidth={4} opacity={0.9} /></g>;
};
// hand scanner; (x, y) = its window, a = where it looks (degrees), the grip is at (62, 34)
export const Gun: React.FC<{ x: number; y: number; a?: number; k?: number; lit?: string }> = ({ x, y, a = 180, k = 1, lit = C.accent }) => (
  <g transform={`translate(${x} ${y}) scale(${k}) rotate(${a - 180})`}><path d="M 40 8 L 62 8 L 84 74 L 56 78 Z" fill={K.dark} stroke={C.bgGradientBottom} strokeWidth={3} /><path d="M 0 -20 L 92 -26 Q 106 -8 92 14 L 0 16 Z" fill={mix(C.accent, C.bg, 0.35)} stroke={C.bgGradientBottom} strokeWidth={3} strokeLinejoin="round" /><rect x={-5} y={-18} width={10} height={32} rx={4} fill={lit} /><path d="M 20 -14 L 82 -18" stroke={C.text} strokeWidth={5} opacity={0.3} strokeLinecap="round" /></g>
);
export const Bars: React.FC<{ x: number; y: number; w?: number; h?: number; seed?: number; c?: string }> = ({ x, y, w = 90, h = 50, seed = 1, c = C.bg }) => {
  const n = 13, q = Array.from({ length: n }, (_, i) => 1 + (((i + 1) * 7 * seed + i * i * 3) % 4)), tot = q.reduce((a, b) => a + b, 0) * 1.55; let p = 0;
  return <g transform={`translate(${x - w / 2} ${y - h / 2})`}><rect x={-8} y={-8} width={w + 16} height={h + 16} rx={5} fill={C.text} />{q.map((v, i) => { const r = <rect key={i} x={(p / tot) * w} y={0} width={(v / tot) * w} height={h} fill={c} />; p += v * 1.55; return r; })}</g>;
};
export const Thread: React.FC<{ d: string; p?: number; c?: string; w?: number; pulse?: boolean; o?: number }> = ({ d, p = 1, c = C.accent, w = 7, pulse, o = 1 }) => {
  const f = useCurrentFrame();
  return p <= 0 || o <= 0 ? null : <g fill="none" strokeLinecap="round" opacity={o}><path d={d} stroke={c} strokeWidth={w * 2.6} opacity={0.16} pathLength={100} strokeDasharray="100 100" strokeDashoffset={100 - 100 * p} /><path d={d} stroke={c} strokeWidth={w} pathLength={100} strokeDasharray="100 100" strokeDashoffset={100 - 100 * p} />{pulse && p >= 1 && <path d={d} stroke={C.text} strokeWidth={w} pathLength={100} strokeDasharray="6 94" strokeDashoffset={-(f * 1.6) % 100} />}</g>;
};
export const Paper: React.FC<{ x: number; y: number; w?: number; h?: number; rot?: number; o?: number; k?: number; c?: string; lines?: number; p?: number; children?: React.ReactNode }> = ({ x, y, w = 150, h = 190, rot = 0, o = 1, k = 1, c = F.paper, lines = 0, p = 1, children }) => o <= 0 ? null : (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${k})`} opacity={o}><rect x={-w / 2 + 5} y={-h / 2 + 7} width={w} height={h} rx={7} fill={C.bgGradientBottom} opacity={0.5} /><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={7} fill={c} stroke={INK} strokeWidth={2.5} />{Array.from({ length: lines }, (_, i) => <path key={i} d={`M ${-w * 0.38} ${-h * 0.1 + i * (h * 0.52 / Math.max(1, lines))} h ${w * 0.76 * (i % 3 === 2 ? 0.6 : 1) * cl(p * lines - i)}`} stroke={C.textDim} strokeWidth={h * 0.032} strokeLinecap="round" />)}{children}</g>
);
// light gate: a post with an eye, a lamp and a barrier that drops when it sees something wrong
export const Gate: React.FC<{ x: number; y?: number; shut: number; tone?: string; eye?: P2; eyeO?: number; k?: number; arm?: boolean }> = ({ x, y = BY, shut, tone, eye, eyeO = 1, k = 1, arm = true }) => {
  const f = useCurrentFrame(), c = tone ?? (shut > 0.1 ? C.danger : C.accent);
  return <g>{eye && <Beam from={[x, y - 300 * k]} to={eye} w={46} c={c} o={eyeO} />}<g transform={`translate(${x} ${y}) scale(${k})`}><rect x={-15} y={-330} width={30} height={330} rx={8} fill={K.hullDark} stroke={C.bgGradientBottom} strokeWidth={2} /><rect x={-26} y={-330} width={52} height={50} rx={10} fill={K.steel} /><circle cy={-305} r={13} fill={c} /><circle cy={-364} r={30} fill={c} opacity={shut > 0.1 ? 0.8 + 0.2 * Math.sin(f / 3) : 0.55} />{shut > 0.1 && <Glow x={0} y={-364} r={150} c={C.danger} o={0.8 * shut} />}
    {arm && <g transform={`translate(36 0) rotate(${lerp(-86, 0, shut)})`}><rect x={-13} y={-150} width={26} height={150} rx={8} fill={C.danger} stroke={C.bgGradientBottom} strokeWidth={2} /><path d="M -13 -122 h 26 M -13 -82 h 26 M -13 -42 h 26" stroke={C.text} strokeWidth={10} /></g>}</g></g>;
};
// a carton: draw part="back", then what is inside, then part="front"; (x, y) = bottom middle
export const Carton: React.FC<{ x: number; y: number; w?: number; h?: number; open?: number; part: "back" | "front"; tape?: number; children?: React.ReactNode }> = ({ x, y, w = 360, h = 190, open = 1, part, tape = 0, children }) => {
  const c = "#b98a5a", cc = mix(c, C.bg, 0.12), d = 34, fl = (s: 1 | -1) => `M ${s * w / 2} ${-h} L ${s * lerp(2, w / 2 + 92, open)} ${-h - lerp(6, 34, open)} L ${s * lerp(2, w / 2 + 74, open)} ${-h - d + lerp(0, 8, open)} L ${s * (w / 2 - 16)} ${-h - d} Z`;
  return part === "back" ? <g transform={`translate(${x} ${y})`}><ellipse rx={w * 0.56} ry={12} fill={C.bgGradientBottom} opacity={0.6} /><path d={`M ${-w / 2 + 16} ${-h - d} H ${w / 2 - 16} L ${w / 2} ${-h} H ${-w / 2} Z`} fill={mix(c, C.bg, 0.6)} /></g>
    : <g transform={`translate(${x} ${y})`}><rect x={-w / 2} y={-h} width={w} height={h} rx={4} fill={cc} stroke={INK} strokeWidth={3} /><path d={`M ${-w / 2 + 8} -14 H ${w / 2 - 8}`} stroke={mix(c, C.bg, 0.35)} strokeWidth={5} />{([-1, 1] as const).map((s) => <path key={s} d={fl(s)} fill={mix(c, C.text, 0.12)} stroke={INK} strokeWidth={3} strokeLinejoin="round" />)}{tape > 0 && <rect x={-w / 2} y={-h - 26} width={w * tape} height={20} fill={mix(C.accentSoft, C.text, 0.4)} opacity={0.85} />}{children}</g>;
};
// two pins of different size, and a panel that only sits one way round; (x, y) = middle of the base
export const PinPlate: React.FC<{ x: number; y: number; k?: number; flip?: number; h?: number; tilt?: number; tone?: string; panel?: boolean; up?: number }> = ({ x, y, k = 1, flip = 1, h = 0, tilt = 0, tone, panel = true, up = 1 }) => {
  const s = Math.abs(flip) < 0.1 ? 0.1 * Math.sign(flip || 1) : flip, pin = mix(C.accent, C.text, 0.25);
  return (
    <g transform={`translate(${x} ${y}) scale(${k})`}>
      <rect x={-176} y={0} width={352} height={30} rx={7} fill={K.hullDark} stroke={C.bgGradientBottom} strokeWidth={3} />
      <path d="M -116 2 V -44 Q -92 -64 -68 -44 V 2 Z" fill={pin} stroke={INK} strokeWidth={3} /><path d="M 82 2 V -28 Q 92 -40 102 -28 V 2 Z" fill={pin} stroke={INK} strokeWidth={3} />
      {panel && <g transform={`translate(0 ${-h}) rotate(${tilt} ${-92} 0) translate(0 -42) scale(${s} ${Math.abs(up) < 0.1 ? 0.1 : up}) translate(0 42)`} style={tone ? { filter: `drop-shadow(0 0 14px ${tone})` } : undefined}>
        <path d="M -170 -2 V -82 H 170 V -2 H 110 V -34 Q 92 -48 74 -34 V -2 H -62 V -50 Q -92 -72 -122 -50 V -2 Z" fill={mix(F.lid, F.lidHi, 0.4)} stroke={INK} strokeWidth={3.5} strokeLinejoin="round" /><path d="M -160 -74 H 160" stroke={C.text} strokeWidth={4} opacity={0.4} strokeLinecap="round" />
        <path d="M 20 -28 L 34 -58 L 48 -28 Z" fill={C.accent2} stroke={INK} strokeWidth={2} />{[-30, -14, 2].map((q) => <path key={q} d={`M ${q} -56 V -32`} stroke={F.lidLo} strokeWidth={6} strokeLinecap="round" />)}
      </g>}
    </g>
  );
};
export const Ask: React.FC<{ x: number; y: number; p: number; r?: number; c?: string }> = ({ x, y, p, r = 58, c = C.accent2 }) => { const f = useCurrentFrame(); return p <= 0 ? null : <g transform={`translate(${x} ${y + Math.sin(f / 9) * 5}) scale(${p})`}><circle r={r * 1.25} fill={c} opacity={0.16} /><path d={`M ${-r * 0.3} ${r * 0.8} L ${-r * 0.75} ${r * 1.45} L ${r * 0.25} ${r * 0.94} Z`} fill={c} /><circle r={r} fill={C.bg} stroke={c} strokeWidth={r * 0.11} /><Txt x={0} y={r * 0.06} s={r * 1.25} w={700} head c={c}>?</Txt></g>; };
export const Burst: React.FC<{ x: number; y: number; at: number; c?: string; r?: number }> = ({ x, y, at, c = C.good, r = 90 }) => { const f = useCurrentFrame(), q = lin(f, at, at + 18); return q > 0 && q < 1 ? <g fill="none" stroke={c}>{Array.from({ length: 9 }, (_, i) => { const a = (i / 9) * Math.PI * 2 - 0.5; return <path key={i} d={`M ${x + Math.cos(a) * r * (0.5 + q * 0.6)} ${y + Math.sin(a) * r * (0.5 + q * 0.6)} L ${x + Math.cos(a) * r * (0.7 + q * 0.8)} ${y + Math.sin(a) * r * (0.7 + q * 0.8)}`} strokeWidth={9 * (1 - q)} strokeLinecap="round" />; })}</g> : null; };
export { Txt, C, K, mix, F };

// ---------- the page: each box is large while it is spoken, then shrinks to a small label ----------
const lines = (t: string) => { if (t.length <= 46) return 1; let n = 1, w = 0; for (const s of t.split(" ")) { if (w && w + 1 + s.length > 41) { n++; w = s.length; } else w += (w ? 1 : 0) + s.length; } return Math.max(2, n); };
export const FilmPg: React.FC<{ page: Page; total: number; label: string; Art: React.FC<ScP>; icons: [string, string][] }> = ({ page, total, label, Art, icons }) => {
  const f = useCurrentFrame(), { durationInFrames: dur } = useVideoConfig(), c = useCue(page.key);
  const at = page.bullets.map((_, i) => Math.max(16 + i * 4, Math.round((page.at?.[i] ?? 1 + i) * fps) - 4)), ex = Math.max(16, Math.round((page.exampleAt ?? 6) * fps) - 4);
  const items = [...page.bullets.map((t, i) => ({ t, at: at[i], hold: 78, icon: icons[i] })), { t: page.example, at: ex, hold: 112, icon: icons[page.bullets.length] }].sort((a, b) => a.at - b.at);
  const shr = items.map((q, i) => { const e = Math.min(q.at + q.hold, (items[i + 1]?.at ?? 9e6) - 16); return ease(f, e, e + 16); }), tp = ease(f, 70, 92);
  let y = lerp(262, 206, tp);
  return (
    <Film>
      <Art at={at} ex={ex} c={c} dur={dur} />
      <AbsoluteFill style={{ background: `linear-gradient(180deg, ${C.bg}c8 0%, ${C.bg}00 24%)` }} />
      <AbsoluteFill style={{ opacity: ease(f, items[0].at, items[0].at + 40), background: `linear-gradient(90deg, ${C.bg}d8 0%, ${C.bg}b8 20%, ${C.bg}00 36%)`, maskImage: "linear-gradient(180deg, #000 52%, transparent 74%)", WebkitMaskImage: "linear-gradient(180deg, #000 52%, transparent 74%)" }} />
      <div style={{ position: "absolute", left: 90, top: 112, transform: `scale(${lerp(1, 0.6, tp)})`, transformOrigin: "0 0", whiteSpace: "nowrap" }}>
        <div style={{ color: C.accent, fontFamily: theme.font.body, fontSize: 26, fontWeight: 700, letterSpacing: 3 }}>{label}</div>
        <div style={{ color: C.text, fontFamily: theme.font.heading, fontSize: 70, fontWeight: 700, lineHeight: 1.15, textShadow: `0 2px 18px ${C.bg}` }}>{page.title}</div>
      </div>
      <div style={{ position: "absolute", right: 90, top: 116, color: C.textDim, fontFamily: theme.font.body, fontSize: 24, fontWeight: 600 }}>{`${String(page.num).padStart(2, "0")} / ${total}`}</div>
      {items.map((q, i) => {
        const rows = lines(q.t), s = lerp(1, 0.66, shr[i]), top = y, [icon, tone] = q.icon, on = interpolate(f, [q.at, q.at + 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        if (f >= q.at) y += ([0, 92, 105, 141, 176][rows] + 12) * s;
        return on > 0 ? (
          <div key={i} style={{ position: "absolute", left: 90, top, opacity: on * lerp(1, 0.82, shr[i]), transform: `translateX(${(1 - on) * -30}px) scale(${s})`, transformOrigin: "0 0", display: "flex", alignItems: "center", gap: 18, width: rows > 1 ? 720 : "auto", padding: "14px 26px 14px 18px", borderRadius: 18, background: `${C.bg}e8`, border: `${lerp(3, 2.4, shr[i])}px solid ${tone}`, boxShadow: `0 0 ${lerp(30, 0, shr[i])}px ${tone}55` }}>
            <div style={{ flex: "none", width: 56, height: 56, borderRadius: 14, background: `${tone}26`, display: "flex", alignItems: "center", justifyContent: "center" }}><VisualIcon name={icon} color={tone} size={42} progress={1} /></div>
            <div style={{ color: C.text, fontFamily: theme.font.body, fontSize: rows > 1 ? 29 : 34, fontWeight: 600, lineHeight: 1.22, whiteSpace: rows > 1 ? "normal" : "nowrap" }}>{q.t}</div>
          </div>
        ) : null;
      })}
      {items.map((q, i) => <Sfx key={i} name="card" at={q.at} volume={0.22} />)}
    </Film>
  );
};

// ---------- the quiz: hanging boards in the factory; the wrong ones drop away ----------
export const FilmQuiz: React.FC<{ q: NonNullable<Block["quiz"]>; Art: React.FC<{ rv: number }> }> = ({ q, Art }) => {
  const f = useCurrentFrame(), rv = quizRevealFrame(q.think, fps), done = f >= rv, n = q.options.length, H = n > 3 ? 92 : 104, top = 380;
  return (
    <Film>
      <Art rv={rv} />
      <AbsoluteFill style={{ background: `linear-gradient(90deg, ${C.bg}f0 0%, ${C.bg}d0 42%, ${C.bg}00 62%)` }} />
      <div style={{ position: "absolute", left: 110, top: 118, width: 940, transform: `translateY(${(1 - ramp(f, 4, 16)) * -24}px)`, opacity: ramp(f, 4, 16) }}>
        <div style={{ display: "inline-block", color: C.bg, background: C.accent, fontFamily: theme.font.body, fontSize: 24, fontWeight: 700, letterSpacing: 2, padding: "6px 20px", borderRadius: 20 }}>{`QUICK CHECK #${q.num}`}</div>
        <div style={{ color: C.text, fontFamily: theme.font.heading, fontSize: n > 3 ? 40 : 46, fontWeight: 600, lineHeight: 1.22, marginTop: 16 }}>{q.question}</div>
      </div>
      {q.options.map((t, i) => {
        const ok = i === q.correct, on = ramp(f, 40 + i * 9, 18), fall = done && !ok ? Math.max(0, f - rv - 4 - i * 4) : 0, gone = lin(fall, 14, 30), up = done && ok ? ease(f, rv + 22, rv + 44) : 0;
        return gone >= 1 ? null : (
          <div key={i} style={{ position: "absolute", left: 110, top: top + i * (H + 18) - up * i * (H + 18), width: 900, minHeight: H, boxSizing: "border-box", display: "flex", alignItems: "center", gap: 22, padding: "12px 26px", borderRadius: 18, background: `${C.panel}f4`, border: `3px solid ${done && ok ? C.good : C.panelBorder}`, boxShadow: done && ok ? `0 0 34px ${C.good}66` : "none", opacity: on * (1 - gone), transformOrigin: "0 0", transform: `translate(${(1 - on) * -40}px, ${0.5 * fall * fall}px) rotate(${fall * 0.55 * (i % 2 ? -1 : 1)}deg) scale(${done && ok ? 1 + 0.03 * Math.sin(lin(f, rv, rv + 14) * Math.PI) : 1})` }}>
            <div style={{ flex: "none", width: 56, height: 56, borderRadius: 14, background: done && ok ? C.good : C.panelBorder, color: done && ok ? C.bg : C.text, fontFamily: theme.font.heading, fontWeight: 700, fontSize: 32, display: "flex", alignItems: "center", justifyContent: "center" }}>{done && ok ? "✓" : "ABCD"[i]}</div>
            <div style={{ color: C.text, fontFamily: theme.font.body, fontSize: n > 3 ? 31 : 36, fontWeight: 600, lineHeight: 1.2 }}>{t}</div>
          </div>
        );
      })}
      {!done && <div style={{ position: "absolute", left: 1480, top: 806, transform: "scale(1.05)" }}><CountdownRing start={36} end={rv} /></div>}
      {done && <div style={{ position: "absolute", left: 110, top: top + H + 60, width: 900, boxSizing: "border-box", opacity: ramp(f, rv + 40, 16), background: `${C.good}1c`, border: `2.5px solid ${C.good}`, borderRadius: 18, padding: "20px 28px", color: C.text, fontFamily: theme.font.body, fontSize: 32, lineHeight: 1.36 }}>{q.explanation}</div>}
      <Sfx name="sting" at={0} volume={0.4} />
      {Array.from({ length: Math.max(0, Math.floor(q.think)) }, (_, i) => <Sfx key={i} name="tick" at={36 + i * fps} volume={0.25} />)}
      <Sfx name="reveal" at={rv} volume={0.4} />
    </Film>
  );
};
