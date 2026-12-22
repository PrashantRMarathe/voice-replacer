import React from "react";
import { PageLesson, LessonText } from "../shared/PageLesson";
import type { Polish } from "../shared/polish";
import { planLesson, LessonData, Page, Quiz, Word } from "../plan";
import { fps } from "../../theme";
import { setUI } from "../../ui";
import timings from "./timings.json";
import content from "./content.json";
import quizzes from "./quizzes.json";
import words from "../../captions/yz_arz/words.json";

// Egyptian Arabic version of YamazumiArz (same design and polish as the English lesson).
// All data comes from narration/yamazumi_arz.py (+ import_clones.py).
const DATA: LessonData = {
  id: "yz_arz",
  timings: timings as Record<string, number>,
  pages: (content as { pages: Page[] }).pages,
  quizzes: (quizzes as { quizzes: Quiz[] }).quizzes,
  words: words as Record<string, Word[]>,
};

const TEXT: LessonText = {
  label: "YAMAZUMI",
  title: "Yamazumi",
  subtitle: "Balance the line against TAKT — with real data",
  outroLine: "Measure. Stack. Balance.",
  outroSub: "Yamazumi — flow that holds, by design",
};

// Same polish as English Yamazumi; cues are phrases from the Egyptian Arabic intro/outro.
const POLISH: Polish = {
  sound: true, acting: true, focus: true, bigQuiz: true,
  hook: {
    value: 3, icon: "person", label: "operators waiting, while one is buried in screws",
    sub: "Nobody is lazy. The work is just stacked unevenly.", until: "In this lesson",
  },
  recap: {
    problem: "Station B above TAKT", before: 35, after: 30, unit: "seconds of work at Station B",
    fixedLabel: "Back on TAKT",
    takeaways: [
      { text: "Measure the real work, not the best case", cue: "Measure the real work" },
      { text: "Stack it against TAKT to see the piles", cue: "Stack it against" },
      { text: "Rebalance without risking safety or quality", cue: "And rebalance with care" },
    ],
    action: { text: "Time one station on your line, and draw its bar against TAKT.", cue: "Your action this week" },
    next: { letter: "Z", title: "Zero Defects", cue: "See you in the next one" },
  },
};

const PLAN = planLesson(DATA, fps);
export const YAMAZUMI_ARZ_DURATION = PLAN.total;

export const YamazumiArz: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  setUI("arz");
  return (
    <PageLesson data={DATA} blocks={PLAN.blocks} text={TEXT} captions={captions}
      polish={{ ...POLISH, sound: captions }} />
  );
};
