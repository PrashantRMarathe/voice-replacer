import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/op_arz/words.json";

// Egyptian Arabic version of OnePointLessonArz (same design and polish as the English lesson).
// All data comes from narration/one_point_lesson_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "op_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "ONE POINT LESSON",
  title: "One Point Lesson",
  subtitle: "One topic. One clear point. One better action.",
  outroLine: "Simple. Visual. Correct.",
  outroSub: "One Point Lesson — teach one point well",
};

// Same polish as English OnePointLesson; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 1, icon: "warning", label: "connector fitted the wrong way, and cracked",
    sub: "The day shift knew the trick. Nobody had shared it.", until: "In this lesson",
  },
  recap: {
    problem: "Night shift cracking connectors", before: 14, after: 1, unit: "cracked connectors a week",
    takeaways: [
      { text: "One topic, one point, one strong visual", cue: "One topic" },
      { text: "Teach at the gemba, then watch the work", cue: "Teach it at" },
      { text: "Keep it matching the current standard", cue: "And control it" },
    ],
    action: { text: "Pick one mistake that keeps repeating, and draft a One Point Lesson for it.", cue: "Here's your action" },
    next: { letter: "P", title: "Poka Yoke", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const ONE_POINT_LESSON_ARZ_DURATION = PLAN.total;

export const OnePointLessonArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
