import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/sk_vi/words.json";

// Vietnamese version of SkillMatrixVi (same design and polish as the English lesson).
// All data comes from narration/skill_matrix_vi.py (+ import_clones.py).
const DATA: LessonData = {
  id: "sk_vi",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "SKILL TRAINING MATRIX",
  title: "Skill Training Matrix",
  subtitle: "Who can really do which job — and where the gaps are",
  outroLine: "Assess. Train. Cover.",
  outroSub: "Skill Matrix — a live capability control",
};

// Same polish as English SkillMatrix; cues are phrases from the Vietnamese intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 1, icon: "person", label: "person who can set up lens focus",
    sub: "Bala called in sick. By ten, the whole cell had stopped.", until: "In this lesson",
  },
  recap: {
    problem: "One lens focus expert, and he was off sick", before: 1, after: 2, unit: "qualified lens focus experts",
    takeaways: [
      { text: "Demonstrated ability, not attendance", cue: "A skill matrix shows" },
      { text: "Count qualified backups, every shift", cue: "Count qualified backups" },
      { text: "Keep it live, with evidence", cue: "And keep it live" },
    ],
    action: { text: "List your three most critical stations, and count the qualified people for each.", cue: "Here's your action" },
    next: { letter: "T", title: "TAKT Time", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const SKILL_MATRIX_VI_DURATION = PLAN.total;

export const SkillMatrixVi: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("vi");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
