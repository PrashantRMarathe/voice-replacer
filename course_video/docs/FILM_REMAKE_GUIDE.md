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
[7 Better next time](#7-how-to-make-the-next-one-better) · [8 Starter prompt](#8-starter-prompt-for-a-new-chat)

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
3. No subtitles in the picture for film lessons (`FILM_LESSON_GUIDE.md`). The first Poka Yoke film still has them, like the
   old lesson; the owner has not said yet which is better. One switch: `CAPTIONS` in the lesson's main file.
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
They are not in git (public repository). Look for them in this order:

1. `public/audio/<old id>/` on the computer that made the lesson.
2. The recordings on the owner's Drive: `FFIQ_voice/output/<module>/`. Import them with
   `python narration/import_clones.py <module> "<that folder>"`. **Then look at `git diff`:** if `timings.json` or `words.json`
   changed, the video on Drive was made from other clips. Restore the two files and use way 3.
3. Cut them out of the old **voice-only** video (`<Lesson>Dub.mp4`):
   `python scripts/film/voice_from_video.py <id> <Dub.mp4> <old video.mp4>`. It finds every clip by listening, and says so when
   a page was voiced again later. Take those from way 2.

---

## 3. The drawing kit

`src/lessons/filmkit/`. Everything is our own code drawing, no pictures from elsewhere, no AI pictures.

| File | Gives you |
|---|---|
| `people.tsx` | the cast `CAST`, moods, heads that turn, eyes, hands (`open`, `grip`, `point`, `flat`), arms with real elbows |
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
| **Look** | `node scripts/film/sheets.mjs <id> p03`, or one moment: `p03@250` | everything a tool can't see |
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

## 8. Starter prompt for a new chat

> Read `CLAUDE.md`, then `course_video/docs/FILM_REMAKE_GUIDE.md` and `FILM_LESSON_GUIDE.md`, and follow them exactly. First set up this
> computer and build the example `stlive` until it says ALL GOOD. Then remake the lesson **<LESSON>** as a living film, in the
> style and quality of the Poka Yoke film or better: same voice, same words, same timing, as little text as possible. Draw one page first
> and show it to me as a short video before you draw the rest. Look at your own pictures and run every check in section 5. Give me the
> finished video as a new file, don't overwrite anything, and wait for my yes before you start another lesson. Answer me in
> short, plain words.
