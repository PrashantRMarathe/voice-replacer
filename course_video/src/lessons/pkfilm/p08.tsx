import React from "react";
import { useCurrentFrame } from "remotion";
import { ScP, Svg } from "../cc/film";
import { Belt, Bench, cam, Coins, Driver, Hall, Pill, Recorder, Screw, screwAt, Spot, uid, Vignette } from "./art";
import { Clamp, tipPath } from "./scenes";
import { Badge, C, cl, ease, F, Glow, K, kf, lerp, lin, mix, moods, P2, pop, ramp, Sound, Txt } from "./kit";
import { CAST, PArm, Person } from "./people";

// Page 8: the fixture that counts every screw (the approved scene, with the livelier people)
export const P08: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const big = c("Her missing screws"), b0 = at[0], order = c("to the work"), b1 = at[1], every = c("every screw has"), good = c("good result"), tray = c("A magnetic tray"), prove = c("prove that"),
    one = c("to one"), pct = c("ninety-four percent"), b2 = at[2], gas = c("gasket sensor"), closing = c("before closing"), boards = c("What about the");
  const X = 1200, Y = 850, W = 480;
  const t = [0, 1, 2, 3, 4].map((i) => b0 + 26 + i * 25), last = every + 4;
  const scrF = [...t, last].map((q) => lin(f, q, q + 9));
  const okF = [...t, last].map((q) => ramp(f, q + 10, 8));
  const count = okF.filter((v) => v > 0.5).length;
  const free = ramp(f, good + 6, 16), tug = f > b1 + 4 && f < every - 8 ? Math.sin((f - b1) * 1.1) * 5 : 0, locked = lin(f, b1, b1 + 6) * (1 - lin(f, every - 6, every + 2));
  const oldX = kf(f, [b0 - 46, X], [b0 - 8, X + 1000]), newX = kf(f, [b0 - 36, X - 1480], [b0 + 4, X], [good + 26, X], [good + 74, X + 1000]);
  const nextX = kf(f, [good + 38, X - 1480], [good + 90, X]);
  const field = ramp(f, ex - 6, 20) * (1 - ease(f, b2 - 14, b2 + 4));
  const late = f >= b2 - 10;
  const openC = f < b0 - 40 ? 0 : f < b0 + 6 ? kf(f, [b0 - 40, 1], [b0 - 4, 1], [b0 + 6, 0]) : late ? 1 : free;
  const tone = late ? C.good : free > 0.4 ? C.good : locked > 0.3 || (f > big && f < b0 - 40) ? C.danger : C.accent;
  const stops: [number, P2][] = [...t, last].map((q, i) => [q, screwAt(X, Y, W, [0, 1, 2, 3, 4, 5][i])]);
  const drv = tipPath(f, stops, [X + 236, 590]);
  const bx = X - 74, by = 552, bk = 2.2;
  const pulse = Math.max(...[...t, last].map((q) => (f >= q + 6 && f < q + 26 ? 1 - Math.abs(f - q - 14) / 14 : 0)), ramp(f, b0, 16) * (1 - lin(f, b0 + 34, b0 + 60)) * 0.9);
  const trayP = ease(f, tray - 6, tray + 22) * (1 - ease(f, ex - 14, ex + 2)), zT = lerp(1, 1.55, trayP);
  const zE = late ? lerp(1.1, 1.4, ease(f, boards - 6, boards + 90)) : lerp(1.0, 1.05, ease(f, 0, 140));
  const lift = late ? kf(f, [b2 - 10, 170], [closing + 2, 170], [closing + 34, 0]) : 0, xr = late ? ramp(f, boards, 26) : 0;
  const scan = lin(f, gas - 4, gas + 26), me = { x: late ? X : bx, y: by, k: bk, look: CAST.meera };
  // 10,000 units as 10,000 dots, eighteen of them red
  const FX = 800, FY = 286, S = 7.6, id = uid("dt");
  const reds = Array.from({ length: 60 }, (_, i) => [Math.floor(((i * 0.7549 + 0.31) % 1) * 119) + 3, Math.floor(((i * 0.5698 + 0.17) % 1) * 66) + 3])
    .filter(([a, b]) => Math.hypot((a - 62.5) * S, (b - 39.5) * S) > 215).slice(0, 18);
  const gone = (i: number) => (i === 11 ? 0 : ramp(f, one - 46 + ((i * 7) % 18) * 3, 14));
  const left = reds.filter((_, i) => gone(i) < 0.5).length;
  return (
    <>
      <Svg>
        <g transform={late ? cam(zE, X, 720, X, 700, 1) : cam(zT * zE, lerp(X, X - 320, trayP), lerp(760, 830, trayP), lerp(X, 1200, trayP), lerp(760, 620, trayP), 1)}>
          <Hall shift={300} floor={740} />
          <g transform={`translate(${X - 1330} 0)`}>
          {/* the work order on a screen */}
          <path d="M 1772 610 V 760" stroke={K.steel} strokeWidth={16} />
          <rect x={1640} y={330} width={264} height={290} rx={16} fill={C.bgGradientBottom} stroke={K.steel} strokeWidth={7} />
          <g opacity={0.35 * (1 - ramp(f, order - 10, 10))}><Txt x={1772} y={480} s={90} w={700} head c={C.textDim}>–</Txt></g>
          <g opacity={ramp(f, order, 14)}>
            <Txt x={1772} y={372} s={25} w={700} c={C.textDim} ls={2}>WORK ORDER</Txt>
            {[0, 1, 2, 3, 4, 5].map((i) => <g key={i} transform={`translate(${1702 + (i % 3) * 70} ${436 + Math.floor(i / 3) * 70})`}><circle r={24} fill={late || okF[i] > 0.5 ? C.good : "none"} stroke={late || okF[i] > 0.5 ? C.good : locked > 0.3 ? C.danger : C.textDim} strokeWidth={4} />{(late || okF[i] > 0.5) && <path d="M -10 1 L -3 9 L 11 -8" fill="none" stroke={C.bg} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />}</g>)}
            <Txt x={1772} y={584} s={40} w={700} head c={late || count === 6 ? C.good : locked > 0.3 ? C.danger : C.text}>{late ? 6 : count} / 6</Txt>
          </g>
          <path d="M 1560 -40 C 1560 180 1772 170 1772 328" fill="none" stroke={K.hullDark} strokeWidth={9} />
          {pulse > 0 && <path d="M 1560 -40 C 1560 180 1772 170 1772 328" fill="none" stroke={C.accent} strokeWidth={6} opacity={pulse} strokeDasharray="26 22" strokeDashoffset={-f * 5} />}
          </g>
          {!late && <Driver x={drv.at[0]} y={drv.at[1]} s={0.72} lead={[1430, -40]} signal={pulse} only="cord" />}
          <Person {...me} mood={moods(f, [0, "calm"], [big, "worry"], [b0 - 30, "focus"], [b1 + 4, "surprise"], [every - 10, "focus"], [good + 6, "happy"], [tray, "worry"], [b2 - 10, "focus"], [closing + 30, "happy"])} turn={late ? 0 : f > good + 8 && f < tray ? 0.35 : locked > 0.3 ? -0.15 : 0} gaze={late ? [0, 0.8] : f > good + 8 && f < tray ? [0.9, -0.3] : [cl((drv.at[0] - bx) / 260, -1, 1), 0.95]} nod={f > good + 8 && f < tray ? 0 : 4} tilt={locked * 5} />
          <Bench y={742} />
          {/* fixture */}
          <rect x={X - 330} y={Y - 2} width={660} height={34} rx={10} fill={K.hullDark} stroke={K.steel} strokeWidth={3} /><rect x={X - 200} y={Y + 9} width={400} height={11} rx={5} fill={tone} style={{ filter: `drop-shadow(0 0 12px ${tone})` }} />
          {!late && f < b0 && <Recorder x={oldX} y={Y} w={W} screws={[1, 1, 0, 1, 1, 1]} miss={[2, ramp(f, big, 14)]} />}
          {!late && f > b0 - 36 && f < good + 80 && <Recorder x={newX + tug} y={Y} w={W} screws={scrF} ringScrews={okF.map((v, i) => v * (1 - 0.65 * lin(f, [...t, last][i] + 20, [...t, last][i] + 40)))} led={free > 0.5 ? C.good : C.accent} miss={[5, locked]} />}
          {!late && f > good + 38 && <Recorder x={nextX} y={Y} w={W} screws={[0, 0, 0, 0, 0, 0]} />}
          {late && <Recorder x={X} y={Y} w={W} lift={lift} plug={lin(f, b2 + 14, c("keyed connectors", b2 + 28) + 14)} plugC={C.good} gasket={ramp(f, gas + 20, 10)} xray={lift > 1 ? 0 : xr} led={C.good} good={xr > 0 ? 0 : ramp(f, closing + 34, 10)} />}
          {late && scan > 0 && scan < 1 && lift > 100 && <g><path d={`M ${X - 300 + scan * 600} 560 L ${X - 330 + scan * 600} 740 L ${X - 270 + scan * 600} 740 Z`} fill={C.good} opacity={0.4} /><rect x={X - 330 + scan * 600} y={538} width={60} height={24} rx={8} fill={K.steel} /></g>}
          {[-1, 1].map((s) => <Clamp key={s} x={X + s * (W / 2) + tug * 0.3} y={Y} side={s as 1 | -1} open={openC} tone={tone} />)}
          {/* a magnetic tray of loose screws */}
          <g opacity={late ? 0 : 1} transform={`translate(${X - 1330} 0)`}>
            <path d="M 916 862 L 936 800 H 1052 L 1078 862 Z" fill={K.steel} stroke={F.edge} strokeWidth={3} /><path d="M 930 852 L 946 810 H 1042 L 1062 852 Z" fill={K.dark} />
            {[[962, 824], [992, 818], [1026, 826], [950, 842], [984, 840], [1012, 844], [1042, 840]].map(([a, b], i) => <Screw key={i} x={a} y={b} r={9} p={1} />)}
          </g>
          {!late && (
            <>
              <PArm {...me} side={-1} to={[X - 196 + tug, 724]} pose="flat" ha={160} />
              <Driver x={drv.at[0]} y={drv.at[1]} s={0.72} run={drv.run} only="tool" />
              <PArm {...me} side={1} to={[drv.at[0] + 4, drv.at[1] - 112]} pose="grip" ha={190} />
            </>
          )}
          {late && <><PArm {...me} side={-1} to={[X - 222, 850 - W * 0.4 - lift]} pose="grip" ha={30} /><PArm {...me} side={1} to={[X + 222, 850 - W * 0.4 - lift]} pose="grip" ha={150} /></>}
          {late && xr > 0 && <Glow x={X} y={670} r={380} c={C.accent} o={0.4 * xr} />}
          {trayP > 0 && <><Spot x={X - 332} y={832} r={360} p={trayP} k={0.9} /><Txt x={X - 396} y={742} s={92} w={700} head c={C.danger} o={ramp(f, prove - 10, 12) * trayP}>?</Txt></>}
        </g>
        <Vignette k={0.6} />
        <Badge x={X + 262} y={402} name="lock" c={C.danger} p={locked} r={54} /><Badge x={X + 262} y={402} name="check" c={C.good} p={free * (1 - ramp(f, tray - 14, 10))} r={54} />
        <Badge x={X - 330} y={470} name="key" c={C.good} p={pop(f, c("keyed connectors")) * (1 - lin(f, boards - 4, boards + 8))} r={48} /><Badge x={X + 330} y={470} name="shield" c={C.good} p={pop(f, gas + 16) * (1 - lin(f, boards - 4, boards + 8))} r={48} /><Badge x={X - 240} y={440} name="chip" c={C.accent2} p={pop(f, boards + 10)} r={62} />
        {/* before and after */}
        {field > 0 && (
          <g opacity={field}>
            <rect width={1920} height={1080} fill={C.bgGradientBottom} />
            <defs><pattern id={id} x={FX} y={FY} width={S} height={S} patternUnits="userSpaceOnUse"><circle cx={S / 2} cy={S / 2} r={2} fill={mix(C.accent, C.bg, 0.25)} /></pattern>
              <pattern id={`${id}b`} x={FX} y={FY} width={S} height={S} patternUnits="userSpaceOnUse"><circle cx={S / 2} cy={S / 2} r={2.4} fill={C.accentSoft} /></pattern>
              <linearGradient id={`${id}g`}><stop offset="0%" stopColor={C.text} stopOpacity={0} /><stop offset="85%" stopColor={C.text} stopOpacity={0.8} /><stop offset="100%" stopColor={C.text} stopOpacity={0} /></linearGradient>
              <mask id={`${id}m`}><rect x={FX - 300 + (((f - big) * 11) % 1500)} y={FY} width={300} height={S * 80} fill={`url(#${id}g)`} /></mask></defs>
            <rect x={FX} y={FY} width={S * 125} height={S * 80} fill={`url(#${id})`} /><rect x={FX} y={FY} width={S * 125} height={S * 80} fill={`url(#${id}b)`} mask={`url(#${id}m)`} />
            {reds.map(([a, b], i) => { const x = FX + (a + 0.5) * S, y = FY + (b + 0.5) * S, g = gone(i); return <g key={i}><circle cx={x} cy={y} r={8 + 30 * g} fill="none" stroke={C.good} strokeWidth={3} opacity={g > 0 ? 1 - g : 0} /><g opacity={1 - g}><circle cx={x} cy={y} r={19 + 4 * Math.sin(f / 6 + i)} fill={C.danger} opacity={0.24} /><circle cx={x} cy={y} r={7} fill={C.danger} /></g></g>; })}
            <Glow x={FX + 475} y={FY + 300} r={330} c={C.bgGradientBottom} o={1} /><circle cx={FX + 475} cy={FY + 300} r={176} fill={C.bgGradientBottom} opacity={0.86} />
            <Txt x={FX + 475} y={FY + 282} s={230} w={700} head c={left <= 1 ? C.good : C.danger}>{left}</Txt><Txt x={FX + 475} y={FY + 412} s={34} w={600}>in 10,000</Txt>
            <Pill x={FX + 475} y={852} w={470} s={36} c={C.good} o={ramp(f, pct - 6, 12)}>About 94% fewer</Pill>
          </g>
        )}
      </Svg>
      <Sound name="pk_low" at={big} secs={1.8} volume={0.18} />
      {[...t, last].map((q, i) => <Sound key={i} name="pk_whirr" at={q - 1} secs={0.5} volume={0.15} />)}
      {[...t, last].map((q, i) => <Sound key={i} name="pk_blip" at={q + 11} secs={0.4} volume={0.12} />)}
      <Sound name="pk_clunk" at={b1 + 4} secs={0.7} volume={0.26} /><Sound name="pk_clunk" at={b1 + 26} secs={0.7} volume={0.18} /><Sound name="pk_latch" at={good + 6} secs={1.4} volume={0.26} />
      <Sound name="pk_shimmer" at={one - 46} secs={2.4} volume={0.15} /><Sound name="pk_latch" at={c("keyed connectors") + 12} secs={1.4} volume={0.16} /><Sound name="pk_clunk" at={closing + 33} secs={0.7} volume={0.16} />
    </>
  );
};
