import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/ew_arz/words.json";

// Egyptian Arabic version of EliminationOfWasteArz (same design and polish as the English lesson).
// All data comes from narration/elimination_of_waste_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "ew_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "ELIMINATION OF WASTE",
  title: "Elimination of Waste",
  subtitle: "Remove what your customer won't pay for",
  outroLine: "See it. Remove the cause. Prove it.",
  outroSub: "Elimination of Waste — more value, less effort",
};

// Same polish as English EliminationOfWaste; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 1500, icon: "wrench", label: "soundbars reworked every month",
    sub: "₹42 each to fix. Nobody had ever added it up.", until: "In this lesson",
  },
  recap: {
    problem: "Soundbars reworked for a buzzing speaker wire", before: 1500, after: 300, unit: "reworks a month", fixedLabel: "Rework cut by 80%",
    takeaways: [
      { text: "Waste: what the customer won't pay for", cue: "Waste is anything" },
      { text: "Find it with facts at the gemba", cue: "Find it with facts" },
      { text: "Remove the cause, prove it, hold it", cue: "And remove the cause" },
    ],
    action: { text: "Walk your line for thirty minutes, and write down three wastes as facts.", cue: "Here's your action" },
    next: { letter: "F", title: "FMEA", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const ELIMINATION_OF_WASTE_ARZ_DURATION = PLAN.total;

export const EliminationOfWasteArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
