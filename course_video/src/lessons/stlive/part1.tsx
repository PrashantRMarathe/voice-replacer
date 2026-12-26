import React from "react";
import type { ScP } from "../cc/film";
import { useCue } from "../cc/film";
import { useF as useCurrentFrame } from "../filmkit/smooth";
import { Coins } from "../filmkit/art";
import { Ask, Badge, Burst, C, camera, cl, ease, Folk, Glow, go, inView, K, kf, lerp, lin, Mark, mix, moods, pop, ramp, Sound, Txt, V3, World } from "../filmkit/kit";
import { Chair, Screw } from "../st/part1";

// The Loose Screw as a living film. How to read a scene:
//   1. the cues: c("words") = the frame where the voice says these words. Nothing is timed by hand.
//   2. the camera: one journey through one place, [frame, x, y, zoom] points. No cuts.
//   3. who is where: go(...) walks people from [frame, x] to [frame, x]; `sit` sits them down.
//   4. what they feel and look at: moods(...), turn (head), gaze (eyes), L / R = their hands.
// World units: the floor is y = 930, a person is about 470 high. The camera's x lands at 1130 on the screen,
// right of the text boxes: keep faces there, right of x = 830 on the screen.
const FL = 930, CH = 0.75, wob = (f: number, on: boolean, a = 2.4) => (on ? a * Math.sin(f / 3.2) : 0);
const TOP = (x: number): [number, number] => [x - 74, FL - 246];   // where a hand holds the back of the chair

// ---------- the café ----------
const Lamp: React.FC<{ x: number }> = ({ x }) => <g><path d={`M ${x} -400 V 318`} stroke={K.steel} strokeWidth={4} /><path d={`M ${x - 60} 362 Q ${x - 48} 316 ${x} 314 Q ${x + 48} 316 ${x + 60} 362 Z`} fill={mix(C.accent, C.bg, 0.45)} stroke={C.bgGradientBottom} strokeWidth={3} /><ellipse cx={x} cy={363} rx={52} ry={9} fill={C.text} /><Glow x={x} y={366} r={150} c={K.ember} o={0.55} /><path d={`M ${x - 56} 366 L ${x - 190} ${FL} H ${x + 190} L ${x + 56} 366 Z`} fill={K.ember} opacity={0.055} /></g>;
const Tab: React.FC<{ x: number; shake?: number }> = ({ x, shake = 0 }) => <g><ellipse cx={x} cy={FL + 3} rx={74} ry={9} fill={C.bgGradientBottom} opacity={0.6} /><path d={`M ${x - 46} ${FL} Q ${x} ${FL - 16} ${x + 46} ${FL} Z M ${x - 7} ${FL - 178} h 14 V ${FL - 8} h -14 Z`} fill={K.hullDark} /><rect x={x - 96} y={FL - 192} width={192} height={16} rx={8} fill={K.hull} /><g transform={`translate(${x + 20} ${FL - 192}) rotate(${shake})`}><path d="M -20 -34 H 20 L 15 -3 H -15 Z M 18 -28 q 18 2 10 14 q -4 6 -14 5" fill={C.text} stroke={K.hullDark} strokeWidth={2.5} /><path d="M -18 -30 H 18" stroke={mix(K.ember, C.bg, 0.6)} strokeWidth={5} /></g></g>;
const Bar: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <rect x={x - 170} y={392} width={340} height={150} rx={10} fill={C.bg} stroke={K.hullDark} strokeWidth={8} />{[0, 1, 2].map((i) => <g key={i}><rect x={x - 140} y={424 + i * 36} width={150 - i * 22} height={9} rx={4} fill={C.accentSoft} opacity={0.75} /><rect x={x + 90} y={424 + i * 36} width={44} height={9} rx={4} fill={K.ember} opacity={0.8} /></g>)}
    <rect x={x - 250} y={690} width={500} height={FL - 690} fill={mix(C.panel, C.accent, 0.12)} stroke={C.bgGradientBottom} strokeWidth={3} />{[-190, -65, 60].map((q) => <rect key={q} x={x + q} y={730} width={112} height={FL - 770} rx={6} fill="none" stroke={mix(C.accent, C.bg, 0.5)} strokeWidth={4} />)}<rect x={x - 268} y={672} width={536} height={22} rx={8} fill={K.hull} />
    <g transform={`translate(${x - 120} 672)`}><rect x={-84} y={-128} width={168} height={128} rx={12} fill={K.steel} stroke={C.bgGradientBottom} strokeWidth={3} /><rect x={-66} y={-82} width={132} height={56} rx={6} fill={C.bg} /><path d="M -30 -82 v 16 h 14 v -16 M 18 -82 v 16 h 14 v -16" fill={K.hullDark} /><circle cx={56} cy={-106} r={7} fill={C.good} /></g>
    {[60, 104, 148].map((q) => <path key={q} d={`M ${x + q} 640 h 34 l -5 32 h -24 Z`} fill={C.text} opacity={0.85} />)}
  </g>
);
const Cafe: React.FC<{ v: V3 }> = ({ v }) => <>{[-900, -200, 500, 1200, 1900, 2600, 3300].map((x) => inView(v, x, 200) && <Lamp key={x} x={x} />)}{[-640, 2640].map((x) => inView(v, x, 300) && <Bar key={x} x={x} />)}</>;
const Say: React.FC<{ x: number; y: number; p: number; t?: string; c?: string }> = ({ x, y, p, t = "…", c = C.textDim }) => p <= 0 ? null : <g transform={`translate(${x} ${y}) scale(${p})`}><path d="M -10 34 L -22 62 L 14 36 Z" fill={c} /><rect x={-52} y={-38} width={104} height={76} rx={26} fill={C.bg} stroke={c} strokeWidth={5} /><Txt x={0} y={-2} s={46} w={700} head c={C.text}>{t}</Txt></g>;
const Day: React.FC<{ n: number; x: number; y: number; k?: number; o?: number; hot?: boolean }> = ({ n, x, y, k = 1, o = 1, hot }) => o <= 0 ? null : <g transform={`translate(${x} ${y}) scale(${k})`} opacity={o}><rect x={-75} y={-80} width={150} height={164} rx={18} fill={C.bg} stroke={hot ? C.danger : C.accent} strokeWidth={6} /><path d="M -75 -34 V -62 Q -75 -80 -57 -80 H 57 Q 75 -80 75 -62 V -34 Z" fill={hot ? C.danger : C.accent} /><Txt x={0} y={-55} s={28} w={700} c={C.bg} ls={3}>DAY</Txt><Txt x={0} y={26} s={92} w={700} head>{n}</Txt></g>;

export const Opening: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame(), c = useCue("intro"), chair = c("it holds a chair"), cafe = c("In Mina's"), nine = c("loose for nine"), three = c("Three people"), nobody = c("Nobody said"), ttl = c("In this short"), stop = c("to stop one");
  const v = camera(f, [0, 65, 790, 6.4], [chair - 22, 62, 794, 6], [chair + 24, 70, 790, 2.5], [cafe - 4, 74, 780, 2.3], [cafe + 34, 230, 640, 1.06], [nobody, 230, 640, 1.1], [ttl - 16, 230, 650, 1.1], [ttl + 26, 100, 830, 1.5], [dur, 90, 830, 1.62]);
  const day = Math.round(kf(f, [nine, 1], [nine + 34, 9])), T = ramp(f, ttl + 6, 22), see = f > three && f < nobody + 6, off = ease(f, nobody + 4, nobody + 22);
  const P = [["ravi", -330, 1], ["noor", 330, -1], ["arif", 560, -1]] as const;
  return (
    <>
      <World v={v} back={<Cafe v={v} />} over={<>
        <Day n={day} x={1790} y={250} k={1.1} hot={day === 9} o={ramp(f, nine - 10, 12) * (1 - ease(f, ttl - 16, ttl))} />
        <rect width={1920} height={1080} fill={C.bg} opacity={0.68 * T} />
        <g opacity={T}><Txt x={960} y={330 - 14 * (1 - T)} s={134} w={700} head>The Loose Screw</Txt><Txt x={960} y={438} s={42} c={C.accentSoft} o={ramp(f, stop - 60, 20)}>How a small problem grows, and how you stop one</Txt></g>
      </>}>
        <Tab x={190} />
        {f > cafe - 14 && P.map(([w, x, d], i) => <Folk key={w} who={w} x={x + d * -30 * off} dir={d} o={ramp(f, cafe - 14, 18)} mood={moods(f, [0, "calm"], [three + 6 + i * 9, "worry"], [nobody + 6, "tired"])} turn={lerp(0.6 * d, -0.75 * d, off)} gaze={[lerp(d, -d, off), lerp(0.8, 0, off)]} nod={see ? 4 : 0} />)}
        <Chair x={0} y={FL} s={CH} rock={wob(f, f > nine && f < ttl + 200, 1.8)} />
        <Screw x={64} y={FL - 104} s={0.2} turn={f / 30} out={5 + 2.5 * Math.sin(f / 17)} />
        {P.map(([w, x], i) => <Badge key={w} x={x} y={330} name="search" c={C.accent2} p={pop(f, three + i * 9) * (1 - lin(f, nobody - 8, nobody))} r={44} />)}
        {P.map(([w, x], i) => <Say key={w} x={x} y={340} p={pop(f, nobody + 2 + i * 6) * (1 - lin(f, ttl - 14, ttl - 4))} />)}
      </World>
      <Sound name="metal" at={4} secs={1.4} volume={0.14} /><Sound name="theme" at={ttl} secs={6.4} volume={0.07} />
    </>
  );
};

// page 1: one chair, nine days. The camera follows the chair into its corner and then shows all nine days at once
export const S01: React.FC<ScP> = ({ at, ex, c, dur }) => {
  const f = useCurrentFrame(), sits = c("sits down"), moves = c("moves a"), next = c("The next day"), feels = c("feels it"), back = c("gets back"), nine = c("On day nine"), leg = c("the leg gives"), lands = c("lands on"), fine = c("but not hurt"), luck = c("Was it"), no = c("No."), all = c("The chair had"), you = c("What is"), D9 = 1000;
  const X = lerp(0, D9, ease(f, at[1] + 4, at[1] + 58)), day = f < next ? 1 : f < nine - 4 ? 2 : 9, dip = Math.max(0, 1 - Math.abs(f - next + 4) / 9, 1 - Math.abs(f - nine + 6) / 9);
  const v = camera(f, [0, 110, 640, 1.02], [sits, 60, 690, 1.3], [at[0], 130, 680, 1.24], [next, 100, 680, 1.24], [at[1], 40, 690, 1.3], [at[1] + 60, D9 - 60, 690, 1.24], [nine, D9, 690, 1.26], [leg, D9 + 20, 710, 1.44], [luck - 14, D9 + 40, 690, 1.36], [all - 6, D9, 670, 1.2], [all + 52, 180, 560, 0.62], [you - 10, 180, 560, 0.63], [you + 40, D9 + 30, 680, 1.22], [dur, D9 + 30, 680, 1.28]);
  // Ravi: comes in, sits, feels it, changes seats. On day nine he is the guest on that chair
  const up = lin(f, at[0] - 4, at[0] + 10), one = f < next - 4, R = one ? go(f, 1.45, 1, [4, -520], [sits - 12, -4], [at[0] + 8, -4], [at[0] + 46, 480]) : go(f, 1.45, 1, [nine - 4, D9 + 620], [nine + 18, D9 - 4]);
  const sit = one ? lin(f, sits - 8, sits + 6) * (1 - up) + lin(f, at[0] + 52, at[0] + 66) : lin(f, nine + 18, nine + 30) * (1 - ease(f, fine + 4, fine + 30)), fall = ease(f, leg + 22, leg + 32), seat = lerp(100, 6, fall), hit = f > leg + 4 && f < leg + 24;
  // Arif, the waiter: feels it, pushes it into the corner, goes back to work. Later he helps
  const A = f < nine ? go(f, 1.45, 1, [next - 2, -640], [feels - 8, -168], [at[1] + 4, -168], [at[1] + 58, D9 - 168], [back, D9 - 168], [back + 44, D9 + 900]) : go(f, 1.45, -1, [lands + 4, D9 + 860], [fine - 6, D9 + 290]), holds = f > feels - 6 && f < back - 6, help = f > fine - 4 && f < luck - 6;
  const rock = (f > moves - 4 && f < at[0]) || (f > feels && f < at[1]) || hit, wide = ramp(f, all + 20, 20) * (1 - ease(f, you - 6, you + 12));
  return (
    <>
      <World v={v} back={<Cafe v={v} />} dark={0.8 * ease(dip, 0, 1)} over={<Day n={day} x={1700} y={300} hot={day === 9} o={ramp(f, 40, 14) * (1 - ease(f, all - 4, all + 12))} />}>
        <Tab x={190} shake={wob(f, rock && one, 5)} />
        <Chair x={560} y={FL} s={CH} /><Tab x={750} />
        {f > next - 4 && f < nine - 4 && <Folk who="arif" {...A} mood={moods(f, [0, "calm"], [feels + 4, "surprise"], [feels + 26, "worry"], [back, "tired"])} turn={holds ? 0.55 : undefined} gaze={holds ? [0.7, 0.9] : undefined} L={holds ? [...TOP(X), "grip", 20] : undefined} R={holds ? [TOP(X)[0] + 14, TOP(X)[1] + 26, "grip", 20] : undefined} lean={f > at[1] && f < at[1] + 58 ? 7 : 0} />}
        <Chair x={X} y={FL} s={CH} rock={wob(f, rock, hit ? 3.4 : 2.4)} broken={ease(f, leg + 20, leg + 30)} />
        {(one || f > nine - 4) && <Folk who="ravi" {...R} sit={sit} seat={one ? 100 : seat} x={R.x + (one ? 0 : 66 * fall)} mood={one ? moods(f, [0, "happy"], [moves, "surprise"], [at[0], "worry"], [at[0] + 60, "calm"]) : moods(f, [0, "happy"], [leg - 4, "surprise"], [fine + 6, "calm"], [no, "worry"])} gaze={f > you ? [0, 0] : one && f > moves && f < at[0] ? [-0.3, 1] : sit > 0.5 ? [0.7, 0.3] : undefined}
          L={hit || (f > leg && f < lands) ? [R.x - 90, 560, "open", 230] : undefined} R={hit || (f > leg && f < lands) ? [R.x + 130, 550, "open", -50] : help ? [A.x - 92, 716, "open", 0] : undefined} />}
        {f > lands && <Folk who="arif" {...A} mood={moods(f, [0, "surprise"], [fine, "worry"], [luck + 10, "worry"])} turn={A.step > 0.2 ? undefined : f > you ? 0 : -0.5} gaze={f > you ? [0, 0] : [-0.8, 0.4]} L={help ? [A.x - 98, 720, "open", 180] : undefined} />}
        <Say x={530} y={400} p={pop(f, at[0] + 46) * (1 - lin(f, next - 18, next - 10))} />
        <Ask x={D9 + 60} y={330} p={pop(f, luck) * (1 - lin(f, all - 12, all - 4))} c={K.ember} />{f < all - 6 && <Mark ok={false} x={D9 + 60} y={330} s={150} w={18} p={lin(f, no, no + 8)} />}
        {wide > 0 && <g opacity={wide}>{Array.from({ length: 9 }, (_, i) => { const x = -60 + i * 132, p = pop(f, all + 24 + i * 5); return <g key={i}>{i > 0 && <path d={`M ${x - 132 + 52} 300 H ${x - 52}`} stroke={C.danger} strokeWidth={7} opacity={cl(p) * 0.7} />}<Day n={i + 1} x={x} y={300} k={0.62 * p} hot={i === 8 || i < 2} /></g>; })}</g>}
        <Ask x={D9 + 60} y={330} p={pop(f, you)} />
      </World>
      <Sound name="pk_clunk" at={moves} secs={0.6} volume={0.16} /><Sound name="pk_low" at={feels} secs={1} volume={0.16} /><Sound name="metal" at={leg + 22} secs={1.4} volume={0.2} /><Sound name="pk_shimmer" at={all + 24} secs={2} volume={0.1} />
    </>
  );
};

// page 2: three steps, three places in the same café; then the real cause, close up at the floor
export const S02: React.FC<ScP> = ({ at, ex, c, dur }) => {
  const f = useCurrentFrame(), blame = c("She doesn't"), team = c("She gives"), tag = c("gets a red"), leaves = c("it leaves"), why = c("Then Mina"), uneven = c("The floor is"), rocks = c("chair rocks"), never = c("The wobble"), which = c("Which step"), S = [1250, 1610, 1970], Q = 3300;
  const v = camera(f, [0, 60, 640, 1.06], [team, 80, 650, 1.14], [at[0] - 46, 90, 650, 1.14], [at[0] + 6, S[0] + 60, 610, 1.12], [at[2] + 12, S[1] + 100, 610, 1.02], [tag - 6, S[1] - 20, 650, 1.1], [leaves, S[1] - 20, 650, 1.1], [why - 14, S[1] + 420, 650, 1.1], [why + 26, Q - 40, 680, 1.24], [uneven, Q - 80, 720, 1.4], [uneven + 40, Q - 130, 760, 1.6], [ex, Q - 130, 760, 1.62], [never, Q - 120, 755, 1.58], [never + 40, Q - 30, 680, 1.24], [which - 12, Q - 40, 680, 1.24], [which + 34, S[1] - 100, 560, 0.92], [dur, S[1] - 100, 560, 0.96]);
  const out = ease(f, leaves, leaves + 40), CX = S[1] + out * 900, N = go(f, 1.45, 1, [leaves, S[1] - 172], [leaves + 40, S[1] + 728]), tagged = ramp(f, tag + 8, 8), feet = ramp(f, ex + 2, 14), still = f > ex + 10, glow = (i: number) => (f > which ? 0.5 + 0.5 * Math.sin((f - which) / 9 - i * 1.1) : 0);
  const M = go(f, 1.45, 1, [why - 10, Q - 520], [why + 26, Q - 210]);
  return (
    <>
      <World v={v} back={<Cafe v={v} />} over={f > uneven - 6 && f < never + 20 ? <g opacity={ramp(f, ex, 12) * (1 - ease(f, never, never + 16))}><Coins x={1690} y={520} n={lin(f, ex + 8, ex + 44) * 4} s={1.15} /><Txt x={1690} y={606} s={46} w={700} head>40 rupees</Txt></g> : null}>
        {/* Mina and her team: nobody is blamed */}
        {f < at[0] + 4 && <><Folk who="divya" x={-90} mood={moods(f, [0, "calm"], [blame, "happy"])} turn={0.45} gaze={[0.8, 0]} R={f > team - 6 ? [40 + 10 * Math.sin(f / 9), 600, "open", -40] : [-30, 700, "open", 10]} />{(["arif", "meera"] as const).map((w, i) => <Folk key={w} who={w} x={190 + i * 165} dir={-1} mood={moods(f, [0, "worry"], [blame + 14 + i * 5, "happy"])} turn={-0.55} gaze={[-0.9, 0]} nod={f > team ? 2 * Math.sin((f + i * 7) / 6) : 0} />)}</>}
        {/* see it, say it, fix the cause */}
        {S.map((x, i) => { const p = pop(f, at[i]) * (1 - ease(f, leaves, leaves + 12) + ease(f, which + 16, which + 34)); return <g key={x}><rect x={x - 120} y={FL + 8} width={240} height={14} rx={7} fill={[C.accent2, C.danger, C.good][i]} opacity={cl(p) * (0.6 + 0.4 * glow(i))} />{glow(i) > 0.05 && <Glow x={x} y={340} r={190} c={[C.accent2, C.danger, C.good][i]} o={0.7 * glow(i)} />}<Badge x={x} y={340} name={["search", "label", "wrench"][i]} c={[C.accent2, C.danger, C.good][i]} p={p * (1 + 0.1 * glow(i))} r={70} label={["See it", "Say it", "Fix it"][i]} /></g>; })}
        {f > at[0] - 46 && <><Folk who="ravi" x={S[0] - 130} mood={moods(f, [0, "focus"], [which, "calm"])} turn={f > which ? 0 : 0.5} gaze={f > which ? [0, 0] : [0.8, 0.9]} nod={3} /><Chair x={S[0] + 40} y={FL} s={CH} rock={wob(f, f < why, 2)} /></>}
        {f > at[0] - 46 && <><Folk who="asha" x={S[2] - 130} mood={moods(f, [0, "focus"], [which, "calm"])} turn={f > which ? 0 : 0.5} gaze={f > which ? [0, 0] : [0.7, 0.9]} nod={3} /><Chair x={S[2] + 40} y={FL} s={CH} feet={1} /></>}
        {f > at[0] - 46 && <><Folk who="noor" {...(f < why + 30 ? N : { x: S[1] - 172 })} mood={moods(f, [0, "calm"], [tag + 10, "happy"])} turn={f > which ? 0 : 0.5} gaze={f > which ? [0, 0] : [0.8, 0.5]} R={f > tag - 14 && f < leaves - 2 ? [lerp(S[1] - 60, S[1] + 40, ease(f, tag - 12, tag + 6)), 806, "grip", 20] : f >= leaves - 2 && f < why ? [...TOP(CX), "grip", 20] : undefined} lean={f > leaves && f < leaves + 40 ? 6 : 0} />
          <Chair x={f < why + 30 ? CX : S[1] + 20} y={FL} s={CH} rock={wob(f, f < tag, 2)} tag={f < why + 30 ? tagged : 1} /></>}
        {/* why does it come loose? the floor */}
        {inView(v, Q, 700) && f > why - 20 && <g>
          <path d={`M ${Q - 330} ${FL + 6} q 70 -9 140 0 t 140 0 t 140 0 t 140 0`} fill="none" stroke={C.danger} strokeWidth={6} opacity={ramp(f, uneven, 16) * (1 - feet)} />
          <Folk who="divya" {...M} mood={moods(f, [0, "focus"], [ex + 20, "happy"])} turn={M.step > 0.2 ? undefined : 0.5} gaze={[0.7, 0.9]} nod={4} R={f > why + 26 && f < never ? [...TOP(Q), "grip", 20] : undefined} />
          <Chair x={Q} y={FL + 2} s={CH} rock={wob(f, f > rocks - 60 && !still, 3)} feet={feet} />
          <Ask x={Q + 40} y={400} p={pop(f, why + 30) * (1 - lin(f, uneven, uneven + 10))} /><Badge x={Q + 40} y={400} name="check" c={C.good} p={pop(f, never + 24)} r={62} /><Burst x={Q + 40} y={400} at={never + 28} r={120} />
        </g>}
      </World>
      <Sound name="pk_paper" at={tag + 4} secs={0.5} volume={0.2} /><Sound name="pk_clunk" at={rocks} secs={0.6} volume={0.16} /><Sound name="pk_coins" at={ex + 8} secs={0.8} volume={0.16} /><Sound name="pk_latch" at={never + 24} secs={1.2} volume={0.16} />
    </>
  );
};

// the quiz picture: rv = the frame where the answer is shown
export const Quiz1: React.FC<{ rv: number }> = ({ rv }) => {
  const f = useCurrentFrame(), a = useCue("quiz1_a"), g = f - rv, tell = a("tell the"), X = 60, v = camera(f, [0, -170, 660, 1.16], [rv, -170, 660, 1.2], [rv + 60, -170, 660, 1.24]), done = g > 10;
  return (
    <><World v={v} back={<Cafe v={v} />}>
      <Folk who="noor" x={X - 160} mood={moods(f, [0, "calm"], [40, "worry"], [rv + 8, "happy"])} turn={0.5} gaze={done ? [0.8, 0.2] : [0.8, 0.9]} tilt={done ? 0 : 5} R={g > -6 && g < 26 ? [lerp(X - 70, X + 40, ease(g, -6, 8)), 806, "grip", 20] : [...TOP(X), "flat", 20]} />
      <Chair x={X} y={FL} s={CH} rock={wob(f, !done, 2.2)} tag={ramp(g, 8, 8)} />
      {g > tell - 14 && <Folk who="divya" {...go(g, 1.45, -1, [tell - 14, 700], [tell + 20, 260])} mood={moods(g, [0, "calm"], [tell + 16, "happy"])} />}
      <Say x={X - 100} y={370} t="!" c={C.good} p={pop(g, tell)} />
    </World><Sound name="pk_paper" at={rv + 6} secs={0.5} volume={0.2} /></>
  );
};

export const Ending: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame(), c = useCue("outro"), listen = c("so listen"), rows = [["See it", c("See it"), "search", C.accent2], ["Say it", c("say it"), "label", C.danger], ["Fix the cause", c("and fix"), "wrench", C.good]] as const, act = c("Here's your"), find = c("Find one"), tell = c("and tell");
  const v = camera(f, [0, 90, 790, 3.6], [listen - 30, 90, 790, 3], [listen + 20, -60, 680, 1.2], [act - 14, -60, 670, 1.18], [act + 30, -60, 640, 1.04], [dur, -60, 640, 1.07]), T = 1 - ease(f, act - 14, act), end = lin(f, dur - 14, dur - 1);
  return (
    <>
      <World v={v} back={<Cafe v={v} />} over={<>
        <defs><linearGradient id="enl" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor={C.bg} stopOpacity={0.94} /><stop offset="55%" stopColor={C.bg} stopOpacity={0.8} /><stop offset="100%" stopColor={C.bg} stopOpacity={0} /></linearGradient></defs>
        <rect width={900} height={1080} fill="url(#enl)" opacity={ramp(f, rows[0][1] - 14, 16)} />
        {rows.map(([t, q, ic, k], i) => <g key={t} opacity={T} transform={`translate(${(1 - ramp(f, q, 12)) * -30} 0)`}><Badge x={170} y={300 + i * 150} name={ic} c={k} p={pop(f, q)} r={52} /><Txt x={256} y={304 + i * 150} s={64} w={700} head a="start" o={ramp(f, q, 12)}>{t}</Txt></g>)}
        <g opacity={ramp(f, act + 4, 14)}><Txt x={110} y={300} s={34} w={700} c={C.accent} a="start" ls={4}>TODAY</Txt><Txt x={110} y={382} s={62} w={700} head a="start" o={ramp(f, find, 12)}>Find one thing</Txt><Txt x={110} y={456} s={62} w={700} head a="start" o={ramp(f, find, 12)}>that wobbles</Txt><Txt x={110} y={560} s={62} w={700} head c={C.accentSoft} a="start" o={ramp(f, tell, 12)}>Tell someone</Txt></g>
        <rect width={1920} height={1080} fill={C.bg} opacity={end} />
      </>}>
        {f > listen - 34 && <><Folk who="divya" x={-150} o={ramp(f, listen - 34, 18)} mood={moods(f, [0, "calm"], [act, "happy"])} turn={f > act ? 0 : 0.4} gaze={f > act ? [0, 0] : [0.7, 0.8]} R={f > tell ? [-40, 480 + 16 * Math.sin(f / 5), "open", -70] : undefined} /><Folk who="arif" x={260} o={ramp(f, listen - 34, 18)} dir={-1} mood={moods(f, [0, "calm"], [act, "happy"])} turn={f > act ? 0 : -0.5} gaze={f > act ? [0, 0] : [-0.8, 0.8]} /><Folk who="noor" x={420} o={ramp(f, listen - 34, 18)} dir={-1} mood={moods(f, [0, "calm"], [act, "happy"])} turn={f > act ? 0 : -0.5} gaze={f > act ? [0, 0] : [-0.8, 0.8]} L={f > tell ? [330, 500 + 14 * Math.sin(f / 5 + 1), "open", 250] : undefined} /></>}
        <Chair x={60} y={FL} s={CH} feet={1} /><Screw x={124} y={FL - 104} s={0.2} turn={Math.min(f, 40) / 14} out={5 * (1 - ease(f, 6, 44))} />
      </World>
      <Sound name="pk_whirr" at={8} secs={0.5} volume={0.14} /><Sound name="theme" at={act} secs={6.4} volume={0.06} />
    </>
  );
};
