import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { Sfx } from "../shared/polish";
import { VisualIcon } from "../../components/visualIcons";
import type { Page } from "../plan";
import { fps, theme } from "../../theme";
import { C, K, mix, Txt } from "../cc/art";
import { ease, Film, lerp, ramp, ScP, Sound, Svg, useCue } from "../cc/film";
import { Belt, Coins, Driver, F, Glow, Hall, kf, Recorder, recPt, screwAt, uid, Vignette, Zap } from "./art";
import { CAST, moods, PArm, Person, Walker } from "./people";

// "Error vs Defect", second version (26 Dec 2026): one camera journey without cuts, people
// who look, react and walk, and text boxes that shrink to small labels once spoken.

import { cl, lin, sp, pop, Ic, Badge, Lid, Sock, Plug2, Fore, DX, Outside, DY, DW, DH } from "../filmkit/parts";
export { cl, lin, sp, pop, Ic, Badge, Lid, Sock, Plug2, Fore, DX, Outside, DY, DW, DH };
type P2 = [number, number];
const ST = [0, 760, 1520, 2280], SIGN = ["plug", "box", "screw", "search"];
const Station: React.FC<{ x: number; i: number; tone: string }> = ({ x, i, tone }) => {
  const id = uid("st");
  return (
    <g>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.text} stopOpacity={0.2} /><stop offset="100%" stopColor={C.accentSoft} stopOpacity={0} /></linearGradient></defs>
      {/* shelf with parts bins behind the worker */}
      <rect x={x - 246} y={566} width={492} height={10} fill={K.hullDark} />
      {[-226, -170, 118, 174].map((q, j) => <g key={j}><path d={`M ${x + q} 566 V 518 H ${x + q + 48} V 566 Z`} fill={mix([C.accent2, C.accent, K.steel, C.accentSoft][(j + i) % 4], C.bg, 0.58)} stroke={C.bgGradientBottom} strokeWidth={2} /><path d={`M ${x + q + 6} 518 q 8 -14 18 -6 q 8 -10 18 6`} fill={mix(K.steel, C.text, 0.1)} /></g>)}
      <rect x={x - 262} y={350} width={16} height={462} fill={K.hullDark} /><rect x={x + 246} y={350} width={16} height={462} fill={K.hullDark} /><rect x={x - 284} y={330} width={568} height={26} rx={6} fill={K.steel} />
      <rect x={x - 150} y={356} width={300} height={9} rx={4} fill={C.text} opacity={0.9} /><path d={`M ${x - 150} 365 L ${x - 235} 806 H ${x + 235} L ${x + 150} 365 Z`} fill={`url(#${id})`} />
      <circle cx={x} cy={300} r={52} fill={C.panel} stroke={tone} strokeWidth={5} /><Ic name={SIGN[i]} x={x} y={300} s={62} c={tone} />
    </g>
  );
};
// ---------- the scene ----------
const Y = 812, W = 350;
export const S02b: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const err0 = c("An error and"), def0 = c("a defect are"), b1 = at[1], like = c("like reversing"), b2 = at[2], b3 = at[3], before = c("before it becomes"), spent = c("spent the labor"), labor = c("the labor"), parts = c("parts. Why"), why = c("Why wait");
  // ---- times ----
  const inside = c("His key insight") + 8, wrong = like + 26, go = b2 - 28, t1 = go + 30, t2 = go + 70, arr = go + 118, rew = b3 + 2, back = rew + 34, block1 = back + 14, block2 = back + 24, turnA = back + 33, home = back + 56, found = ex + 52;
  // story time: runs backwards during the rewind
  const s = f < rew ? f : lerp(rew, like - 6, ease(f, rew, back));
  const fix = f >= back, second = f >= ex - 14;
  const off = kf(f, [inside - 40, -1500], [b1 - 20, 0]);                                      // the line brings the units in
  const px = f < b1 ? off : fix ? 0 : kf(s, [go, 0], [t1, ST[1]], [t1 + 10, ST[1]], [t2, ST[2]], [t2 + 12, ST[2]], [arr, ST[3]]);
  // ---- camera ----
  const cx = sp(f, [b1 - 12, 1040], [b1 + 30, 50], [like - 6, 4], [go - 10, 4], [go + 8, 90], [t1 + 4, 720], [t2 + 4, 1480], [arr + 4, 2330], [rew, 2336], [back - 14, 900], [back + 2, 6], [ex - 12, 0], [ex + 4, 270], [ex + 34, 2120], [ex + 56, 2350], [spent, 2400], [why - 14, 2420], [why + 34, 1040]) + Math.sin(f / 47) * 5;
  const z = sp(f, [inside, 0.465], [b1 - 12, 0.485], [b1 + 30, 1.5], [like - 6, 1.86], [go - 8, 1.86], [go + 20, 1.2], [t2, 1.16], [arr + 6, 1.5], [rew, 1.54], [back - 16, 0.98], [back + 4, 1.72], [ex - 10, 1.8], [ex + 18, 1.14], [ex + 58, 1.62], [spent, 1.3], [why - 14, 1.26], [why + 36, 0.485], [why + 110, 0.47]);
  const cy = sp(f, [b1 - 12, 470], [b1 + 30, 640], [like - 6, 684], [go - 8, 684], [go + 20, 640], [arr, 636], [rew, 636], [back, 676], [ex - 10, 676], [ex + 20, 640], [why - 14, 634], [why + 34, 470]) + Math.sin(f / 61) * 3;
  const FX = 1130, FY = 590, wide = 1 - lin(z, 0.55, 0.85), inv = 1 / Math.max(z, 0.46);
  const seen = (x: number) => Math.abs(FX + z * (x - cx) - 960) < 1240 + 300 * z;
  // ---- from outside through the door ----
  const P = sp(f, [0, 0], [inside - 44, 0.075], [inside + 18, 1]), e = Math.pow(1920 / DW, P), dx = lerp(DX, 960, P), dy = lerp(DY, 540, P), open = ease(f, inside - 122, inside - 66);
  const out = P < 0.999, dw = DW * e, dh = DH * e;
  // ---- station 1: Meera and the plug ----
  const hasPlug = f >= b1 - 4 && (s < t1 + 12 || fix);
  const pl = fix ? kf(f, [back, 0], [block1, 0.68], [block1 + 5, 0.5], [block2, 0.7], [block2 + 6, 0.2], [turnA + 12, 0.16], [home, 1]) : s < like ? 0 : kf(s, [like, 0], [wrong, 1]);
  const flip = fix ? lerp(-1, 1, ease(f, turnA, turnA + 13)) : -1, key1 = fix ? ramp(f, back - 4, 8) : 0;
  const shake = fix ? (lin(f, block1, block1 + 2) * (1 - lin(f, block1 + 6, block1 + 12)) + lin(f, block2, block2 + 2) * (1 - lin(f, block2 + 6, block2 + 12))) * Math.sin(f * 2.4) * 4 : 0;
  const atSt1 = f < b1 - 4 ? 0 : fix ? 1 : 1 - lin(s, go, go + 14);
  const [cxP, cyP] = recPt(W, 0.19, 0.34), sockX = px + cxP, sockY = Y + cyP, plugY = sockY - 2 - (1 - pl) * 92;
  const chat = fix ? 0 : ease(s, b1 + 36, b1 + 48) * (1 - ease(s, wrong + 6, wrong + 18));     // she looks up at a colleague
  const nudge = fix ? 0 : ease(s, go - 12, go + 4) * (1 - ease(s, go + 10, go + 26));
  const meeraMood = fix ? moods(f, [0, "calm"], [block1, "surprise"], [turnA - 2, "focus"], [home, "happy"]) : moods(s, [0, "focus"], [b1 + 38, "happy"], [wrong + 14, "calm"]);
  const meera = { x: 66, y: 618, k: 1.7, look: CAST.meera, lean: fix ? 0 : nudge * 4 };
  const letGo = fix ? ease(f, home + 5, home + 18) : 0, hL: P2 = letGo > 0 ? [lerp(sockX - 26, -96, letGo), lerp(plugY - 46, 556, letGo)] : hasPlug && atSt1 > 0 ? [lerp(-150, sockX - 26 + shake, Math.min(1, ramp(f, b1 - 2, 14) * atSt1)), lerp(722, plugY - 46, Math.min(1, ramp(f, b1 - 2, 14) * atSt1))] : [-110 + nudge * 60, 728];
  const wave = chat * ramp(s, b1 + 46, 10) * (1 - ramp(s, like + 4, 10)), hR: P2 = [lerp(168 + nudge * 40, 258, wave), lerp(708, 520, wave) + Math.sin(f / 2.6) * 8 * wave];
  const cheer = fix ? ramp(f, home + 3, 10) : 0;
  // ---- station 2: Noor and the lid ----
  const lidH = second ? 46 + Math.sin(f / 13) * 4 : kf(s, [t1 - 12, 46], [t1 - 5, 74], [t1 + 7, 0]) + Math.sin(f / 13) * 4 * (1 - lin(s, t1 - 4, t1)), lidOn = !second && s >= t1 + 7, lidW = lidOn ? 1 - ease(s, t1 + 12, t1 + 26) : 1;
  const noor = { x: 770, y: 620, k: 1.7, look: CAST.noor }, lidY = Y - 136 - (lidOn ? 0 : lidH);
  // ---- station 3: Arif and the screwdriver ----
  const sc = (i: number) => (second ? 0 : lin(s, t2 + i * 2, t2 + 3 + i * 2)), hit = s > t2 - 4 && s < t2 + 12 && !second, tip: P2 = (() => { const rest: P2 = [1676, 640 + Math.sin(f / 15) * 6]; if (second) return rest; const p = lin(s, t2 - 10, t2) * (1 - lin(s, t2 + 12, t2 + 24)), q = lin(s, t2, t2 + 12) * 2.99, a = screwAt(ST[2], Y, W, Math.floor(q)), b = screwAt(ST[2], Y, W, Math.min(2, Math.floor(q) + 1)), m = cl((q % 1) * 1.6 - 0.6); return [lerp(rest[0], lerp(a[0], b[0], m), p), lerp(rest[1], a[1] - Math.sin(m * Math.PI) * 24, p)]; })();
  const arif = { x: 1532, y: 616, k: 1.72, look: CAST.arif };
  // ---- station 4: Asha finds it ----
  const hereA = second ? 1 : lin(s, arr - 22, arr - 4), foundA = second ? found : arr + 5, tA = second ? f : s;
  const scan = tA < foundA ? Math.sin(tA / 6) : Math.sin(tA / 26) * 0.25 - 0.9, lens: P2 = [lerp(2210, ST[3] - 66 + (tA < foundA ? scan * 78 + 40 : scan * 22), hereA), lerp(700, 654 + Math.cos(tA / 8) * 9, hereA)];
  const no = second ? Math.sin((f - spent) / 3.6) * 0.5 * lin(f, spent - 4, spent + 4) * (1 - lin(f, parts + 14, parts + 30)) : 0;
  const ashaMood = moods(tA, [0, "calm"], [foundA - 60, "focus"], [foundA, "surprise"], [foundA + 16, "worry"], [second ? parts + 4 : 9e6, "sad"]);
  const asha = { x: 2352, y: 614, k: 1.72, look: CAST.asha, lean: -5 * hereA + (second ? 5 * ease(f, spent - 10, spent + 6) : 0) };
  const tag = second ? ease(f, found + 10, found + 24) : 0;
  // ---- light, lamps ----
  const red1 = !fix && s >= wrong ? 1 : 0, sick = red1 * (px > 30 ? 0.85 : 0.6), green = fix ? ramp(f, home, 10) : 0, late = second && f > why ? 1 : 0;
  const tone = (i: number) => i === 0 ? (green > 0.5 ? C.good : red1 && s < t1 ? C.danger : C.accent) : i === 3 && tA > foundA && hereA > 0.9 ? C.danger : C.accent;
  const unit2 = second ? [{ x: ST[3], bad: true }] : [];
  const look = (x: number, to: number, far = 520): [number, number] => [cl((to - x) / far, -1, 1), 0.5];
  const id = uid("s2");
  return (
    <>
      <Svg>
        <defs><clipPath id={id}><rect x={dx - dw / 2} y={dy + dh / 2 - dh * open} width={dw} height={dh * open} /></clipPath>
          <linearGradient id={`${id}h`} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.accentSoft} stopOpacity={0} /><stop offset="100%" stopColor={C.accentSoft} stopOpacity={0.16} /></linearGradient></defs>
        {out && <g transform={`translate(${dx} ${dy}) scale(${e}) translate(${-DX} ${-DY})`}><Outside f={f} open={open} /><rect x={DX - DW / 2} y={DY - DH / 2} width={DW} height={DH} fill={mix(K.steel, C.bg, 0.25)} />{Array.from({ length: 9 }, (_, i) => <rect key={i} x={DX - DW / 2} y={DY - DH / 2 + i * 18} width={DW} height={3} fill={C.bg} opacity={0.5} />)}</g>}
        {f > inside - 124 && (
          <g clipPath={out ? `url(#${id})` : undefined}><g transform={out ? `translate(${dx - dw / 2} ${dy - dh / 2}) scale(${dw / 1920})` : undefined}>
            <Hall shift={600 + cx * 0.5} floor={FY + z * (704 - cy)} />
            <rect y={FY + z * (704 - cy) - 260} width={1920} height={262} fill={`url(#${id}h)`} />
            <g transform={`translate(${FX - z * cx} ${FY - z * cy}) scale(${z})`}>
              {/* people passing behind the line */}
              {f < b2 && <Walker x={sp(f, [inside, -1500], [b1 - 14, -380], [b1 + 44, 262], [wrong, 420], [b2, 900])} y={842} k={1.18} look={CAST.ravi} dir={1} mood={moods(f, [0, "calm"], [b1 + 40, "happy"])} turn={0.2} gaze={[-0.9, 0.2]} wave={ease(f, b1 + 44, b1 + 54) * (1 - ease(f, wrong, wrong + 12))} o={0.86} />}
              {f > ex && <Walker x={1980 - (f - why) * 5.6} y={842} k={1.18} look={CAST.divya} dir={-1} o={0.92} carry={<g transform="translate(-26 52) rotate(-8)"><rect x={-20} y={-28} width={42} height={54} rx={4} fill={C.text} stroke={K.dark} strokeWidth={3} /><path d="M -12 -12 h 26 M -12 0 h 26 M -12 12 h 18" stroke={C.textDim} strokeWidth={3} /></g>} />}
              {ST.map((x, i) => seen(x) && <Station key={i} x={x} i={i} tone={tone(i)} />)}
              {seen(0) && <Person {...meera} mood={meeraMood} turn={fix ? 0.1 : lerp(-0.18, 0.8, chat)} gaze={fix ? (f > home + 4 ? [0.25, 0] : [-0.5, 0.95]) : [lerp(-0.45, 0.9, chat), lerp(0.95, 0.05, chat)]} nod={fix ? (f > home + 4 ? Math.sin(lin(f, home + 6, home + 20) * Math.PI * 2) * 2.4 : 4) : lerp(4.5, 0, chat)} tilt={lerp(0, 4, chat) + (fix && f > block1 && f < turnA ? 5 : 0)} />}
              {seen(760) && <Person {...noor} mood={moods(s, [0, "calm"], [t1 + 10, "happy"])} turn={look(760, px)[0] * 0.6} gaze={look(760, px, 260)} nod={Math.abs(px - 760) < 200 ? 4 : 1} />}
              {seen(1520) && <Person {...arif} mood={moods(s, [0, "calm"], [t2 - 6, "focus"], [t2 + 16, "happy"])} turn={look(1520, second ? 1100 : px)[0] * 0.6} gaze={look(1520, second ? 1100 : px, 260)} nod={hit ? 5 : 1} />}
              {seen(2280) && <Person {...asha} mood={ashaMood} turn={(second && f > spent - 6 ? lerp(-0.2, 0.45, ease(f, labor + 4, labor + 16)) : -0.42 * hereA) + no} gaze={second && f > labor + 6 ? [0.8, 0.8] : [lerp(-0.8, -0.75, hereA), lerp(0.2, 0.9, hereA)]} nod={lerp(0, 4, hereA)} />}
              <Belt y={Y} shift={f < b1 ? off : second ? 0 : px} x0={-3400} x1={5200} />
              <rect x={-3400} y={868} width={8600} height={2400} fill={mix(C.bg, C.panelBorder, 0.22)} /><rect x={-3400} y={868} width={8600} height={34} fill={mix(K.dark, C.bg, 0.3)} />
              {Array.from({ length: 19 }, (_, i) => i * 380 - 2470).map((x) => seen(x) && <g key={x}><rect x={x} y={890} width={26} height={176} fill={K.dark} /><rect x={x - 12} y={1058} width={50} height={14} rx={4} fill={K.steel} opacity={0.6} /></g>)}
              {ST.map((x) => seen(x) && <g key={x}><ellipse cx={x} cy={1120} rx={330} ry={62} fill={C.accentSoft} opacity={0.07} /><ellipse cx={x} cy={1120} rx={210} ry={38} fill={C.accentSoft} opacity={0.07} /></g>)}
              <rect x={-3400} y={1210} width={8600} height={16} fill={mix(C.accent, C.bg, 0.55)} />{Array.from({ length: 44 }, (_, i) => <rect key={i} x={i * 180 - 3400} y={1210} width={70} height={16} fill={C.bg} />)}
              {[-1860, -1120, 380, 1140, 1900, 2700, 3300].map((x) => { const q = x + (f < b1 ? off : 0); return seen(q) && Math.abs(q - (second ? -9e3 : px)) > 260 ? <Recorder key={x} x={q} y={Y} w={250} o={0.62} /> : null; })}
              {/* our unit; later the one nobody stopped */}
              {!second && <Recorder x={px} y={Y} w={W} plug={s > t1 + 6 && !fix ? 1 : 0} plugC={C.danger} sick={px > 30 ? sick : 0} lift={lidOn && !fix ? 0 : 330} lidO={lidOn && !fix ? 1 : 0} screws={fix ? [0, 0, 0, 0, 0, 0] : [0, 1, 2, 3, 4, 5].map((i) => sc(i % 3))} xray={lidOn && !fix ? 0.35 + (s > arr ? 0.25 : 0) : 0} gasket={green} led={green > 0 ? C.good : red1 ? C.danger : C.accent} />}
              {second && seen(0) && <Recorder x={0} y={Y} w={W} plug={0} lift={330} lidO={0} gasket={1} led={C.good} screws={[0, 0, 0, 0, 0, 0]} />}
              {unit2.map((u) => <Recorder key={u.x} x={u.x} y={Y} w={W} plugC={C.danger} sick={0.5 + 0.45 * lin(f, found - 6, found + 6)} xray={0.35 + 0.35 * lin(f, found - 6, found + 6)} led={C.danger} />)}
              {hasPlug && seen(0) && <><Sock x={sockX} y={sockY} key1={key1} /></>}
              {green > 0 && <Glow x={sockX} y={sockY - 10} r={190} c={C.good} o={0.55 * green * (1 - 0.6 * lin(f, home + 20, home + 50))} />}
              {/* hands on the work */}
              {seen(0) && <PArm {...meera} side={1} to={cheer > 0 ? [lerp(168, 232, cheer), lerp(708, 556, cheer)] : hR} pose={wave > 0.35 || cheer > 0.4 ? "open" : "flat"} ha={wave > 0.35 || cheer > 0.4 ? -72 : 12} />}
              {seen(0) && <PArm {...meera} only="arm" side={-1} to={hL} pose={hasPlug && atSt1 > 0.3 && letGo < 0.4 ? "grip" : letGo > 0 ? "open" : "flat"} ha={letGo > 0 ? lerp(96, 252, letGo) : hasPlug && atSt1 > 0.3 ? 96 : 165} />}
              {hasPlug && seen(0) && <Plug2 x={sockX + shake} y={plugY} flip={flip} key1={key1} glow={green > 0.2 ? C.good : fix && f > block1 && f < turnA ? C.danger : undefined} />}
              {seen(0) && <PArm {...meera} only="hand" side={-1} to={hL} pose={hasPlug && atSt1 > 0.3 && letGo < 0.4 ? "grip" : letGo > 0 ? "open" : "flat"} ha={letGo > 0 ? lerp(96, 252, letGo) : hasPlug && atSt1 > 0.3 ? 96 : 165} />}
              {seen(760) && <>{!lidOn && <Lid x={ST[1]} y={Y} w={W} lift={lidH} />}<PArm {...noor} side={-1} to={[lerp(700, ST[1] - 158, lidW), lerp(738, lidY, lidW)]} pose="grip" ha={40} /><PArm {...noor} side={1} to={[lerp(842, ST[1] + 158, lidW), lerp(738, lidY, lidW)]} pose="grip" ha={140} /></>}
              {seen(1520) && <><PArm {...arif} side={-1} to={[hit || (px > 1300 && px < 1700) ? px - 130 : 1452, 716]} pose="flat" ha={150} /><Driver x={tip[0]} y={tip[1]} s={0.52} run={hit ? 1 : 0} lead={[1690, 120]} /><PArm {...arif} side={1} to={[tip[0] + 4, tip[1] - 80]} pose="grip" ha={190} /></>}
              {seen(2280) && <><PArm {...asha} side={1} to={second ? [lerp(2436, lerp(ST[3] + 96, 2452, ease(f, found + 26, found + 42)), ease(f, found - 4, found + 12)), lerp(716, lerp(742, 716, ease(f, found + 26, found + 42)), ease(f, found - 4, found + 12))] : [2440, 716]} pose={second && f > found - 4 && f < found + 32 ? "point" : "flat"} ha={second && f > found - 4 && f < found + 32 ? 170 : 20} />
                {tag > 0 && <g transform={`translate(${ST[3] + 92} ${Y - 46}) rotate(${lerp(-24, -6, tag)}) scale(${tag})`} opacity={tag}><rect x={-44} y={-30} width={88} height={60} rx={8} fill={C.danger} stroke={C.bgGradientBottom} strokeWidth={3} /><path d="M -16 -16 L 16 16 M 16 -16 L -16 16" stroke={C.text} strokeWidth={9} strokeLinecap="round" /></g>}
                <g><path d={`M ${lens[0] + 38} ${lens[1] + 38} l 36 34`} stroke={K.steel} strokeWidth={15} strokeLinecap="round" /><circle cx={lens[0]} cy={lens[1]} r={52} fill={C.text} fillOpacity={0.12} stroke={F.edge} strokeWidth={9} /><path d={`M ${lens[0] - 32} ${lens[1] - 14} a 36 36 0 0 1 26 -22`} stroke={C.text} strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.7} /></g><PArm {...asha} side={-1} to={[lens[0] + 72, lens[1] + 70]} pose="grip" ha={225} /></>}
              {!fix && s >= wrong - 1 && s < wrong + 20 && f < rew && <Zap x={sockX} y={sockY - 14} r={78} p={(1 - lin(s, wrong + 6, wrong + 20)) * 0.9} />}
              {fix && [block1, block2].map((b) => { const q = lin(f, b, b + 14); return q > 0 && q < 1 ? <ellipse key={b} cx={sockX} cy={sockY - 18} rx={40 + 70 * q} ry={24 + 40 * q} fill="none" stroke={C.danger} strokeWidth={8 * (1 - q)} /> : null; })}
              {/* what has been spent: time and parts fly in from every station */}
              {second && [0, 1].map((k) => { const t0 = k ? parts - 6 : labor - 6, X0 = ST[3] + 330 + k * 130, n = 2 + 5 * lin(f, t0 + 6, t0 + 30), col = k ? mix(C.accent2, C.text, 0.2) : K.ember; return <g key={k}><Coins x={X0} y={798} n={n} s={1.15} c={col} />{[0, 1, 2, 3, 4].map((j) => { const q = ease(f, t0 + j * 5 - 8, t0 + j * 5 + 12); return q > 0 && q < 1 ? <ellipse key={j} cx={lerp(X0 - 700 - j * 60, X0, q)} cy={lerp(560, 700, q) - Math.sin(q * Math.PI) * 300} rx={40} ry={13 + 22 * Math.abs(Math.sin(q * 9))} fill={col} stroke={C.bgGradientBottom} strokeWidth={3} /> : null; })}<Badge x={X0} y={798 - n * 17 - 72} name={k ? "gear" : "clock"} c={col} p={pop(f, t0) * (1 - late * wide)} r={40} /></g>; })}
              {/* big signs: no reading needed */}
              <Badge x={sockX - 150} y={sockY - 170} name="cross" c={C.danger} p={!fix && f < go + 6 ? pop(f, wrong + 4) * (1 - lin(f, go - 6, go + 4)) : 0} r={40} />
              <Badge x={ST[3] - 210} y={560} name="cross" c={C.danger} p={f < rew + 6 ? pop(f, arr + 8) * (1 - lin(f, rew - 4, rew + 4)) : 0} r={46} />
              <Badge x={sockX - 104} y={sockY - 236} name="shield" c={C.good} p={fix ? pop(f, home + 4) * (1 - lin(f, ex - 12, ex)) : 0} r={44} />
              <g opacity={wide}>
                <Badge x={0} y={176} name={late ? "shield" : "hand"} c={late ? C.good : C.danger} p={late ? pop(f, why + 34) : pop(f, err0) * (1 - lin(f, b1 - 6, b1 + 8))} r={42 * inv} label={late ? undefined : "Error"} />
                <Badge x={ST[3]} y={176} name="cross" c={C.danger} p={late ? pop(f, why + 14) : pop(f, def0) * (1 - lin(f, b1 - 6, b1 + 8))} r={42 * inv} label={late ? undefined : "Defect"} />
                {late > 0 && <><path d={`M ${ST[3] - 150} 100 C 1760 -190 520 -190 170 90`} fill="none" stroke={C.good} strokeWidth={16} strokeLinecap="round" pathLength={100} strokeDasharray="100" strokeDashoffset={100 - 100 * ease(f, why + 18, why + 46)} />{f > why + 43 && <path d="M 170 90 l 74 -8 M 170 90 l 26 -70" stroke={C.good} strokeWidth={16} strokeLinecap="round" />}</>}
              </g>
            </g>
            <Fore cx={cx} z={z} />
            <Vignette k={0.6} />
            {f > rew && f < back + 4 && <g opacity={lin(f, rew, rew + 5) * (1 - lin(f, back - 5, back + 4))}>{Array.from({ length: 9 }, (_, i) => <rect key={i} x={0} y={(i * 137 + f * 47) % 1080} width={1920} height={3 + (i % 3) * 3} fill={C.text} opacity={0.1} />)}<path d="M 1130 420 L 1040 490 L 1130 560 Z M 1226 420 L 1136 490 L 1226 560 Z" fill={C.text} opacity={0.88} /></g>}
          </g></g>
        )}
        {out && <g opacity={1 - ease(f, inside - 26, inside - 12)}>
          {[[1960 - f * 2.1, 0.46, "arif", 0], [2110 - f * 2.1, 0.44, "noor", 4]].map(([x, k, n], i) => { const X0 = x as number; return <g key={i} transform={`translate(${dx} ${dy}) scale(${e}) translate(${-DX} ${-DY})`}><Walker x={X0} y={852} k={k as number} look={CAST[n as "arif"]} dir={-1} /></g>; })}
          <Txt x={1190} y={262} s={58} w={700} head o={ramp(f, c("Toyota Production") + 4, 16)}>Toyota Production System</Txt><Txt x={1190} y={334} s={38} w={600} c={C.accentSoft} o={ramp(f, c("through engineer"), 12)}>Shigeo Shingo, engineer</Txt></g>}
      </Svg>
      <Sound name="hush" at={0} secs={8} volume={0.07} />
      <Sound name="pk_belt" at={inside - 118} secs={2.2} volume={0.2} /><Sound name="pk_gate" at={inside - 70} secs={0.9} volume={0.2} />
      <Sound name="pk_clunk" at={wrong - 3} secs={0.7} volume={0.3} /><Sound name="pk_zap" at={wrong - 1} secs={0.8} volume={0.24} />
      <Sound name="pk_belt" at={go} secs={3.8} volume={0.22} /><Sound name="pk_clunk" at={t1 + 5} secs={0.7} volume={0.22} />
      <Sound name="pk_whirr" at={t2 - 2} secs={0.5} volume={0.2} /><Sound name="pk_low" at={arr + 3} secs={1} volume={0.34} />
      <Sound name="pk_rewind" at={rew} secs={1.1} volume={0.32} /><Sound name="pk_clunk" at={block1 - 2} secs={0.5} volume={0.2} /><Sound name="pk_clunk" at={block2 - 2} secs={0.5} volume={0.2} />
      <Sound name="pk_latch" at={home - 2} secs={1.4} volume={0.36} /><Sound name="pk_belt" at={ex - 12} secs={2.4} volume={0.13} /><Sound name="pk_low" at={found - 2} secs={1.6} volume={0.19} />
      <Sound name="pk_paper" at={found + 14} secs={0.6} volume={0.24} /><Sound name="pk_coins" at={labor} secs={0.9} volume={0.24} /><Sound name="pk_coins" at={parts} secs={0.9} volume={0.24} /><Sound name="pk_latch" at={why + 34} secs={1.4} volume={0.2} />
    </>
  );
};
// ---------- the page: each box is large while it is spoken, then shrinks to a small label ----------
const BIG = 104, SMALL = 0.66;
export const FilmPage2: React.FC<{ page: Page; total: number; label: string; Art: React.FC<ScP>; icons: [string, string][] }> = ({ page, total, label, Art, icons }) => {
  const f = useCurrentFrame(), { durationInFrames: dur } = useVideoConfig(), c = useCue(page.key);
  const at = page.bullets.map((_, i) => Math.max(16 + i * 4, Math.round((page.at?.[i] ?? 1 + i) * fps) - 4)), ex = Math.round((page.exampleAt ?? 6) * fps) - 4;
  const items = [...page.bullets.map((t, i) => ({ t, at: at[i], hold: 74 })), { t: page.example, at: ex, hold: 104 }];
  const shr = items.map((q, i) => ease(f, Math.min(q.at + q.hold, (items[i + 1]?.at ?? 9e6) - 16), Math.min(q.at + q.hold, (items[i + 1]?.at ?? 9e6) - 16) + 16));
  const tp = ease(f, 70, 92);
  let y = lerp(262, 206, tp);
  return (
    <Film>
      <Art at={at} ex={ex} c={c} dur={dur} />
      <AbsoluteFill style={{ background: `linear-gradient(180deg, ${C.bg}c8 0%, ${C.bg}00 24%)` }} />
      <div style={{ position: "absolute", left: 90, top: 112, transform: `scale(${lerp(1, 0.6, tp)})`, transformOrigin: "0 0", whiteSpace: "nowrap" }}>
        <div style={{ color: C.accent, fontFamily: theme.font.body, fontSize: 26, fontWeight: 700, letterSpacing: 3 }}>{label}</div>
        <div style={{ color: C.text, fontFamily: theme.font.heading, fontSize: 70, fontWeight: 700, lineHeight: 1.15, textShadow: `0 2px 18px ${C.bg}` }}>{page.title}</div>
      </div>
      <div style={{ position: "absolute", right: 90, top: 116, color: C.textDim, fontFamily: theme.font.body, fontSize: 24, fontWeight: 600 }}>{`${String(page.num).padStart(2, "0")} / ${total}`}</div>
      {items.map((q, i) => {
        const long = q.t.length > 44, s = lerp(1, SMALL, shr[i]), top = y, [icon, tone] = icons[i], on = interpolate(f, [q.at, q.at + 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        if (f >= q.at) y += ((long ? 100 : BIG - 12) + 12) * s;
        return on > 0 ? (
          <div key={i} style={{ position: "absolute", left: 90, top, opacity: on * lerp(1, 0.82, shr[i]), transform: `translateX(${(1 - on) * -30}px) scale(${s})`, transformOrigin: "0 0", display: "flex", alignItems: "center", gap: 18, width: long ? 700 : "auto", padding: "14px 26px 14px 18px", borderRadius: 18, background: `${C.bg}e8`, border: `${lerp(3, 2.4, shr[i])}px solid ${tone}`, boxShadow: `0 0 ${lerp(30, 0, shr[i])}px ${tone}55` }}>
            <div style={{ flex: "none", width: 56, height: 56, borderRadius: 14, background: `${tone}26`, display: "flex", alignItems: "center", justifyContent: "center" }}><VisualIcon name={icon} color={tone} size={42} progress={1} /></div>
            <div style={{ color: C.text, fontFamily: theme.font.body, fontSize: long ? 29 : 34, fontWeight: 600, lineHeight: 1.22, whiteSpace: long ? "normal" : "nowrap" }}>{q.t}</div>
          </div>
        ) : null;
      })}
      {items.map((q, i) => <Sfx key={i} name="card" at={q.at} volume={0.22} />)}
    </Film>
  );
};
