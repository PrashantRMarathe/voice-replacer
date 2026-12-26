import React from "react";
import { Easing, useCurrentFrame } from "remotion";
import { Character, Expr } from "../../components/characters";
import { C, K, mix, Txt } from "../cc/art";
import { lerp } from "../cc/film";

// Drawing kit for the factory "film" scenes: a hall in evening light, a belt,
// the video recorder with its six screws, a screwdriver, a plug and socket, and
// people whose arms reach for what they work on. Every tone is mixed from theme.ts.

import { F, recPt } from "../filmkit/art";
export * from "../filmkit/art";
type P2 = [number, number];

// ---------- people ----------
// (x, y) = the middle of the chest, k = scale. The body has no arms: draw <Arm> above or below other things.
export const Body: React.FC<{ x: number; y: number; k: number; coat?: boolean; expr?: Expr; tilt?: number; outfit?: string; hair?: string; o?: number }> = ({ x, y, k, coat, expr = "smile", tilt = 0, outfit = C.accent2, hair = mix(C.panelBorder, C.bg, 0.4), o = 1 }) => {
  const f = useCurrentFrame();
  return (
    <g transform={`translate(${x} ${y + Math.sin(f / 22) * 2.5}) scale(${k}) rotate(${tilt} 0 90)`} opacity={o}>
      <g transform="translate(-127.05 -180)"><Character size={254.1} gender="f" hairColor={hair} outfit={outfit} expr={expr} pose="none" top={coat ? "coat" : "blazer"} ppe={coat ? { coat: true, cap: true, glasses: true } : {}} /></g>
    </g>
  );
};
export const Arm: React.FC<{ x: number; y: number; k: number; side: 1 | -1; to: P2; coat?: boolean; outfit?: string; bare?: boolean; o?: number; up?: boolean }> = ({ x, y, k, side, to, coat, outfit = C.accent2, bare, o = 1, up }) => {
  const f = useCurrentFrame(), yy = y + Math.sin(f / 22) * 2.5;
  const S: P2 = [36 * side, 2], T: P2 = [(to[0] - x) / k, (to[1] - yy) / k];
  const dx = T[0] - S[0], dy = T[1] - S[1], d = Math.max(1, Math.hypot(dx, dy)), L = Math.max(45, d / 1.94);
  const h = Math.sqrt(Math.max(0, L * L - (d * d) / 4)), mx = S[0] + dx / 2, my = S[1] + dy / 2, nx = -dy / d, ny = dx / d;
  const a: P2 = [mx + nx * h, my + ny * h], b: P2 = [mx - nx * h, my - ny * h];
  const E = (a[1] + a[0] * side * 0.4 > b[1] + b[0] * side * 0.4) !== !!up ? a : b;         // elbow hangs down and out
  const sleeve = coat ? F.coat : outfit, skin = bare ? mix(C.danger, C.text, 0.62) : F.glove;
  const p = `M ${S[0]} ${S[1]} L ${E[0]} ${E[1]} L ${T[0]} ${T[1]}`;
  return (
    <g transform={`translate(${x} ${yy}) scale(${k})`} opacity={o} strokeLinecap="round" strokeLinejoin="round" fill="none">
      <path d={p} stroke={C.bgGradientBottom} strokeWidth={24} opacity={0.55} /><path d={p} stroke={sleeve} strokeWidth={20} />
      <path d={p} stroke={C.text} strokeWidth={5} opacity={0.16} transform="translate(-3 -4)" />
      <circle cx={T[0]} cy={T[1]} r={11} fill={skin} stroke={C.bgGradientBottom} strokeWidth={1.5} /><path d={`M ${T[0] - 5} ${T[1] - 3} h 10 M ${T[0] - 5} ${T[1] + 2} h 10`} stroke={F.gloveLo} strokeWidth={1.6} opacity={0.6} />
    </g>
  );
};
// The small plug while it is still in the hand (drawn over the arm, same place as inside Recorder).
export const HeldPlug: React.FC<{ x: number; y: number; w: number; p: number; c: string }> = ({ x, y, w, p, c }) => {
  const m = recPt(w, 0.175, 0.33), g = lerp(1.7, 1, p), q = (u: number, v: number, l: number) => { const [a, b] = recPt(w, u, v, l); return `${a} ${b}`; }, t = w * 0.045;
  return (
    <g transform={`translate(${x + m[0]} ${y + m[1] - (1 - p) * w * 0.3}) scale(${g}) translate(${-m[0]} ${-m[1]})`} style={{ filter: `drop-shadow(0 0 10px ${c})` }}>
      <path d={`M ${q(0.125, 0.24, t)} L ${q(0.225, 0.24, t)} L ${q(0.225, 0.42, t)} L ${q(0.125, 0.42, t)} Z`} fill={c} /><path d={`M ${q(0.125, 0.24, t)} L ${q(0.225, 0.24, t)} L ${q(0.225, 0.24, 0)} L ${q(0.125, 0.24, 0)} Z`} fill={mix(c, C.bg, 0.4)} />
    </g>
  );
};
