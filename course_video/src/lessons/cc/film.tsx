import React from "react";
import { AbsoluteFill, Audio, Easing, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { RiseIn } from "../../components/ui";
import { usePolish, Sfx, cueTime } from "../shared/polish";
import type { Page } from "../plan";
import { fps, theme } from "../../theme";
import { C } from "./art";

// Full-screen "film" pages for the Concorde lesson: the picture fills the frame,
// the boxes sit on a soft dark edge at the left. A scene times itself from the
// voice: at[i] = box i, ex = the example, c("phrase") = any words in the script.

export type ScP = { at: number[]; ex: number; c: (phrase: string, fallback?: number) => number; dur: number };

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const ramp = (f: number, from: number, dur = 18) => interpolate(f, [from, from + dur], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
export const ease = (f: number, from: number, to: number) => interpolate(f, [from, to], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;

const LEAD = 4;
export const useCue = (key: string) => {
  const { words } = usePolish();
  return (phrase: string, fallback = 9e6) => {
    const t = cueTime(words[key], phrase);
    return t === undefined ? fallback : Math.max(0, Math.round(t * fps) - LEAD);
  };
};

// A longer sound than Sfx (which stops after 1.5 s)
export const Sound: React.FC<{ name: string; at?: number; secs: number; volume?: number }> = ({ name, at = 0, secs, volume = 0.4 }) => {
  const { polish } = usePolish();
  if (!polish.sound || at > 1e6) return null;
  return (
    <Sequence from={Math.round(at)} durationInFrames={Math.round(secs * fps)} layout="none">
      <Audio src={staticFile(`audio/sfx/${name}.mp3`)} volume={volume} />
    </Sequence>
  );
};

// Full-frame picture that only fades (a slide or zoom would show its edges)
export const Film: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const f = useCurrentFrame();
  const { durationInFrames: d } = useVideoConfig();
  const o = Math.min(interpolate(f, [0, 14], [0, 1], clamp), interpolate(f, [d - 14, d], [1, 0], clamp));
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};
export const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>{children}</svg>
);

export const FilmPage: React.FC<{
  page: Page; total: number; label: string; Art: React.FC<ScP>; chapter?: { num: number; title: string; count: number; until: string };
  wide?: boolean;   // the scene draws its own text: no boxes at the left
}> = ({ page, total, label, Art, chapter, wide }) => {
  const f = useCurrentFrame();
  const { durationInFrames: dur } = useVideoConfig();
  const c = useCue(page.key);
  const at = page.bullets.map((_, i) => Math.max(16 + i * 4, Math.round((page.at?.[i] ?? 1 + i) * fps) - LEAD));
  const ex = Math.round((page.exampleAt ?? 6) * fps) - LEAD;
  const latest = at.reduce((a, t, i) => (f >= t ? i : a), -1);
  const onEx = f >= ex && ex > (at[latest] ?? 0);
  const active = onEx ? -1 : latest;
  const chEnd = chapter ? c(chapter.until, 120) : 0;
  return (
    <>
      <Film>
        <Art at={at} ex={ex} c={c} dur={dur} />
        {!wide && <AbsoluteFill style={{ background: `linear-gradient(90deg, ${C.bg}f2 0%, ${C.bg}d9 31%, ${C.bg}00 41%)` }} />}
        <AbsoluteFill style={{ background: `linear-gradient(180deg, ${C.bg}d0 0%, ${C.bg}00 26%)` }} />
        <div style={{ position: "absolute", left: 90, right: 90, top: 116 }}>
          <RiseIn delay={chEnd}>
            <div style={{ display: "flex", justifyContent: "space-between" }}>
              <div style={{ color: C.accent, fontFamily: theme.font.body, fontSize: 24, fontWeight: 700, letterSpacing: 3 }}>{label}</div>
              <div style={{ color: C.textDim, fontFamily: theme.font.body, fontSize: 24, fontWeight: 600 }}>{`${String(page.num).padStart(2, "0")} / ${total}`}</div>
            </div>
            <div style={{ color: C.text, fontFamily: theme.font.heading, fontSize: 66, fontWeight: 700, lineHeight: 1.15 }}>{page.title}</div>
          </RiseIn>
        </div>
        {!wide && (
          <div style={{ position: "absolute", left: 90, width: 600, top: 262, height: 690, display: "flex", flexDirection: "column", justifyContent: "center", gap: 18 }}>
            {page.bullets.map((b, i) => (
              <RiseIn key={i} delay={at[i]}>
                <div style={{ opacity: f >= at[i] && i !== active ? 0.55 : 1, display: "flex", gap: 16, alignItems: "center", background: `${C.panel}e6`, border: `2px solid ${i === active ? C.accent : C.panelBorder}`, boxShadow: i === active ? `0 0 ${26 + 9 * Math.sin(f / 15)}px ${C.accent}44` : "none", borderRadius: 14, padding: "18px 24px" }}>
                  <div style={{ color: C.accent, fontSize: 28, lineHeight: 1 }}>{"▸"}</div>
                  <div style={{ color: C.text, fontFamily: theme.font.body, fontSize: 33, fontWeight: 500, lineHeight: 1.25 }}>{b}</div>
                </div>
              </RiseIn>
            ))}
            <RiseIn delay={ex}>
              <div style={{ opacity: f >= ex && !onEx ? 0.55 : 1, background: `${C.accent2}1f`, border: `2px solid ${C.accent2}`, boxShadow: onEx ? `0 0 ${26 + 9 * Math.sin(f / 15)}px ${C.accent2}44` : "none", borderRadius: 14, padding: "18px 24px", color: C.text, fontFamily: theme.font.body, fontSize: 30, lineHeight: 1.3 }}>{page.example}</div>
            </RiseIn>
          </div>
        )}
        {at.map((t, i) => <Sfx key={i} name="card" at={t} volume={0.22} />)}
        {!wide && <Sfx name="card" at={ex} volume={0.22} />}
      </Film>
      {chapter && <ChapterCard {...chapter} end={chEnd} />}
    </>
  );
};

const ChapterCard: React.FC<{ num: number; title: string; count: number; end: number }> = ({ num, title, count, end }) => {
  const f = useCurrentFrame();
  if (f > end + 14) return null;
  const o = interpolate(f, [end - 8, end + 12], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ background: C.bg, opacity: o, justifyContent: "center", alignItems: "center" }}>
      <RiseIn><div style={{ color: C.accent, fontFamily: theme.font.body, fontSize: 34, fontWeight: 700, letterSpacing: 10 }}>{`PART ${num} OF ${count}`}</div></RiseIn>
      <RiseIn delay={8}><div style={{ color: C.text, fontFamily: theme.font.heading, fontSize: 104, fontWeight: 700, marginTop: 10, textShadow: `0 0 40px ${C.accent}55` }}>{title}</div></RiseIn>
      <div style={{ height: 6, width: interpolate(f, [6, 27], [0, 520], clamp), background: C.accent, borderRadius: 4, marginTop: 24, boxShadow: `0 0 24px ${C.accent}` }} />
      <div style={{ display: "flex", gap: 14, marginTop: 40 }}>
        {Array.from({ length: count }, (_, i) => <div key={i} style={{ width: 46, height: 8, borderRadius: 4, background: i < num ? C.accent : C.panelBorder }} />)}
      </div>
      <Sound name="chapter" secs={2.4} volume={0.2} />
    </AbsoluteFill>
  );
};
