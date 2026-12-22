import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/dt_arz/words.json";

// Egyptian Arabic version of DesignThinkingArz (same design and polish as the English lesson).
// All data comes from narration/design_thinking_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "dt_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "DESIGN THINKING",
  title: "Design Thinking",
  subtitle: "Solve the right problem, with the people who do the work",
  outroLine: "Observe. Define. Test small.",
  outroSub: "Design Thinking — people first, evidence always",
};

// Same polish as English DesignThinking; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 12, icon: "label", label: "label errors in every 1,000 pumps",
    sub: "The first idea: a costly faster printer. Nobody had asked the packers.", until: "In this lesson",
  },
  recap: {
    problem: "Label errors at infusion-pump packing", before: 12, after: 2, unit: "per 1,000 pumps",
    takeaways: [
      { text: "Start with the people; watch before you decide", cue: "Start with the people" },
      { text: "Define the need, with no solution inside", cue: "Define the need" },
      { text: "Test small: results and real use", cue: "And test small" },
    ],
    action: { text: "Watch ten cycles of one painful job, and talk to three people who do it.", cue: "Here's your action" },
    next: { letter: "E", title: "Elimination of Waste", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const DESIGN_THINKING_ARZ_DURATION = PLAN.total;

export const DesignThinkingArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
