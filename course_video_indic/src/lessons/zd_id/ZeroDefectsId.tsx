import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/zd_id/words.json";

// Indonesian version of ZeroDefectsId (same design and polish as the English lesson).
// All data comes from narration/zero_defects_id.py (+ import_clones.py).
const DATA: LessonData = {
  id: "zd_id",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "ZERO DEFECTS",
  title: "Zero Defects",
  subtitle: "Prevent defects — don't just inspect them",
  outroLine: "Prevent. Measure. Improve.",
  outroSub: "Zero Defects — built into daily management",
};

// Same polish as English ZeroDefects; cues are phrases from the Indonesian intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 400, icon: "power", label: "phones back for rework",
    sub: "One connector, seated badly. It passed every visual check.", until: "In this lesson",
  },
  recap: {
    problem: "Charging failures from a badly seated connector", before: 1200, after: 200,
    unit: "phones failing, out of 40,000", fixedLabel: "Made hard to repeat: 83% fewer",
    takeaways: [
      { text: "Prevent defects, don't just inspect", cue: "Prevent defects" },
      { text: "Measure honestly, with clear definitions", cue: "Measure honestly" },
      { text: "Fix the system, not the person", cue: "And when something fails" },
    ],
    action: { text: "Pick one defect that keeps coming back, and ask how to make it impossible.", cue: "Here's your action" },
    next: { letter: "Z", title: "Zero Defects", kicker: "LESSON COMPLETE", cue: "See you in the next one" },
  },
};

const PLAN = planLesson(DATA, fps);
export const ZERO_DEFECTS_ID_DURATION = PLAN.total;

export const ZeroDefectsId: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("id");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
