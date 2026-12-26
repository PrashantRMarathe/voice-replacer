// English subtitles of a film lesson -> out/<id>/<Comp>_en.srt (a separate file: the picture carries no text lines).
//   node scripts/film/srt.mjs <id>
import { writeFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, load, toLines } from "./lesson.mjs";
const L = load(process.argv[2]), cues = [];
for (const b of L.plan.blocks) for (const c of b.clips) for (const l of toLines(L.words[c.key])) cues.push({ s: (b.start + c.from) / 30 + l.s, e: (b.start + c.from) / 30 + l.e, t: l.text });
const ts = (x) => { const ms = Math.round(x * 1000), p = (n, w = 2) => String(n).padStart(w, "0"); return `${p(Math.floor(ms / 3600000))}:${p(Math.floor(ms / 60000) % 60)}:${p(Math.floor(ms / 1000) % 60)},${p(ms % 1000, 3)}`; };
const out = join(ROOT, "out", L.id, `${L.cfg.comp}_en.srt`);
writeFileSync(out, cues.map((c, i) => `${i + 1}\n${ts(c.s)} --> ${ts(Math.min(Math.max(c.e, c.s + 1), cues[i + 1]?.s ?? 9e9))}\n${c.t}\n`).join("\n"));
console.log(cues.length, "subtitles ->", out);
