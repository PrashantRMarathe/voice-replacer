// Runs every scene of a film lesson WITHOUT a browser (seconds, not minutes) and reports
//   - scenes that crash,
//   - movements whose moments are in the wrong order (two spoken cues closer together than planned: the thing jumps),
//   - a fingerprint per page: tidy up the code, run it again, same fingerprint = same picture.
//   node scripts/film/moves.mjs <id> [every N frames, default 15]
import { createHash } from "node:crypto";
import { createRequire } from "node:module";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, load } from "./lesson.mjs";
const req = createRequire(join(ROOT, "package.json")), es = req("esbuild");
const L = load(process.argv[2]), step = +(process.argv[3] ?? 15), dir = join(ROOT, "out", L.id), stub = join(dir, "_stub.jsx"), built = join(dir, "_moves.cjs");
mkdirSync(dir, { recursive: true });
// a small stand-in for Remotion: time comes from a context, sound and video draw nothing
writeFileSync(stub, `import React from "react"; export * from "remotion-real";
const At = React.createContext({ f: 0, d: 0 });
export const __at = (f, d, el) => <At.Provider value={{ f, d }}>{el}</At.Provider>;
export const useCurrentFrame = () => React.useContext(At).f;
export const useVideoConfig = () => ({ durationInFrames: React.useContext(At).d, fps: 30, width: 1920, height: 1080 });
export const Sequence = ({ from = 0, durationInFrames = Infinity, children }) => { const { f, d } = React.useContext(At), n = f - from; return n < 0 || n >= durationInFrames ? null : <At.Provider value={{ f: n, d: Math.min(durationInFrames, d - from) }}>{children}</At.Provider>; };
export const AbsoluteFill = ({ children, style }) => <div style={style}>{children}</div>;
export const Audio = () => null, Html5Audio = () => null, Video = () => null, OffthreadVideo = () => null, Img = () => null;
export const Folder = ({ children }) => <>{children}</>;
export const Composition = (p) => { globalThis.__comps[p.id] = p; return null; };
export const registerRoot = (R) => { globalThis.__root = R; }; export const staticFile = (x) => x;`);
await es.build({
  entryPoints: [join(ROOT, L.cfg.entry ?? "src/index.ts")], bundle: true, platform: "node", format: "cjs", outfile: built, jsx: "automatic", logLevel: "error", external: ["react", "react-dom", "react/jsx-runtime"],
  footer: { js: "module.exports.__at = __at;" },
  plugins: [{ name: "stub", setup(b) {
    b.onResolve({ filter: /^remotion$/ }, () => ({ path: stub })); b.onResolve({ filter: /^remotion-real$/ }, () => ({ path: req.resolve("remotion") }));
    // kf(...) and sp(...) are the two functions that move things through [frame, value] points
    b.onLoad({ filter: /lessons[\\/]\w+[\\/]\w+\.tsx$/ }, (a) => ({ loader: "tsx", contents: readFileSync(a.path, "utf8").replace(/^(export const (?:kf|sp) = \(f: number, \.\.\.k: P2\[\]\) => \{)/gm, "$1 (globalThis as any).__k?.(k);") }));
  } }],
});
globalThis.__comps = {};
const src = readFileSync(built, "utf8").split("\n"), bad = new Map(); let cur = "", f = 0;
globalThis.__k = (k) => {
  for (let i = 1; i < k.length; i++) if (k[i][0] < k[i - 1][0] - 1e-6 && Math.abs(k[i][1] - k[i - 1][1]) > 1e-6) {
    const m = (new Error().stack.split("\n").slice(3).find((s) => !/ (camera|go|kf|sp) /.test(s)) ?? "").match(/_moves\.cjs:(\d+):(\d+)/) ?? [0, 1, 1], id = `${cur}:${m[1]}:${m[2]}`;
    if (!bad.has(id)) bad.set(id, [f, k.map((q) => q.map((v) => Math.round(v * 100) / 100).join(":")).join("  "), src[m[1] - 1].slice(Math.max(0, m[2] - 40), +m[2] + 170).trim()]);
  }
};
const { __at } = req(built), React = req("react"), { renderToStaticMarkup } = req("react-dom/server"), t0 = Date.now();
renderToStaticMarkup(React.createElement(globalThis.__root));
const C = globalThis.__comps[L.cfg.comp]; if (!C) { console.error("no composition", L.cfg.comp, "in", L.cfg.entry ?? "src/Root.tsx"); process.exit(1); }
if (C.durationInFrames !== L.plan.total) console.log("LENGTH", C.durationInFrames, "planned", L.plan.total);
let n = 0, crash = 0; const print = [];
for (const b of L.plan.blocks) {
  cur = b.key; const h = createHash("md5");
  for (let i = 0; i < b.dur; i += step) {
    f = i; n++;
    try { h.update(renderToStaticMarkup(__at(b.start + i, C.durationInFrames, React.createElement(C.component, C.defaultProps)))); } catch (e) { crash++; console.log("CRASH", cur, i, String(e.stack).slice(0, 300)); break; }
  }
  print.push(`${cur}=${h.digest("hex").slice(0, 8)}`);
}
console.log(n, "frames in", ((Date.now() - t0) / 1000).toFixed(0) + " s,", crash, "crashes,", bad.size, "movements out of order\n" + print.join(" "));
for (const [id, [at, k, s]] of bad) console.log(`\n${id.split(":")[0]} (seen at frame ${at})  ${k}\n   ${s}`);
process.exit(crash || bad.size ? 1 : 0);
