# 🎥 The living film guide: how we remade Poka Yoke

On 26 December 2026 we remade a finished A–Z lesson, *Poka Yoke* (12 minutes, 15 pages, 2 quizzes), as one living film:
people who look, react and walk, one camera that travels through one factory, and almost no text. The voice, the words
and the timing stayed exactly the same. The owner: "this was the best". **Make the next videos like this, or better.**

Two guides belong together:

| Your job | Read |
|---|---|
| A **new** lesson: story, facts, script, voice, languages | `FILM_LESSON_GUIDE.md` first, then sections 3–6 here for the pictures |
| An **old** lesson gets new pictures, the voice stays (a *remake*) | this page, top to bottom |

New computer or new account: do section 2 of `FILM_LESSON_GUIDE.md` first (programs, download, what is on Drive).

**Contents:** [1 What changed](#1-what-makes-this-style) · [2 The job](#2-a-remake-step-by-step) · [3 The kit](#3-the-drawing-kit) ·
[4 A scene](#4-how-to-build-a-scene) · [5 Checks](#5-checks) · [6 Mistakes](#6-mistakes-we-made-so-you-dont) ·
[7 Better next time](#7-how-to-make-the-next-one-better) · [8 A–Z work list](#8-the-az-work-list) ·
[9 Starter prompt](#9-starter-prompt-for-a-new-chat)

---

## 1. What makes this style

| Before (A–Z page) | Now |
|---|---|
| Boxes with text fill the left half | A box is large only while it is spoken, then shrinks to a small label. **The picture tells the story** |
| A small drawing on the right | The whole screen is one place (a factory, a café) |
| A new picture for each point | **One camera journey per page, no cuts:** close to a screw, out to the person, along the line, out to the whole hall |
| Figures that stand still | People with moods who blink, breathe, look at what matters, use their hands, walk, sit |
| Things appear | Things **happen**: the wrong part doesn't fit, the gate drops, the lamp turns green |
| Quiz on a plain screen | The quiz happens in the same place; wrong answers fall away |

The same six people return in every lesson: Meera, Noor, Arif, Asha, Ravi, Divya. Viewers get to know them.

**Why a remake is cheap:** the voice clips, the timing and the other languages stay valid, because every word is still
spoken at the same moment. Only the picture and the quiet background sound are new.

### The owner's choices
1. Text on the screen: as little as possible. Movement and faces instead.
2. Same voice, same words, same timing in a remake. Never overwrite the old video: the new one is a separate file.
3. **Never draw subtitles on the video.** Not in one line, not in any other way (owner, 26 December 2026). Keep `CAPTIONS = false`
   in the lesson's main file; `render.sh` writes the subtitles as a separate `.srt` file. The first Poka Yoke video was
   rendered before this rule and still shows them: don't copy that.
4. One lesson first. The owner watches it and decides about the next ones.

---

## 2. A remake, step by step

Run everything from `course_video/`. `<id>` = a new name for the remake (`stlive`); the old lesson keeps its own (`st`).

| # | Step | Command |
|---|---|---|
| 0 | Prove the computer works: build the example | `python narration/film.py st temp`, then `bash scripts/film/render.sh stlive all` |
| 1 | Copy the example, fill in `film.json` (below) | copy `src/lessons/stlive/` to `src/lessons/<id>/` |
| 2 | Plan of the timeline | `node scripts/film/plan.mjs <id>` |
| 3 | Get the voice clips | see below |
| 4 | Write one line per page: the place, who is there, what happens, where the camera goes | – |
| 5 | Draw 1 page, **show the owner a short video of it** | sections 3 and 4 |
| 6 | Draw the rest, 3–4 pages at a time, look at each | `node scripts/film/sheets.mjs <id> p03 p04` |
| 7 | Check all movements in seconds, without a browser | `node scripts/film/moves.mjs <id>` |
| 8 | Build it | `bash scripts/film/render.sh <id> all` |
| 9 | Jumps, frozen or dark moments | `python scripts/film/jumps.py <id>` |
| 10 | Is the voice at the same moments as in the old video? | `python scripts/film/sync.py <id> <old video.mp4>` |
| 11 | Repair single pages | `bash scripts/film/render.sh <id> patch p03 p07` |
| 12 | The owner watches it. Stop here and wait | – |

Drawing is most of the work. For Poka Yoke, rendering the 12 minutes took about an hour, the sound a few minutes.
`npm run check` complains about missing voice files of other lessons on a new computer; that is normal.

### `film.json` of a remake

```json
{
  "id": "stlive",
  "data": "st",
  "audio": "st",
  "entry": "src/lessons/stlive/StarterLive.tsx",
  "comp": "StarterLive",
  "module": "film_starter",
  "names": "Mina, café",
  "dip": true
}
```

| Key | Meaning |
|---|---|
| `data` | the old lesson: its texts, timing and word times are used. `temp`, `queue` and `import` refuse to work on a remake, so the old voice can't be harmed |
| `audio` | the folder with the clips in `public/audio/`. Leave it out when it is the same as `data`. It must be the same name as `id` inside `DATA` in the main file |
| `entry` | the lesson registers itself, `src/Root.tsx` stays untouched |
| `module` | the script file of the old lesson in `narration/` (Poka Yoke: `poka_yoke`) |
| `dip` | effects go 8 dB under the voice while it speaks |

### The voice clips
They are not in git (public repository). With the owner's Drive on the computer, one command gets them back:

```bash
python scripts/film/voice_clips.py <old id> --check     # only looks
python scripts/film/voice_clips.py <old id>             # writes public/audio/<old id>/
```

A page was often recorded more than once. The tool compares every recording on Drive (`FFIQ_voice/output/`, also `_archive/`) with the
finished video, takes the one that is really heard there, and puts it at exactly the same moment. All 21 clips must be found.
**Don't use `import_clones.py` for this:** it would change the timing, and the other languages would no longer fit.

---

## 3. The drawing kit

`src/lessons/filmkit/`. Everything is our own code drawing, no pictures from elsewhere, no AI pictures.

| File | Gives you |
|---|---|
| `people.tsx` | the cast `CAST`, moods, heads that turn, eyes, hands (`ease`, `hold`, `open`, `grip`, `point`, `flat`), natural arms and legs (`NArm`, `NLeg`) |
| `kit.tsx` | **start here:** `camera`, `World`, `Act`, `Folk`, `go`, `Bay`, `Table`, `Mon` (screen), `Stack` (signal lamp), `Beam`, `Gun` (scanner), `Gate`, `Carton`, `Paper`, `Bars`, `Thread`, `Mark` (✓ ✗), `Ask` (?), `Burst`, the page `FilmPg` and the quiz `FilmQuiz` |
| `parts.tsx` | `Badge`, `Ic`, `pop`, `lin`, `sp`, plug and socket, circuit board, clamp, the factory from outside, `drive` (a screwdriver going from screw to screw) |
| `art.tsx` | the hall, belt, recorder, screwdriver, coins, sparks, light |
| `smooth.tsx` | `smooth(Scene)`: turns a hand or head that jumps into a short movement |

Sounds: `python narration/make_filmkit_sfx.py` makes `pk_belt`, `pk_whirr`, `pk_clunk`, `pk_gate`, `pk_latch`, `pk_paper`, `pk_zap`, `pk_low`,
`pk_blip`, `pk_shimmer`, `pk_rewind`, `pk_coins`. Use them at 0.14–0.20.

**People**

```tsx
<Folk who="arif" {...go(f, 1.45, 1, [40, -600], [90, 0])}      // walks from x = -600 to 0 between frames 40 and 90
      mood={moods(f, [0, "calm"], [120, "surprise"])}            // calm happy focus surprise worry tired sad
      turn={0.5} gaze={[0.8, 0.9]}                               // head and eyes: -1 .. 1, right and down
      R={[140, 700, "grip", 20]}                                 // right hand: x, y, shape, angle
      sit={0} />                                                 // 1 = sits, seat = height of the chair
```

`Folk` is a whole person on the floor. `Act` is a person behind a bench or belt: draw `part="body"` first, then the work,
then `part="arms"`, so the hands lie on top of the work.

### Hands, arms and legs
The owner sent a sample back for this (27 December 2026): knees always bent, elbows out like cup handles, fists, shoes like dark blobs.
Since then the kit draws natural limbs. **Every `Folk` and `Act` has them, you don't switch anything on:**

| | How it looks | You write |
|---|---|---|
| Standing | straight legs, arms beside the body, open relaxed hands | nothing: leave `L` and `R` out |
| Walking | knees and arms swing by themselves | `{...go(...)}` |
| Sitting | hands on the lap | `sit={1}` |
| Holding a tray or plate | fingers under it, thumbs on top | `L={[x, y, "hold", -8]} R={[x, y, "hold", 188]} carry={<Tray />}` |
| Using a tool or a handle | a closed hand | `"grip"` |
| Explaining, asking | open hands, a little away from the body | `"open"`, y about 610 |

- **Leave a hand alone when it has nothing to do.** A fist in front of the belly looks wrong.
- `carry` is drawn in body units: (0, 0) is the chest, the belt line is about y = 99. Hands (`L`, `R`) are in world units.
  For a tray: hands at y = 740 and about 60 left and right of the person, the rim of the tray in `carry` at y = 70, 46 wide to each side.
- **Own figures** (guests, patients, other clothes): use `NLeg`, `NArm` and `REST` from `people.tsx`. Don't draw limbs again.
- `Act` (a person behind a bench) has the same arms. Its hands lie flat on the bench unless you say something else.
- People who come through a door: let them walk in from behind the door post. Half-transparent people look like ghosts.
- **Look before you send:** full-size close-ups of somebody standing, walking, sitting and holding something. On a small sheet you don't see it.

**Another workplace** (hospital, hotel, office): `World` without `belt`, and your own few things in front of the hall, like the
lamps, tables and counter of the café in `stlive/part1.tsx`. Coats are the kit's; new clothes go into `CAST`.

---

## 4. How to build a scene

Open `src/lessons/stlive/part1.tsx` next to this. Every scene has the same four parts, in this order:

1. **Cues.** `const leg = c("the leg gives")` is the frame where the voice says these words. Everything hangs on cues; no frame numbers for
   anything the voice talks about.
2. **Camera.** `camera(f, [frame, x, y, zoom], ...)`. 5–12 points a page, 20–40 frames for a move, and rest while something is
   explained. Zoom: 0.6 the whole line, 1.0–1.3 people, 2–6 one detail.
3. **Who is where and feels what**, as above.
4. **What happens** to the thing: it wobbles, breaks, is repaired.

### The recipe of a page
- Before drawing, write the page as a tiny story: *who wants what, what goes wrong, what changes.* If nothing changes, find a better idea.
- **First second:** somebody or something is already there.
- **Every sentence:** one thing moves, and somebody reacts to it. The face tells the viewer how to feel.
- Eyes go to the important thing a moment **before** it happens. The viewer follows the eyes.
- Show the effect, not a symbol for it: the plug that doesn't fit is better than a red cross.
- Numbers in the script become things: 18 recorders, nine calendar days, four coins.
- **Last seconds:** the question at the end belongs to the viewer. People look out of the picture, `gaze={[0, 0]}`.

### Places on the screen
- The camera's x lands at **1130** on the screen, its y at 590. Screen x = 1130 + zoom × (x − camera x).
- Text boxes live at the left, up to about x = 690 (long ones 890). **Keep faces right of x = 830**, and wide rows right of 930.
- The title sits at the top left, the page number at the top right: no signs behind them.
- Text drawn in the picture: a few words, 28 or more in size, 60 pixels from every edge.
- `Folk` on the floor: y = 930. Belt edge: y = 812. Colours only from the theme.

### Names the tools look for
`Opening`, `Ending`, `S01`, `S02` … in `part1.tsx`, `part2.tsx` …. In the main file wrap each scene: `smooth(S01)`. In part files import
`useF as useCurrentFrame` from `filmkit/smooth`, or smoothing does nothing.

---

## 5. Checks

| Check | Command | What it finds |
|---|---|---|
| Cues | `node scripts/film/sheets.mjs <id>` | words that are not in the script |
| Movements | `node scripts/film/moves.mjs <id>` | crashes; movements that run backwards because two cues are too close. Whole lesson in seconds |
| No subtitles | look at the lower edge of a few finished pictures | text lines drawn on the video. There must be none |
| **Look** | `node scripts/film/sheets.mjs <id> p03`, or one moment: `p03@250` | everything a tool can't see |
| Hands and legs | `node scripts/film/sheets.mjs <id> p03@250`, then zoom in | bent knees, fists, elbows that stick out, a hand that holds nothing |
| Finished file | `bash scripts/film/render.sh <id> check` | length, black, frozen, flashes, loudness, each voice clip on time. Must say `ALL GOOD` |
| Jumps | `python scripts/film/jumps.py <id>` | a hand, box or camera that moves in one frame. Look at `out/<id>/qc/*_jumps.jpg`; blinking lamps and counters are fine |
| Same moments | `python scripts/film/sync.py <id> <old video.mp4>` | must say `SAME MOMENTS`, or the other languages no longer fit |

**Look at the moments between the cues too.** Half of our faults were in the middle of a camera move.

Tidying up code without changing the picture: run `moves.mjs` before and after. The same fingerprint for a page = the same picture.

Poka Yoke passed with 21,569 frames, −14.0 LUFS, peak −1.5 dB, every page 0.000 s off the old voice.

---

## 6. Mistakes we made, so you don't

| What happened | What we do now |
|---|---|
| Text boxes covered faces | people right of x = 830; look at the moment when all boxes are there |
| The owner didn't like the hands and legs: bent knees, fists, elbows like cup handles | natural limbs in the kit, see "Hands, arms and legs" in section 3 |
| A big title lay over a sign | start the page with the camera a little lower or to the side |
| Hands jumped when a person changed what they do | `smooth()` around every scene |
| Two spoken words were closer together than the movement between them: a plug jumped back | `moves.mjs` |
| The same person stood in the picture twice during a fast camera move | give each place on a page its own people |
| People and boxes popped up inside the picture | they walk in from outside, or fade in over 12 frames |
| A head was cut off in a close-up | zoom 1.6 at most when a standing person must be seen whole |
| People in the example lesson popped into the picture in one frame; seen only by `jumps.py` | fade in with `o={ramp(f, start, 18)}`, or walk in |
| Signs slid across the title while the camera moved | fade them out before the camera leaves |
| New effects were louder than the voice (the cloned voice is recorded softly) | the kit's sounds are made at half level, and `dip` |
| The sync check said 0.04 s off, but it was the music | the check listens without the low tones |
| Rendering one long file: a fault at the end cost everything | small pieces, finished ones are kept, `patch` for single pages |

---

## 7. How to make the next one better

Ideas, not tested yet. Try one or two per lesson and write here what the owner said.

- **Hands that really hold:** more close-ups of hands doing the work, zoom 2–3.
- **Talk between people:** two people look at each other and nod while the voice tells what they decide.
- **The place gets better during the lesson:** dark and red at the start, tidy and green at the end. The last picture repeats the first.
- **Sound of the place** at 0.05 under everything: a hall, a café, a corridor.
- **Other workplaces:** one page of a lesson in a hospital, hotel or office. The course is for every field.
- **New things for the kit:** draw a thing once, well, and move it from the lesson to `filmkit/`. The next lesson gets faster and richer.

---

## 8. The A–Z work list

The owner wants all 26 lessons like the Poka Yoke film. **Do them one at a time, starting with A,** and let the owner watch each one.
Tick a lesson off here and push the guide when the owner has said yes, so that the next chat or computer knows where to go on.

| | Lesson (`comp` of the old video) | `data` | `module` | Film |
|---|---|---|---|---|
| A | A3ProblemSolving | `a3` | `a3_problem_solving` |  |
| B | BurnDownChart | `bd` | `burn_down_chart` |  |
| C | CycleTimeStudy | `ct` | `cycle_time_study` |  |
| D | DesignThinking | `dt` | `design_thinking` |  |
| E | EliminationOfWaste | `ew` | `elimination_of_waste` |  |
| F | FMEA | `fm` | `fmea` |  |
| G | Gemba | `gb` | `gemba` |  |
| H | Hancho | `hc` | `hancho` |  |
| I | Ishikawa | `ik` | `ishikawa` |  |
| J | Jidoka | `jd` | `jidoka` |  |
| K | Kaizen | `kz` | `kaizen` |  |
| L | LowCostAutomation | `lc` | `low_cost_automation` |  |
| M | MudaMuraMuri | `mm` | `muda_mura_muri` |  |
| N | NextInspection | `ni` | `next_inspection` |  |
| O | OnePointLesson | `op` | `one_point_lesson` |  |
| P | PokaYoke | `pk` | `poka_yoke` | **done**, approved: `src/lessons/pkfilm/` |
| Q | QRQC | `qr` | `qrqc` |  |
| R | RootCauseAnalysis | `rc` | `root_cause` |  |
| S | SkillMatrix | `sk` | `skill_matrix` |  |
| T | TaktTime | `tt` | `takt_time` |  |
| U | UniformProduction | `up` | `uniform_production` |  |
| V | ValueStreamMapping | `vs` | `value_stream` |  |
| W | WhyWhy | `ww` | `why_why` |  |
| X | XMatrix | `xm` | `x_matrix` |  |
| Y | Yamazumi | `yz` | `yamazumi` |  |
| Z | ZeroDefects | `zd` | `zero_defects` |  |

- Name of a remake: the old id + `film` (`a3film`), folder `src/lessons/a3film/`, `comp` for example `A3Film`.
- Read the old lesson first: `narration/<module>.py`. Its characters, product and numbers must stay the same, because the voice names them.
- **The best example is the Poka Yoke film**, `src/lessons/pkfilm/`: read `full.tsx`, then `a.tsx`, `b.tsx`, `c.tsx` next to the finished video.
  Its people are older too (`pkfilm/people.tsx`: bent knees, fists): **always take people from `filmkit/`.**
  It is older than `stlive`: its scenes are called `P01`, `Open2` … and `sheets.mjs` finds no cues there. Copy the *structure* from `stlive`
  and the *ideas* from Poka Yoke. `scenes.tsx` and `PokaYokeFilm.tsx` are the first sample, not the final film.
- Voice clips: checked on 26 December 2026. all 26 lessons can be restored. 25 of them straight from the owner's Drive.
  Y (Yamazumi) also needs an early version of this project. Run from `course_video/`:
  `mkdir -p out/yz_old && git -C .. archive fb42f5c course_video/public/audio/yz | tar -x -C out/yz_old`, then
  `python scripts/film/voice_clips.py yz --from out/yz_old/course_video/public/audio/yz`.
- This repository is public. The owner allowed the scenes of the Poka Yoke film here. **Ask before publishing the scenes of another lesson.**
- The other languages: the voice tracks stay valid because every word keeps its moment. `sync.py` must say `SAME MOMENTS`.

---

## 9. Starter prompt for a new chat

> Read `CLAUDE.md`, then `course_video/docs/FILM_REMAKE_GUIDE.md` and `FILM_LESSON_GUIDE.md`, and follow them exactly. First set up this
> computer and build the example `stlive` until it says ALL GOOD. Then remake the lesson **<LESSON>** as a living film, in the
> style and quality of the Poka Yoke film or better: same voice, same words, same timing, as little text as possible, no subtitles drawn on the video. Draw one page first
> and show it to me as a short video before you draw the rest. Look at your own pictures and run every check in section 5. Give me the
> finished video as a new file, don't overwrite anything, and wait for my yes before you start another lesson. Answer me in
> short, plain words.
