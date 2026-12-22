import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/hc_arz/words.json";

// Egyptian Arabic version of HanchoArz (same design and polish as the English lesson).
// All data comes from narration/hancho_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "hc_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "HANCHO",
  title: "Hancho",
  subtitle: "Shop-floor leadership, every hour of every shift",
  outroLine: "Lead at the gemba. Develop people.",
  outroSub: "Hancho — restore standards, improve every day",
};

// Same polish as English Hancho; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 20, icon: "clock", label: "TVs an hour short, for a whole shift",
    sub: "Nobody noticed until the next morning's report.", until: "In this lesson",
  },
  recap: {
    problem: "Output gap after a model change", before: 98, after: 120, unit: "TVs an hour",
    fixedLabel: "Recovered in the same shift",
    takeaways: [
      { text: "Lead from the gemba: standard vs actual", cue: "Lead from the gemba" },
      { text: "Make gaps visible hourly; react the same shift", cue: "Make every gap visible" },
      { text: "Build people, so the line doesn't depend on you", cue: "And build your people" },
    ],
    action: { text: "Write your own leader standard work, for one shift.", cue: "Here's your action" },
    next: { letter: "I", title: "Ishikawa Diagram", cue: "Next, you'll learn" },
  },
};

const PLAN = planLesson(DATA, fps);
export const HANCHO_ARZ_DURATION = PLAN.total;

export const HanchoArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
