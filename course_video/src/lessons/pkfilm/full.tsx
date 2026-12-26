import React from "react";
import { Composition, registerRoot } from "remotion";
import { fps, height, width } from "../../theme";
import { C } from "../cc/art";
import type { ScP } from "../cc/film";
import { PageLesson } from "../shared/PageLesson";
import type { Block, LessonData, Page, Word } from "../plan";
import { planLesson } from "../plan";
import { POKA_YOKE_DATA, POKA_YOKE_TEXT } from "../pk/PokaYoke";
import * as A from "./a";
import * as B from "./b";
import * as D from "./c";
import { P08 } from "./p08";
import { smooth } from "./smooth";
import { FilmPg, FilmQuiz } from "./kit";
import { FilmPage2, S02b } from "./page2";

// Poka Yoke, the whole lesson as a film. Voice and timing are those of the older lesson. No subtitles on the picture: owner's rule.
const DATA: LessonData = { ...POKA_YOKE_DATA, id: "pk_film", words: POKA_YOKE_DATA.words as Record<string, Word[]> };
const PLAN = planLesson(DATA, fps);
type Pg = { Art: React.FC<ScP>; icons: [string, string][] };
const g = C.good, r = C.danger, a = C.accent, b = C.accent2;
const PAGES: Record<string, Pg> = {
  p01: { Art: smooth(A.P01), icons: [["shield", a], ["person", r], ["lock", g], ["key", b]] },
  p03: { Art: smooth(A.P03), icons: [["pin", g], ["barcode", g], ["sensor", b], ["warning", r], ["search", r], ["shield", a]] },
  p04: { Art: smooth(A.P04), icons: [["check", g], ["power", g], ["key", b], ["test", a], ["lock", b]] },
  p05: { Art: smooth(A.P05), icons: [["shape", a], ["count", a], ["sequence", a], ["search", b]] },
  p06: { Art: smooth(B.P06), icons: [["person", r], ["warning", r], ["search", a], ["chip", b]] },
  p07: { Art: smooth(B.P07), icons: [["search", a], ["pin", g], ["test", a], ["clipboard", a], ["check", g]] },
  p08: { Art: P08, icons: [["screw", a], ["lock", g], ["key", b], ["chartDown", g]] },
  p09: { Art: smooth(B.P09), icons: [["barcode", a], ["chip", a], ["label", g], ["warning", r], ["lock", b]] },
  p11: { Art: smooth(D.P11), icons: [["wrench", a], ["hand", r], ["sensor", b], ["calendar", a], ["pin", g]] },
  p12: { Art: smooth(D.P12), icons: [["search", a], ["clipboard", a], ["check", g], ["test", r], ["lock", b]] },
  p13: { Art: smooth(D.P13), icons: [["chartDown", g], ["chartUp", g], ["warning", r], ["scale", b]] },
  p14: { Art: smooth(D.P14), icons: [["chartDown", a], ["wrench", a], ["pin", g], ["clipboard", a], ["test", r]] },
  p15: { Art: smooth(D.P15), icons: [["search", a], ["shield", g], ["test", r], ["power", b], ["person", a]] },
  p10: { Art: smooth(B.P10), icons: [["barcode", a], ["count", a], ["scale", r], ["warning", r], ["tray", g]] },
};
const Opening = smooth(A.Open2), Ending = smooth(D.End2), Quiz1 = smooth(D.Q1), Quiz2 = smooth(D.Q2);
const P2I: [string, string][] = [["gear", a], ["hand", r], ["box", r], ["shield", g], ["search", b]];
const render = (k: Block) => {
  if (k.kind === "intro") return <Opening />;
  if (k.kind === "outro") return <Ending dur={k.dur} />;
  if (k.kind === "quiz") return <FilmQuiz q={k.quiz!} Art={k.quiz!.num === 1 ? Quiz1 : Quiz2} />;
  const base = { page: k.page as Page, total: DATA.pages.length, label: POKA_YOKE_TEXT.label };
  if (k.key === "p02") return <FilmPage2 {...base} Art={S02b} icons={P2I} />;
  const p = PAGES[k.key]; return p ? <FilmPg {...base} {...p} /> : undefined;
};
const Full: React.FC = () => <PageLesson data={DATA} blocks={PLAN.blocks} text={POKA_YOKE_TEXT} captions={false} polish={{ sound: true }} renderBlock={render} />;
registerRoot(() => <Composition id="PokaYokeFull" component={Full} durationInFrames={PLAN.total} fps={fps} width={width} height={height} />);
