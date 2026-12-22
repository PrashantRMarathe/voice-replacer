import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/lc_arz/words.json";

// Egyptian Arabic version of LowCostAutomationArz (same design and polish as the English lesson).
// All data comes from narration/low_cost_automation_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "lc_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "LOW COST AUTOMATION",
  title: "Low Cost Automation",
  subtitle: "The simplest safe device that does the job",
  outroLine: "Simplify. Automate the need. Prove it.",
  outroSub: "Low Cost Automation — never low safety",
};

// Same polish as English LowCostAutomation; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 400, icon: "hand", label: "mallet taps an hour, per operator",
    sub: "Sore wrists, and loose grilles rattling at test.", until: "In this lesson",
  },
  recap: {
    problem: "Loose speaker grilles from mallet seating", before: 18, after: 2, unit: "per 1,000 speakers",
    fixedLabel: "Paid back in 4 months",
    takeaways: [
      { text: "Simplify first; never automate waste", cue: "Simplify first" },
      { text: "Simplest safe solution; safety is the first gate", cue: "Choose the simplest" },
      { text: "Prove the real benefit, then maintain it", cue: "And prove the real benefit" },
    ],
    action: { text: "Find one repetitive motion, and ask if it can be eliminated before it's automated.", cue: "Here's your action" },
    next: { letter: "M", title: "Muda, Mura, Muri", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const LOW_COST_AUTOMATION_ARZ_DURATION = PLAN.total;

export const LowCostAutomationArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
