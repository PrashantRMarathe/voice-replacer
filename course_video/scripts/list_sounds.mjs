// node scripts/list_sounds.mjs <bundle> <CompId> <out.json> <port> [every] [from-to]  -> every sound: file, start frame, volume, last frame seen
import { createRequire } from "node:module";
const req = createRequire(new URL("../package.json", import.meta.url));
const { renderFrames, selectComposition } = req("@remotion/renderer");
import { writeFileSync } from "node:fs";
const [serveUrl, id, out, port, every = "20", range = ""] = process.argv.slice(2);
const composition = await selectComposition({ serveUrl, id, port: +port, timeoutInMilliseconds: 120000 });
const { assetsInfo } = await renderFrames({ serveUrl, composition, port: +port, imageFormat: "none", timeoutInMilliseconds: 120000, everyNthFrame: +every, frameRange: range ? range.split("-").map(Number) : null, concurrency: 2, outputDir: null, inputProps: {}, onStart: () => {}, onFrameUpdate: () => {} });
const ev = {};
for (const { frame, audioAndVideoAssets } of assetsInfo.assets) for (const a of audioAndVideoAssets) {
  const start = frame - a.mediaFrame, key = a.src.split("/audio/")[1] + "@" + start;
  const e = (ev[key] ??= { file: a.src.split("/audio/")[1], start, volume: a.volume, last: frame });
  e.last = Math.max(e.last, frame); e.volume = Math.max(e.volume, a.volume);
}
const list = Object.values(ev).sort((a, b) => a.start - b.start);
writeFileSync(out, JSON.stringify({ frames: composition.durationInFrames, fps: composition.fps, every: +every, sounds: list }, null, 1));
console.log(assetsInfo.assets.length, "frames sampled,", list.length, "sounds");
for (const e of list) console.log(e.start, e.file, e.volume, "last", e.last);
process.exit(0);
