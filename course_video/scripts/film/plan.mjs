// out/<id>/plan.json: every block of the lesson (start, length, voice clips), for the sound mix and the checks.
//   node scripts/film/plan.mjs <id>
import { writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";
import { ROOT, load, checkCues } from "./lesson.mjs";
const L = load(process.argv[2]), { plan } = L, dir = join(ROOT, "out", L.id);
mkdirSync(dir, { recursive: true });
writeFileSync(join(dir, "plan.json"), JSON.stringify({ total: plan.total, fps: 30, blocks: plan.blocks.map(({ key, kind, start, dur, clips }) => ({ key, kind, start, dur, clips })) }, null, 1));
console.log(plan.blocks.length, "blocks,", plan.total, "frames,", (plan.total / 1800).toFixed(2), "min");
process.exit(checkCues(L) ? 1 : 0);
