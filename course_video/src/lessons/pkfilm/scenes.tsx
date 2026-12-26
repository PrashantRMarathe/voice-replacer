import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { RiseIn } from "../../components/ui";
import { VisualIcon } from "../../components/visualIcons";
import { theme } from "../../theme";
import { C, K, mix, Sky, Txt } from "../cc/art";
import { Film, ScP, Sound, Svg, ease, lerp, ramp, useCue } from "../cc/film";
import { Arm, Belt, Bench, Body, Coins, Driver, F, Glow, Hall, Hand, HeldPlug, Pill, Plug, Recorder, Screw, Socket, Spot, Vignette, Zap, cam, kf, screwAt, uid } from "./art";

import { Clamp, Pcb, tipPath } from "../filmkit/parts";
export { Clamp, Pcb, tipPath };
// Four film scenes for Poka Yoke: the opening, page 1, page 2 and page 8.
// They only replace the picture: voice, captions and page timing stay the same.
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const lin = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], clamp);
const Icon: React.FC<{ x: number; y: number; name: string; size?: number; c?: string; o?: number }> = ({ x, y, name, size = 60, c = C.accent, o = 1 }) => (
  <foreignObject x={x - size / 2} y={y - size / 2} width={size} height={size} opacity={o}><VisualIcon name={name} color={c} size={size} /></foreignObject>
);
const five = [1, 1, 1, 1, 1, 0];
type P2 = [number, number];
// ================= the opening =================
export const Opening: React.FC = () => {
  const f = useCurrentFrame();
  const c = useCue("intro");
  const ship = c("Eighteen video"), miss = c("a screw missing"), op = c("The operator was"), human = c("She was simply"), fam = c("Sound familiar"),
    title = c("In this lesson"), see = c("You'll see how"), imp = c("is impossible"), caught = c("or caught"), div = c("We'll follow Divya"), mem = c("as she takes memory");
  const A = 1 - ease(f, op - 12, op + 4);
  const B = ramp(f, op - 8, 18) * (1 - ease(f, title - 14, title + 2));
  const T = ramp(f, title - 4, 22) * (1 - ease(f, see - 12, see + 4));
  const V = ramp(f, see - 6, 18) * (1 - ease(f, div - 14, div + 2));
  const D = ramp(f, div - 6, 22);

  // A: recorders leave the line, the camera closes in on one empty hole
  const zp = ease(f, miss - 34, miss + 26), z = lerp(1, 3.1, zp), roll = 6 * Math.min(f, miss - 20) + 6 * 14 * ramp(f, miss - 20, 34);
  const [hx, hy] = screwAt(960, 800, 460, 2);
  const n = Math.max(1, Math.round(18 * ease(f, ship, miss - 6)));

  // B: a skilled worker, a long shift, one screw forgotten
  const t0 = op + 12, r1x = kf(f, [op - 8, 560], [op + 8, 960], [human + 12, 960], [human + 66, 1530], [title, 1575]), r2x = kf(f, [human + 24, 210], [human + 76, 960]);
  const P = [0, 1, 2, 3, 4], done = (k: number) => lin(f, t0 + k * 19, t0 + k * 19 + 9);
  const s2 = human + 86, order = [0, 1, 2, 3];
  const stops: [number, P2][] = [...P.map((k): [number, P2] => [t0 + k * 19, screwAt(960, 872, 430, [0, 1, 3, 4, 5][k])]), ...order.map((k): [number, P2] => [s2 + k * 17, screwAt(960, 872, 430, [0, 1, 2, 3][k])])];
  const drv = tipPath(f, stops, [1190, 590]);
  const scr1 = [done(0), done(1), 0, done(2), done(3), done(4)], scr2 = [0, 1, 2, 3].map((k) => lin(f, s2 + k * 17, s2 + k * 17 + 9));
  const forgot = ramp(f, human + 18, 24);
  const bx = 884, by = 572, bk = 2.15;
  const clock = f < human ? f * 2 : human * 2 + (f - human) * 14;

  // V: impossible / caught
  const vp = kf(f, [see + 14, 0], [imp - 6, 0.52], [imp, 0.46], [imp + 6, 0.52], [imp + 11, 0.47], [imp + 16, 0.51], [imp + 60, 0.3]);
  const stopX = 1300, cx = Math.min(stopX, lerp(1010, stopX, lin(f, see + 30, caught + 6))), hitB = ramp(f, caught + 4, 8);

  // D: Divya, and the reminders that come down
  const dx = kf(f, [div - 6, 180], [div + 56, 620]);
  const notes = ["Remember!", "All 6 screws?", "Double-check", "Don't forget"];
  const lineX = f * 3.2;
  return (
    <>
      <Film>
        {A > 0 && (
          <AbsoluteFill style={{ opacity: A }}>
            <Svg>
              <g transform={cam(z, hx, hy, 960, 640, zp)}>
                <Hall shift={-roll} /><Belt y={800} shift={roll} />
                {[-1440, -720, 720, 1440].map((o) => <Recorder key={o} x={960 + o} y={800} w={460} screws={five} />)}
                <Recorder x={960} y={800} w={460} screws={[1, 1, 0, 1, 1, 1]} miss={[2, ramp(f, miss - 6, 14)]} />
              </g>
              <Spot x={960} y={640} r={760} p={zp * 0.9} />
              <defs><linearGradient id="pkTop" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={C.bg} stopOpacity={0.95} /><stop offset="70%" stopColor={C.bg} stopOpacity={0.78} /><stop offset="100%" stopColor={C.bg} stopOpacity={0} /></linearGradient></defs><rect width={1920} height={560} fill="url(#pkTop)" opacity={0.3 * ramp(f, ship) + 0.65 * zp} />
              <g opacity={ramp(f, ship, 14)}>
                <Txt x={960} y={214} s={210} w={700} head c={C.danger}>{n}</Txt>
                <Txt x={960} y={358} s={52} w={600} head>{f < miss - 6 ? "recorders shipped" : "recorders shipped with a screw missing"}</Txt>
              </g>
            </Svg>
          </AbsoluteFill>
        )}
        {B > 0 && (
          <AbsoluteFill style={{ opacity: B }}>
            <Svg>
              <g transform={cam(lerp(1, 1.09, ease(f, op, title)), 1040, 700, 1040, 690, 1)}>
                <Hall shift={260} floor={740} />
                <g transform="translate(1500 330)">
                  <circle r={74} fill={C.bg} stroke={K.steel} strokeWidth={9} />{Array.from({ length: 12 }, (_, i) => <path key={i} d="M 0 -62 V -52" stroke={C.textDim} strokeWidth={4} transform={`rotate(${i * 30})`} />)}
                  <path d="M 0 6 V -52" stroke={C.text} strokeWidth={6} strokeLinecap="round" transform={`rotate(${clock})`} /><path d="M 0 5 V -34" stroke={C.accent} strokeWidth={8} strokeLinecap="round" transform={`rotate(${200 + clock / 12})`} />
                </g>
                <Driver x={drv.at[0]} y={drv.at[1]} s={0.72} lead={[1340, -40]} only="cord" />
                <Body x={bx} y={by} k={bk} coat expr={f > human && f < human + 60 ? "tired" : "smile"} tilt={(drv.at[0] - 960) * 0.012} />
                <Bench y={760} />
                <Recorder x={r2x} y={872} w={430} screws={[scr2[0], scr2[1], scr2[2], scr2[3], 0, 0]} o={ramp(f, human + 24, 14)} />
                <Recorder x={r1x} y={872} w={430} screws={scr1} miss={[2, forgot]} />
                <Arm x={bx} y={by} k={bk} side={-1} coat to={f < human + 14 ? [r1x - 208, 742] : [Math.min(752, r2x - 200) < 640 ? 752 : r2x - 208, 742]} />
                <Driver x={drv.at[0]} y={drv.at[1]} s={0.72} run={drv.run} only="tool" />
                <Arm x={bx} y={by} k={bk} side={1} coat to={[drv.at[0] + 4, drv.at[1] - 108]} />
                {(() => { const [a, b] = screwAt(r1x, 872, 430, 2); return <><Spot x={a} y={b} r={560} p={ramp(f, fam - 4, 20) * 0.95} k={0.92} />{f > fam - 4 && <Glow x={a} y={b} r={110} c={C.danger} o={0.7 * ramp(f, fam - 4, 20)} />}</>; })()}
              </g>
              <Vignette />
            </Svg>
          </AbsoluteFill>
        )}
        {T > 0 && (
          <AbsoluteFill style={{ opacity: T }}>
            <Svg>
              <Hall shift={400 + f} /><Belt y={820} shift={lineX} />
              {[0, 1, 2, 3, 4].map((i) => <Recorder key={i} x={((i * 520 + lineX) % 2600) - 340} y={820} w={330} good={0} />)}
              <rect width={1920} height={1080} fill={C.bg} opacity={0.42} /><Vignette />
            </Svg>
            <AbsoluteFill style={{ alignItems: "center", top: 225 }}>
              <RiseIn delay={title}><div style={{ color: C.accent, fontFamily: theme.font.body, fontSize: 30, letterSpacing: 8 }}>{theme.brand.courseName.toUpperCase()}</div></RiseIn>
              <RiseIn delay={title + 10}><div style={{ color: C.text, fontFamily: theme.font.heading, fontSize: 168, fontWeight: 700, lineHeight: 1.15, textShadow: `0 0 50px ${C.accent}66` }}>Poka Yoke</div></RiseIn>
              <RiseIn delay={c("or error proofing", title + 60)}><div style={{ color: C.accentSoft, fontFamily: theme.font.body, fontSize: 44 }}>Make the wrong action impossible</div></RiseIn>
            </AbsoluteFill>
          </AbsoluteFill>
        )}
        {V > 0 && (
          <AbsoluteFill style={{ opacity: V }}>
            <Svg>
              <Hall shift={700} glow={0.7} /><rect width={1920} height={1080} fill={C.bg} opacity={0.4} />
              <clipPath id="pkL"><rect x={0} y={0} width={948} height={1080} /></clipPath><clipPath id="pkR"><rect x={972} y={0} width={948} height={1080} /></clipPath>
              <g clipPath="url(#pkL)">
                <Bench y={730} />
                <Socket x={440} y={560} s={0.92} key1={1} part="back" />
                <Plug x={440 + (f > imp - 6 && f < imp + 22 ? Math.sin(f * 2.2) * 5 : 0)} y={lerp(330, 780, vp)} s={0.92} fx={-1} key1={1} />
                <Socket x={440} y={560} s={0.92} key1={1} part="front" light={f > imp ? C.danger : undefined} />
                <Pill x={440} y={852} w={330} s={38} o={ramp(f, imp, 12)}>Impossible</Pill>
              </g>
              <path d="M 960 230 V 1080" stroke={C.bgGradientBottom} strokeWidth={24} />
              <g clipPath="url(#pkR)">
                <Belt y={740} shift={(cx - 1010) * 1} x0={960} />
                <Recorder x={cx} y={740} w={330} screws={five} miss={[5, hitB]} />
                {/* the light gate */}
                <rect x={1494} y={420} width={30} height={330} rx={8} fill={K.hullDark} /><rect x={1486} y={408} width={46} height={26} rx={8} fill={K.steel} />
                <path d="M 1509 440 L 1240 640" stroke={hitB > 0.1 ? C.danger : C.accent} strokeWidth={5} opacity={0.55 + 0.3 * Math.sin(f / 3)} strokeDasharray="4 10" />
                <circle cx={1509} cy={372} r={34} fill={hitB > 0.1 ? C.danger : K.dark} style={hitB > 0.1 ? { filter: `drop-shadow(0 0 ${22 + 14 * Math.sin(f / 3)}px ${C.danger})` } : undefined} />
                <g transform={`translate(1580 740) rotate(${lerp(-88, 0, hitB)})`}><rect x={-14} y={-150} width={28} height={150} rx={8} fill={C.danger} /><path d="M -14 -120 h 28 M -14 -80 h 28 M -14 -40 h 28" stroke={C.text} strokeWidth={9} /></g>
                <Pill x={1440} y={852} w={470} s={38} o={ramp(f, caught + 6, 12)}>Caught instantly</Pill>
              </g>
              <rect width={1920} height={300} fill={C.bg} opacity={0.5} />
              <Txt x={1024} y={150} s={56} w={700} head o={ramp(f, see, 16)}>Design it so the wrong action is…</Txt>
            </Svg>
          </AbsoluteFill>
        )}
        {D > 0 && (
          <AbsoluteFill style={{ opacity: D }}>
            <Svg>
              <Hall shift={900 + f * 0.6} floor={790} />
              <path d="M 0 404 Q 960 440 1920 404" fill="none" stroke={K.steel} strokeWidth={5} />
              {notes.map((t, i) => {
                const x = 890 + i * 258, y0 = 424 + 14 * Math.sin((x / 1920) * Math.PI), go = mem + 8 + i * 15, q = Math.max(0, f - go), sw = Math.sin(f / 20 + i * 1.7) * 4;
                return (
                  <g key={t} transform={`translate(${x + q * 1.6 * (i % 2 ? 1 : -1)} ${y0 + 0.11 * q * q}) rotate(${sw + q * (i % 2 ? 1.6 : -1.9)})`} opacity={ramp(f, div + 6 + i * 5, 12) * (1 - lin(q, 26, 52))}>
                    <rect x={-104} y={0} width={208} height={150} rx={6} fill={F.paper} /><rect x={-22} y={-14} width={44} height={30} rx={4} fill={C.danger} /><path d="M 104 150 l -34 0 l 34 -34 z" fill={C.textDim} />
                    <Txt x={0} y={80} s={24} w={700} head c={C.bg}>{t}</Txt>
                  </g>
                );
              })}
              <Body x={dx} y={646 + (f < div + 56 ? Math.abs(Math.sin(f / 5)) * -9 : 0)} k={2.2} expr="smile" tilt={f < div + 56 ? 2 : 0} />
              <Arm x={dx} y={646} k={2.2} side={-1} bare to={[dx - 118, 806]} />
              <Belt y={860} shift={lineX} />
              {[0, 1, 2, 3, 4].map((i) => { const x = ((i * 520 + lineX) % 2600) - 340, ok = ramp(f, mem + 20, 30) * (x > 700 ? 1 : 0.0); return <Recorder key={i} x={x} y={860} w={340} good={x > 700 ? ok : 0} />; })}
              <Arm x={dx} y={646} k={2.2} side={1} bare to={[lerp(dx + 128, dx + 190, ease(f, mem - 8, mem + 14)), lerp(806, 500, ease(f, mem - 8, mem + 14)) + (f > mem + 14 ? Math.sin(f / 7) * 10 : 0)]} />
              <Vignette />
              <rect width={1920} height={330} fill={C.bg} opacity={0.4} />
              <g opacity={ramp(f, div + 22, 18)}>
                <Txt x={960} y={196} s={86} w={700} head>Divya</Txt><Txt x={960} y={284} s={38} c={C.accentSoft}>Process engineer, NVR assembly line</Txt>
              </g>
            </Svg>
          </AbsoluteFill>
        )}
      </Film>
      <Sound name="pk_belt" at={0} secs={5} volume={0.1} />
      {P.map((k) => <Sound key={k} name="pk_whirr" at={t0 + k * 19 - 1} secs={0.5} volume={0.16} />)}
      {order.map((k) => <Sound key={k} name="pk_whirr" at={s2 + k * 17 - 1} secs={0.5} volume={0.07} />)}
      <Sound name="pk_low" at={miss - 4} secs={2} volume={0.22} /><Sound name="pk_low" at={fam - 4} secs={2} volume={0.18} />
      <Sound name="theme" at={title} secs={5.6} volume={0.1} />
      <Sound name="pk_clunk" at={imp - 6} secs={0.7} volume={0.3} /><Sound name="pk_gate" at={caught + 4} secs={0.9} volume={0.22} />
      {notes.map((_, i) => <Sound key={i} name="pk_paper" at={mem + 8 + i * 15} secs={0.6} volume={0.12} />)}
    </>
  );
};
export const S01: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const b1 = at[1], b2 = at[2], say = c("saying, check"), check = c("check the connector"), rep = c("She replaced"), keyed = c("keyed connector that"), fits = c("fits only one"), way = c("way. A"),
    warns = c("A sticker warns"), prev = c("A key prevents"), cant = c("can't happen"), shows = c("or shows up"), bad1 = b1 + 58, bad2 = check + 40, home = way + 38;
  const X = 1330, SY = 590, hover = 400, seat = SY + 126;
  const ins = kf(f, [b1 - 24, -1.15], [b1 + 4, 0], [b1 + 34, 0], [bad1, 1], [b2 - 14, 1], [b2 + 14, -0.1], [b2 + 24, -1.2], [say - 4, -1.2], [check + 4, 0], [check + 12, 0], [bad2, 1], [rep - 6, 1], [rep + 18, 0], [fits - 6, 0], [fits + 10, 0.44], [fits + 15, 0.36], [fits + 22, 0.44], [fits + 27, 0.38], [fits + 33, 0.44], [way - 6, 0], [way + 18, 0], [home, 1]);
  const fx = kf(f, [b1, 1], [b1 + 14, -1], [b1 + 20, -1], [b1 + 30, -1], [way - 6, -1], [way + 14, 1]);
  const py = lerp(hover, seat, ins);
  const key1 = ramp(f, keyed, 24), sticker = ramp(f, c("a sticker saying"), 10), off = Math.max(0, f - rep - 4);
  const err = Math.max(lin(f, bad1 - 2, bad1 + 2) * (1 - ease(f, b2 - 10, b2 + 6)), lin(f, bad2 - 2, bad2 + 2) * (1 - ease(f, rep - 6, rep + 8)));
  const zap = Math.max(1 - lin(f, bad1 + 14, bad1 + 34), 0) * lin(f, bad1 - 1, bad1 + 1) + Math.max(1 - lin(f, bad2 + 10, bad2 + 26), 0) * lin(f, bad2 - 1, bad2 + 1);
  const ok = lin(f, home - 2, home + 4);
  const blueprint = ramp(f, b2 + 8, 30) * (1 - ease(f, ex - 14, ex + 6));
  const gy = kf(f, [b2 + 30, hover - 40], [cant - 4, SY - 2], [cant + 4, SY - 22], [cant + 10, SY - 2], [shows - 8, SY - 60]);
  const wrongLamp = blueprint * ramp(f, shows, 8);
  const shake = zap > 0 ? Math.sin(f * 2.9) * 7 * zap : 0;
  const jp = ramp(f, at[0], 22) * (1 - ease(f, b1 - 26, b1 - 6));
  const push = lerp(1.03, 1.18, lin(f, 0, 1110));
  const live = Math.max(err, ok);
  return (
    <>
      <Svg>
        <Hall shift={520 + f * 0.15} glow={0.8} lamps={false} floor={860} />
        <rect width={1920} height={1080} fill={C.bg} opacity={0.42} />
        <g transform={`translate(${X * (1 - push) + shake} ${760 * (1 - push)}) scale(${push})`}>
          <Pcb y={796} tone={err > ok ? C.danger : C.good} live={live} />
          <Glow x={X} y={690} r={420} c={C.accent} o={0.42 * ramp(f, 8, 50) * (1 - ease(f, b1 - 20, b1 + 20))} />
          {ok > 0 && <Glow x={X} y={690} r={460} c={C.good} o={0.5 * ok} />}
          {err > 0 && <Glow x={X} y={690} r={430} c={C.danger} o={0.6 * err} />}
          <g opacity={jp}>
            <Glow x={X} y={410} r={420} c={C.accent} o={0.35} />
            <Txt x={X} y={370} s={150} w={700} c={C.accentSoft}>ポカヨケ</Txt>
            <Txt x={X - 152} y={482} s={34} w={600}>mistake</Txt><Txt x={X + 152} y={482} s={34} w={600}>avoid</Txt>
            <path d={`M ${X - 290} 452 H ${X - 14} M ${X + 14} 452 H ${X + 290}`} stroke={C.accent} strokeWidth={4} />
          </g>
          <Socket x={X} y={SY} key1={key1} part="back" />
          <Plug x={X} y={py} fx={fx} key1={key1} />
          <Socket x={X} y={SY} key1={key1} part="front" light={err > 0.3 ? C.danger : ok > 0.3 ? C.good : undefined} line={ramp(f, keyed - 4, 26) * (1 - ramp(f, home + 30, 30))} />
          <Hand x={X} y={py} o={1 - ease(f, home + 16, home + 46)} />
          {/* the design idea, drawn like a plan */}
          {blueprint > 0 && (
            <g opacity={blueprint}>
              <Socket x={X} y={SY} part="front" key1={0} line={ramp(f, b2 + 14, 34)} />
              <Plug x={X} y={gy} fx={-1} key1={1} ghost tone={wrongLamp > 0.4 ? C.danger : C.accentSoft} />
              {f >= cant - 4 && f < cant + 26 && <path d={`M ${X - 210} ${SY - 8} H ${X + 210}`} stroke={C.accentSoft} strokeWidth={8} opacity={1 - lin(f, cant, cant + 26)} />}
              <Pill x={X} y={860} w={360} o={ramp(f, cant, 12) * (1 - ramp(f, shows - 8, 10))}>{"Can't go in"}</Pill>
              <circle cx={X} cy={SY + 184} r={22} fill={C.danger} opacity={wrongLamp * (0.6 + 0.4 * Math.sin(f / 3))} style={{ filter: `drop-shadow(0 0 26px ${C.danger})` }} />
              <Pill x={X} y={860} w={380} c={C.danger} o={wrongLamp}>Seen instantly</Pill>
            </g>
          )}
          {/* the sticker */}
          {sticker > 0 && off < 60 && (
            <g transform={`translate(${1650 + off * 2.2} ${640 + 0.16 * off * off}) rotate(${5 + off * 1.7}) scale(${lerp(1.7, 1, sticker)})`} opacity={sticker * (1 - lin(off, 30, 58))}>
              <rect x={-140} y={-92} width={280} height={184} rx={10} fill={F.paper} stroke={C.danger} strokeWidth={9} />
              <Txt x={0} y={-38} s={38} w={700} head c={C.danger}>CHECK</Txt><Txt x={0} y={8} s={29} w={700} head c={C.bg}>CONNECTOR</Txt><Txt x={0} y={46} s={29} w={700} head c={C.bg}>ORIENTATION</Txt>
            </g>
          )}
          <Zap x={X} y={SY + 100} r={230} p={Math.min(1, zap)} />
          {[0, 1].map((i) => <circle key={i} cx={X} cy={SY + 110} r={60 + 320 * lin(f, home + i * 9, home + 36 + i * 9)} fill="none" stroke={C.good} strokeWidth={6} opacity={f >= home ? 0.8 * (1 - lin(f, home + i * 9, home + 36 + i * 9)) : 0} />)}
        </g>
        <Vignette k={0.6} />
        <Pill x={1130} y={892} w={350} c={C.danger} o={ramp(f, warns, 12)}>A sticker warns</Pill>
        <Pill x={1530} y={892} w={350} c={C.good} o={ramp(f, prev, 12)}>A key prevents</Pill>
      </Svg>
      <Sound name="pk_zap" at={bad1 - 1} secs={0.8} volume={0.2} /><Sound name="pk_clunk" at={cant - 4} secs={0.7} volume={0.18} />
      <Sound name="pk_paper" at={c("a sticker saying")} secs={0.6} volume={0.16} /><Sound name="pk_zap" at={bad2 - 1} secs={0.8} volume={0.18} /><Sound name="pk_paper" at={rep + 4} secs={0.6} volume={0.13} />
      <Sound name="pk_clunk" at={fits + 9} secs={0.7} volume={0.32} /><Sound name="pk_clunk" at={fits + 21} secs={0.7} volume={0.24} /><Sound name="pk_latch" at={home - 2} secs={1.4} volume={0.26} />
    </>
  );
};
// ================= page 2: one wrong action travels down the line =================
const ST = [0, 760, 1520, 2280];
const NAMES = ["Connector", "Cover", "Screws", "Inspection"];
const Station: React.FC<{ x: number; i: number; tone?: string }> = ({ x, i, tone = C.accent }) => (
  <g>
    <rect x={x - 262} y={330} width={16} height={480} fill={K.hullDark} /><rect x={x + 246} y={330} width={16} height={480} fill={K.hullDark} /><rect x={x - 280} y={318} width={560} height={26} rx={6} fill={K.steel} />
    <path d={`M ${x - 150} 344 L ${x - 220} 800 H ${x + 220} L ${x + 150} 344 Z`} fill={C.text} opacity={0.05} />
    <rect x={x - 160} y={254} width={320} height={74} rx={12} fill={C.panel} stroke={tone} strokeWidth={4} /><Txt x={x} y={293} s={36} w={700} head c={tone}>{NAMES[i]}</Txt>
  </g>
);
export const S02: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const insight = c("His key insight"), err0 = c("An error and"), def0 = c("a defect are"), b1 = at[1], like = c("like reversing"), b2 = at[2], b3 = at[3], before = c("before it becomes"),
    after = c("after you've spent"), labor = c("the labor"), parts = c("parts. Why"), why = c("Why wait");
  const past = 1 - ease(f, insight - 14, insight + 10);
  const plugged = like + 14, arrive = b2 + 84, back = b3 + 30, fixed = before + 44;
  // the unit's place on the line, and the camera
  const flow = f < b2 ? kf(f, [insight - 16, -940], [b1 - 14, 0]) : 0;
  const ux = f < b2 ? flow : kf(f, [b2 + 4, 0], [arrive, ST[3]], [b3, ST[3]], [back, 0], [ex - 4, 0]);
  const cx = kf(f, [b1 - 8, 1140], [b1 + 34, 0], [b2 + 2, 0], [arrive, ST[3]], [b3, ST[3]], [back, 0], [ex - 6, 0], [ex + 44, ST[3]], [why - 10, ST[3]], [why + 36, 1140]);
  const z = kf(f, [b1 - 8, 0.38], [b1 + 34, 1.12], [b2, 1.12], [b2 + 20, 0.9], [arrive, 1.02], [b3, 1.02], [b3 + 14, 0.8], [back, 1.12], [ex - 6, 1.12], [ex + 20, 0.86], [ex + 44, 1.02], [why - 10, 1.02], [why + 36, 0.38]);
  const second = f >= ex - 2;                              // the unit nobody stopped
  const px = second ? ST[3] : ux;
  const built = second ? 1 : Math.max(0, Math.min(1, (px - 700) / 120));
  const scr = second ? 1 : Math.max(0, Math.min(1, (px - 1460) / 120));
  const stopped = f >= b3 + 8 && !second;
  const sick = second ? 1 : stopped ? 0 : lin(f, plugged - 2, plugged + 4);
  const gate = ramp(f, before, 12);
  const pl = second ? 1 : f < b3 + 10 ? lin(f, like - 10, plugged) : kf(f, [back, 0], [before + 8, 0.55], [before + 14, 0.46], [before + 20, 0.55], [before + 28, 0.2], [fixed, 1]);
  const plC = second || f < b3 + 10 || f < before + 26 ? C.danger : C.good;
  const good = !second && f > before + 26 ? ramp(f, fixed, 10) : 0;
  const cost = second ? 1 : lin(px, 300, ST[3]);
  const wide = Math.max(1 - ease(f, b1 - 8, b1 + 20), ease(f, why, why + 30));
  const scan = second ? Math.sin((f - ex) / 11) : 0, pile = second ? 3 : 0;
  const nL = pile + 5 * ease(f, labor - 6, labor + 16), nP = pile + 6 * ease(f, parts - 4, parts + 18);
  const V = (x: number) => Math.max(0, Math.min(1, (1330 + z * (x - cx) - 660) / 190));   // stations fade before they reach the text
  const inv = Math.min(2.1, 1 / z);                        // keeps labels readable in the wide shot
  const hand: P2 = [-150 + 0, 520];
  return (
    <>
      <Svg>
        {past < 1 && (
          <g>
            <Hall shift={600 + cx * 0.5} floor={lerp(800, 780, lin(1 - z, 0, 0.62))} />
            <g transform={`translate(${1330 - z * cx} ${lerp(720, 752, lin(1 - z, 0, 0.62)) - z * 720}) scale(${z})`}>
              {ST.map((x, i) => <g key={i} opacity={V(x)}><Station x={x} i={i} tone={i === 0 && (sick > 0 && !second && f < b3) ? C.danger : i === 0 && gate > 0 ? C.good : i === 3 && (second || (f > arrive - 10 && f < b3)) ? C.danger : C.accent} /></g>)}
              {ST.slice(0, 3).map((x, i) => <g key={i} opacity={V(x)}><Body x={x + 10} y={622} k={1.7} coat expr={i === 0 && f > b1 && f < b3 ? "smile" : "neutral"} hair={C.bg} /></g>)}
              <Body x={ST[3] + 60} y={614} k={1.8} outfit={C.accent} expr={(second && f > ex + 60) || (f > arrive && f < b3) ? "concerned" : "neutral"} />
              <Belt y={812} shift={second ? 0 : px} x0={-3400} x1={5200} />
              <rect x={-3400} y={870} width={8600} height={2400} fill={mix(C.bg, C.panelBorder, 0.35)} />
              {/* other units, waiting quietly */}
              {second && <Recorder x={0} y={812} w={350} plugC={C.good} lift={330} lidO={0} gasket={1} led={C.good} screws={[0, 0, 0, 0, 0, 0]} />}
              {[-1500, -560, 380, 1140, 1900, 2760].map((x) => <Recorder key={x} x={x + flow} y={812} w={250} o={0.55 * V(x + flow)} />)}
              {/* our unit */}
              <Recorder x={px} y={812} w={350} plug={!second && pl < 1 ? 0 : pl} plugC={plC} sick={sick * (built > 0.5 ? 0.85 : 0.6)} lift={built < 1 ? lerp(330, 0.6, built) : 0} lidO={built <= 0 ? 0 : 1} screws={[0, 1, 2, 3, 4, 5].map((i) => Math.max(0, Math.min(1, scr * 6 - i)))} xray={built >= 1 && sick > 0 ? 0.35 : 0} gasket={good} led={good > 0 ? C.good : sick > 0 ? C.danger : C.accent} />
              {/* the worker's hands at station 1 */}
              {(() => { const h = second ? 0 : lin(Math.abs(px), 20, 190), put = !second && pl > 0 && pl < 1; return <g opacity={V(0)}><Arm x={10} y={622} k={1.7} side={-1} coat up={put} to={put ? [px - 146 - (1 - pl) * 10, 684 - (1 - pl) * 112] : [lerp(-172, -62, h), lerp(716, 742, h)]} /><Arm x={10} y={622} k={1.7} side={1} coat to={[lerp(172, 84, h), lerp(716, 742, h)]} />{put && <HeldPlug x={px} y={812} w={350} p={pl} c={plC} />}</g>; })()}
              {ST.slice(1, 3).map((x, i) => <g key={x} opacity={V(x)}><Arm x={x + 10} y={622} k={1.7} side={-1} coat to={[x - 62, 742]} /><Arm x={x + 10} y={622} k={1.7} side={1} coat to={[x + 84, 742]} /></g>)}
              {!second && f >= plugged - 1 && f < plugged + 22 && <Zap x={-112} y={672} r={120} p={1 - lin(f, plugged + 8, plugged + 22)} />}
              {/* the stop at the source */}
              {(gate > 0) && (
                <g opacity={gate}>
                  <path d={`M 214 ${812 + 6} V ${812 - 330 * gate}`} stroke={C.good} strokeWidth={14} strokeLinecap="round" style={{ filter: `drop-shadow(0 0 16px ${C.good})` }} />
                  <rect x={120} y={486} width={188} height={12} rx={6} fill={C.good} opacity={0} />
                </g>
              )}
              {/* the inspector's hand lens */}
              {(second || (f > arrive - 16 && f < b3)) && (() => { const lx = ST[3] - 40 + scan * 90, ly = 690 + Math.cos((f - ex) / 15) * 14; return (
                <g><Arm x={ST[3] + 60} y={614} k={1.8} side={-1} outfit={C.accent} bare to={[lx + 58, ly + 62]} /><circle cx={lx} cy={ly} r={56} fill={C.text} fillOpacity={0.1} stroke={F.edge} strokeWidth={10} /><path d={`M ${lx + 40} ${ly + 42} l 36 40`} stroke={K.steel} strokeWidth={16} strokeLinecap="round" /></g>); })()}
              <Arm x={ST[3] + 60} y={614} k={1.8} side={1} outfit={C.accent} bare to={[ST[3] + 176, 738]} />
              {/* what has been spent so far */}
              {second && (
                <g>
                  <Coins x={ST[3] + 330} y={798} n={nL} s={1.15} /><Coins x={ST[3] + 450} y={798} n={nP} s={1.15} c={mix(C.accent2, C.text, 0.2)} />
                  <g opacity={1 - wide}><Txt x={ST[3] + 330} y={852} s={32} w={700} o={ramp(f, labor, 10)}>labor</Txt><Txt x={ST[3] + 450} y={852} s={32} w={700} o={ramp(f, parts, 10)}>parts</Txt></g>
                </g>
              )}
              {!second && f > b2 && f < b3 + 10 && <Coins x={px + 250} y={806} n={1 + cost * 6} />}
              {/* labels on the line */}
              <g opacity={wide}>
                <g transform={`translate(${ST[0]} 160) scale(${inv})`}><Pill x={0} y={0} w={f > why ? 260 : 190} c={f > why ? C.good : C.danger} s={34} o={f > why ? ramp(f, why + 14, 12) : ramp(f, err0, 12)}>{f > why ? "Stop it here" : "Error"}</Pill></g>
                <g transform={`translate(${ST[3]} 160) scale(${inv})`}><Pill x={0} y={0} w={f > why ? 210 : 200} c={C.danger} s={34} o={f > why ? ramp(f, why + 14, 12) : ramp(f, def0, 12)}>{f > why ? "Too late" : "Defect"}</Pill></g>
                {f > why && <path d={`M ${ST[3] - 280} 130 C 1700 -110 580 -110 300 130`} fill="none" stroke={C.good} strokeWidth={14} strokeLinecap="round" pathLength={100} strokeDasharray="100" strokeDashoffset={100 - 100 * ease(f, why + 20, why + 58)} />}
                {f > why + 56 && <path d="M 300 130 l 62 -14 M 300 130 l 14 -62" stroke={C.good} strokeWidth={14} strokeLinecap="round" />}
              </g>
            </g>
            <Vignette k={0.62} />
            <Pill x={1330} y={892} w={520} c={C.danger} s={34} o={ramp(f, plugged + 4, 12) * (1 - ramp(f, b2 - 4, 10))}>Error: plugged in reversed</Pill>
            <Pill x={1330} y={892} w={450} c={C.danger} s={34} o={ramp(f, arrive - 4, 12) * (1 - ramp(f, b3 - 6, 8))}>Defect: a bad product</Pill>
            <Pill x={1330} y={892} w={510} c={C.good} s={34} o={ramp(f, fixed, 12) * (1 - ramp(f, ex - 10, 10))}>Stopped. No defect made.</Pill>
            {/* rewinding */}
            {f > b3 && f < back && Array.from({ length: 9 }, (_, i) => <rect key={i} x={0} y={(i * 137 + f * 47) % 1080} width={1920} height={3 + (i % 3) * 3} fill={C.text} opacity={0.1} />)}
            <g opacity={lin(f, b3 + 1, b3 + 5) * (1 - lin(f, back - 4, back + 4))}><path d="M 1290 430 L 1210 490 L 1290 550 Z M 1376 430 L 1296 490 L 1376 550 Z" fill={C.text} opacity={0.85} /></g>
          </g>
        )}
        {past > 0 && (
          <g opacity={past}>
            <Sky horizon={820} glow={0.75} />
            <circle cx={1716} cy={262} r={46} fill={C.text} opacity={0.75} /><Glow x={1716} y={262} r={190} c={C.accentSoft} o={0.4} />
            <g transform={`translate(${lerp(30, -30, lin(f, 0, insight))} 0)`}>
              {/* a saw-tooth factory at night; its windows light up one by one */}
              <path d="M 1770 820 V 380 h 46 V 820 Z M 1840 820 V 440 h 40 V 820 Z" fill={F.far} />
              {[0, 1, 2].map((i) => { const q = ((f * 0.7 + i * 50) % 150) / 150; return <circle key={i} cx={1793 + q * 120} cy={360 - q * 190} r={18 + q * 50} fill={C.textDim} opacity={0.13 * (1 - q)} />; })}
              <path d={`M 860 820 V 560 ${[0, 1, 2, 3, 4].map((i) => `L ${860 + i * 176} 560 L ${860 + i * 176 + 20} 450 L ${860 + (i + 1) * 176} 560`).join(" ")} V 820 Z`} fill={mix(F.far, C.panelBorder, 0.5)} stroke={K.steel} strokeWidth={3} />
              {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M ${860 + i * 176 + 30} 472 L ${860 + i * 176 + 150} 548 H ${860 + i * 176 + 30} Z`} fill={C.accentSoft} opacity={0.15 + 0.5 * ramp(f, 20 + i * 8, 20)} />)}
              {Array.from({ length: 20 }, (_, i) => <rect key={i} x={892 + (i % 10) * 85} y={604 + Math.floor(i / 10) * 92} width={54} height={58} rx={3} fill={mix(C.accentSoft, C.text, 0.55)} opacity={0.1 + 0.72 * ramp(f, 26 + ((i * 7) % 20) * 7, 14)} />)}
              <rect x={1260} y={748} width={90} height={72} fill={C.bgGradientBottom} />
            </g>
            <rect x={0} y={820} width={1920} height={260} fill={K.dark} /><path d="M 0 820 H 1920" stroke={C.accentSoft} strokeWidth={2} opacity={0.3} />
            <Glow x={1300} y={850} r={420} c={C.accentSoft} o={0.12} />
            <Txt x={1240} y={290} s={50} w={700} head o={ramp(f, c("Toyota Production"), 18)}>Toyota Production System</Txt>
            <Txt x={1240} y={360} s={36} c={C.accentSoft} o={ramp(f, c("Shigeo Shingo"), 18)}>Shigeo Shingo, engineer</Txt>
            <Vignette />
          </g>
        )}
      </Svg>
      <Sound name="hush" at={0} secs={8} volume={0.07} />
      <Sound name="pk_zap" at={plugged - 1} secs={0.8} volume={0.17} /><Sound name="pk_belt" at={b2 + 2} secs={3.6} volume={0.13} /><Sound name="pk_low" at={arrive - 4} secs={1.6} volume={0.2} />
      <Sound name="pk_rewind" at={b3} secs={1.1} volume={0.2} /><Sound name="pk_gate" at={before} secs={0.9} volume={0.2} /><Sound name="pk_clunk" at={before + 7} secs={0.7} volume={0.22} /><Sound name="pk_latch" at={fixed - 2} secs={1.4} volume={0.22} />
      <Sound name="pk_coins" at={labor - 4} secs={0.9} volume={0.13} /><Sound name="pk_coins" at={parts - 2} secs={0.9} volume={0.13} />
    </>
  );
};
export const S08: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const big = c("Her missing screws"), b0 = at[0], order = c("to the work"), b1 = at[1], every = c("every screw has"), good = c("good result"), tray = c("A magnetic tray"), prove = c("prove that"),
    one = c("to one"), pct = c("ninety-four percent"), b2 = at[2], gas = c("gasket sensor"), closing = c("before closing"), boards = c("What about the");
  const X = 1330, Y = 850, W = 480;
  const t = [0, 1, 2, 3, 4].map((i) => b0 + 26 + i * 25), last = every + 4;
  const scrF = [...t, last].map((q) => lin(f, q, q + 9));
  const okF = [...t, last].map((q) => ramp(f, q + 10, 8));
  const count = okF.filter((v) => v > 0.5).length;
  const free = ramp(f, good + 6, 16), tug = f > b1 + 4 && f < every - 8 ? Math.sin((f - b1) * 1.1) * 5 : 0, locked = lin(f, b1, b1 + 6) * (1 - lin(f, every - 6, every + 2));
  const oldX = kf(f, [b0 - 44, X], [b0 - 8, X + 900]), newX = kf(f, [b0 - 34, X - 900], [b0 + 4, X], [good + 26, X], [good + 74, X + 900]);
  const nextX = kf(f, [good + 44, X - 900], [good + 90, X]);
  const field = ramp(f, ex - 6, 20) * (1 - ease(f, b2 - 14, b2 + 4));
  const late = f >= b2 - 10;
  const openC = f < b0 - 40 ? 0 : f < b0 + 6 ? kf(f, [b0 - 40, 1], [b0 - 4, 1], [b0 + 6, 0]) : late ? 1 : free;
  const tone = late ? C.good : free > 0.4 ? C.good : locked > 0.3 || (f > big && f < b0 - 40) ? C.danger : C.accent;
  const stops: [number, P2][] = [...t, last].map((q, i) => [q, screwAt(X, Y, W, [0, 1, 2, 3, 4, 5][i])]);
  const drv = tipPath(f, stops, [X + 236, 590]);
  const bx = X - 74, by = 552, bk = 2.2;
  const pulse = Math.max(...[...t, last].map((q) => (f >= q + 6 && f < q + 26 ? 1 - Math.abs(f - q - 14) / 14 : 0)), ramp(f, b0, 16) * (1 - lin(f, b0 + 34, b0 + 60)) * 0.9);
  const trayP = ease(f, tray - 6, tray + 22) * (1 - ease(f, ex - 14, ex + 2)), zT = lerp(1, 1.55, trayP);
  const zE = late ? lerp(1.1, 1.62, ease(f, boards - 6, boards + 90)) : lerp(1.0, 1.05, ease(f, 0, 140));
  const lift = late ? kf(f, [b2 - 10, 170], [closing + 2, 170], [closing + 34, 0]) : 0, xr = late ? ramp(f, boards, 26) : 0;
  const scan = lin(f, gas - 4, gas + 26);
  // 10,000 units as 10,000 dots, eighteen of them red
  const FX = 846, FY = 286, S = 7.6, id = uid("dt");
  const reds = Array.from({ length: 60 }, (_, i) => [Math.floor(((i * 0.7549 + 0.31) % 1) * 119) + 3, Math.floor(((i * 0.5698 + 0.17) % 1) * 66) + 3])
    .filter(([a, b]) => Math.hypot((a - 62.5) * S, (b - 39.5) * S) > 215).slice(0, 18);
  const gone = (i: number) => (i === 11 ? 0 : ramp(f, one - 46 + ((i * 7) % 18) * 3, 14));
  const left = reds.filter((_, i) => gone(i) < 0.5).length;
  return (
    <>
      <Svg>
        <g transform={late ? cam(zE, X, 720, X, 700, 1) : cam(zT * zE, lerp(X, 1010, trayP), lerp(760, 830, trayP), lerp(X, 1330, trayP), lerp(760, 620, trayP), 1)}>
          <Hall shift={300} floor={740} />
          {/* the work order on a screen */}
          <path d="M 1772 610 V 760" stroke={K.steel} strokeWidth={16} />
          <rect x={1640} y={330} width={264} height={290} rx={16} fill={C.bgGradientBottom} stroke={K.steel} strokeWidth={7} />
          <g opacity={ramp(f, order, 14)}>
            <Txt x={1772} y={372} s={25} w={700} c={C.textDim} ls={2}>WORK ORDER</Txt>
            {[0, 1, 2, 3, 4, 5].map((i) => <g key={i} transform={`translate(${1702 + (i % 3) * 70} ${436 + Math.floor(i / 3) * 70})`}><circle r={24} fill={late || okF[i] > 0.5 ? C.good : "none"} stroke={late || okF[i] > 0.5 ? C.good : locked > 0.3 ? C.danger : C.textDim} strokeWidth={4} />{(late || okF[i] > 0.5) && <path d="M -10 1 L -3 9 L 11 -8" fill="none" stroke={C.bg} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />}</g>)}
            <Txt x={1772} y={584} s={40} w={700} head c={late || count === 6 ? C.good : locked > 0.3 ? C.danger : C.text}>{late ? 6 : count} / 6</Txt>
          </g>
          <path d="M 1560 -40 C 1560 180 1772 170 1772 328" fill="none" stroke={K.hullDark} strokeWidth={9} />
          {pulse > 0 && <path d="M 1560 -40 C 1560 180 1772 170 1772 328" fill="none" stroke={C.accent} strokeWidth={6} opacity={pulse} strokeDasharray="26 22" strokeDashoffset={-f * 5} />}
          {!late && <Driver x={drv.at[0]} y={drv.at[1]} s={0.72} lead={[1560, -40]} signal={pulse} only="cord" />}
          <Body x={late ? X : bx} y={by} k={bk} coat expr={f > big && f < b0 - 30 ? "concerned" : locked > 0.3 ? "surprised" : "smile"} tilt={late ? 0 : (drv.at[0] - X) * 0.01} />
          <Bench y={742} />
          {/* fixture */}
          <rect x={X - 330} y={Y - 2} width={660} height={34} rx={10} fill={K.hullDark} stroke={K.steel} strokeWidth={3} /><rect x={X - 200} y={Y + 9} width={400} height={11} rx={5} fill={tone} style={{ filter: `drop-shadow(0 0 12px ${tone})` }} />
          {!late && f < b0 && <Recorder x={oldX} y={Y} w={W} screws={[1, 1, 0, 1, 1, 1]} miss={[2, ramp(f, big, 14)]} />}
          {!late && f > b0 - 36 && f < good + 80 && <Recorder x={newX + tug} y={Y} w={W} screws={scrF} ringScrews={okF.map((v, i) => v * (1 - 0.65 * lin(f, [...t, last][i] + 20, [...t, last][i] + 40)))} led={free > 0.5 ? C.good : C.accent} miss={[5, locked]} />}
          {!late && f > good + 44 && <Recorder x={nextX} y={Y} w={W} screws={[0, 0, 0, 0, 0, 0]} />}
          {late && <Recorder x={X} y={Y} w={W} lift={lift} plug={lin(f, b2 + 14, c("keyed connectors", b2 + 28) + 14)} plugC={C.good} gasket={ramp(f, gas + 20, 10)} xray={lift > 1 ? 0 : xr} led={C.good} good={xr > 0 ? 0 : ramp(f, closing + 34, 10)} />}
          {late && scan > 0 && scan < 1 && lift > 100 && <g><path d={`M ${X - 300 + scan * 600} 560 L ${X - 330 + scan * 600} 740 L ${X - 270 + scan * 600} 740 Z`} fill={C.good} opacity={0.4} /><rect x={X - 330 + scan * 600} y={538} width={60} height={24} rx={8} fill={K.steel} /></g>}
          {[-1, 1].map((s) => <Clamp key={s} x={X + s * (W / 2) + tug * 0.3} y={Y} side={s as 1 | -1} open={openC} tone={tone} />)}
          {/* a magnetic tray of loose screws */}
          <g opacity={late ? 0 : 1}>
            <path d="M 916 862 L 936 800 H 1052 L 1078 862 Z" fill={K.steel} stroke={F.edge} strokeWidth={3} /><path d="M 930 852 L 946 810 H 1042 L 1062 852 Z" fill={K.dark} />
            {[[962, 824], [992, 818], [1026, 826], [950, 842], [984, 840], [1012, 844], [1042, 840]].map(([a, b], i) => <Screw key={i} x={a} y={b} r={9} p={1} />)}
          </g>
          {!late && (
            <>
              <Arm x={bx} y={by} k={bk} side={-1} coat to={[X - 196 + tug, 722]} />
              <Driver x={drv.at[0]} y={drv.at[1]} s={0.72} run={drv.run} only="tool" />
              <Arm x={bx} y={by} k={bk} side={1} coat to={[drv.at[0] + 4, drv.at[1] - 108]} />
            </>
          )}
          {late && <><Arm x={X} y={by} k={bk} side={-1} coat to={[X - 216, 850 - W * 0.4 - lift]} /><Arm x={X} y={by} k={bk} side={1} coat to={[X + 216, 850 - W * 0.4 - lift]} /></>}
          {late && xr > 0 && <Glow x={X} y={670} r={380} c={C.accent} o={0.4 * xr} />}
          {trayP > 0 && <><Spot x={998} y={832} r={360} p={trayP} k={0.9} /><Txt x={934} y={742} s={92} w={700} head c={C.danger} o={ramp(f, prove - 10, 12) * trayP}>?</Txt></>}
        </g>
        <Vignette k={0.6} />
        <Pill x={1330} y={892} w={640} s={34} c={C.danger} o={locked}>5 of 6. The fixture stays locked.</Pill>
        <Pill x={1330} y={892} w={480} s={34} c={C.good} o={free * (1 - ramp(f, tray - 10, 10))}>6 of 6. It lets go.</Pill>
        <Pill x={1330} y={892} w={610} s={34} c={C.danger} o={ramp(f, tray + 14, 12) * trayP}>A tray holds screws. No proof.</Pill>
        <Pill x={1130} y={892} w={350} c={C.good} o={ramp(f, c("keyed connectors"), 12) * (1 - ramp(f, boards - 4, 12))}>Keyed connector</Pill>
        <Pill x={1530} y={892} w={350} c={C.good} o={ramp(f, gas + 16, 12) * (1 - ramp(f, boards - 4, 12))}>Gasket checked</Pill>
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
