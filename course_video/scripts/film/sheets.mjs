// Contact sheets: one still per cue, so a page can be judged before the long render.
//   node scripts/film/sheets.mjs <id>                    only the check: every c("...") phrase must be in that page's script
//   node scripts/film/sheets.mjs <id> p10 intro          out/<id>/sheets/p10.jpg ...
//   node scripts/film/sheets.mjs <id> p10@50 p11@300     single stills (frames into the page) on one sheet, single.jpg
//   node scripts/film/sheets.mjs <id> all
import { mkdirSync, rmSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { join } from "node:path";
import { ROOT, load, checkCues, stills } from "./lesson.mjs";
const [id, ...args] = process.argv.slice(2), L = load(id), { plan, pages, cue, cues } = L;
const bad = checkCues(L);
if (!args.length) process.exit(bad ? 1 : 0);
const dir = join(ROOT, "out", id, "sheets"); mkdirSync(dir, { recursive: true });
const block = (key) => { const b = plan.blocks.find((x) => x.key === key); if (!b) { console.error("no page", key); process.exit(1); } return b; };
const one = args.filter((k) => k.includes("@")), want = args.includes("all") ? plan.blocks.map((b) => b.key) : args.filter((k) => !k.includes("@"));
const jobs = one.map((k, i) => { const [key, n] = k.split("@"); return { key: "single", i, local: +n, frame: block(key).start + +n }; });
for (const key of want) {
  const b = block(key), pg = pages.find((x) => x.key === key);
  const t = [...(cues[key] ?? []).map((p) => cue(key, p)), ...(pg?.at ?? []), pg?.exampleAt].filter((x) => x !== undefined).map((x) => Math.round(x * 30) + 26).sort((a, z) => a - z);
  if (!t.length) t.push(60, Math.round(b.dur / 2));
  t.push(b.dur - 40);
  const pick = []; for (const x of t) if (x < b.dur - 14 && (!pick.length || x - pick.at(-1) >= 40)) pick.push(x);
  jobs.push(...pick.map((x, i) => ({ key, i, local: x, frame: b.start + x })));
}
const name = (j) => join(dir, `${j.key}_${String(j.i).padStart(2, "0")}.jpg`);
await stills(L.cfg, jobs.map((j) => ({ frame: j.frame, output: name(j), scale: 0.4 })), { port: 3921 });
for (const key of new Set(jobs.map((j) => j.key))) {
  const list = jobs.filter((j) => j.key === key), rows = Math.ceil(list.length / 3);
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", join(dir, `${key}_%02d.jpg`), "-frames:v", "1", "-q:v", "3", "-vf", `tile=3x${rows}:padding=6:color=white`, join(dir, `${key}.jpg`)]);
  for (const j of list) rmSync(name(j));
  console.log(`${key}.jpg`, list.map((j) => j.local).join(" "));
}
process.exit(0);
