import React from "react";
import { AbsoluteFill } from "remotion";
import { useF as useCurrentFrame } from "./smooth";
import { theme } from "../../theme";
import { Film, ScP, Svg, useCue } from "../cc/film";
import { Coins, Driver, Hall, Hand as BigHand, Plug, Recorder, recPt, screwAt, Socket, Vignette, Zap } from "./art";
import { Clamp, Pcb } from "./scenes";
import { Plug2, Sock } from "./page2";
import { Act, Ask, Badge, Bars, Bay, Beam, Burst, BY, C, camera, cl, ease, F, Folk, Gate, Glow, go, Gun, HT, Ic, inView, K, kf, lerp, lin, Mark, mix, Mon, MOOD, moods, P2, Paper, PinPlate, pop, ramp, Sound, Stack, Thread, Txt, World } from "./kit";

import { drive } from "../filmkit/parts";
export { drive };
export const inBox = (x: number, W = 350): P2 => { const [a, b] = recPt(W, 0.19, 0.34); return [x + a, BY + b]; };
const open6 = [0, 0, 0, 0, 0, 0];
// ================= the opening =================
export const Open2: React.FC = () => {
  const f = useCurrentFrame(), c = useCue("intro");
  const ship = c("Eighteen video"), miss = c("a screw missing"), op = c("The operator was"), hum = c("She was simply"), fam = c("Sound familiar"), ttl = c("In this lesson"), sub = c("or error proofing"), see = c("You'll see how"), imp = c("is impossible"), caught = c("or caught"), div = c("We'll follow Divya"), mem = c("as she takes memory"), out = c("out of quality");
  const W = 420, n = Math.max(1, Math.round(18 * ease(f, ship, miss - 4))), roll = kf(f, [0, -1240], [miss - 12, 0]), nx = kf(f, [op - 14, 0], [op + 12, 660], [hum + 24, 660], [hum + 70, 1320]);
  const [hx, hy] = screwAt(0, BY, W, 2), t0 = op + 20, ord = [0, 1, 3, 4, 5], T = ord.map((_, i) => t0 + i * 16), ux = nx - 660;
  const d = drive(f, ord.map((s, i): [number, P2] => [T[i], screwAt(0, BY, W, s)]), [236, 640]), tired = ease(f, hum, hum + 14), clock = f < hum ? f * 3 : hum * 3 + (f - hum) * 17;
  const v = camera(f, [0, 0, 690, 1.28], [miss - 26, 40, 690, 1.3], [miss + 18, hx + 6, hy + 14, 3.5], [op - 16, hx + 6, hy + 14, 3.7], [op + 14, 40, 640, 1.52], [hum + 10, 40, 632, 1.6], [fam, 50, 560, 1.95], [ttl - 16, 50, 556, 2], [ttl + 26, 760, 330, 0.56], [see - 16, 960, 330, 0.56], [see + 26, 1390, 684, 2.7], [imp + 30, 1390, 684, 2.8], [caught + 12, 2330, 650, 1.55], [div - 14, 2340, 650, 1.55], [div + 54, 3330, 610, 1.36], [mem, 3330, 612, 1.42], [out + 80, 3330, 600, 1.5]);
  const [px, py0] = inBox(1400), keyed = kf(f, [see + 24, 0], [imp, 0.62], [imp + 6, 0.46], [imp + 14, 0.62], [imp + 20, 0.3], [imp + 34, 0.2]), py = py0 - 2 - (1 - keyed) * 92, sh = Math.max(lin(f, imp, imp + 2) * (1 - lin(f, imp + 6, imp + 12)), 0) * Math.sin(f * 2.5) * 4;
  const gx = kf(f, [caught - 40, 2050], [caught + 18, 2330]), shut = ramp(f, caught + 14, 8);
  const D = go(f, 1.42, 1, [div - 10, 2960], [div + 50, 3080]), notes: [number, number, string][] = [[2948, 440, "hand"], [3150, 398, "warning"], [3286, 384, "screw"], [3424, 398, "warning"], [3552, 442, "search"], [3560, 610, "hand"]];
  const T1 = ramp(f, ttl + 4, 22) * (1 - ease(f, see - 14, see)), pick = (i: number) => mem + i * 11, free = lin(f, mem + 40, mem + 70);
  return (
    <>
      <Film>
        <World v={v} belt={f < op - 14 ? roll : f < hum + 90 ? nx : f * 3} fore={v[2] > 1.2 && v[2] < 2} back={<>
          {[0, 700, 1400, 2300, 3300].map((x, i) => inView(v, x) && <Bay key={x} x={x} seed={i} sign={["screw", "box", "plug", "sensor", "hand"][i]} tone={i === 0 && f > miss && f < see ? C.danger : C.accent} />)}
          {inView(v, 0) && <g transform="translate(196 432)"><circle r={50} fill={C.bg} stroke={K.steel} strokeWidth={7} />{Array.from({ length: 12 }, (_, i) => <path key={i} d="M 0 -41 V -34" stroke={C.textDim} strokeWidth={3} transform={`rotate(${i * 30})`} />)}<path d="M 0 5 V -35" stroke={C.text} strokeWidth={5} strokeLinecap="round" transform={`rotate(${clock})`} /><path d="M 0 4 V -24" stroke={C.accent} strokeWidth={6} strokeLinecap="round" transform={`rotate(${160 + clock / 12})`} /></g>}
          {inView(v, 0) && f > op - 24 && <Act part="body" who="meera" x={20} o={ramp(f, op - 22, 16)} mood={moods(f, [0, "focus"], [hum, "tired"], [fam, "worry"])} turn={lerp(0.05, 0.3, tired) * (1 - ease(f, fam, fam + 10))} gaze={f < hum ? [cl((d.t[0] - 20) / 200, -1, 1), 0.95] : f < fam ? [0.8, -0.5] : [0, 0]} nod={f < hum ? 4 : 2} tilt={tired * 5} />}
          {f > ttl - 14 && f < see + 40 && <Act part="body" who="arif" x={700} />}
          {inView(v, 1400) && f > ttl - 14 && <Act part="body" who="noor" x={1452} mood={moods(f, [0, "focus"], [imp, "surprise"], [imp + 20, "happy"])} turn={-0.2} gaze={[-0.7, 0.8]} nod={4} />}
          {inView(v, 2300) && f > ttl - 14 && <Act part="body" who="arif" x={2190} mood={moods(f, [0, "calm"], [caught + 14, "surprise"], [caught + 34, "happy"])} turn={0.35} gaze={[0.8, 0.6]} nod={2} />}
          {f > div - 14 && <><Act part="body" who="meera" x={3310} mood={moods(f, [0, "worry"], [mem + 34, "surprise"], [out, "happy"])} turn={f > mem ? -0.2 : 0.1} gaze={f > mem + 40 ? [-0.7, -0.1] : [Math.sin(f / 7), -0.9]} /><Folk who="divya" {...D} y={900} mood={moods(f, [0, "calm"], [div + 30, "happy"])} turn={D.step > 0.2 ? undefined : 0.35} gaze={[0.7, -0.2]} R={f > mem - 12 ? [lerp(D.x + 60, 3150, ease(f, mem - 12, mem + 4)), lerp(720, 470, ease(f, mem - 12, mem + 4)) + Math.sin(f / 5) * 8, "open", -70] : undefined} carry={<g transform="translate(-30 60) rotate(-8)"><rect x={-20} y={-28} width={42} height={54} rx={4} fill={C.text} stroke={K.dark} strokeWidth={3} /><path d="M -12 -12 h 26 M -12 0 h 26 M -12 12 h 18" stroke={C.textDim} strokeWidth={3} /></g>} /></>}
        </>} over={<>
          <defs><linearGradient id="o2t" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.bg} stopOpacity={0.94} /><stop offset="65%" stopColor={C.bg} stopOpacity={0.6} /><stop offset="100%" stopColor={C.bg} stopOpacity={0} /></linearGradient></defs>
          <g opacity={ramp(f, ship, 12) * (1 - ease(f, op - 18, op - 4))}><rect width={1920} height={500} fill="url(#o2t)" /><Txt x={960} y={214} s={218} w={700} head c={C.danger}>{n}</Txt><Txt x={960} y={362} s={50} w={600} head>{f < miss - 4 ? "recorders shipped" : "recorders shipped with a screw missing"}</Txt></g>
          <rect width={1920} height={1080} fill={C.bg} opacity={0.34 * T1} />
          <g opacity={ramp(f, div + 26, 14) * (1 - ease(f, mem - 14, mem))}><Txt x={110} y={330} s={96} w={700} head a="start">Divya</Txt><Txt x={114} y={412} s={36} c={C.accentSoft} a="start">Process engineer</Txt><Txt x={114} y={460} s={36} c={C.accentSoft} a="start">NVR assembly line</Txt></g>
        </>}>
          {f < hum + 110 && [-3, -2, -1, 0, 1, 2].map((i) => { const x = i * 620 + (f < op - 14 ? roll : nx); return i !== -1 && Math.abs(x) < 2400 && (f < op - 14 || i >= 0) ? <Recorder key={i} x={x} y={BY} w={W} screws={[1, 1, 0, 1, 1, 1]} miss={[2, i === 0 ? ramp(f, miss - 4, 12) : 0]} /> : null; })}
          {f >= op - 14 && f < hum + 110 && <Recorder x={ux} y={BY} w={W} screws={[0, 1, 2, 3, 4, 5].map((i) => (i === 2 ? 0 : lin(f, T[ord.indexOf(i)], T[ord.indexOf(i)] + 7)))} miss={[2, ramp(f, hum + 16, 12)]} />}
          {inView(v, 0) && f > op - 24 && f < ttl + 40 && <><Driver x={d.t[0]} y={d.t[1]} s={0.62} run={d.run} lead={[250, 60]} /><Act part="arms" who="meera" x={20} o={ramp(f, op - 22, 16)} L={f < hum + 14 ? [-150, 716, "flat", 160] : [lerp(-150, -30, ease(f, hum + 14, hum + 28)), lerp(716, lerp(716, 560, tired), ease(f, hum + 14, hum + 28)), "open", 260]} R={[d.t[0] + 4, d.t[1] - 96, "grip", 190]} /></>}
          <Ask x={300} y={430} p={pop(f, fam) * (1 - lin(f, ttl - 14, ttl - 4))} r={48} />
          {f > ttl - 14 && f < see + 40 && <><Recorder x={700} y={BY} w={330} screws={open6} /><Act part="arms" who="arif" x={700} /></>}
          {inView(v, 1400) && f > ttl - 14 && <><Recorder x={1400} y={BY} w={350} plug={0} lift={330} lidO={0} screws={open6} led={C.accent} /><Sock x={px} y={py0} key1={1} /><Act part="arms" who="noor" x={1452} L={[px - 26 + sh, py - 46, "grip", 96]} R={[1560, 716, "flat", 12]} /><Plug2 x={px + sh} y={py} flip={-1} key1={1} glow={f > imp && f < imp + 34 ? C.danger : undefined} />{[imp, imp + 14].map((b) => { const q = lin(f, b, b + 14); return q > 0 && q < 1 ? <ellipse key={b} cx={px} cy={py0 - 18} rx={40 + 70 * q} ry={24 + 40 * q} fill="none" stroke={C.danger} strokeWidth={8 * (1 - q)} /> : null; })}<Badge x={px - 104} y={py0 - 190} name="lock" c={C.good} p={pop(f, imp + 8)} r={34} /></>}
          {inView(v, 2300) && f > ttl - 14 && <><Recorder x={gx} y={BY} w={330} screws={[1, 1, 1, 1, 1, 0]} miss={[5, shut]} /><Gate x={2560} shut={shut} eye={[gx + 116, 660]} /><Act part="arms" who="arif" x={2190} /></>}
          {f > div - 14 && <>
            <Recorder x={3310} y={BY} w={350} screws={[1, 1, 1, 1, 1, 1]} good={free} led={C.good} /><Act part="arms" who="meera" x={3310} L={[3190, lerp(720, 560, ramp(f, out, 14)), "open", 250]} R={[3430, lerp(720, 560, ramp(f, out, 14)), "open", -70]} />
            {notes.map(([x, y, ic], i) => { const q = Math.max(0, f - pick(i)), s = i % 2 ? 1 : -1; return <g key={i} transform={`translate(${x + q * 2.2 * s + Math.sin(q / 5) * 16} ${y + 0.13 * q * q}) rotate(${s * 5 + q * 2.6 * s})`} opacity={ramp(f, div + i * 5, 8) * (1 - lin(q, 34, 52))}><rect x={-44} y={-44} width={88} height={88} rx={4} fill={mix(K.ember, C.text, 0.45)} stroke={C.bgGradientBottom} strokeWidth={2.5} /><circle cy={-38} r={7} fill={C.danger} /><Ic name={ic} x={0} y={6} s={52} c={C.bg} /></g>; })}
          </>}
        </World>
        {T1 > 0 && <AbsoluteFill style={{ alignItems: "center", top: 250, opacity: T1 }}><div style={{ color: C.accent, fontFamily: theme.font.body, fontSize: 30, letterSpacing: 8 }}>{theme.brand.courseName.toUpperCase()}</div><div style={{ color: C.text, fontFamily: theme.font.heading, fontSize: 184, fontWeight: 700, lineHeight: 1.15, textShadow: `0 0 50px ${C.accent}88`, transform: `scale(${lerp(0.9, 1, T1)})` }}>Poka Yoke</div><div style={{ color: C.accentSoft, fontFamily: theme.font.body, fontSize: 46, opacity: ramp(f, sub, 14) }}>Make the wrong action impossible</div></AbsoluteFill>}
      </Film>
      <Sound name="pk_belt" at={0} secs={4} volume={0.18} /><Sound name="pk_low" at={miss - 2} secs={1.8} volume={0.26} />
      {T.map((t, i) => <Sound key={i} name="pk_whirr" at={t - 1} secs={0.5} volume={0.16} />)}
      <Sound name="pk_belt" at={hum + 22} secs={1.8} volume={0.14} /><Sound name="theme" at={ttl} secs={5.6} volume={0.1} />
      <Sound name="pk_clunk" at={imp - 2} secs={0.6} volume={0.26} /><Sound name="pk_clunk" at={imp + 12} secs={0.6} volume={0.2} /><Sound name="pk_gate" at={caught + 12} secs={0.9} volume={0.26} />
      {notes.map((_, i) => i % 2 === 0 && <Sound key={i} name="pk_paper" at={pick(i)} secs={0.6} volume={0.16} />)}<Sound name="pk_latch" at={out} secs={1.4} volume={0.16} />
    </>
  );
};
// ================= page 1: a sticker warns, a key prevents =================
export const P01: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const [a0, b1, b2] = at, rem = c("remembering to"), cant = c("can't happen"), shows = c("or shows up"), stk = c("a sticker saying"), chk = c("check the connector"), rep = c("She replaced"), key = c("keyed connector that"), fits = c("fits only one"), way = c("way. A"), warns = c("A sticker warns"), prev = c("A key prevents"), so = c("So where did");
  const bad = chk + 38, home = way + 26;
  const cu = Math.max(ease(f, b2 - 10, b2 + 6) * (1 - ease(f, ex - 16, ex)), ease(f, rep - 4, rep + 12) * (1 - ease(f, so - 14, so + 2)));
  const v = camera(f, [0, 60, 600, 1.3], [b1, 60, 590, 1.42], [b2 - 26, 60, 580, 1.5], [b2 + 4, -40, 700, 3.2], [ex - 18, -40, 700, 3.2], [ex + 6, 0, 620, 1.4], [bad - 6, -20, 640, 1.55], [rep - 6, -20, 660, 1.75], [rep + 10, -40, 700, 3], [so - 16, -40, 700, 3], [so + 14, 180, 600, 1.42], [so + 110, 190, 590, 1.36]);
  const [sx, sy] = inBox(0), pl = f < ex - 10 ? 0.1 : f < so - 20 ? kf(f, [ex, 0], [chk + 6, 0], [bad, 1]) : 1, py = sy - 2 - (1 - pl) * 92, err = f >= bad && f < so - 20;
  const orbit = ramp(f, b1 - 2, 16) * (1 - ease(f, b2 - 14, b2)), spd = f / 22 + 0.0011 * Math.max(0, f - b1) ** 2, icons = ["plug", "screw", "box", "label", "key", "chip", "clock"], drop = (i: number) => (i === 1 ? rem + 8 : i === 4 ? rem + 30 : i === 5 ? rem + 46 : 9e6);
  const sticker = ease(f, stk - 10, stk + 6), D = go(f, 1.42, -1, [ex - 30, 640], [ex + 30, 372], [rep - 40, 372], [rep - 6, 330]);
  // ---- close-up ----
  const X = 1190, SY = 590, blue = f < ex, g = kf(f, [b2 + 8, 330], [b2 + 24, 360], [cant - 4, SY - 2], [cant + 4, SY - 22], [cant + 10, SY - 2], [shows - 8, SY - 60]), lampR = blue ? ramp(f, shows, 8) : 0;
  const ins = kf(f, [rep, 1], [rep + 22, 0], [fits - 6, 0], [fits + 8, 0.44], [fits + 13, 0.36], [fits + 20, 0.44], [way + 7, 0], [way + 13, 0], [home, 1]), fx = kf(f, [way - 2, -1], [way + 14, 1]), key1 = ramp(f, key, 20), ok = lin(f, home - 1, home + 5), bigY = lerp(400, SY + 126, ins), off = Math.max(0, f - rep - 6);
  return (
    <>
      {cu < 1 && (
        <World v={v} belt={0} fore back={<>
          {[-760, 0, 760].map((x, i) => inView(v, x) && <Bay key={x} x={x} seed={i} sign={x === 0 && f < b1 - 6 ? undefined : ["box", "plug", "screw"][i]} tone={x === 0 && err ? C.danger : C.accent} />)}
          {f > ex - 30 && <Folk who="divya" {...D} y={900} mood={moods(f, [0, "calm"], [bad + 2, "worry"], [so, "happy"])} turn={D.step > 0.2 ? undefined : f > so + 20 ? 0 : -0.5} gaze={f > so + 20 ? [0, -0.1] : [-0.8, 0.5]} L={f > ex + 40 && f < stk + 14 ? [lerp(D.x - 60, 262, ease(f, ex + 30, stk)), lerp(740, 640, ease(f, ex + 30, stk)), "flat", 190] : undefined} />}
          <Act part="body" who="meera" x={66} mood={moods(f, [0, "happy"], [b1, "focus"], [rem, "worry"], [ex, "calm"], [bad + 3, "surprise"], [bad + 18, "worry"], [so - 10, "happy"])} turn={f > ex && f < chk ? 0.45 : f > so + 16 ? 0.5 : 0} gaze={orbit > 0.2 ? [Math.sin(spd), -0.8] : f > ex && f < chk ? [0.8, 0.5] : f > so ? [0.7, 0] : [-0.5, 0.9]} nod={f > stk && f < chk ? Math.sin(f / 4) * 3 + 2 : 3} tilt={orbit * Math.sin(f / 9) * 4} />
        </>} over={<g opacity={ramp(f, a0, 20) * (1 - ease(f, b1 - 22, b1 - 4))}><Glow x={1190} y={250} r={430} c={C.accent} o={0.35} /><Txt x={1190} y={234} s={132} w={700} c={C.accentSoft}>ポカヨケ</Txt><path d="M 930 306 H 1176 M 1204 306 H 1450" stroke={C.accent} strokeWidth={4} /><Txt x={1053} y={338} s={32} w={600}>mistake</Txt><Txt x={1327} y={338} s={32} w={600}>avoid</Txt></g>}>
          <Recorder x={0} y={BY} w={350} plug={0} lift={330} lidO={0} screws={open6} led={err ? C.danger : C.accent} sick={err ? 0.6 : 0} />
          <Sock x={sx} y={sy} key1={f > so - 20 ? 1 : 0} />
          <Act part="arms" who="meera" x={66} L={f > ex - 10 && f < so - 20 ? [sx - 26, py - 46, "grip", 96] : f >= so - 20 ? [-120, 716, "flat", 160] : orbit > 0.3 ? [lerp(-100, -20, orbit), lerp(716, 520, orbit), "open", 270] : [-100, 716, "flat", 160]} R={orbit > 0.3 ? [lerp(180, 160, orbit), lerp(716, 520, orbit), "open", -90] : [176, 716, "flat", 12]} />
          {f > ex - 10 && <Plug2 x={sx} y={py} flip={f > so - 20 ? 1 : -1} key1={f > so - 20 ? 1 : 0} glow={f > so - 20 ? C.good : err ? C.danger : undefined} />}
          {err && <Zap x={sx} y={sy - 14} r={78} p={(1 - lin(f, bad + 6, bad + 22)) * 0.9} />}
          {/* everything she has to keep in her head */}
          {orbit > 0 && icons.map((n, i) => { const a = spd * 1.1 + (i / 7) * Math.PI * 2, q = Math.max(0, f - drop(i)), x = 66 + Math.cos(q ? drop(i) / 22 + (i / 7) * Math.PI * 2 : a) * 190, y = 424 + Math.sin(q ? drop(i) / 22 + (i / 7) * Math.PI * 2 : a) * 62 + 0.42 * q * q, back = Math.sin(a) < 0; return y > 1100 ? null : <g key={n} opacity={orbit * (back && !q ? 0.55 : 1)} transform={`translate(${x} ${y}) rotate(${q * 5}) scale(${back && !q ? 0.8 : 1})`}><circle r={33} fill={C.bg} stroke={q ? C.danger : C.accent2} strokeWidth={4} /><Ic name={n} x={0} y={0} s={40} c={q ? C.danger : C.accent2} /></g>; })}
          {/* the sticker */}
          {sticker > 0 && f < so - 20 && <g transform={`translate(262 ${lerp(560, 600, sticker)}) rotate(${lerp(-20, 4, sticker)}) scale(${lerp(1.5, 1, sticker)})`} opacity={sticker}><rect x={-52} y={-42} width={104} height={84} rx={6} fill={F.paper} stroke={C.danger} strokeWidth={6} /><Ic name="warning" x={-22} y={2} s={42} c={C.danger} /><Ic name="plug" x={24} y={2} s={40} c={C.bg} /></g>}
          <Badge x={sx - 116} y={sy - 180} name="cross" c={C.danger} p={err && f < rep ? pop(f, bad + 4) : 0} r={38} />
          <Ask x={250} y={360} p={pop(f, so + 18)} />
        </World>
      )}
      {cu > 0 && (
        <div style={{ position: "absolute", inset: 0, opacity: cu }}><Svg>
          <Hall shift={520 + f * 0.2} glow={0.8} lamps={false} floor={860} /><rect width={1920} height={1080} fill={C.bg} opacity={blue ? 0.62 : 0.42} />
          <g transform={`translate(${X * (1 - 1.12)} ${720 * (1 - 1.12)}) scale(1.12)`}>
            <g transform={`translate(${X - 1330} 0)`}><Pcb y={796} tone={C.good} live={blue ? 0 : ok} /></g>
            {blue && Array.from({ length: 16 }, (_, i) => <path key={i} d={`M ${500 + i * 90} 180 V 960 M 480 ${200 + i * 50} H 1900`} stroke={C.accentSoft} strokeWidth={1.4} opacity={0.12} />)}
            <Glow x={X} y={690} r={440} c={blue ? (lampR > 0.4 ? C.danger : C.accent) : ok > 0.4 ? C.good : C.accent} o={0.42} />
            {blue ? (<g><Socket x={X} y={SY} key1={1} part="front" line={ramp(f, b2 + 2, 34)} /><Plug x={X} y={g} fx={-1} key1={1} ghost tone={lampR > 0.4 ? C.danger : C.accentSoft} />
              {f >= cant - 4 && f < cant + 26 && <path d={`M ${X - 210} ${SY - 8} H ${X + 210}`} stroke={C.accentSoft} strokeWidth={9} opacity={1 - lin(f, cant, cant + 26)} />}
              <Badge x={X + 330} y={430} name="lock" c={C.accentSoft} p={pop(f, cant) * (1 - lin(f, shows - 8, shows))} r={62} />
              <circle cx={X} cy={SY + 184} r={24} fill={C.danger} opacity={lampR * (0.65 + 0.35 * Math.sin(f / 3))} />{lampR > 0 && <Glow x={X} y={SY + 184} r={210} c={C.danger} o={lampR} />}<Badge x={X + 330} y={430} name="warning" c={C.danger} p={pop(f, shows + 4)} r={62} /></g>)
              : (<g><Socket x={X} y={SY} key1={key1} part="back" /><Plug x={X} y={bigY} fx={fx} key1={key1} /><Socket x={X} y={SY} key1={key1} part="front" light={ok > 0.3 ? C.good : undefined} line={ramp(f, key - 4, 22) * (1 - ramp(f, home + 20, 20))} /><BigHand x={X} y={bigY} o={1 - ease(f, home + 10, home + 34)} />
                {off < 60 && <g transform={`translate(${X - 330 - off * 2.4} ${560 + 0.18 * off * off}) rotate(${4 - off * 2})`} opacity={1 - lin(off, 34, 58)}><rect x={-110} y={-88} width={220} height={176} rx={10} fill={F.paper} stroke={C.danger} strokeWidth={10} /><Ic name="warning" x={-46} y={0} s={86} c={C.danger} /><Ic name="plug" x={50} y={0} s={80} c={C.bg} /></g>}
                {[0, 1].map((i) => <circle key={i} cx={X} cy={SY + 110} r={60 + 320 * lin(f, home + i * 9, home + 36 + i * 9)} fill="none" stroke={C.good} strokeWidth={6} opacity={f >= home ? 0.8 * (1 - lin(f, home + i * 9, home + 36 + i * 9)) : 0} />)}
                <Badge x={X - 390} y={470} name="warning" c={C.danger} p={pop(f, warns)} r={74} /><Badge x={X + 390} y={470} name="shield" c={C.good} p={pop(f, prev)} r={74 + 5 * Math.sin(f / 8)} /></g>)}
          </g><Vignette k={0.6} />
        </Svg></div>
      )}
      <Sound name="pk_paper" at={stk - 6} secs={0.6} volume={0.2} /><Sound name="pk_clunk" at={cant - 4} secs={0.7} volume={0.2} /><Sound name="pk_blip" at={shows + 2} secs={0.5} volume={0.16} /><Sound name="pk_low" at={rem + 8} secs={1.4} volume={0.16} />
      <Sound name="pk_zap" at={bad - 1} secs={0.8} volume={0.2} /><Sound name="pk_paper" at={rep + 6} secs={0.6} volume={0.18} /><Sound name="pk_clunk" at={fits + 7} secs={0.7} volume={0.26} /><Sound name="pk_clunk" at={fits + 19} secs={0.7} volume={0.18} /><Sound name="pk_latch" at={home - 2} secs={1.4} volume={0.28} />
    </>
  );
};
// ================= page 3: five steps, the strongest at the top =================
export const P03: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const [s1, s2, s3, s4, s5] = at, elim = c("with asymmetric"), prev = c("prevent the wrong"), bar = c("barcode interlock"), stop = c("stop, like"), spot = c("missing screw"), alarm = c("alarm. Weakest"), later = c("later. Choose"), rel = c("reliably they"), easy = c("not by how easy"), inst = c("to install"), which = c("Which level"), here = c("Here's the order");
  const X = (i: number) => i * 600, Y = (i: number) => 540 + i * 84, FL = 1130, tone = [C.good, mix(C.good, C.accent2, 0.5), C.accent2, K.ember, C.danger];
  const v = camera(f, [0, 800, 700, 0.41], [here - 10, 760, 700, 0.42], [s1 - 6, 700, 660, 0.48], [s1 + 24, X(0), Y(0) - 104, 1.5], [s2 - 16, X(0), Y(0) - 104, 1.58], [s2 + 18, X(1), Y(1) - 104, 1.5], [s3 - 16, X(1), Y(1) - 104, 1.58], [s3 + 18, X(2), Y(2) - 104, 1.5], [s4 - 16, X(2), Y(2) - 104, 1.58], [s4 + 14, X(3), Y(3) - 104, 1.5], [s5 - 14, X(3), Y(3) - 104, 1.56], [s5 + 14, X(4), Y(4) - 104, 1.5], [ex - 14, X(4), Y(4) - 104, 1.54], [ex + 32, 525, 690, 0.368], [easy, 545, 690, 0.37], [which + 100, 690, 690, 0.4]);
  const rise = (i: number) => ease(f, 8 + i * 7, 44 + i * 7), lit = (i: number) => ramp(f, here + i * 5, 12);
  const pf = kf(f, [elim - 34, -1], [elim + 2, -1], [elim + 16, 1]), ph = kf(f, [s1, 190], [elim - 30, 150], [elim - 14, 20], [elim - 6, 26], [elim, 20], [elim + 18, 130], [elim + 40, 0]), pOk = lin(f, elim + 40, elim + 46);
  const scanB = f > bar - 30 && f < bar + 40, red2 = ramp(f, bar - 6, 6), u3 = kf(f, [s3, -330], [spot - 6, 24]), shut = ramp(f, spot, 8), u4 = X(3) + kf(f, [s4, -260], [s5 - 10, 230]), lens = X(4) - 40 + Math.sin(f / 9) * 60;
  const ball = (i: number, k: number) => { const t0 = rel - 14 + i * 5 + k * 34, q = lin(f, t0, t0 + 24); return { q, y: Y(i) - 560 + 330 * q * q }; }, through = [0, 0, 0.15, 0.6, 1];
  const sq = Math.max(0, f - which) / 14, tri = (i: number) => { const m = i % 8; return m > 4 ? 8 - m : m; }, sweep = lerp(tri(Math.floor(sq)), tri(Math.floor(sq) + 1), ease(sq % 1, 0.45, 1));
  return (
    <>
      <World v={v} back={<>
        <rect x={-3000} y={FL} width={9000} height={1600} fill={mix(K.dark, C.bg, 0.4)} />
        {[0, 1, 2, 3, 4].map((i) => { const h = (FL - Y(i)) * rise(i), y = FL - h, t = lit(i) > 0.1 ? tone[i] : K.steel; return (
          <g key={i}><rect x={X(i) - 262} y={y} width={524} height={h + 20} fill={mix(K.dark, t, 0.1)} stroke={C.bgGradientBottom} strokeWidth={3} /><rect x={X(i) - 274} y={y - 2} width={548} height={26} rx={6} fill={mix(K.steel, t, 0.35)} /><rect x={X(i) - 262} y={y + 24} width={524} height={7} fill={t} opacity={0.8 * lit(i)} />
            <g opacity={rise(i)}><Txt x={X(i)} y={y + 84} s={88} w={700} head c={t} o={0.25 + 0.75 * lit(i)}>{i + 1}</Txt>{Array.from({ length: 5 - i }, (_, j) => <g key={j} opacity={ramp(f, rel - 16 + j * 4, 10)}><Ic name="shield" x={X(i) + (j - (4 - i) / 2) * 66} y={y + 186} s={60} c={t} /></g>)}</g></g>); })}
      </>}>
        {/* 1: the wrong way does not exist */}
        <g opacity={rise(0)}><Folk who="divya" x={X(0) + 168} y={Y(0)} k={1.12} turn={-0.4} gaze={[-0.8, 0.5]} mood={moods(f, [0, "calm"], [elim + 40, "happy"])} /><g transform={`translate(${X(0) - 60} ${Y(0) - 34})`}><rect x={-150} y={4} width={300} height={30} fill={K.dark} /><PinPlate x={0} y={-20} k={0.86} flip={f < elim - 40 ? 1 : pf} h={f < s1 ? 0 : ph} tilt={f > elim - 18 && f < elim + 4 ? -3 : 0} tone={pOk > 0.3 ? C.good : f > elim - 16 && f < elim + 4 ? C.danger : undefined} /></g><Burst x={X(0) - 60} y={Y(0) - 100} at={elim + 40} r={120} /></g>
        {/* 2: the machine will not start with the wrong part */}
        <g opacity={rise(1)}>
          <rect x={X(1) + 20} y={Y(1) - 270} width={210} height={270} rx={12} fill={K.hullDark} stroke={C.bgGradientBottom} strokeWidth={4} /><rect x={X(1) + 42} y={Y(1) - 248} width={166} height={150} rx={8} fill={C.bg} stroke={red2 > 0 ? C.danger : C.accent} strokeWidth={5} />{Array.from({ length: 6 }, (_, i) => <rect key={i} x={X(1) + 46} y={Y(1) - 244 + i * 24} width={158} height={18} fill={mix(K.steel, C.bg, 0.4)} />)}<Badge x={X(1) + 125} y={Y(1) - 172} name="lock" c={red2 > 0 ? C.danger : C.accent} p={1 + 0.08 * red2 * Math.sin(f / 3)} r={44} /><circle cx={X(1) + 125} cy={Y(1) - 56} r={22} fill={red2 > 0 ? C.danger : K.steel} />
          <Folk who="noor" x={X(1) - 168} y={Y(1)} k={1.12} turn={0.5} gaze={[0.8, 0.5]} mood={moods(f, [0, "calm"], [bar - 2, "surprise"], [bar + 18, "calm"])} R={[X(1) - 100, Y(1) - 180, "grip", 20]} />
          <rect x={X(1) - 84} y={Y(1) - 64} width={96} height={64} rx={5} fill={mix(C.danger, C.bg, 0.45)} stroke={C.bgGradientBottom} strokeWidth={3} /><Bars x={X(1) - 36} y={Y(1) - 32} w={52} h={24} /><Gun x={X(1) - 66} y={Y(1) - 190} a={130} k={0.62} lit={red2 > 0 ? C.danger : C.accent} />{scanB && <Beam from={[X(1) - 70, Y(1) - 182]} to={[X(1) - 36, Y(1) - 34]} w={28} c={red2 > 0 ? C.danger : C.accentSoft} />}<Badge x={X(1) - 36} y={Y(1) - 330} name="cross" c={C.danger} p={pop(f, bar + 2) * (1 - lin(f, s3 + 10, s3 + 20))} r={36} />
        </g>
        {/* 3: found, and stopped on the spot */}
        <g opacity={rise(2)}><Folk who="arif" x={X(2) - 178} y={Y(2)} k={1.12} turn={0.5} gaze={[0.8, 0.5]} mood={moods(f, [0, "calm"], [spot, "surprise"], [spot + 20, "calm"])} /><Recorder x={X(2) + u3} y={Y(2)} w={210} o={lin(u3, -320, -230)} screws={[1, 1, 1, 1, 1, 0]} miss={[5, shut]} /><Gate x={X(2) + 176} y={Y(2)} shut={shut} k={0.82} eye={[X(2) + u3 + 76, Y(2) - 100]} /></g>
        {/* 4: it only calls; somebody must listen */}
        <g opacity={rise(3)}><Stack x={X(3) + 190} y={Y(3)} on={f > s4 && f < s5 + 30 && f % 16 < 11 ? "warn" : undefined} k={1.25} />{f > s4 && f < s5 && [0, 1, 2].map((i) => { const q = ((f + i * 12) % 36) / 36; return <path key={i} d={`M ${X(3) + 190 - 60 - q * 70} ${Y(3) - 250} a ${70 + q * 70} ${70 + q * 70} 0 0 1 14 ${-40 - q * 40}`} fill="none" stroke={K.ember} strokeWidth={7} opacity={1 - q} strokeLinecap="round" />; })}<Folk who="ravi" x={X(3) - 150} y={Y(3)} k={1.12} turn={-0.8} gaze={[-0.9, -0.3]} mood={MOOD.calm} /><Recorder x={u4} y={Y(3)} w={190} screws={[1, 1, 1, 1, 1, 0]} miss={[5, f > alarm ? 1 : 0]} o={cl((X(3) + 262 - u4) / 40)} /></g>
        {/* 5: looking for it afterwards */}
        <g opacity={rise(4)}><Folk who="asha" x={X(4) + 110} y={Y(4)} k={1.12} turn={-0.5} gaze={[-0.8, 0.8]} mood={moods(f, [0, "focus"], [later - 4, "tired"])} L={[lens + 44, Y(4) - 92, "grip", 215]} />{[-190, -60].map((q, i) => <Recorder key={q} x={X(4) + q} y={Y(4)} w={122} sick={i ? 0.75 : 0} xray={i ? 0.3 : 0} />)}<circle cx={lens} cy={Y(4) - 130} r={36} fill={C.text} fillOpacity={0.12} stroke={F.edge} strokeWidth={7} /><path d={`M ${lens + 26} ${Y(4) - 104} l 18 14`} stroke={K.steel} strokeWidth={11} strokeLinecap="round" /><Coins x={X(4) + 214} y={Y(4) - 14} n={1 + 6 * lin(f, s5 + 10, later + 20)} s={0.85} /></g>
        {/* errors rain on all five: how many get through? */}
        {f > rel - 16 && f < which + 40 && [0, 1, 2, 3, 4].flatMap((i) => [0, 1, 2, 3].map((k) => { const b = ball(i, k), pass = through[i] > ((k * 0.37 + 0.2) % 1), g = Math.max(0, f - (rel - 14 + i * 5 + k * 34 + 24)); if (b.q <= 0) return null; const x = X(i) + (k - 1.5) * 44; return b.q < 1 ? <circle key={`${i}${k}`} cx={x} cy={b.y} r={22} fill={C.danger} /> : pass ? <circle key={`${i}${k}`} cx={x} cy={Y(i) - 230 + g * 13} r={22} fill={C.danger} opacity={1 - lin(g, 16, 30)} /> : <circle key={`${i}${k}`} cx={x + g * 9 * (k % 2 ? 1 : -1)} cy={Y(i) - 230 - g * 11 + 0.8 * g * g} r={22} fill={C.danger} opacity={1 - lin(g, 10, 26)} />; }))}
        {f > rel - 20 && f < which + 50 && [0, 1, 2, 3, 4].map((i) => <path key={i} d={`M ${X(i) - 190} ${Y(i) - 196} Q ${X(i)} ${Y(i) - 296} ${X(i) + 190} ${Y(i) - 196}`} fill="none" stroke={tone[i]} strokeWidth={[26, 21, 15, 9, 4][i]} strokeLinecap="round" opacity={ramp(f, rel - 20 + i * 4, 12) * (1 - lin(f, which + 30, which + 50))} strokeDasharray={["none", "none", "none", "44 30", "14 46"][i]} />)}
        {f > easy - 6 && f < which + 10 && <g opacity={ramp(f, easy - 4, 10) * (1 - lin(f, which - 6, which + 8))}><Badge x={X(3)} y={Y(3) - 420} name="wrench" c={K.ember} p={1} r={78} /><Mark ok={false} x={X(3)} y={Y(3) - 420} s={170} p={lin(f, inst - 8, inst + 8)} w={24} /></g>}
        {f > which && <><Ask x={X(sweep)} y={Y(sweep) - 390} p={pop(f, which)} r={92} /><Glow x={X(sweep)} y={Y(sweep) - 130} r={330} c={C.accent2} o={0.5} /></>}
      </World>
      <Sound name="pk_belt" at={8} secs={2} volume={0.14} /><Sound name="pk_clunk" at={elim - 14} secs={0.6} volume={0.22} /><Sound name="pk_latch" at={elim + 39} secs={1.3} volume={0.22} /><Sound name="pk_blip" at={bar - 22} secs={0.4} volume={0.16} /><Sound name="pk_low" at={bar - 6} secs={1} volume={0.2} />
      <Sound name="pk_gate" at={spot - 1} secs={0.9} volume={0.24} /><Sound name="pk_blip" at={s4 + 20} secs={0.4} volume={0.14} /><Sound name="pk_blip" at={s4 + 36} secs={0.4} volume={0.14} /><Sound name="pk_blip" at={s4 + 52} secs={0.4} volume={0.14} /><Sound name="pk_coins" at={s5 + 16} secs={0.9} volume={0.16} /><Sound name="pk_clunk" at={rel + 10} secs={0.6} volume={0.16} /><Sound name="pk_clunk" at={rel + 44} secs={0.6} volume={0.14} />
    </>
  );
};
// ================= page 4: four rules for one device =================
export const P04: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const [r1, r2, r3, r4] = at, pass = c("positive pass"), nots = c("not just the"), safe = c("fail safe"), pow = c("power or a"), sens = c("sensor is lost"), stops = c("it stops"), rare = c("rare, logged"), log = c("logged and"), lim = c("time limited"), test = c("tested it with"), wrong = c("wrong conditions"), cable = c("the sensor cable"), trial = c("during a trial"), lock = c("stayed locked"), kinds = c("So what kinds");
  const W = 380, dark = Math.max(kf(f, [pow - 2, 0], [pow, 0.7], [pow + 5, 0.15], [pow + 8, 0.72], [stops + 26, 0.68], [stops + 36, 0]), 0), off = dark > 0.4;
  const pulled = ease(f, cable + 6, cable + 20), out1 = kf(f, [pass + 26, 0], [pass + 54, 800]), in2 = kf(f, [pass + 30, -800], [pass + 60, 0]), ux = f < pass + 44 ? out1 : in2;
  const okSig = f >= pass && f < pass + 34, silent = f > Math.max(nots - 10, pass + 62) && f < r2 - 6;
  const byp = kf(f, [r3 + 14, 0], [r3 + 34, 1], [lim + 44, 1], [lim + 54, 0]), left = 1 - lin(f, r3 + 34, lim + 44);
  const tries = [test - 34, test - 2, test + 30], ti = tries.filter((t) => f >= t).length - 1, tq = ti < 0 ? 0 : lin(f, tries[ti], tries[ti] + 28), testing = f > tries[0] - 6 && f < tries[2] + 34;
  const open = Math.max(kf(f, [pass + 10, 0], [pass + 20, 1], [pass + 54, 1], [pass + 66, 0]), byp * 0.9), hold = open < 0.2;
  const tone = off ? C.danger : okSig ? C.good : byp > 0.5 ? K.ember : silent ? K.steel : f > cable + 16 && f < kinds ? C.danger : testing ? C.danger : C.accent;
  const v = camera(f, [0, 60, 600, 1.05], [r1, 60, 610, 1.4], [pass - 8, 90, 610, 1.62], [nots, 90, 610, 1.62], [r2 - 8, 40, 620, 1.5], [pow, 40, 640, 1.6], [stops, 20, 676, 1.95], [r3 - 8, 60, 640, 1.5], [r3 + 28, 180, 610, 1.5], [lim + 40, 190, 606, 1.56], [r4 + 6, 60, 630, 1.45], [test + 40, 30, 640, 1.6], [ex - 10, 40, 630, 1.45], [ex + 24, 170, 620, 1.42], [lock, 150, 640, 1.5], [kinds - 8, 150, 640, 1.54], [kinds + 26, 60, 560, 1.16]);
  const D = go(f, 1.42, -1, [ex - 22, 960], [ex + 22, 530]), plugX = -210, box = (i: number) => ["plug", "screw", "box"][i];
  return (
    <>
      <World v={v} belt={out1} dark={0} glow={1 - dark} back={<>
        {[-900, 900].map((x, i) => inView(v, x) && <Bay key={x} x={x} seed={i} sign={["box", "label"][i]} />)}
        <Bay x={0} seed={2} shelf={false} sign="lock" tone={tone} w={290} />
        <Act part="body" who="meera" x={30} mood={moods(f, [0, "calm"], [pass + 4, "happy"], [nots, "worry"], [r2, "calm"], [pow, "surprise"], [stops, "happy"], [r3, "calm"], [test - 34, "focus"], [ex, "calm"], [lock + 4, "happy"])} turn={off ? Math.sin(f / 6) * 0.4 : f > r3 && f < r4 ? 0.5 : f > ex && f < lock ? 0.5 : -0.1} gaze={silent ? [-0.8, -0.8] : off ? [0, -0.8] : f > r3 && f < r4 ? [0.8, 0.2] : f > ex && f < lock ? [0.8, 0.3] : [-0.2, 0.9]} nod={3} tilt={silent ? 5 : 0} />
        {f > r3 - 20 && f < r4 + 30 && <Folk who="arif" {...go(f, 1.42, -1, [r3 - 20, 960], [r3 + 14, 560], [r4 - 14, 560], [r4 + 24, 1000])} y={900} turn={-0.4} gaze={[-0.8, 0.2]} mood={moods(f, [0, "calm"], [lim, "surprise"], [lim + 50, "calm"])} L={f > r3 + 10 && f < r4 - 14 ? [400, 600, "grip", 190] : undefined} />}
        {f > ex - 22 && <Folk who="divya" {...D} y={900} turn={D.step > 0.2 ? undefined : -0.45} gaze={f > kinds ? [0, 0] : [-0.8, 0.4]} mood={moods(f, [0, "calm"], [cable, "focus"], [lock, "happy"])} L={f > ex + 24 && f < trial + 60 ? [lerp(400, 436, pulled), lerp(600, 640, pulled), "grip", 180] : undefined} />}
      </>} over={off ? undefined : undefined}>
        {/* fixture, unit, clamps */}
        <rect x={-270} y={BY - 2} width={540} height={26} rx={8} fill={K.hullDark} stroke={K.steel} strokeWidth={3} /><rect x={-170} y={BY + 6} width={340} height={9} rx={4} fill={tone} />
        {f > pass + 26 && f < pass + 62 && <Recorder x={ux === out1 ? in2 : out1} y={BY} w={W} led={C.accent} screws={[1, 1, 1, 1, 1, 1]} />}<Recorder x={ux} y={BY} w={W} led={off ? K.dark : C.accent} screws={[1, 1, 1, 1, 1, f > r4 ? 0 : 1]} />
        <Act part="arms" who="meera" x={30} L={silent ? [-130, 560, "open", 250] : stops <= f && f < r3 ? [-120, 560, "open", 250] : [-116, 716, "flat", 160]} R={silent ? [190, 560, "open", -70] : [176, 716, "flat", 12]} />
        {[-1, 1].map((s) => <Clamp key={s} x={s * (W / 2)} y={BY} side={s as 1 | -1} open={open} tone={tone} />)}
        {hold && (off || (f > lock - 4 && f < kinds)) && <Glow x={0} y={BY - 90} r={330} c={C.danger} o={0.34 + 0.1 * Math.sin(f / 5)} />}
        {/* sensor on its arm, and the cable */}
        <path d="M -262 812 V 470 H -120" fill="none" stroke={K.steel} strokeWidth={13} /><rect x={-138} y={452} width={66} height={42} rx={8} fill={K.hullDark} stroke={C.bgGradientBottom} strokeWidth={3} /><circle cx={-105} cy={496} r={11} fill={off || pulled > 0.5 ? K.steel : tone} />{!off && pulled < 0.4 && !silent && <Beam from={[-105, 500]} to={[-105, 650]} w={66} c={tone} o={0.8} />}
        <path d={`M ${lerp(-72, 250, pulled)} ${lerp(470, 596, pulled)} C ${lerp(60, 300, pulled)} ${lerp(400, 660, pulled)} ${lerp(250, 400, pulled)} ${lerp(430, 700, pulled)} ${lerp(300, 436, pulled)} ${lerp(500, 640, pulled)}`} fill="none" stroke={pulled > 0.1 ? C.danger : K.steel} strokeWidth={9} strokeLinecap="round" />{pulled > 0.1 && pulled < 1 && <Zap x={-60} y={470} r={50} p={1 - pulled} />}{pulled > 0.5 && <rect x={232} y={582} width={30} height={24} rx={4} fill={C.accent2} stroke={C.bgGradientBottom} strokeWidth={2} />}
        {f > sens && f < stops && <Zap x={-80} y={474} r={54} p={0.8} />}
        {/* the screen: only a tick means pass */}
        <Mon x={360} y={500} w={190} h={150} tone={off ? K.steel : tone} off={off} stand={250}>{f > r3 && f < r4 - 4 ? <><circle r={52} fill="none" stroke={C.panelBorder} strokeWidth={11} /><circle r={52} fill="none" stroke={K.ember} strokeWidth={11} pathLength={100} strokeDasharray="100" strokeDashoffset={100 - 100 * left * lin(f, r3 + 26, r3 + 34)} transform="rotate(-90)" /><Ic name="key" x={0} y={0} s={56} c={byp > 0.4 ? K.ember : C.textDim} /></> : okSig ? <Mark ok x={0} y={0} s={96} p={lin(f, pass, pass + 8)} /> : silent ? <Txt x={0} y={4} s={86} w={700} head c={C.textDim}>–</Txt> : (testing && tq > 0.45) || (pulled > 0.5 && f < kinds) ? <Mark ok={false} x={0} y={0} s={86} /> : <Ic name="search" x={0} y={0} s={74} c={C.accent} />}</Mon>
        <Stack x={-330} y={BY} on={off ? undefined : okSig ? "good" : byp > 0.5 ? "warn" : (testing && tq > 0.45) || (pulled > 0.5 && f < kinds) ? "danger" : undefined} k={1.15} />
        {/* key switch and the log */}
        {f > r3 - 10 && f < r4 + 10 && <g opacity={ramp(f, r3 - 6, 10) * (1 - lin(f, r4 - 6, r4 + 6))}><rect x={330} y={590} width={62} height={62} rx={10} fill={K.hullDark} stroke={K.steel} strokeWidth={4} /><g transform={`translate(361 621) rotate(${90 * byp})`}><circle r={17} fill={K.ember} /><rect x={-4} y={-15} width={8} height={30} rx={3} fill={C.bg} /></g><Paper x={204} y={356} w={112} h={146} rot={4} lines={5} p={lin(f, log - 4, log + 34)} o={pop(f, log - 8)}><Ic name="clock" x={0} y={-50} s={38} c={C.accent2} /></Paper></g>}
        {/* wrong on purpose, three times */}
        {testing && ti >= 0 && [0, 1, 2].map((i) => { if (i > ti) return null; const q = lin(f, tries[i], tries[i] + 14), b = Math.max(0, f - tries[i] - 14), x = lerp(-620, -230, q) - b * 13, y = lerp(520, 640, q) - b * 9 + 0.62 * b * b; return b > 34 ? null : <g key={i} transform={`translate(${x} ${y}) rotate(${-b * 7})`}><rect x={-48} y={-48} width={96} height={96} rx={16} fill={C.bg} stroke={C.danger} strokeWidth={6} /><Ic name={box(i)} x={0} y={0} s={62} c={C.danger} /></g>; })}
        {testing && tries.map((t, i) => <Badge key={i} x={-90 + i * 90} y={392} name="check" c={C.good} p={pop(f, t + 18)} r={32} />)}
        <Badge x={176} y={412} name="lock" c={off ? C.danger : C.good} p={Math.max(off ? pop(f, stops - 2) : 0, f > lock - 6 ? pop(f, lock) * (1 - lin(f, kinds - 6, kinds + 4)) : 0) * (1 - lin(f, stops + 26, stops + 34) * (f < r3 ? 1 : 0))} r={52} />
        {["shape", "count", "sequence"].map((n, i) => <Badge key={n} x={-190 + i * 190} y={210} name={n} c={C.accent2} p={pop(f, kinds + 14 + i * 9)} r={62} />)}
        {dark > 0 && <rect x={-3000} y={-1500} width={6000} height={4000} fill={C.bgGradientBottom} opacity={dark * 0.55} />}
      </World>
      <Sound name="pk_blip" at={pass} secs={0.5} volume={0.2} /><Sound name="pk_latch" at={pass + 10} secs={1.2} volume={0.2} /><Sound name="pk_belt" at={pass + 28} secs={1.4} volume={0.16} /><Sound name="pk_low" at={pow - 1} secs={1.8} volume={0.3} /><Sound name="pk_clunk" at={stops - 2} secs={0.7} volume={0.28} />
      <Sound name="pk_clunk" at={r3 + 30} secs={0.6} volume={0.2} /><Sound name="pk_paper" at={log - 6} secs={0.6} volume={0.18} />{[0, 1, 2, 3].map((i) => <Sound key={i} name="tick" at={lim - 20 + i * 18} secs={0.4} volume={0.16} />)}<Sound name="pk_clunk" at={lim + 50} secs={0.6} volume={0.22} />
      {tries.map((t, i) => <Sound key={i} name="pk_clunk" at={t + 12} secs={0.6} volume={0.18} />)}<Sound name="pk_zap" at={cable + 8} secs={0.7} volume={0.16} /><Sound name="pk_clunk" at={lock - 2} secs={0.7} volume={0.24} />
    </>
  );
};
// ================= page 5: shape, count, sequence =================
export const P05: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const [m1, m2, m3] = at, three = c("three classic"), right = c("right from"), nest = c("asymmetric nest"), cnt = c("the count"), all6 = c("all six"), seq = c("the sequence"), scan = c("Scan, program"), prog = c("program, test"), tst = c("test, then"), lab = c("label, in"), order = c("that order"), each = c("Each can"), shapeQ = c("orientation problem"), use1 = c("Use contact"), miss = c("A missing part"), use2 = c("Use fixed");
  const S = [0, 900, 1800], v = camera(f, [0, 900, 560, 0.56], [m1 - 18, 880, 560, 0.58], [m1 + 18, 20, 630, 1.55], [right, 0, 660, 1.75], [m2 - 14, 0, 650, 1.65], [m2 + 20, 920, 630, 1.5], [m3 - 14, 930, 640, 1.65], [m3 + 20, 1810, 620, 1.45], [each - 12, 1820, 620, 1.6], [each + 34, 520, 430, 0.47], [shapeQ - 4, 500, 430, 0.46], [use1 + 90, 500, 430, 0.47]);
  const pf = kf(f, [right + 6, -1], [right + 26, -1], [nest + 6, 1]), ph = kf(f, [m1 + 10, 200], [right - 6, 20], [right, 28], [right + 6, 20], [nest - 6, 130], [nest + 8, 130], [nest + 26, 0]), okA = lin(f, nest + 26, nest + 32);
  const T = [0, 1, 2, 3, 4, 5].map((i) => i < 5 ? m2 + 14 + i * 15 : all6 + 4), n = T.filter((t) => f >= t + 7).length, d = drive(f, T.map((t, i): [number, P2] => [t, screwAt(S[1], BY, 360, i)]), [S[1] + 210, 640]), ok6 = n === 6;
  const steps = ["barcode", "chip", "search", "label"], on = [scan, prog, tst, lab], early = m3 + 40, bad = f > early && f < early + 26, okC = f > lab + 8;
  const fly = (t0: number, t1: number, from: P2, to: P2) => { const q = ease(f, t1, t1 + 20); return { x: lerp(from[0], to[0], q), y: lerp(from[1], to[1], q) - Math.sin(q * Math.PI) * 180, p: pop(f, t0) * (1 - 0.35 * q) }; };
  const c1 = fly(shapeQ - 10, use1 - 2, [900, 60], [S[0], 170]), c2 = fly(miss, use2 - 2, [900, 60], [S[1], 170]), hit1 = f > use1 + 16, hit2 = f > use2 + 16;
  const finger: P2 = f < early - 14 ? [S[2] + 150, 700] : f < early + 26 ? [lerp(S[2] + 150, S[2] + 157, ease(f, early - 14, early)), lerp(700, 476, ease(f, early - 14, early))] : (() => { let p: P2 = [S[2] + 150, 640]; on.forEach((t, i) => { const q = ease(f, t - 12, t); if (f > t - 12) p = [lerp(p[0], S[2] - 135 + i * 97, q), lerp(p[1], 476, q)]; }); return f > lab + 20 ? [lerp(p[0], S[2] + 150, ease(f, lab + 20, lab + 34)), lerp(p[1], 708, ease(f, lab + 20, lab + 34))] : p; })();
  return (
    <>
      <World v={v} belt={0} back={<>
        {S.map((x, i) => inView(v, x) && <Bay key={x} x={x} seed={i} shelf={i < 2} sign={["shape", "count", "sequence"][i]} tone={(i === 0 && hit1) || (i === 1 && hit2) || [okA > 0.4, ok6, okC][i] ? C.good : C.accent} w={i === 2 ? 300 : 246} />)}
        {inView(v, 0) && <Act part="body" who="noor" x={24} mood={moods(f, [0, "calm"], [right - 6, "surprise"], [right + 14, "focus"], [nest + 28, "happy"])} turn={-0.1} gaze={f > each ? [0.6, -0.5] : [-0.1, 0.9]} nod={3} tilt={f > right - 6 && f < nest - 10 ? 5 : 0} />}
        {inView(v, 900) && <Act part="body" who="arif" x={926} mood={moods(f, [0, "focus"], [all6 + 12, "happy"])} gaze={f > each ? [0, -0.8] : [cl((d.t[0] - 926) / 200, -1, 1), 0.9]} turn={0.05} nod={4} />}
        {inView(v, 1800) && <Mon x={S[2]} y={476} w={420} h={124} tone={bad ? C.danger : okC ? C.good : C.accent}>{steps.map((s, i) => { const l = f >= on[i], x = -135 + i * 97 + (bad && i === 3 ? Math.sin(f * 2.4) * 5 : 0); return <g key={s}><rect x={x - 41} y={-43} width={82} height={86} rx={14} fill={l ? C.good : bad && i === 3 ? C.danger : C.panelBorder} opacity={l || (bad && i === 3) ? 0.95 : 0.7} /><Ic name={s} x={x} y={0} s={56} c={l || (bad && i === 3) ? C.bg : C.textDim} />{i < 3 && <path d={`M ${x + 43} 0 h 11`} stroke={l ? C.good : C.textDim} strokeWidth={5} />}</g>; })}</Mon>}
        {inView(v, 1800) && <Act part="body" who="meera" x={S[2] + 10} y={690} k={1.55} mood={moods(f, [0, "calm"], [early, "surprise"], [early + 24, "focus"], [lab + 6, "happy"])} turn={0.05} gaze={[cl((finger[0] - S[2]) / 160, -1, 1), finger[1] < 600 ? -0.9 : 0.6]} />}
      </>}>
        {inView(v, 0) && <><rect x={-190} y={BY - 34} width={380} height={30} rx={6} fill={K.dark} /><PinPlate x={0} y={BY - 62} k={1} flip={f < right ? -1 : pf} h={ph} tilt={f > right - 8 && f < right + 16 ? -3 : 0} tone={okA > 0.3 ? C.good : f > right - 8 && f < right + 16 ? C.danger : undefined} /><Act part="arms" who="noor" x={24} L={okA > 0.6 ? [-120, 600, "open", 250] : [-168, BY - 106 - ph, "grip", 40]} R={okA > 0.6 ? [166, 600, "open", -70] : [168, BY - 106 - ph, "grip", 140]} /><Mark ok={false} x={-250} y={620} s={62} p={f > right - 6 && f < nest - 8 ? lin(f, right - 6, right + 2) : 0} /><Mark ok x={-250} y={620} s={74} p={okA} /><Burst x={0} y={700} at={nest + 26} r={150} /></>}
        {inView(v, 900) && <><Recorder x={900} y={BY} w={360} screws={T.map((t) => lin(f, t, t + 7))} ringScrews={T.map((t) => ramp(f, t + 7, 6) * 0.9)} miss={[5, n === 5 ? 1 : 0]} /><Driver x={d.t[0]} y={d.t[1]} s={0.56} run={d.run} lead={[1080, 60]} /><Act part="arms" who="arif" x={926} L={[756, 716, "flat", 160]} R={[d.t[0] + 4, d.t[1] - 86, "grip", 190]} />
          <Mon x={1210} y={520} w={170} h={150} tone={ok6 ? C.good : C.accent} stand={220}><Txt x={0} y={-14} s={82} w={700} head c={ok6 ? C.good : C.text}>{n}</Txt>{[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={-55 + i * 22} cy={48} r={7.5} fill={i < n ? C.good : C.panelBorder} />)}</Mon><Burst x={900} y={690} at={all6 + 12} r={190} /></>}
        {inView(v, 1800) && <><Recorder x={S[2]} y={BY} w={300} screws={[1, 1, 1, 1, 1, 1]} led={okC ? C.good : C.accent} good={okC ? 1 : 0} />{f > lab + 4 && <g transform={`translate(${S[2] + 66} ${BY - 26}) scale(${pop(f, lab + 4)})`}><Bars x={0} y={0} w={54} h={24} /></g>}{f >= scan && f < prog && <Beam from={[S[2] - 135, 540]} to={[S[2] - 70, 720]} w={50} c={C.good} />}<Act part="arms" who="meera" x={S[2] + 10} y={690} k={1.55} L={[S[2] - 110, 764, "flat", 160]} R={[finger[0], finger[1] + 26, finger[1] < 640 ? "point" : "flat", finger[1] < 640 ? -95 : 12]} /><Burst x={S[2]} y={476} at={lab + 8} r={200} /></>}
        {/* which one do I need? */}
        {f < m1 && ["shape", "count", "sequence"].map((s, i) => <Badge key={s} x={S[i]} y={150} name={s} c={C.accent} p={pop(f, three + i * 9) * (1 - lin(f, m1 - 12, m1))} r={100} />)}
        {f > each - 4 && S.map((x, i) => <g key={x} opacity={ramp(f, each + 14 + i * 5, 10) * (1 - lin(f, shapeQ - 20, shapeQ - 8))}><Badge x={x - 90} y={150} name="shield" c={C.good} p={1} r={74} /><Badge x={x + 90} y={150} name="search" c={C.accent2} p={1} r={74} /></g>)}
        {f > shapeQ - 12 && <Badge x={c1.x} y={c1.y} name="plug" c={hit1 ? C.good : C.danger} p={c1.p} r={120} />}{f > miss - 2 && <Badge x={c2.x} y={c2.y} name="screw" c={hit2 ? C.good : C.danger} p={c2.p} r={120} />}
        <Burst x={S[0]} y={170} at={use1 + 16} r={190} /><Burst x={S[1]} y={170} at={use2 + 16} r={190} />
      </World>
      <Sound name="pk_clunk" at={right - 7} secs={0.7} volume={0.22} /><Sound name="pk_latch" at={nest + 24} secs={1.3} volume={0.24} />{T.map((t, i) => <Sound key={i} name="pk_whirr" at={t - 1} secs={0.5} volume={0.16} />)}{T.map((t, i) => <Sound key={`b${i}`} name="pk_blip" at={t + 8} secs={0.4} volume={0.11} />)}
      <Sound name="pk_low" at={early} secs={1} volume={0.22} />{on.map((t, i) => <Sound key={`s${i}`} name="pk_blip" at={t} secs={0.4} volume={0.17} />)}<Sound name="pk_latch" at={lab + 8} secs={1.3} volume={0.18} /><Sound name="pk_latch" at={use1 + 14} secs={1.2} volume={0.18} /><Sound name="pk_latch" at={use2 + 14} secs={1.2} volume={0.18} />
    </>
  );
};
