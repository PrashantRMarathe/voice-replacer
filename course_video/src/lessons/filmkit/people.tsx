import React from "react";
import { Easing, useCurrentFrame } from "remotion";
import { C, K, mix } from "../cc/art";
import { F, uid } from "./art";

// Livelier people for the film scenes: eyes that look at things and blink, heads that
// turn, faces that blend from one mood to the next, arms with real elbows and hands,
// and a walk. Units: head radius ~31, chest at (0, 0), belt line ~ (0, 110). k = scale.
type P2 = [number, number];
const INK = mix(C.bgGradientBottom, C.panel, 0.3);
const io = Easing.inOut(Easing.cubic);
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));

// ---------- moods ----------
export type Mood = { smile: number; open: number; raise: number; worry: number; lid: number };
const M = (smile: number, open: number, raise: number, worry: number, lid: number): Mood => ({ smile, open, raise, worry, lid });
export const MOOD = {
  calm: M(0.45, 0, 0, 0, 1), happy: M(1, 0.35, 0.35, 0, 0.92), focus: M(0.4, 0, -0.15, 0, 0.84), surprise: M(-0.1, 0.8, 1, 0.2, 1.18),
  worry: M(-0.75, 0, 0.3, 1, 0.98), tired: M(-0.15, 0, -0.1, 0.45, 0.5), sad: M(-0.9, 0, 0.1, 1, 0.72),
};
export type MoodName = keyof typeof MOOD;
// moods(f, [0, "calm"], [90, "surprise"]) -> blends over 8 frames at each change
export const moods = (f: number, ...k: [number, MoodName][]): Mood => {
  let m: Mood = MOOD[k[0][1]];
  for (let i = 1; i < k.length; i++) { const p = io(cl((f - k[i][0]) / 8)), n = MOOD[k[i][1]]; if (p > 0) m = M(lerp(m.smile, n.smile, p), lerp(m.open, n.open, p), lerp(m.raise, n.raise, p), lerp(m.worry, n.worry, p), lerp(m.lid, n.lid, p)); }
  return m;
};

// ---------- the cast ----------
export type Look = {
  skin: string; hair: string; head: "cap" | "scarf" | "bun" | "short" | "pony"; wear: string; coat: string; shirt: string;
  glasses?: "safety" | "round"; beard?: "moustache" | "beard"; glove?: boolean; ear?: boolean; build?: number; female?: boolean; seed: number; open?: boolean;
};
// skin and hair are the only tones outside theme.ts (like components/characters.tsx)
export const CAST: Record<"meera" | "arif" | "noor" | "asha" | "ravi" | "divya" | "host" | "director" | "cook" | "cook2" | "cook3", Look> = {
  meera: { skin: "#e8b98f", hair: "#2a1c16", head: "cap", wear: mix(C.accent2, C.panelBorder, 0.35), coat: F.coat, shirt: C.accent2, glasses: "safety", glove: true, ear: true, female: true, seed: 3 },
  noor: { skin: "#d9a679", hair: "#2a1c16", head: "scarf", wear: mix(C.accent, C.bg, 0.3), coat: F.coat, shirt: mix(C.accent, C.bg, 0.3), glove: true, female: true, seed: 11, build: 0.97 },
  arif: { skin: "#a86f47", hair: "#1c1512", head: "cap", wear: mix(C.textDim, C.panelBorder, 0.45), coat: F.coat, shirt: K.dark, beard: "beard", glove: true, seed: 23, build: 1.14 },
  asha: { skin: "#c08a5e", hair: "#b9bfca", head: "bun", wear: "#b9bfca", coat: mix(C.accent, C.bg, 0.12), shirt: C.text, glasses: "round", ear: true, female: true, seed: 37, open: true },
  ravi: { skin: "#8d5a3a", hair: "#15100e", head: "short", wear: "#15100e", coat: mix(C.accent2, C.bg, 0.5), shirt: C.text, beard: "moustache", seed: 51, build: 1.08, open: true },
  divya: { skin: "#e8b98f", hair: "#241a2b", head: "pony", wear: "#241a2b", coat: C.accent2, shirt: C.text, ear: true, female: true, seed: 71, open: true },
  // not in the factory: a host, a director, three cooks
  host: { skin: "#e8b98f", hair: "#2a1c16", head: "bun", wear: "#2a1c16", coat: mix(C.accent, C.bg, 0.42), shirt: C.text, ear: true, female: true, seed: 3, open: true },
  director: { skin: "#c08a5e", hair: "#8a909c", head: "short", wear: "#8a909c", coat: mix(C.panelBorder, C.accent2, 0.18), shirt: C.text, beard: "moustache", seed: 61, build: 1.12, open: true },
  cook: { skin: "#a86f47", hair: "#1c1512", head: "short", wear: "#1c1512", coat: F.coat, shirt: C.danger, beard: "moustache", seed: 27, build: 1.1 },
  cook2: { skin: "#d9a679", hair: "#2a1c16", head: "pony", wear: "#2a1c16", coat: F.coat, shirt: C.good, ear: true, female: true, seed: 45 },
  cook3: { skin: "#e8b98f", hair: "#5b3a22", head: "short", wear: "#5b3a22", coat: F.coat, shirt: C.accent2, beard: "beard", seed: 13, build: 1.06 },
};
const shade = (c: string, t = 0.28) => mix(c, "#5a2f2a", t);

// ---------- head ----------
export type HeadP = { back?: boolean; look: Look; mood: Mood; turn?: number; nod?: number; tilt?: number; gaze?: P2 };
export const Head: React.FC<HeadP> = ({ look, mood, turn = 0, nod = 0, tilt = 0, gaze = [0, 0], back }) => {
  const f = useCurrentFrame(), id = uid("hd"), t = cl(turn, -1, 1), at = Math.abs(t);
  // blink about every 3 seconds, sometimes twice
  const cyc = 84 + (look.seed % 5) * 9, bf = (f + look.seed * 13) % cyc, dbl = Math.floor((f + look.seed * 13) / cyc) % 3 === 0;
  const blink = Math.max(bf < 7 ? 1 - Math.abs(bf - 3) / 3.5 : 0, dbl && bf > 9 && bf < 16 ? 1 - Math.abs(bf - 12) / 3.5 : 0);
  const op = cl(mood.lid * (1 - cl(blink * 1.15)), 0, 1.25);
  const lo = shade(look.skin), line = mix(look.skin, "#2a1512", 0.62), fx = t * 9;
  const eye = (s: 1 | -1) => {
    const w = 1 - (s === Math.sign(t) ? at * 0.28 : 0), x = s * 11.8 * (1 - at * 0.1), h = 6.1 * op;
    return (
      <g key={s} transform={`translate(${x} -1) scale(${w} 1)`}>
        {op > 0.16 ? (<>
          <clipPath id={`${id}e${s}`}><ellipse rx={6.3} ry={h} /></clipPath>
          <ellipse rx={6.3} ry={h} fill="#fbfdff" />
          <g clipPath={`url(#${id}e${s})`}><circle cx={cl(gaze[0], -1, 1) * 2.9} cy={cl(gaze[1], -1, 1) * 2.4} r={3.9} fill={mix(look.hair, "#3b2314", 0.75)} /><circle cx={cl(gaze[0], -1, 1) * 2.9} cy={cl(gaze[1], -1, 1) * 2.4} r={2} fill="#0b0d14" /><circle cx={cl(gaze[0], -1, 1) * 2.9 + 1.3} cy={cl(gaze[1], -1, 1) * 2.4 - 1.5} r={1.1} fill="#ffffff" /><rect x={-7} y={-h - 1} width={14} height={2.6} fill={line} opacity={0.35} /></g>
          <path d={`M -6.6 ${-h * 0.35} Q 0 ${-h * 1.42} 6.6 ${-h * 0.35}`} fill="none" stroke={INK} strokeWidth={2.1} strokeLinecap="round" />
          {look.female && <path d={`M ${s * 6.2} ${-h * 0.45} l ${s * 3} -2`} stroke={INK} strokeWidth={1.8} strokeLinecap="round" />}
        </>) : <path d="M -6.2 0.6 Q 0 3.6 6.2 0.6" fill="none" stroke={INK} strokeWidth={2.2} strokeLinecap="round" />}
      </g>
    );
  };
  const brow = (s: 1 | -1) => { const r = mood.raise * 4, y = -13.2 - r; return <path key={s} d={`M ${s * 18.5} ${y + 1.4 + mood.worry * 1.8} Q ${s * 12} ${y - 2.6 + mood.worry} ${s * 5.6} ${y - mood.worry * 3.6 + (mood.raise < 0 ? 1 : 0)}`} fill="none" stroke={look.beard ? look.hair : mix(look.hair, line, look.head === "bun" ? 0.35 : 0.1)} strokeWidth={look.beard ? 3.4 : 2.6} strokeLinecap="round" />; };
  const my = 17.5, mw = 8.2, sm = mood.smile;
  const lip = look.female ? mix(C.danger, "#7a3030", 0.45) : line;
  const ears = (s: 1 | -1) => { const near = t * s < 0; return { x: s * (30.5 - (near ? at * 9 : at * 1)), near, s }; };
  const Ear = ({ e }: { e: ReturnType<typeof ears> }) => look.head === "scarf" ? null : <g><ellipse cx={e.x} cy={3} rx={5.2} ry={7} fill={look.skin} stroke={INK} strokeWidth={2} /><path d={`M ${e.x} 0 q ${e.s * 2.4} 3 0 5.6`} fill="none" stroke={lo} strokeWidth={1.6} />{look.ear && <circle cx={e.x} cy={11.4} r={2.5} fill="#f2c94c" />}</g>;
  const L = ears(-1), R = ears(1), hx = -t * 5;
  const T0 = `translate(${t * 2.5} ${nod}) rotate(${tilt} 0 34)`;
  if (back) return (
    <g transform={T0}>
      {look.head === "pony" && <g fill={look.hair}><path d={`M ${-33 + hx} -8 C ${-48 + hx} 24 ${-46 + hx} 58 ${-34 + hx} 70 C ${-14 + hx} 76 ${14 + hx} 76 ${34 + hx} 70 C ${46 + hx} 58 ${48 + hx} 24 ${33 + hx} -8 Z`} /></g>}
      {look.head === "bun" && <g><circle cx={hx * 1.6 + 4} cy={-45} r={14} fill={look.hair} stroke={INK} strokeWidth={2.4} /><path d={`M ${hx * 1.6 - 5} -47 q 9 -8 18 0`} fill="none" stroke={mix(look.hair, INK, 0.3)} strokeWidth={2} /></g>}
      {look.head === "scarf" && <path d="M 0 -43 C -46 -43 -42 8 -37 28 C -34 50 -24 62 0 62 C 24 62 34 50 37 28 C 42 8 46 -43 0 -43 Z" fill={mix(look.wear, C.bg, 0.3)} stroke={INK} strokeWidth={2.6} />}
    </g>
  );
  return (
    <g transform={T0}>
      {/* behind the head */}
      {!L.near && <Ear e={L} />}{!R.near && <Ear e={R} />}
      <defs><radialGradient id={id} cx={0.42 + t * 0.1} cy="0.38" r="0.72"><stop offset="0%" stopColor={mix(look.skin, "#fff3e2", 0.3)} /><stop offset="70%" stopColor={look.skin} /><stop offset="100%" stopColor={shade(look.skin, 0.16)} /></radialGradient></defs>
      <path d="M -30.5 -6 C -31 -42 31 -42 30.5 -6 C 30.5 16 17 34 0 34 C -17 34 -30.5 16 -30.5 -6 Z" fill={`url(#${id})`} stroke={INK} strokeWidth={2.6} />
      <path d="M 30 -8 C 30.5 15 17 33 1 33.4 C 13 27 21 11 21 -10 Z" fill={lo} opacity={0.3} />
      {at > 0.12 && L.near && <Ear e={L} />}{at > 0.12 && R.near && <Ear e={R} />}
      {at <= 0.12 && <><Ear e={L} /><Ear e={R} /></>}
      {look.beard === "beard" && <path d={`M -30 0 C -30 22 -17 36 0 36 C 17 36 30 22 30 0 C 27 8 ${20 + fx * 0.6} 12 ${12 + fx} 11.4 C ${6 + fx} 8.8 ${-6 + fx} 8.8 ${-12 + fx} 11.4 C ${-20 + fx * 0.6} 12 -27 8 -30 0 Z`} fill={look.hair} />}
      {/* the face slides sideways as the head turns */}
      <g transform={`translate(${fx} 0) scale(${1 - at * 0.07} 1)`}>
        <ellipse cx={-17} cy={11} rx={5.4} ry={3.2} fill="#f08f78" opacity={look.beard === "beard" ? 0 : 0.32} /><ellipse cx={17} cy={11} rx={5.4} ry={3.2} fill="#f08f78" opacity={look.beard === "beard" ? 0 : 0.32} />
        {eye(-1)}{eye(1)}{brow(-1)}{brow(1)}
        <path d={`M ${t * 3} 1 q ${t < -0.1 ? -4 : 4} 6.4 ${t < -0.1 ? 1 : -1} 8`} fill="none" stroke={lo} strokeWidth={2.3} strokeLinecap="round" />
        {mood.open > 0.06
          ? <g><path d={`M ${-mw} ${my - sm * 2} Q 0 ${my - 1 + sm * 2.4} ${mw} ${my - sm * 2} Q 0 ${my + sm * 6 + mood.open * 15} ${-mw} ${my - sm * 2} Z`} fill="#5a2427" stroke={lip} strokeWidth={2} strokeLinejoin="round" />{sm > 0.4 && <path d={`M ${-mw + 2} ${my - sm * 1.4} Q 0 ${my + sm * 2.4} ${mw - 2} ${my - sm * 1.4} L ${mw - 3} ${my + 0.8} Q 0 ${my + 3.4 + sm * 1.4} ${-mw + 3} ${my + 0.8} Z`} fill="#ffffff" />}</g>
          : <path d={`M ${-mw} ${my - sm * 2} Q 0 ${my + sm * 5.6} ${mw} ${my - sm * 2}`} fill="none" stroke={lip} strokeWidth={look.female ? 3.1 : 2.6} strokeLinecap="round" />}
        {look.beard === "moustache" && <path d="M -12.5 13.6 Q -6 7.4 0 10.6 Q 6 7.4 12.5 13.6 Q 5.6 15.4 0 13.8 Q -5.6 15.4 -12.5 13.6 Z" fill={look.hair} />}
        {look.glasses && (
          <g fill="none" stroke={look.glasses === "safety" ? mix(C.accent2, C.text, 0.5) : INK} strokeWidth={2} opacity={0.95}>
            {look.glasses === "safety" ? <path d="M -21 -8 H -4 Q 0 -5 4 -8 H 21 V 2 Q 20 8 13 8 Q 5 8 3 1 Q 0 -2 -3 1 Q -5 8 -13 8 Q -20 8 -21 2 Z" fill={C.accent2} fillOpacity={0.12} /> : <><circle cx={-11.8} cy={-0.5} r={9.4} /><circle cx={11.8} cy={-0.5} r={9.4} /><path d="M -2.4 -1.5 Q 0 -3.4 2.4 -1.5" /></>}
            <path d={`M -21 -4 L ${-31 - fx} -5 M 21 -4 L ${31 - fx} -5`} />
            <path d="M -16 -5 l 4 -2" stroke={C.text} opacity={0.8} />
          </g>
        )}
      </g>
      {/* on top of the head */}
      {look.head === "cap" && <g stroke={INK} strokeWidth={2.4}><path d="M -33 -9 C -36 -50 36 -50 33 -9 C 17 -16 -17 -16 -33 -9 Z" fill={look.wear} /><path d={`M ${-25 + t * 9} -14.5 C ${-20 + t * 17} ${-4 + at * 1} ${20 + t * 17} ${-4 + at * 1} ${25 + t * 9} -14.5 C ${12 + t * 9} -19 ${-12 + t * 9} -19 ${-25 + t * 9} -14.5 Z`} fill={mix(look.wear, C.bg, 0.38)} /><path d={`M ${t * 8} -41 C ${t * 13} -34 ${t * 14} -26 ${t * 12} -18`} fill="none" stroke={mix(look.wear, C.bg, 0.35)} strokeWidth={1.8} /><path d="M -22 -27 Q -14 -35 -2 -35.5" fill="none" stroke={mix(look.wear, C.text, 0.4)} strokeWidth={3} strokeLinecap="round" opacity={0.6} /></g>}
      {look.head === "scarf" && <g stroke={INK} strokeWidth={2.4} strokeLinejoin="round"><path d={`M -32 0 C -36 -46 36 -46 32 0 C 29 -20 ${14 + fx * 0.5} -25 ${fx * 0.6} -25 C ${-14 + fx * 0.5} -25 -29 -20 -32 0 Z`} fill={look.wear} /><path d="M -32 -2 C -30 25 -15 33 0 33 C 15 33 30 25 32 -2 C 39 24 34 62 0 64 C -34 62 -39 24 -32 -2 Z" fill={look.wear} /><path d="M -27 28 C -12 46 12 46 29 24 M -20 46 C -6 56 10 54 24 42" fill="none" stroke={mix(look.wear, C.bg, 0.35)} strokeWidth={2} /></g>}
      {look.head === "bun" && <g><path d={`M -33 0 C -38 -48 38 -48 33 0 C 28 -17 ${12 + fx} -25 ${-3 + fx} -24 C ${-16 + fx} -22 -28 -15 -33 0 Z`} fill={look.hair} stroke={INK} strokeWidth={2.4} strokeLinejoin="round" /><path d={`M ${-14 + fx} -34 Q ${-2 + fx} -40 ${14 + fx} -36`} fill="none" stroke={C.text} strokeWidth={2.4} strokeLinecap="round" opacity={0.6} /></g>}
      {look.head === "short" && <path d={`M -32.5 -2 C -39 -49 40 -49 32.5 -2 C 31 -13 28 -19 ${20 + fx * 0.4} -22 C ${6 + fx * 0.4} -17 ${-14 + fx * 0.4} -19 -25 -23 C -29 -17 -31 -12 -32.5 -2 Z`} fill={look.hair} stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />}
      {look.head === "pony" && <g><path d={`M -33 2 C -39 -49 39 -49 33 2 C 30 -15 ${19 + fx * 0.6} -23 ${9 + fx * 0.6} -25 C ${2 + fx * 0.6} -14 ${-20 + fx * 0.6} -13 -33 2 Z`} fill={look.hair} stroke={INK} strokeWidth={2.2} strokeLinejoin="round" /><path d="M -14 -31 Q 0 -36 14 -32" fill="none" stroke={mix(look.hair, C.text, 0.4)} strokeWidth={3} strokeLinecap="round" opacity={0.6} /></g>}
    </g>
  );
};

// ---------- body (no arms: <PArm> is drawn above or below other things) ----------
export type PersonP = { x: number; y: number; k: number; look: Look; lean?: number };
const breath = (f: number, seed: number) => Math.sin((f + seed * 7) / 23);
const root = (p: PersonP, f: number) => `translate(${p.x} ${p.y + breath(f, p.look.seed) * 1.6}) scale(${p.k}) rotate(${p.lean ?? 0} 0 110)`;
export const Person: React.FC<PersonP & Omit<HeadP, "look" | "back"> & { o?: number; hem?: number }> = ({ mood, turn, nod, tilt, gaze, o = 1, hem = 128, ...p }) => {
  const f = useCurrentFrame(), id = uid("ps"), { look } = p, b = look.build ?? 1, w = 41 * b, lo = mix(look.coat, C.panelBorder, 0.28), br = breath(f, look.seed);
  return (
    <g transform={root(p, f)} opacity={o}>
      <defs><linearGradient id={id} x1="0" y1="0" x2="1" y2="0.25"><stop offset="0%" stopColor={mix(look.coat, C.text, 0.12)} /><stop offset="60%" stopColor={look.coat} /><stop offset="100%" stopColor={lo} /></linearGradient></defs>
      <g transform="translate(0 -70)"><Head back look={look} mood={mood} turn={turn} nod={(nod ?? 0) + br * 0.5} tilt={tilt} /></g>
      <path d={`M -9.5 -44 H 9.5 V -14 Q 0 -4 -9.5 -14 Z`} fill={shade(look.skin, 0.22)} />
      <path d={`M ${-w} ${-9 - br * 0.6} Q ${-w * 0.7} -21 -12 -25 Q 0 -13 12 -25 Q ${w * 0.7} -21 ${w} ${-9 - br * 0.6} Q ${w + 6} 22 ${w + 3} 62 L ${w + (hem > 120 ? 6 : 2)} ${hem} H ${-w - (hem > 120 ? 6 : 2)} L ${-w - 3} 62 Q ${-w - 6} 22 ${-w} ${-9 - br * 0.6} Z`} fill={`url(#${id})`} stroke={INK} strokeWidth={2.8} strokeLinejoin="round" />
      {/* shirt, collar, buttons */}
      <path d={look.open ? "M -12 -25 Q 0 -13 12 -25 L 5 34 L 0 44 L -5 34 Z" : "M -12 -25 Q 0 -13 12 -25 L 0 0 Z"} fill={look.shirt} stroke={INK} strokeWidth={1.8} strokeLinejoin="round" />
      <path d={look.open ? "M -13 -25 L -20 -4 L -5 36 M 13 -25 L 20 -4 L 5 36" : "M -13 -25 L -17 -6 L 0 2 L 17 -6 L 13 -25"} fill={look.open ? "none" : look.coat} stroke={mix(lo, INK, 0.35)} strokeWidth={2} strokeLinejoin="round" />
      <path d={`M 0 ${look.open ? 44 : 2} V ${hem - 2}`} stroke={mix(lo, INK, 0.25)} strokeWidth={2} />{[24, 50, 76].filter((y) => (look.open ? y + 28 : y) < hem - 6).map((y) => <circle key={y} cx={5} cy={look.open ? y + 28 : y} r={2.2} fill={mix(lo, INK, 0.3)} />)}
      <path d={`M ${w - 6} 0 Q ${w - 2} 40 ${w - 8} ${hem - 2}`} fill="none" stroke={INK} strokeWidth={12} opacity={0.07} />
      {/* pocket and badge */}
      <rect x={-31} y={24} width={19} height={24} rx={3} fill={C.text} stroke={INK} strokeWidth={1.4} /><rect x={-28} y={28} width={7} height={8} rx={1.5} fill={shade(look.skin, 0.1)} /><path d="M -19 30 h 4.5 M -19 34 h 4.5 M -28 41 h 13" stroke={C.textDim} strokeWidth={1.8} /><rect x={-31} y={20} width={19} height={6} rx={2} fill={C.accent} />
      <g transform="translate(0 -70)"><Head look={look} mood={mood} turn={turn} nod={(nod ?? 0) + br * 0.5} tilt={tilt} gaze={gaze} /></g>
    </g>
  );
};

// ---------- arms ----------
// ease = a relaxed hand; hold = fingers under a tray or plate, the thumb on top of it
export type HandPose = "open" | "grip" | "point" | "flat" | "ease" | "hold";
export const ik = (S: P2, T: P2, l1: number, l2: number, bend: number, side = 0): P2 => {
  const dx = T[0] - S[0], dy = T[1] - S[1], d0 = Math.max(4, Math.hypot(dx, dy)), k = Math.max(1, d0 / ((l1 + l2) * 0.985)), a = l1 * k, b = l2 * k, d = Math.max(d0, Math.abs(a - b) + 1);
  const m = (a * a - b * b + d * d) / (2 * d), h = Math.sqrt(Math.max(0, a * a - m * m));
  if (side) { const nx = -dy / d0, ny = dx / d0, sc = nx * side + ny * 0.75; bend = cl(sc / 0.3, -1, 1); }   // side = -1 | 1: elbow goes out and down, no sudden flips
  return [S[0] + (dx / d0) * m - (dy / d0) * h * bend, S[1] + (dy / d0) * m + (dx / d0) * h * bend];
};
export const Hand: React.FC<{ x: number; y: number; a: number; pose: HandPose; side: 1 | -1; c: string; s?: number }> = ({ x, y, a, pose, side, c, s = 1 }) => {
  const lo = mix(c, INK, 0.32);
  const fingers: [P2, P2, P2][] = pose === "open" ? [[[6, -7], [13, -10], [19, -12]], [[8, -3], [16, -3.6], [23, -4]], [[8, 2], [16, 3], [22, 4]], [[6, 6.5], [12, 9], [17, 11]]]
    : pose === "point" ? [[[7, -5], [16, -6], [25, -6]]] : pose === "flat" ? [[[7, -5], [15, -5], [21, -3]], [[8, 0], [17, 0], [23, 1.4]], [[6, 5], [14, 5.6], [19, 6]]] : [];
  const thumb: [P2, P2, P2] = pose === "grip" ? [[-2, -8], [6, -12], [12, -7]] : pose === "point" ? [[-1, -8], [5, -12], [10, -11]] : [[-3, -7], [2, -14], [8, -17]];
  const line = (q: [P2, P2, P2]) => `M ${q[0].join(" ")} Q ${q[1].join(" ")} ${q[2].join(" ")}`;
  const palm = pose === "flat" ? "M -10 -8 Q 2 -10 9 -6 Q 12 0 8 7 Q 0 10 -10 8 Z" : "M -10 -8 Q -2 -12 8 -9 Q 14 -4 13 2 Q 12 9 4 10.5 Q -5 11 -10 8 Z";
  return (
    <g transform={`translate(${x} ${y}) rotate(${a}) scale(${s} ${s * side})`} fill="none" strokeLinecap="round" strokeLinejoin="round">
      {[...fingers, thumb].map((q, i) => <path key={i} d={line(q)} stroke={INK} strokeWidth={8.4} />)}
      <path d={palm} fill={INK} stroke={INK} strokeWidth={3.6} />
      {[...fingers, thumb].map((q, i) => <path key={i} d={line(q)} stroke={c} strokeWidth={5.6} />)}
      <path d={palm} fill={c} />
      {(pose === "grip" || pose === "point") && <path d={pose === "grip" ? "M 5 -6 Q 13 -5 11 -1 M 5 -0.6 Q 13 0 11 4 M 4 5 Q 11 6 8 9" : "M 5 0 Q 13 0 11 4 M 4 5 Q 11 6 8 9"} stroke={lo} strokeWidth={1.8} />}
      {pose === "flat" && <path d="M -2 -3 h 7 M -2 2 h 7" stroke={lo} strokeWidth={1.5} opacity={0.7} />}
    </g>
  );
};
export const PArm: React.FC<PersonP & { side: 1 | -1; to: P2; pose?: HandPose; bend?: 1 | -1; ha?: number; o?: number; only?: "arm" | "hand" }> = ({ side, to, pose = "flat", bend, ha, o = 1, only, ...p }) => {
  const f = useCurrentFrame(), { look, x, y, k } = p, b = look.build ?? 1, yy = y + breath(f, look.seed) * 1.6, lean = ((p.lean ?? 0) * Math.PI) / 180;
  // target in body units (undo the lean)
  const tx = (to[0] - x) / k, ty = (to[1] - yy) / k - 110, T: P2 = [tx * Math.cos(lean) + ty * Math.sin(lean), -tx * Math.sin(lean) + ty * Math.cos(lean) + 110];
  const S: P2 = [35 * b * side, 2], E = bend ? ik(S, T, 48, 46, bend) : ik(S, T, 48, 46, 1, side);
  const a = (Math.atan2(T[1] - E[1], T[0] - E[0]) * 180) / Math.PI, d = `M ${S.join(" ")} L ${E.join(" ")} L ${T.join(" ")}`, lo = mix(look.coat, C.panelBorder, 0.3);
  const q = (t: number): P2 => [lerp(E[0], T[0], t), lerp(E[1], T[1], t)];
  return (
    <g transform={root(p, f)} opacity={o} fill="none" strokeLinecap="round" strokeLinejoin="round">
      {only !== "hand" && <><path d={d} stroke={INK} strokeWidth={26} /><path d={d} stroke={look.coat} strokeWidth={20.8} /><path d={d} stroke={lo} strokeWidth={6} opacity={0.6} transform={`translate(${side * 4} 5)`} />
      <path d={`M ${E[0] - 5} ${E[1] - 3} q 5 5 10 1`} stroke={mix(lo, INK, 0.2)} strokeWidth={2} opacity={0.7} />
      <path d={`M ${q(0.8).join(" ")} L ${q(0.86).join(" ")}`} stroke={INK} strokeWidth={26} strokeLinecap="butt" /><path d={`M ${q(0.76).join(" ")} L ${q(0.84).join(" ")}`} stroke={mix(look.coat, C.text, 0.2)} strokeWidth={22} strokeLinecap="butt" /></>}
      {only !== "arm" && (pose === "ease" || pose === "hold") && <EaseHand x={T[0]} y={T[1]} a={ha ?? a} flip={-side as 1 | -1} c={look.glove ? F.glove : look.skin} />}
      {only !== "arm" && pose !== "ease" && pose !== "hold" && <Hand x={T[0]} y={T[1]} a={ha ?? a} pose={pose} side={side} c={look.glove ? F.glove : look.skin} />}
    </g>
  );
};

// ---------- somebody walking past; (x, y) = the feet ----------
export const Walker: React.FC<{ x: number; y: number; k: number; look: Look; dir: 1 | -1; mood?: Mood; turn?: number; gaze?: P2; step?: number; o?: number; wave?: number; carry?: React.ReactNode }> = ({ x, y, k, look, dir, mood = MOOD.calm, turn, gaze, step = 1, o = 1, wave = 0, carry }) => {
  const f = useCurrentFrame(), ph = (x * dir) / (k * 30), H: P2 = [0, 96], G = 212, body = y - G * k + Math.abs(Math.sin(ph)) * -3 * k;
  const leg = (s: 1 | -1) => {
    const q = ph + (s === 1 ? 0 : Math.PI), T: P2 = [Math.cos(q) * 30 * dir * step + s * 5 * (1 - step), G - 8 - Math.max(0, -Math.sin(q)) * 15 * step], Kn = ik([s * 7, H[1]], T, 57, 57, -dir);
    const d = `M ${s * 7} ${H[1]} L ${Kn.join(" ")} L ${T.join(" ")}`;
    return <g key={s} fill="none" strokeLinecap="round" strokeLinejoin="round"><path d={d} stroke={INK} strokeWidth={24} /><path d={d} stroke={s === 1 ? K.dark : mix(K.dark, C.bg, 0.4)} strokeWidth={19} /><path d={`M ${T[0] - 6 * dir} ${T[1] + 5} h ${17 * dir}`} stroke={INK} strokeWidth={15} /></g>;
  };
  const sw = Math.cos(ph) * 22 * step, P = { x: 0, y: 0, k: 1, look };
  return (
    <g transform={`translate(${x} ${body}) scale(${k})`} opacity={o}>
      <ellipse cx={0} cy={G + 2} rx={46} ry={7} fill={C.bgGradientBottom} opacity={0.5} />
      <PArm {...P} side={dir === 1 ? -1 : 1} to={[(dir === 1 ? -1 : 1) * 34 + sw * 1.1, 84]} pose="grip" />
      {leg(-1)}{leg(1)}
      <Person {...P} hem={104} mood={mood} turn={turn ?? dir * 0.75} gaze={gaze ?? [dir * 0.5, 0]} />
      {carry}
      <PArm {...P} side={dir} to={wave > 0 ? [dir * lerp(40, 88, wave), lerp(84, -44, wave) + Math.sin(f / 3) * 3 * wave] : [dir * 34 - sw * 1.1, 84]} pose={wave > 0.4 ? "open" : "grip"} />
    </g>
  );
};

// ---------- natural limbs: Folk and Act have them (owner, 27 Dec 2026: no bent knees, no fists, no elbows like cup handles) ----------
// Straight legs when standing, arms that hang down, relaxed hands, real shoes. Body units, inside a Folk-like group.
// where a hand rests: beside the body, or on the lap when somebody sits
export const REST = (s: 1 | -1, sw = 0, sit = 0, dir: 1 | -1 = 1): P2 => [lerp(s * 49 + sw, dir * 26 + s * 17, sit), lerp(90 - Math.abs(sw) * 0.12, 84, sit)];
export const NLeg: React.FC<{ s: 1 | -1; ph: number; dir: 1 | -1; step: number; G: number; c: string; sit?: number; toe?: 1 | -1 }> = ({ s, ph, dir, step, G, c, sit = 0, toe }) => {
  const q = ph + (s === 1 ? 0 : Math.PI), up = Math.max(0, -Math.sin(q)) * step, T: P2 = [Math.cos(q) * 30 * dir * step + s * 12 * (1 - step) + dir * 52 * sit, G - 9 - up * 15];
  const H: P2 = [s * 9, 94], len = lerp(54.6, 57.5, Math.max(step, sit)), Kn = ik(H, T, len, len, -dir as 1 | -1), m = (a: P2, b: P2, t: number): P2 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];
  const d = `M ${H.join(" ")} L ${m(H, Kn, 0.72).join(" ")} Q ${Kn.join(" ")} ${m(Kn, T, 0.28).join(" ")} L ${T[0]} ${T[1] - 5}`, shoe = mix(INK, "#8a5a3c", 0.55);
  return (
    <g strokeLinecap="round" strokeLinejoin="round">
      <g transform={`translate(${T[0]} ${T[1]}) rotate(${dir * up * 24}) scale(${toe ?? dir} 1)`}><path d="M -9 -7 C -10 2 -10 7 -9 9 H 21 C 23 3 17 -1 10 -3 L 6 -8 Z" fill={shoe} stroke={INK} strokeWidth={2.4} /><path d="M -9 8 H 21" stroke={INK} strokeWidth={3} /><path d="M 5 -4 L 9 1" stroke={mix(shoe, C.text, 0.4)} strokeWidth={1.8} /></g>
      <path d={d} fill="none" stroke={INK} strokeWidth={24} strokeLinecap="butt" /><path d={d} fill="none" stroke={c} strokeWidth={19} strokeLinecap="butt" />
    </g>
  );
};
// a hand at ease: fingers together, a little curled; it points along +x, the thumb is on the -y side
export const EaseHand: React.FC<{ x: number; y: number; a: number; flip?: 1 | -1; c: string; thumb?: "only" | "none" }> = ({ x, y, a, flip = 1, c, thumb }) => {
  const lo = mix(c, INK, 0.35), T = "M 1 -5 Q 8 -10.5 14 -8";
  return (
    <g transform={`translate(${x} ${y}) rotate(${a}) scale(1 ${flip})`} fill="none" strokeLinecap="round" strokeLinejoin="round">
      {thumb !== "only" && <><path d="M -7 -5.5 C 0 -8.5 7 -8.5 12 -7 C 19 -6 25 -3.5 25.5 0 C 25.5 4 18 7.5 10 8 C 3 8.5 -3 7.5 -7 5.5 Z" fill={c} stroke={INK} strokeWidth={2.4} /><path d="M 14 -2.6 L 23 -0.8 M 13.5 1.4 L 22 2.6 M 12.5 5 L 18 5.2" stroke={lo} strokeWidth={1.3} /></>}
      {thumb !== "none" && <><path d={T} stroke={INK} strokeWidth={8.4} /><path d={T} stroke={c} strokeWidth={5} />{thumb !== "only" && <path d="M -4 -3 L 3 -4" stroke={c} strokeWidth={4} />}</>}
    </g>
  );
};
export const NArm: React.FC<{ look: Look; side: 1 | -1; to: P2; pose?: HandPose; ha?: number; lean?: number; part?: "thumb"; shaded?: boolean }> = ({ look, side, to: aim, pose = "ease", ha, lean = 0, part, shaded }) => {
  // the hand stays on its target while the body breathes and leans; a resting arm moves along with the body
  const f = useCurrentFrame(), r = pose === "ease" ? 0 : (lean * Math.PI) / 180, ay = aim[1] - breath(f, look.seed) * 1.6 - 110, to: P2 = [aim[0] * Math.cos(r) + ay * Math.sin(r), -aim[0] * Math.sin(r) + ay * Math.cos(r) + 110];
  const b = look.build ?? 1, w = 41 * b, S: P2 = [side * (w - 9), 3], d = Math.hypot(to[0] - S[0], to[1] - S[1]);
  // a hand low in front of the body: the arm points a little at the viewer, so it looks shorter instead of pushing the elbow out
  const high = cl((62 - to[1]) / 44), L = lerp(Math.min(98, d * 1.05), 94, high * high * (3 - 2 * high)), E = ik(S, to, L * 0.51, L * 0.49, 1, side);
  const m = (p: P2, q: P2, t: number): P2 => [lerp(p[0], q[0], t), lerp(p[1], q[1], t)], len = Math.hypot(E[0] - S[0], E[1] - S[1]) || 1, u: P2 = [(E[0] - S[0]) / len, (E[1] - S[1]) / len], n: P2 = [u[1] * side, -u[0] * side];
  const ang = (Math.atan2(to[1] - E[1], to[0] - E[0]) * 180) / Math.PI, a = ha ?? ang, skin = look.glove ? F.glove : look.skin, lo = mix(look.coat, C.panelBorder, 0.32), at = (t: number, off: number): P2 => [S[0] + u[0] * t + n[0] * off, S[1] + u[1] * t + n[1] * off];
  const cuff = m(E, to, 0.8), arm = (p: P2) => `M ${p.join(" ")} L ${m(S, E, 0.74).join(" ")} Q ${E.join(" ")} ${m(E, to, 0.26).join(" ")} L ${cuff.join(" ")}`, flip = (-side) as 1 | -1;
  const T = root({ x: 0, y: 0, k: 1, look, lean }, f);
  if (part === "thumb") return <g transform={T}><EaseHand x={to[0]} y={to[1]} a={a} flip={flip} c={skin} thumb="only" /></g>;
  const coat = !shaded ? look.coat : side < 0 ? mix(look.coat, C.text, 0.09) : mix(look.coat, C.panelBorder, 0.17);   // Person has a shaded coat: the sleeve takes the colour of its side
  const o1 = at(Math.min(20, len * 0.5), 10.6), top = `M ${side * (w - 14)} -19.3 Q ${side * (w + 4)} -13 ${at(8, 10.6).join(" ")}`;   // the shoulder: one line from the collar into the sleeve
  return (
    <g transform={T} fill="none" strokeLinecap="round" strokeLinejoin="round">
      <path d={`M ${m(E, to, 0.7).join(" ")} L ${to.join(" ")}`} stroke={INK} strokeWidth={14.5} /><path d={`M ${m(E, to, 0.7).join(" ")} L ${to.join(" ")}`} stroke={skin} strokeWidth={9.8} />
      {pose === "ease" || pose === "hold" ? <EaseHand x={to[0]} y={to[1]} a={a} flip={flip} c={skin} thumb={pose === "hold" ? "none" : undefined} /> : <Hand x={to[0]} y={to[1]} a={a} pose={pose} side={side} c={skin} s={0.9} />}
      <path d={arm(at(Math.min(20, len * 0.5), 0))} stroke={INK} strokeWidth={23.6} strokeLinecap="butt" />
      <path d={arm(S)} stroke={coat} strokeWidth={18.6} /><path d={`M ${cuff.join(" ")} L ${m(E, to, 0.835).join(" ")}`} stroke={INK} strokeWidth={21} strokeLinecap="butt" />
      <path d={`${top} L ${S.join(" ")} Z`} fill={coat} /><path d={`${top} L ${o1.join(" ")}`} stroke={INK} strokeWidth={2.8} />
      <path d={`M ${m(E, to, 0.68).join(" ")} L ${m(E, to, 0.7).join(" ")}`} stroke={lo} strokeWidth={17} strokeLinecap="butt" />
    </g>
  );
};
