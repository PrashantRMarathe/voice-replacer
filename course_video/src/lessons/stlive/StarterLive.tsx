import React from "react";
import { Composition, registerRoot } from "remotion";
import { fps, height, width } from "../../theme";
import { C } from "../cc/art";
import type { ScP } from "../cc/film";
import { PageLesson } from "../shared/PageLesson";
import { LessonData, Page, planLesson, Quiz, Word } from "../plan";
import { FilmPg, FilmQuiz } from "../filmkit/kit";
import { smooth } from "../filmkit/smooth";
import timings from "../st/timings.json";
import content from "../st/content.json";
import quizzes from "../st/quizzes.json";
import words from "../../captions/st/words.json";
import { Ending, Opening, Quiz1, S01, S02 } from "./part1";

// A REMAKE: the texts, voice and timing of an older lesson (here `st`), with new living pictures.
// Copy this folder for the next one: docs/FILM_REMAKE_GUIDE.md. It has its own entry (registerRoot below), so Root.tsx stays as it is.
const DATA: LessonData = {
  id: "st",   // the folder in public/audio/ with the voice clips
  timings: timings as Record<string, number>, pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes, words: words as Record<string, Word[]>,
};
const PLAN = planLesson(DATA, fps), LABEL = "THE LOOSE SCREW", CAPTIONS = false;   // false: the lines are a separate .srt
const g = C.good, r = C.danger, a = C.accent, b = C.accent2;
// per page: the scene, and one icon + colour per text box (the last one is the example)
const PAGES: Record<string, { Art: React.FC<ScP>; icons: [string, string][] }> = {
  p01: { Art: smooth(S01), icons: [["person", a], ["walk", b], ["warning", r], ["calendar", r]] },
  p02: { Art: smooth(S02), icons: [["search", a], ["label", r], ["wrench", g], ["scale", b]] },
};
const Intro = smooth(Opening), Outro = smooth(Ending), Q1 = smooth(Quiz1);

const StarterLive: React.FC = () => (
  <PageLesson data={DATA} blocks={PLAN.blocks} text={{ label: LABEL, title: "The Loose Screw", subtitle: "", outroLine: "", outroSub: "" }} captions={CAPTIONS} polish={{ sound: true, acting: true, focus: true, bigQuiz: true }}
    renderBlock={(k) => {
      if (k.kind === "intro") return <Intro dur={k.dur} />;
      if (k.kind === "outro") return <Outro dur={k.dur} />;
      if (k.kind === "quiz") return <FilmQuiz q={k.quiz!} Art={Q1} />;
      const p = k.page!; return <FilmPg page={p} total={DATA.pages.length} label={LABEL} {...PAGES[p.key]} />;
    }} />
);
registerRoot(() => <Composition id="StarterLive" component={StarterLive} durationInFrames={PLAN.total} fps={fps} width={width} height={height} />);
