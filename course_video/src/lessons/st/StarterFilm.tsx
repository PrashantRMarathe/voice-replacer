import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { FilmPage, ScP } from "../cc/film";
import { Opening, Ending, PART1 } from "./part1";
import film from "./film.json";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/st/words.json";

// The smallest complete film lesson: copy this folder for a new one (docs/FILM_LESSON_GUIDE.md).
const DATA: LessonData = {
  id: film.id,
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};
const PLAN = planLesson(DATA, fps);
export const STARTER_FILM_DURATION = PLAN.total;

const LABEL = "THE LOOSE SCREW";
const TEXT: LessonText = { label: LABEL, title: "The Loose Screw", subtitle: "", outroLine: "", outroSub: "" };
// the first page of each part; `until` = the words after "Part N. Title."
const CHAPTERS: Record<string, { num: number; title: string; until: string }> = {
  p01: { num: 1, title: "The Warning", until: "It starts with" },
};
const COUNT = Object.keys(CHAPTERS).length;
const SCENES: Record<string, React.FC<ScP>> = { ...PART1 };
const WIDE = new Set(film.wide);   // these scenes draw their own text

export const StarterFilm: React.FC = () => (
  <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={false} polish={{ acting: true, focus: true, bigQuiz: true, sound: true }}
    renderBlock={(b) => {
      if (b.kind === "intro") return <Opening />;
      if (b.kind === "outro") return <Ending />;
      if (b.kind !== "page") return undefined;   // quizzes use the course's own quiz screen
      const p = b.page!, ch = CHAPTERS[p.key];
      return <FilmPage page={p} total={DATA.pages.length} label={LABEL} Art={SCENES[p.key]} wide={WIDE.has(p.key)} chapter={ch && { ...ch, count: COUNT }} />;
    }} />
);
