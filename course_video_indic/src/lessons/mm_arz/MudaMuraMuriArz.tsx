import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/mm_arz/words.json";

// Egyptian Arabic version of MudaMuraMuriArz (same design and polish as the English lesson).
// All data comes from narration/muda_mura_muri_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "mm_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "MUDA · MURA · MURI",
  title: "Muda, Mura & Muri",
  subtitle: "Waste, unevenness and overburden — improve all three",
  outroLine: "Level. Protect. Remove.",
  outroSub: "The 3M — stable flow, not faster people",
};

// Same polish as English MudaMuraMuri; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 40, icon: "clock", label: "cameras behind, one hour before the shift ends",
    sub: "Everyone rushes. Mistakes pile up at test.", until: "In this lesson",
  },
  recap: {
    problem: "Sanjay's line ran late every day", before: 150, after: 0, unit: "minutes of overtime a day",
    takeaways: [
      { text: "Muda waste, Mura unevenness, Muri overburden", cue: "Muda is waste" },
      { text: "They feed each other: improve them together", cue: "They feed each other" },
      { text: "Stable flow, not faster people", cue: "And the goal is" },
    ],
    action: { text: "Walk one product through your line, and tag one example of each M.", cue: "Here's your action" },
    next: { letter: "N", title: "Next Inspection", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const MUDA_MURA_MURI_ARZ_DURATION = PLAN.total;

export const MudaMuraMuriArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
