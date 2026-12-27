import React from "react";
import { useCurrentFrame } from "remotion";
import { Act, Folk, HT } from "./kit";
import { REST } from "./people";

// A scene says where a hand is on each frame. When it changes its mind (hand on the table -> hands up)
// the position would jump in one frame. `smooth` looks a few frames back and ahead in the same scene,
// finds such a jump and turns it into a short movement. Hands that follow a tool are left alone.
let FRAME: number | null = null;
export const useF = () => { const f = useCurrentFrame(); return FRAME === null ? f : FRAME; };

const N = 7, W = 6, LIM = { hand: 38, turn: 0.13, gaze: 0.3, nod: 2.2, tilt: 2.2 };
type E = React.ReactElement<any>;
type Q = { x: number; hand: Record<"L" | "R", [number, number, HT[2], number]>; num: number[]; p: any; kind: string };
const mixN = (a: number, b: number, t: number) => a + (b - a) * t;
const ang = (a: number, b: number, t: number) => { const d = ((((b - a) % 360) + 540) % 360) - 180; return a + d * t; };
const isEl = (n: any): n is E => React.isValidElement(n);

const read = (e: E): Q => {
  const p = e.props, act = e.type === Act, k = p.k ?? (act ? 1.7 : 1.45), y = p.y ?? (act ? 618 : 930), step = p.step ?? 0, d = p.dir ?? 1;
  const rest = (s: 1 | -1): [number, number, HT[2], number] => act ? [p.x + s * 64 * k, y + 64 * k, "flat", s < 0 ? 165 : 12] : (() => { const sw = Math.cos((p.x * d) / (k * 30)) * 22 * step, b = y - (212 + ((p.seat ?? 100) / k + 100 - 212) * (p.sit ?? 0)) * k; const r = REST(s, s === d ? -sw : sw, p.sit ?? 0, d); return [p.x + k * r[0], b + r[1] * k, "ease", 90]; })();
  const h = (s: 1 | -1): [number, number, HT[2], number] => { const t = s < 0 ? p.L : p.R, r = rest(s); return t ? [t[0], t[1], t[2] ?? (act ? "flat" : "grip"), t[3] ?? r[3]] : r; };
  return { x: p.x, hand: { L: h(-1), R: h(1) }, num: [p.turn ?? d * 0.75 * step * (act ? 0 : 1), p.gaze?.[0] ?? 0, p.gaze?.[1] ?? 0, p.nod ?? 0, p.tilt ?? 0], p, kind: `${act ? "a" : "f"}${p.who}${p.part ?? ""}` };
};
const collect = (n: any, out: Q[]) => {
  if (Array.isArray(n)) { n.forEach((c) => collect(c, out)); return; }
  if (!isEl(n)) return;
  if (n.type === Act || n.type === Folk) { out.push(read(n)); return; }
  const p = n.props; if (p.back) collect(p.back, out); if (p.children) collect(p.children, out);
};
// blend across the nearest jump in a row of 2N+1 values; the middle one is now. A jump is one step that is
// much bigger than the steps before and after it: a hand that simply moves fast is not a jump.
const across = <T,>(row: (T | undefined)[], dist: (a: T, b: T) => number, lim: number, blend: (a: T, b: T, t: number) => T): T => {
  const now = row[N]!; let best = 99, at = 0; const gap = (i: number) => { const a = row[i], b = row[i + 1]; return a === undefined || b === undefined ? 0 : dist(a, b); };
  for (let i = 1; i < 2 * N - 1; i++) { const g = gap(i); if (g > lim && g > 2.5 * Math.max(gap(i - 1), gap(i + 1))) { const d = Math.abs(i + 0.5 - N); if (d < best) { best = d; at = i; } } }
  if (best > W) return now;
  const t = 0.5 + (N - at - 0.5) / (2 * W), s = t * t * (3 - 2 * t);
  return at >= N ? blend(now, row[at + 1]!, s) : blend(row[at]!, now, s);
};

export const smooth = <P extends object>(Art: React.FC<P>): React.FC<P> => (props) => {
  const f = useCurrentFrame(), rows: Q[][] = []; let tree: React.ReactNode = null;
  try { for (let i = -N; i <= N; i++) { FRAME = f + i; const t = (Art as (p: P) => React.ReactNode)(props); if (i === 0) tree = t; const o: Q[] = []; collect(t, o); rows.push(o); } } finally { FRAME = null; }
  const fix = (e: E): E => {
    const me = read(e), row: (Q | undefined)[] = Array(2 * N + 1).fill(undefined); row[N] = me;
    for (const d of [-1, 1]) { let x = me.x; for (let i = N + d; i >= 0 && i <= 2 * N; i += d) { const c = rows[i].filter((q) => q.kind === me.kind && Math.abs(q.x - x) < 60).sort((a, b) => Math.abs(a.x - x) - Math.abs(b.x - x))[0]; if (!c) break; row[i] = c; x = c.x; } }
    const up: any = {}, p = e.props;
    if (p.part !== "body") for (const s of ["L", "R"] as const) {
      const r = row.map((q) => q?.hand[s]), v = across(r, (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]), LIM.hand, (a, b, t) => [mixN(a[0], b[0], t), mixN(a[1], b[1], t), t < 0.5 ? a[2] : b[2], ang(a[3], b[3], t)] as Q["hand"]["L"]);
      if (v !== r[N]) up[s] = v;
    }
    if (p.part !== "arms") {
      const lim = [LIM.turn, LIM.gaze, LIM.gaze, LIM.nod, LIM.tilt], v = lim.map((l, j) => across(row.map((q) => q?.num[j]), (a, b) => Math.abs(a - b), l, mixN));
      if (v[0] !== me.num[0]) up.turn = v[0]; if (v[1] !== me.num[1] || v[2] !== me.num[2]) up.gaze = [v[1], v[2]]; if (v[3] !== me.num[3]) up.nod = v[3]; if (v[4] !== me.num[4]) up.tilt = v[4];
    }
    return Object.keys(up).length ? React.cloneElement(e, up) : e;
  };
  const walk = (n: any): any => {
    if (Array.isArray(n)) return n.map(walk);
    if (!isEl(n)) return n;
    if (n.type === Act || n.type === Folk) return fix(n);
    const p = n.props, up: any = {}; if (p.back) up.back = walk(p.back);
    if (p.children && typeof p.children === "object") { const c = p.children; return Array.isArray(c) ? React.cloneElement(n, up, ...c.map(walk)) : React.cloneElement(n, up, walk(c)); }
    return p.back ? React.cloneElement(n, up) : n;
  };
  return <>{walk(tree)}</>;
};
