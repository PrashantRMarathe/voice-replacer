import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/jd_arz/words.json";

// Egyptian Arabic version of JidokaArz (same design and polish as the English lesson).
// All data comes from narration/jidoka_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "jd_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "JIDOKA",
  title: "Jidoka",
  subtitle: "Automation with a human touch",
  outroLine: "See it. Stop it. Solve it.",
  outroSub: "Jidoka — no defect forward, no abnormality hidden",
};

// Same polish as English Jidoka; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 140, icon: "warning", label: "patient monitors with a thin seal",
    sub: "The dispenser ran perfectly all night. Its nozzle was half blocked.", until: "In this lesson",
  },
  recap: {
    problem: "Thin seals from a blocked adhesive nozzle", before: 140, after: 1, unit: "monitors affected per nozzle problem",
    fixedLabel: "Caught at the source",
    takeaways: [
      { text: "Define normal first", cue: "Define normal first" },
      { text: "Detect, stop, contain: no defect forward", cue: "Detect, stop and contain" },
      { text: "Every stop is a lesson: fix the root cause", cue: "And treat every stop" },
    ],
    action: { text: "Pick one automatic process, and write down what should make it stop.", cue: "Here's your action" },
    next: { letter: "K", title: "Kaizen", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const JIDOKA_ARZ_DURATION = PLAN.total;

export const JidokaArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
