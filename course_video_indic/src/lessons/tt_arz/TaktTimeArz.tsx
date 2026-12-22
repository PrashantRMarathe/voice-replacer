import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/tt_arz/words.json";

// Egyptian Arabic version of TaktTimeArz (same design and polish as the English lesson).
// All data comes from narration/takt_time_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "tt_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "TAKT TIME",
  title: "TAKT Time",
  subtitle: "The beat your customer sets",
  outroLine: "Measure. Balance. Flow.",
  outroSub: "TAKT Time — the customer's pace",
};

// Same polish as English TaktTime; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 1000, icon: "stack", label: "cameras built ahead of test",
    sub: "Every station busy. The truck still left late.", until: "In this lesson",
  },
  recap: {
    problem: "A busy line, still missing the truck", before: 0, after: 10, unit: "seconds: the beat for 7,200 cameras a day",
    fixedLabel: "The pace everyone works to",
    takeaways: [
      { text: "TAKT = net available time ÷ demand", cue: "TAKT is net available" },
      { text: "The pace you need, not a station's time", cue: "It's the pace" },
      { text: "Plan for real losses, not theory", cue: "And plan for real" },
    ],
    action: { text: "Calculate the TAKT for one line, and compare it with your slowest station.", cue: "Here's your action" },
    next: { letter: "U", title: "Uniform Production", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const TAKT_TIME_ARZ_DURATION = PLAN.total;

export const TaktTimeArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
