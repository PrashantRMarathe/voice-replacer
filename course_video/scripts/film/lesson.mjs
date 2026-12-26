// Loads a film lesson for the other scripts: its film.json, timeline, spoken words and the cues used in its scenes.
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { planLesson, toLines } from "../../src/lessons/plan.ts";
export { toLines };
export const ROOT = join(import.meta.dirname, "..", "..");
const json = (p) => JSON.parse(readFileSync(join(ROOT, p), "utf-8"));
const norm = (s) => s.toLowerCase().replace(/[^a-z0-9']/g, "");

export const load = (id) => {
  if (!id) { console.error("give the lesson id, e.g. st"); process.exit(1); }
  const dir = `src/lessons/${id}`, cfg = existsSync(join(ROOT, dir, "film.json")) ? json(`${dir}/film.json`) : { id };   // an A-Z lesson has none
  // a remake ("data": "pk" in film.json) has new pictures, but the texts, voice and timing of an older lesson
  const from = cfg.data ?? id, data = `src/lessons/${from}`;
  const pages = json(`${data}/content.json`).pages, words = json(`src/captions/${from}/words.json`);
  const plan = planLesson({ id, timings: json(`${data}/timings.json`), pages, quizzes: json(`${data}/quizzes.json`).quizzes, words }, 30);
  // second at which `phrase` is spoken in a clip
  const cue = (key, phrase) => { const w = words[key], p = phrase.split(/\s+/).map(norm).filter(Boolean); for (let i = 0; i + p.length <= w.length; i++) if (p.every((x, j) => norm(w[i + j].w) === x)) return w[i].s; };
  // every c("...") in the scenes. A scene is `const S01: ...` (page p01), `const Opening: ...` or `const Ending: ...` in part*.tsx
  const src = readdirSync(join(ROOT, dir)).filter((f) => /^part\d+\.tsx$/.test(f)).map((f) => readFileSync(join(ROOT, dir, f), "utf-8")).join("\n");
  const cues = {};
  for (const part of src.split(/^(?=(?:export )?const (?:S\d\d|Opening|Ending): )/m).slice(1)) {
    const n = part.match(/const (S\d\d|Opening|Ending):/)[1], key = n === "Opening" ? "intro" : n === "Ending" ? "outro" : "p" + n.slice(1);
    cues[key] = [...part.matchAll(/\bc\("([^"]+)"/g)].map((m) => m[1]);
  }
  return { id, cfg, plan, pages, words, cue, cues };
};
// Prints every cue phrase that is not in its page's script. Returns how many.
export const checkCues = ({ cues, cue }) => {
  let bad = 0;
  for (const [k, list] of Object.entries(cues)) for (const p of list) if (cue(k, p) === undefined) { bad++; console.log("NOT IN SCRIPT", k, JSON.stringify(p)); }
  console.log(`${Object.values(cues).flat().length} cues in ${Object.keys(cues).length} scenes, ${bad} not found`);
  return bad;
};
// Renders many stills with one bundle and one browser. jobs = [{ frame, output, scale }]
// A page sometimes hangs with nothing left to do: each still gets 25 s, then a new page with twice the time.
const LIMIT = +(process.env.STILL_SECONDS ?? 25);   // slower computer: STILL_SECONDS=60
export const stills = async (cfg, jobs, { port = 4017, tabs = 6, quality = 82 } = {}) => {
  const { bundle } = await import("@remotion/bundler");
  const { renderStill, selectComposition, openBrowser, makeCancelSignal } = await import("@remotion/renderer");
  const serveUrl = await bundle({ entryPoint: join(ROOT, cfg.entry ?? "src/index.ts") });
  const browser = await openBrowser("chrome");
  const composition = await selectComposition({ serveUrl, id: cfg.comp, port, puppeteerInstance: browser, timeoutInMilliseconds: 120000 });
  let n = process.pid % 700;   // every try gets its own port: a cancelled one lets go of its port late
  const once = async (j, secs) => {
    const { cancelSignal, cancel } = makeCancelSignal(); let timer;
    const limit = new Promise((_, no) => { timer = setTimeout(() => { cancel(); no(new Error(`no picture after ${secs} s`)); }, secs * 1000); });
    const work = renderStill({ serveUrl, composition, frame: j.frame, output: j.output, imageFormat: "jpeg", jpegQuality: quality, scale: j.scale, port: 5200 + (n++ % 700), puppeteerInstance: browser, timeoutInMilliseconds: Math.max(7000, secs * 1000 + 5000), cancelSignal, overwrite: true });
    work.catch(() => {});
    try { await Promise.race([work, limit]); } finally { clearTimeout(timer); }
  };
  // a cancelled page still reports "... closed" from inside the renderer: expected, the still is tried again
  process.on("unhandledRejection", (e) => { if (!/closed|cancel|Protocol error/i.test(String(e?.message ?? e))) { console.error(e); process.exit(1); } });
  const queue = [...jobs]; let again = 0;
  await Promise.all(Array.from({ length: tabs }, async () => {
    for (let j; (j = queue.shift());) for (let t = 0; ; t++) {
      try { await once(j, LIMIT * 2 ** t); break; } catch (e) { again++; if (t === 3) throw new Error(`frame ${j.frame}: ${e.message}`); }
    }
  }));
  if (again) console.log(`(${again} stills needed another try)`);
  await browser.close({ silent: true });
};
