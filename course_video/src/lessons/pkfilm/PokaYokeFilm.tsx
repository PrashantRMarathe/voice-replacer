import React from "react";
import { PageLesson } from "../shared/PageLesson";
import type { Block, LessonData, Page, Word } from "../plan";
import { planLesson } from "../plan";
import { fps } from "../../theme";
import { FilmPage, ScP } from "../cc/film";
import { POKA_YOKE_DATA, POKA_YOKE_TEXT } from "../pk/PokaYoke";
import { Opening, S01, S02, S08 } from "./scenes";

// SAMPLE (26 Dec 2026): four Poka Yoke moments as full-screen film scenes, with the
// lesson's own voice, captions and page timing. Voice clips: public/audio/pk_film/
// (cut from out/PokaYokeDub.mp4, because the originals are on the PC).
const ART: Record<string, React.FC<ScP>> = { p01: S01, p02: S02, p08: S08 };
const DATA: LessonData = { ...POKA_YOKE_DATA, id: "pk_film", words: POKA_YOKE_DATA.words as Record<string, Word[]> };
let at = 0;
const BLOCKS: Block[] = planLesson(DATA, fps).blocks.filter((b) => b.kind === "intro" || b.key in ART).map((b) => { const o = { ...b, start: at }; at += b.dur; return o; });
export const POKA_YOKE_FILM_DURATION = at;
export const POKA_YOKE_FILM_STARTS = BLOCKS.map((b) => b.start);

export const PokaYokeFilm: React.FC<{ captions?: boolean }> = ({ captions = true }) => (
  <PageLesson data={DATA} blocks={BLOCKS} text={POKA_YOKE_TEXT} captions={captions} polish={{ sound: captions }}
    renderBlock={(b) => b.kind === "intro" ? <Opening /> : <FilmPage page={b.page as Page} total={POKA_YOKE_DATA.pages.length} label={POKA_YOKE_TEXT.label} Art={ART[b.key]} />} />
);
