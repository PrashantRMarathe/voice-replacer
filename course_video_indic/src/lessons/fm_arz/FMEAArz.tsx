import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/fm_arz/words.json";

// Egyptian Arabic version of FMEAArz (same design and polish as the English lesson).
// All data comes from narration/fmea_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "fm_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "FMEA",
  title: "FMEA",
  subtitle: "Failure Mode and Effects Analysis: think before failure",
  outroLine: "Chain it. Score it. Prevent it.",
  outroSub: "FMEA — a living plan, not a form",
};

// Same polish as English FMEA; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 6, icon: "warning", label: "outdoor radios came back full of water",
    sub: "Gasket missing in two, twisted in four. All passed final inspection.", until: "In this lesson",
  },
  recap: {
    problem: "Gasket risk on the outdoor 5G radio", before: 240, after: 32, unit: "risk priority number",
    fixedLabel: "Risk cut, proven in a trial",
    takeaways: [
      { text: "Effect → failure mode → controllable cause", cue: "Build a clear chain" },
      { text: "Score with evidence; judgement over numbers", cue: "Score with evidence" },
      { text: "Prevent first, prove it, then rescore", cue: "And prefer prevention" },
    ],
    action: { text: "Pick one critical step, and write its failure chain with your team.", cue: "Here's your action" },
    next: { letter: "G", title: "Gemba", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const FMEA_ARZ_DURATION = PLAN.total;

export const FMEAArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
