// Empty-picture scan: one tiny still every 45 frames of every page -> out/<id>/scan/, read by scan.py.
//   node scripts/film/scan.mjs <id> [step] && python scripts/film/scan.py <id>
import { mkdirSync, rmSync } from "node:fs";
import { join } from "node:path";
import { ROOT, load, stills } from "./lesson.mjs";
const L = load(process.argv[2]), step = +(process.argv[3] ?? 45), dir = join(ROOT, "out", L.id, "scan");
rmSync(dir, { recursive: true, force: true }); mkdirSync(dir, { recursive: true });
const jobs = L.plan.blocks.filter((b) => b.kind !== "quiz").flatMap((b) => Array.from({ length: Math.floor((b.dur - 14) / step) }, (_, i) => 20 + i * step).map((x) => ({ frame: b.start + x, output: join(dir, `${b.key}_${String(x).padStart(5, "0")}.jpg`), scale: 0.2 })));
await stills(L.cfg, jobs, { quality: 80 });
console.log(jobs.length, "stills"); process.exit(0);
