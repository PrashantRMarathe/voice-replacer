import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/ww_arz/words.json";

// Egyptian Arabic version of WhyWhyArz (same design and polish as the English lesson).
// All data comes from narration/why_why_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "ww_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "WHY–WHY ANALYSIS",
  title: "Why–Why Analysis",
  subtitle: "Dig past the easy answer to a cause you can prove",
  outroLine: "Define. Prove. Prevent.",
  outroSub: "Why–Why — fix the cause, not the person",
};

// Same polish as English WhyWhy; cues are phrases from the Egyptian Arabic intro/outro.
// recap uses the page-12 numbers (50 → 15, 70%), not the English polish's 60 → 12;
// hook.value is 21 (the intro count), not the English polish's 24.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 21, icon: "power", label: "phones failed charging at final test",
    sub: "First answer: operator error. Two days later, it happened again.", until: "In this lesson",
  },
  recap: {
    problem: "Charging failures on Line 2", before: 50, after: 15, unit: "charging defects, same volume",
    fixedLabel: "Root cause fixed: 80% fewer",
    takeaways: [
      { text: "Sharp problem first, then contain", cue: "Start with a sharp problem" },
      { text: "Evidence for every why, then test it", cue: "Back every why" },
      { text: "Fix how it happened and why it escaped", cue: "And fix both" },
    ],
    action: { text: "Take one repeat defect, and write its 5W2H statement.", cue: "Here's your action" },
    next: { letter: "X", title: "X-Matrix", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const WHY_WHY_ARZ_DURATION = PLAN.total;

export const WhyWhyArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
