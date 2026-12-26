import React from "react";
import { useCurrentFrame } from "remotion";
import { C, K, Txt } from "../cc/art";
import { Film, ScP, Sound, Svg, ease, lerp, ramp, useCue } from "../cc/film";
import { Icon, Lens, Person, HAIR, Pill, Room, Tag } from "../cc/kit";

// How a scene works: `c("words")` = the frame where the voice says these words, `at[i]` = box i, `ex` = the example.
// ramp(f, from, frames) and ease(f, from, to) turn a frame into a smooth 0 -> 1. Nothing is timed by hand.
// Names matter: S01 = page p01, S02 = p02 ..., Opening, Ending (scripts/film checks every c("...") against the script).

// ---------- a chair (origin = the floor between its feet) ----------
export const Chair: React.FC<{ x: number; y: number; s?: number; rock?: number; broken?: number; feet?: number; tag?: number }> = ({ x, y, s = 1, rock = 0, broken = 0, feet = 0, tag = 0 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={2} rx={120} ry={9} fill={C.bgGradientBottom} opacity={0.6} />
    {/* the front leg lies on the floor once it has given way */}
    <rect x={62} y={-120} width={16} height={120} rx={5} fill={K.hullDark} transform={`rotate(${84 * broken} 70 -4) translate(${26 * broken} 0)`} />
    <g transform={`rotate(${rock + 13 * broken} -70 0)`}>
      <rect x={-78} y={-120} width={16} height={120} rx={5} fill={K.hullDark} /><path d="M -84 -120 L -104 -330 Q -104 -346 -88 -346 L -80 -346 L -62 -120 Z" fill={K.steel} />
      <path d="M -96 -300 L -76 -300 M -92 -250 L -72 -250 M -88 -200 L -68 -200" stroke={K.hullMid} strokeWidth={9} strokeLinecap="round" />
      <rect x={-92} y={-138} width={186} height={26} rx={12} fill={C.accent2} /><rect x={-92} y={-120} width={186} height={8} rx={4} fill={K.dark} opacity={0.4} />
      {tag > 0 && <g opacity={tag} transform="translate(60 -112)"><path d="M 0 0 V 22" stroke={C.text} strokeWidth={3} /><rect x={-24} y={22} width={48} height={58} rx={6} fill={C.danger} /><Txt x={0} y={52} s={30} w={800} c={C.bg}>!</Txt></g>}
    </g>
    {feet > 0 && [-70, 70].map((k) => <rect key={k} x={k - 16} y={-14} width={32} height={16} rx={5} fill={C.accent} opacity={feet} />)}
  </g>
);
// ---------- a screw, head up ----------
export const Screw: React.FC<{ x: number; y: number; s: number; turn?: number; out?: number }> = ({ x, y, s, turn = 0, out = 0 }) => (
  <g transform={`translate(${x} ${y - out}) scale(${s})`}>
    <path d="M -13 0 H 13 V 92 L 0 116 L -13 92 Z" fill={K.steel} />
    {Array.from({ length: 7 }, (_, i) => <path key={i} d={`M -17 ${20 + i * 12} L 17 ${13 + i * 12}`} stroke={K.hull} strokeWidth={5} strokeLinecap="round" />)}
    <path d="M -36 4 Q -36 -24 0 -24 Q 36 -24 36 4 Z" fill={K.hull} stroke={K.hullDark} strokeWidth={2} />
    <rect x={-22 * Math.abs(Math.cos(turn)) - 3} y={-19} width={44 * Math.abs(Math.cos(turn)) + 6} height={7} rx={3} fill={K.dark} />
  </g>
);

export const Opening: React.FC = () => {
  const f = useCurrentFrame(), c = useCue("intro");
  const chair = c("it holds a chair"), nine = c("loose for nine"), three = c("Three people"), nobody = c("Nobody said"), title = c("In this short");
  const A = 1 - ease(f, title - 14, title), T = ramp(f, title, 24), day = Math.min(9, Math.floor(lerp(1, 10, ease(f, nine, nine + 50))));
  return (
    <>
      <Film><Svg>
        <Room floor={830} />
        <g opacity={A}>
          <Screw x={lerp(960, 640, ease(f, chair, chair + 26))} y={lerp(430, 360, ease(f, chair, chair + 26))} s={lerp(2.7, 2, ease(f, chair, chair + 26))} turn={f / 28} out={6 * Math.sin(f / 16)} />
          <g opacity={ramp(f, chair, 20)}><Chair x={1190} y={830} s={1.35} rock={f > nine ? 1.6 * Math.sin(f / 5) : 0} /></g>
          <g opacity={ramp(f, nine, 14)}><Txt x={1540} y={420} s={150} w={700} head c={C.accentSoft}>{day}</Txt><Txt x={1540} y={520} s={34} c={C.textDim}>{day === 1 ? "day" : "days"}</Txt></g>
          {[0, 1, 2].map((i) => <g key={i} opacity={ramp(f, three + i * 7, 12) * lerp(1, 0.35, ramp(f, nobody, 16))}><Icon x={250 + i * 96} y={640} name="person" size={74} c={C.accent2} /></g>)}
        </g>
        <g opacity={T}><Txt x={960} y={330 - 12 * (1 - T)} s={120} w={700} head>The Loose Screw</Txt><Txt x={960} y={430} s={40} c={C.textDim}>How small problems grow, and how you stop one</Txt><Chair x={960} y={830} s={0.95} rock={1.4 * Math.sin(f / 5)} /></g>
      </Svg></Film>
      <Sound name="metal" at={4} secs={1.4} volume={0.2} /><Sound name="theme" at={title} secs={6.4} volume={0.1} />
    </>
  );
};

const S01: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const sits = c("A guest sits"), moves = c("the chair moves"), next = c("The next day"), feels = c("a waiter feels"), floor = c("A guest lands"), luck = c("Was it bad luck");
  const push = ease(f, at[1], at[1] + 46), snap = ease(f, at[2] + 16, at[2] + 28), away = ease(f, at[0], at[0] + 40);
  const rocking = (f > moves && f < at[0] + 20) || (f > feels && f < at[1] + 40) || (f > at[2] - 20 && f < at[2] + 16);
  const day = f < next ? 1 : f < at[2] - 6 ? 2 : 9, x = lerp(1180, 1600, push);
  return (
    <>
      <Svg>
        <Room floor={880} />
        <g opacity={0.8}><rect x={880} y={300} width={230} height={210} rx={10} fill={C.panel} stroke={C.panelBorder} strokeWidth={4} /><path d="M 995 300 V 510 M 880 405 H 1110" stroke={C.panelBorder} strokeWidth={4} /></g>
        <g><rect x={790} y={700} width={250} height={20} rx={8} fill={K.hullDark} /><rect x={906} y={720} width={18} height={160} fill={K.dark} /><ellipse cx={915} cy={880} rx={70} ry={8} fill={K.dark} /></g>
        <Chair x={x} y={884} s={1.2} rock={rocking ? 2.2 * Math.sin(f / 3.4) : 0} broken={snap} />
        <Person x={lerp(1420, 1760, away)} y={900} size={330} gender="m" outfit={K.steel} hairColor={HAIR} flip expr={f > moves ? "surprised" : "smile"} o={ramp(f, sits - 10, 14) * (1 - ease(f, next - 16, next))} />
        <Person x={lerp(1010, 1390, push)} y={900} size={330} gender="m" outfit={C.accent2} hairColor={HAIR} expr={f > at[1] ? "neutral" : "concerned"} pose="reaching" o={ramp(f, next, 14) * (1 - ease(f, at[2] - 24, at[2] - 8))} />
        <Pill x={1330} y={330} w={170} c={day === 9 ? C.danger : C.accent}>{`Day ${day}`}</Pill>
        {f > floor - 8 && <Tag x={1330} y={420} s={34} c={C.textDim} o={ramp(f, floor, 14) * (1 - ramp(f, luck, 12))}>Shaken, not hurt</Tag>}
        <Lens x={1330} y={560} r={150} p={ramp(f, ex, 18)} from={[x + 60, 760]}><Screw x={1330} y={520} s={1.1} turn={f / 20} out={10 + 5 * Math.sin(f / 9)} /></Lens>
      </Svg>
      <Sound name="metal" at={at[2] + 18} secs={1.4} volume={0.2} />
    </>
  );
};

const S02: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const team = c("She doesn't blame"), tag = c("Now a loose"), leaves = c("it leaves the"), why = c("Then Mina asks"), rocks = c("so every chair"), never = c("The wobble never"), which = c("Which step");
  const steps = [["search", "See it"], ["person", "Say it"], ["wrench", "Fix the cause"]] as const, feet = ramp(f, ex, 20);
  const x = f < why - 6 ? lerp(960, 2150, ease(f, leaves, leaves + 44)) : 960, tilt = f > rocks && f < ex ? 2 * Math.sin(f / 4) : 0;
  return (
    <Svg>
      <Room floor={930} />
      {/* Mina and her team, until the first step: a page must never open on an empty room */}
      <g opacity={ramp(f, 6, 16) * (1 - ease(f, at[0] - 16, at[0]))}>
        <Person x={760} y={950} size={420} outfit={C.accent} hairColor={HAIR} top="blazer" pose="pointing" />
        {[0, 1, 2].map((i) => <Person key={i} x={1120 + i * 210} y={950} size={330} gender={i === 1 ? "f" : "m"} outfit={i === 1 ? K.steel : C.accent2} hairColor={HAIR} flip o={ramp(f, team - 20 + i * 6, 14)} />)}
      </g>
      {steps.map(([icon, name], i) => {
        const p = ramp(f, at[i], 16), now = f >= at[i] && (i === 2 || f < at[i + 1]) && f < at[2] + 60, last = f > which ? 0.5 + 0.5 * Math.sin((f - which) / 9 - i) : 0;
        return (
          <g key={name} opacity={p} transform={`translate(0 ${(1 - p) * 18})`}>
            <rect x={210 + i * 520} y={290} width={460} height={190} rx={20} fill={C.panel} stroke={now || last > 0.75 ? C.accent : C.panelBorder} strokeWidth={now ? 5 : 3} />
            <Icon x={300 + i * 520} y={385} name={icon} size={86} /><Txt x={366 + i * 520} y={387} s={42} w={700} a="start">{name}</Txt>
          </g>
        );
      })}
      <g opacity={ramp(f, tag - 10, 16) * (f < why - 6 ? 1 : ramp(f, why, 16))}>
        <Chair x={x} y={932} s={1.12} rock={tilt} tag={f < why - 6 ? ramp(f, tag + 14, 10) : 0} feet={feet} />
        {f > why && <path d="M 700 934 q 65 -10 130 0 t 130 0 t 130 0 t 130 0" fill="none" stroke={C.danger} strokeWidth={6} opacity={ramp(f, rocks - 30, 18) * (1 - feet)} />}
      </g>
      <Tag x={1390} y={720} s={36} c={C.accentSoft} o={feet}>Rubber feet: 40 rupees a chair</Tag>
      <g opacity={ramp(f, never, 14)}><Icon x={1390} y={820} name="check" size={90} c={C.good} /></g>
    </Svg>
  );
};

export const Ending: React.FC = () => {
  const f = useCurrentFrame(), c = useCue("outro");
  const rows = [["See it", c("See it say it")], ["Say it", c("say it and fix")], ["Fix the cause", c("fix the cause")]] as const, act = c("Find one thing"), today = c("Here's your action");
  const early = 1 - ease(f, rows[0][1] - 12, rows[0][1]);
  return (
    <>
      <Film><Svg>
        <Room floor={860} />
        <g opacity={early}><Screw x={960} y={330} s={2.4} turn={f / 28} /><Txt x={960} y={760} s={46} w={600} o={ramp(f, c("so listen early"), 14)}>Listen early</Txt></g>
        {rows.map(([t, at], i) => <g key={t} opacity={ramp(f, at, 14)}><Icon x={690} y={270 + i * 110} name="check" size={64} c={C.good} /><Txt x={760} y={272 + i * 110} s={58} w={700} head a="start">{t}</Txt></g>)}
        <g opacity={ramp(f, today, 16)}><rect x={420} y={640} width={1080} height={150} rx={22} fill={C.panel} stroke={C.accent} strokeWidth={4} /><Txt x={960} y={688} s={28} c={C.accent} w={700} ls={4}>TODAY</Txt><Txt x={960} y={742} s={38} w={600} o={ramp(f, act, 14)}>Find one thing that wobbles, and tell someone</Txt></g>
      </Svg></Film>
      <Sound name="theme" at={today} secs={6.4} volume={0.06} />
    </>
  );
};

export const PART1: Record<string, React.FC<ScP>> = { p01: S01, p02: S02 };
