import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/bd_arz/words.json";

// Egyptian Arabic version of BurnDownChartArz (same design and polish as the English lesson).
// All data comes from narration/burn_down_chart_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "bd_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "BURN DOWN CHART",
  title: "Burn Down Chart",
  subtitle: "See the work that's left, before the deadline",
  outroLine: "Plan the line. Track the gap. Act today.",
  outroSub: "Burn Down Chart — no more Friday surprises",
};

// Same polish as English BurnDownChart; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 80, icon: "box", label: "routers missed the truck",
    sub: "Nobody saw it coming, until Friday afternoon.", until: "In this lesson",
  },
  recap: {
    problem: "Routers short at dispatch", before: 80, after: 0, unit: "routers short",
    takeaways: [
      { text: "Draw the ideal line first; never redraw it", cue: "Draw the ideal line" },
      { text: "Count only work that's complete and good", cue: "Count only work" },
      { text: "Above ideal? Act that day, with an owner", cue: "And when the line" },
    ],
    action: { text: "Pick one job with a deadline, and draw its burn-down before tomorrow's shift.", cue: "Here's your action" },
    next: { letter: "C", title: "Cycle Time Study", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const BURN_DOWN_CHART_ARZ_DURATION = PLAN.total;

export const BurnDownChartArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
