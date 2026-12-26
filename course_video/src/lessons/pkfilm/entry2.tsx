import React from "react";
import { AbsoluteFill, Composition, registerRoot, useCurrentFrame } from "remotion";
import { fps, height, width } from "../../theme";
import { C } from "../cc/art";
import { Svg } from "../cc/film";
import { PageLesson } from "../shared/PageLesson";
import type { Block, LessonData, Page, Word } from "../plan";
import { planLesson } from "../plan";
import { POKA_YOKE_DATA, POKA_YOKE_TEXT } from "../pk/PokaYoke";
import { Hall } from "./art";
import { FilmPage2, S02b } from "./page2";
import { CAST, MOOD, MoodName, PArm, Person, Walker } from "./people";

// "Error vs Defect" alone, version 2 (same voice clip, captions and length as before)
const DATA: LessonData = { ...POKA_YOKE_DATA, id: "pk_film", words: POKA_YOKE_DATA.words as Record<string, Word[]> };
const BLOCKS: Block[] = planLesson(DATA, fps).blocks.filter((b) => b.key === "p02").map((b) => ({ ...b, start: 0 }));
const ICONS: [string, string][] = [["gear", C.accent], ["hand", C.danger], ["box", C.danger], ["shield", C.good], ["search", C.accent2]];
const Page2: React.FC = () => <PageLesson data={DATA} blocks={BLOCKS} text={POKA_YOKE_TEXT} captions polish={{ sound: true }} renderBlock={(b) => <FilmPage2 page={b.page as Page} total={POKA_YOKE_DATA.pages.length} label={POKA_YOKE_TEXT.label} Art={S02b} icons={ICONS} />} />;

// test sheet: the cast in different moods and poses
const Cast: React.FC = () => {
  const f = useCurrentFrame(), names = Object.keys(CAST) as (keyof typeof CAST)[], ms = Object.keys(MOOD) as MoodName[], n = Math.floor(f / 30);
  return (
    <AbsoluteFill style={{ background: C.bg }}><Svg><Hall floor={760} />
      {names.map((k, i) => { const P = { x: 190 + i * 308, y: 330, k: 1.75, look: CAST[k], lean: 0 }, t = [0, 0.8, -0.8, 0.3, -0.3, 0][(i + n) % 6]; return <g key={k}><Person {...P} mood={MOOD[ms[(i + n) % 7]]} turn={t} gaze={[t, i % 2 ? 0.8 : 0]} nod={i % 2 ? 4 : 0} /><PArm {...P} side={-1} to={[P.x - 100, 520]} pose={(["flat", "grip", "open"] as const)[(i + n) % 3]} /><PArm {...P} side={1} to={[[P.x + 118, 250], [P.x + 60, 480], [P.x + 128, 430]][(i + n) % 3] as [number, number]} pose={(["open", "grip", "point"] as const)[(i + n) % 3]} /></g>; })}
      {names.map((k, i) => <Walker key={k} x={160 + i * 300 + f * 3} y={1060} k={1.35} look={CAST[k]} dir={i % 2 ? -1 : 1} wave={i === 2 ? 1 : 0} />)}
    </Svg></AbsoluteFill>
  );
};
registerRoot(() => <><Composition id="Page2" component={Page2} durationInFrames={BLOCKS[0].dur} fps={fps} width={width} height={height} /><Composition id="Cast" component={Cast} durationInFrames={300} fps={fps} width={width} height={height} /></>);
