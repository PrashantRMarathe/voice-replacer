# 🎬 The film lesson guide

How we made *The Concorde Lesson*: a 39-minute animated film about one true event, in the course owner's
cloned voice. The owner's verdict: "this was the best", so **this is the standard for new videos**.
Follow this page from top to bottom and you get the same result on another computer, with another account.

**For the pictures also read `FILM_REMAKE_GUIDE.md`:** the newer, livelier way of drawing (Poka Yoke film), and how to give an
older lesson new pictures while its voice stays.

Everything here was measured on the real job (December 2026). Where something is only an idea, it says so.

**Contents:** [1 What it is](#1-what-a-film-lesson-is) · [2 New computer](#2-setting-up-a-new-computer) ·
[3 The whole job](#3-the-whole-job-on-one-page) · [4 Story and facts](#4-story-and-facts) · [5 Script](#5-the-script) ·
[6 Scenes](#6-drawing-the-scenes) · [7 Voice](#7-the-voice) · [8 Sound](#8-the-sound) · [9 Render](#9-render-and-join) ·
[10 Checks](#10-checks-before-the-owner-sees-it) · [11 Small fixes](#11-small-fixes-after-the-render) ·
[12 Languages](#12-the-other-languages) · [13 Mistakes](#13-mistakes-we-made-so-you-dont) ·
[14 Better next time](#14-how-to-make-the-next-one-better) · [15 Starter prompt](#15-starter-prompt-for-a-new-chat)

---

## 1. What a film lesson is

| | A–Z lesson (the older style) | **Film lesson (this guide)** |
|---|---|---|
| Picture | boxes on the left, a small drawing on the right | **a drawn scene fills the whole screen**, a few boxes on a soft dark edge |
| Timing | boxes appear with the voice | **every movement** starts on the spoken word it belongs to |
| Story | one example | one true event + one invented everyday workplace that shows the same pattern |
| Length | 5–10 min | any; Concorde is 39:26 |
| Subtitles | drawn in the picture | **none in the picture**; a separate `.srt` |

What made Concorde work, in numbers:

- 56 pages in 7 parts, 6 quizzes, an opening and an ending: 70 voice clips, 4,655 words.
- 66–85 words a page (about 30–35 seconds), sentences of 7.7 words on average, never over 18.
- 289 moments in 58 scenes tied to spoken words. Nothing was timed by hand.
- 91 questions to the viewer. More than half the pages end with one.
- 406 sounds, all quiet, all made by our own scripts.

### The owner's standing choices
Don't ask about these again. Change them only when the owner says so.

1. **English first.** The owner watches the English video and says yes. Only then start other languages.
2. English = the owner's cloned voice, made in Colab. Other languages = Microsoft voices. **Every voice is female.**
3. **Never draw subtitles on the video**, not even one line. Only a separate `.srt`.
4. Loudness −14 LUFS. No voice read faster than 1.14×.
5. One video file with every language inside: 21 voices and 21 subtitle tracks, English first.
6. Short answers in plain words. The owner can't judge other languages, so the checks are your job.
7. Lesson scripts of paid lessons stay off GitHub unless the owner says otherwise: **this repository is public.**

---

## 2. Setting up a new computer

### Programs

| What | Version we used | Notes |
|---|---|---|
| Node.js | 24.14 | 22.18 or newer (the scripts load `.ts` files directly) |
| Python | 3.10 | |
| ffmpeg + ffprobe | 9.0 | must be on the PATH |
| Git with Git Bash | any recent | the `.sh` scripts run in Git Bash, not in WSL |
| Google Drive for desktop | | signed in with the account used in Colab |

A graphics chip makes the picture twice as fast. Keep 10 GB of disk free for a 40-minute film.

### Get the project

```bash
git clone https://github.com/PrashantRMarathe/voice-replacer.git
cd voice-replacer/course_video
npm ci
pip install edge-tts==7.3.1 numpy pillow
python -m venv ../.venv && ../.venv/Scripts/python -m pip install faster-whisper   # the listening check

# sound files are not in git: make them again (always the same result)
python narration/make_music.py && python narration/make_demo_sfx.py && python narration/make_film_sfx.py && python narration/make_filmkit_sfx.py
```

### Prove that it works
The repository holds a small complete lesson, *The Loose Screw* (id `st`, 2 minutes). Build it before anything else:

```bash
python narration/film.py st temp                 # temporary voice, 1 minute
bash scripts/film/render.sh st all               # sound, picture, join, checks: about 5 minutes
```

It must end with `ALL GOOD`, and `out/StarterFilm.mp4` must look and sound right.
If the picture fails, try `GL=swangle` (no graphics chip) or `WORKERS=2` (weaker computer) in front of `bash`.

`npm run check` will report missing sound files of the older A–Z lessons on a new computer. That is normal: their
voices are not in git. For a film lesson use `npx tsc --noEmit -p .` and the check commands of this guide.

### What is not in git, and where it is

| What | Where |
|---|---|
| `voice_reference_A.wav`, the approved voice | owner's Drive, `FFIQ_voice/`. MD5 `b57f89e392e2f589bdfd0eacfba8c443`. **Without this file you can't make the same voice.** |
| Cloned voice clips of a lesson | Drive `FFIQ_voice/output/<module>/`; imported copies in `public/audio/<id>/` |
| Finished videos | `out/` on the computer, Drive `FFIQ_voice/final/` and `FFIQ_indic/final/dub/` |
| Script and scenes of a paid lesson | on the owner's computer, unless the owner chose to publish them |

**Another Google account?** Copy the folder `FFIQ_voice` (with `input/`, `output/`, `final/` and the voice file) to
that Drive. If Drive is not `G:`, set `FFIQ_VOICE_DIR` to the folder, and `FFIQ_DUB_DIR` for the finished languages.
The notebook `colab_clone_drive.ipynb` needs no change: it reads `MyDrive/FFIQ_voice`.

---

## 3. The whole job on one page

`<id>` = two or more letters for the lesson (`cc`, `st`). `<module>` = its script file in `narration/`.
Run everything from `course_video/`.

| # | Step | Command | Time for 39 min of video |
|---|---|---|---|
| 1 | Pick the event, check the facts | – | |
| 2 | Write the script | `python narration/film.py <id> check` | |
| 3 | Temporary voice, for timing | `python narration/film.py <id> temp` | a few minutes |
| 4 | Draw the scenes | `node scripts/film/sheets.mjs <id> p01 p02` | the biggest part of the work |
| 5 | Look for empty moments | `node scripts/film/scan.mjs <id> && python scripts/film/scan.py <id>` | a few minutes |
| 6 | Queue the real voice | `python narration/film.py <id> queue` | |
| 7 | **Owner:** open the notebook, *Run all* | Colab, T4 GPU | 28 min for 70 clips |
| 8 | Check and import the voice | `python narration/film.py <id> import` | 2 min |
| 9 | Look at all pages again | `node scripts/film/sheets.mjs <id> all` | the real voice moved everything |
| 10 | Build the video | `bash scripts/film/render.sh <id> all` | about 1 hour (sound 7 min, picture 45–50) |
| 11 | Listen and look | `hear.py`, `look.py` (section 10) | 10 min |
| 12 | **Owner watches the English video** | | |
| 13 | Other languages | section 12 | |

Steps 3–5 use the temporary voice, so the slow Colab step happens **once**, when the script is final.

### A new lesson from the starter

1. Copy `narration/film_starter.py` to `narration/<module>.py`. Set `ID`, `NAME` and the texts.
2. Copy `src/lessons/st/` to `src/lessons/<id>/`. Rename the component. Fill in `film.json`:
   `id`, `comp` (composition name), `module`, `names` (words the listening check should expect),
   `wide` (pages that draw their own text).
3. In the component: change the `captions/st` path, `LABEL`, the title and `CHAPTERS`.
4. Create an empty folder `src/captions/<id>/`, run step 3 of the table, then add the composition to `src/Root.tsx`.

---

## 4. Story and facts

### Someone else's film or video
Never put our voice over someone else's documentary: the picture belongs to its maker, and a new voice or a translation
doesn't change that. It needs written permission. So the film is **our own**: own words, own drawings, own music. Facts are free to use; a film's footage, text, order of scenes and drawings are not.

### Choosing the event
One real event with one clear question ("How can a strip of metal stop a Concorde?") and one lesson the viewer
can use tomorrow. Good events have an official report that anyone can read.

### Facts
1. Use the **primary source**: the investigators' report, not articles about it.
2. List every fact with its source at the top of the script file. One line each: number, date, source.
3. Check them **before the voice is made**. A wrong number after Colab costs a full round.
4. Keep the caution of the source: "the investigators said", "the best explanation". Say what was *not* a cause.
5. Never blame a person by name. Never show people being hurt. Concorde shows 113 lights, not a crash.
6. Note what you did not read or could not confirm.

### The second thread
Beside the true event runs an **invented** workplace: for Concorde, a planner at a pump factory. She meets the same
pattern in small: a cheap part, a missing drawing, a check that was skipped. It keeps a disaster story close to daily
work, for viewers in a factory, hospital, hotel or office. Rules:

- The viewer must be able to tell which thread is real. Keep names and numbers of the two apart.
- Write her numbers once, in the script header, and calculate them: 60 pumps × 3,000 = 180,000 rupees.

### The shape we used
Hook with a question → what happened → why, one question per part → who had seen it coming → what changed after →
three things to do → one action for today. Seven parts of 6–12 pages, 5–6 minutes each. A quiz at the end of a part.

---

## 5. The script

Style rules are in `PLAYBOOK.md` §4b. What matters most here:

- **60–90 words a page.** Longer pages feel slow; shorter ones give the scene no time.
- Sentences up to 18 words. Mix very short ones in. "It was a strip of metal."
- Speak to one person: "you", "your team". End many pages with a question the viewer can answer at work.
- Plain words. Explain a term the first time it comes.
- `points` = 3–5 boxes a page (2–3 on simple pages). Each one has a **cue**: words that are really in the script. The box appears there.
- `scene` = one line on what the picture shows. Write it together with the text, not after.
- A new part starts with "Part two. The strip." and then the words given as `until` in `CHAPTERS`.
- Quizzes: a real choice, four options, the right one not always in the same place. A page or two after the answer was taught.
- Words the voice reads wrongly go in `_SAY` as (pattern, spoken form). Look up a pronunciation, or ask the owner.

`film.py <id> check` shows style remarks and the expected length. Our cloned voice speaks about 126 words a
minute; with pauses and quizzes a 40-minute film needs about 4,700 words.

---

## 6. Drawing the scenes

The pictures are drawings in code (SVG in React, with Remotion). No stock pictures, no AI pictures, no 3D.

### The three files of the drawing kit (`src/lessons/cc/`)

| File | Gives you |
|---|---|
| `film.tsx` | the page itself (`FilmPage`), `Film`, `Svg`, `Sound`, and the timing helpers `ramp`, `ease`, `lerp`, `useCue` |
| `art.tsx` | big scenery: `Sky`, `Skyline`, `SideRunway`, `DeepRunway`, aircraft, `Txt`, the colours `C` and `K`, `mix` |
| `kit.tsx` | things and people: `Person`, `Leela`, `Operator`, `Room`, `Bench`, `Paper`, `Stamp`, `Bubble`, `Lens`, `Spot`, `Pill`, `Tag`, `Icon`, `Clock`, `Tyre`, `Fire`, `Pump`, `Bin`, `Ring`, `Car` |

Draw new objects in the lesson's own part files. If a second lesson needs one, move it to `kit.tsx`.

### A scene

```tsx
const S01: React.FC<ScP> = ({ at, ex, c }) => {
  const f = useCurrentFrame();
  const falls = c("the leg gives way");              // the frame where the voice says these words
  const p = ease(f, falls, falls + 12);              // 0 -> 1, smooth
  return <Svg><Room /><Chair x={1300} y={880} broken={p} /></Svg>;
};
```

- `at[i]` = the moment of box i, `ex` = of the example, `c("words")` = of any words in the script.
- **Never type a frame number for something the voice talks about.** When the voice changes, `c()` moves with it.
- `ramp(f, from, frames)` for things that appear, `ease(f, from, to)` for things that travel.
- Name scenes `S01`, `S02` …, `Opening`, `Ending`, in `part1.tsx`, `part2.tsx` …: the check tool finds them by name.

### What makes it look good
1. **One idea per picture.** One big thing in the middle of the free area, not five small ones.
2. The free area next to the boxes runs from x ≈ 740 to 1860, y ≈ 280 to 1000. Pages in `wide` use the full width.
3. Something moves on every sentence, but only one thing at a time. The rest stays calm.
4. Never open on an empty room. Someone or something is there from the first second.
5. Colours only from the theme: teal = good or active, red = danger, blue = example, grey = background. Dark navy behind.
6. Text on the picture: a few words, size 28 or more, at least 60 pixels from every edge.
7. A big idea gets the whole screen: `wide` pages, about one in ten.
8. The same object looks the same everywhere. The strip, the pump and Leela return in every part.
9. Hands and legs look natural: straight legs when standing, relaxed open hands, elbows close to the body. Take people from
   `filmkit/` (`FILM_REMAKE_GUIDE.md`, "Hands, arms and legs") and check them in a close-up.
10. People are calm and respectful. No cartoon faces in a serious moment.

### Look at it, don't guess

```bash
node scripts/film/sheets.mjs <id>                # every c("...") phrase must exist in the script
node scripts/film/sheets.mjs <id> p10 p11        # one picture per spoken cue -> out/<id>/sheets/p10.jpg
node scripts/film/sheets.mjs <id> p10@250        # one exact moment
```

Open every sheet and really look: text over text, a label in front of a face, something half outside the frame, a
moment that shows nothing. Draw 6–8 pages, look, fix, go on. Most of the quality comes from this loop.

---

## 7. The voice

Read `VOICE.md` once. In short: engine **F5-TTS 1.1.22**, voice file `voice_reference_A.wav`, seed 1019, never XTTS.

1. **Temporary voice:** `film.py <id> temp` (a female Microsoft voice). Only to time and draw. Never deliver it.
2. **Queue:** `film.py <id> queue` puts the texts on Drive.
3. **Owner's click:** open
   [the notebook in Colab](https://colab.research.google.com/github/PrashantRMarathe/voice-replacer/blob/main/colab_clone_drive.ipynb),
   *Runtime → Change runtime type → T4 GPU*, *Run all*, allow Drive. If it stops halfway, *Run all* again:
   finished clips are kept.
4. **Import:** `film.py <id> import`. It refuses a batch that is not F5, not from the approved voice file, too bright,
   or with an odd pace. `--check` only looks. It then sets the new timing from the real pauses in the voice.

Stop the Drive watcher (`watch_drive.py`) while a film lesson is in Colab: it only knows the A–Z lessons.
After the import `temp` refuses to run, so the real voice can't be overwritten by accident.

---

## 8. The sound

`bash scripts/film/render.sh <id> sound` does all of it:

1. The renderer **lists** every sound with its time and volume (`list_sounds.mjs`), in four parts at once.
2. `film.py mix` puts them together with numpy. Letting Remotion mix the sound of 39 minutes takes over 1.5 hours; this takes 7 minutes.
3. `film.py master` brings it to −14 LUFS with **one steady gain and a peak limiter**.

| Sound | Volume |
|---|---|
| Music (`music.mp3`, laid down once, repeats overlap by 6 s) | 0.07; fades in over 60 s, out over the last 90 s |
| Box appears | 0.22 |
| Part card | 0.20 |
| Short effect (metal, stamp) | about 0.20 |
| Long effect (engine, rumble, chords) | **0.06–0.13** |

The mix stops with an error when a page has its voice less than 5 dB above the background. Concorde measured 7 dB in
the middle. Fix: lower the long effects on that page.

It also writes `bed.wav`: the same sound without the voice. The other languages are laid over it.

New effects: add them to `make_film_sfx.py`. Made with numpy, so nobody else has rights to them.

---

## 9. Render and join

```bash
bash scripts/film/render.sh <id> all        # or one step: bundle, sound, picture, join, check
```

- The picture is made in **pieces of 3,000 frames**, four at a time. Every piece is tried up to three times.
  Did it stop? Run `picture` again: finished pieces are kept.
- `--gl=angle` uses the graphics chip: twice as fast, and the pictures are the same to the eye (SSIM 0.997).
- Keep the computer awake and plugged in, with the lid open. In `course_video_indic/tools/`, `run_awake.py` does the first part.
- **Never edit a `.sh` file while it is running.** Bash reads it as it goes and trips over the change.

Results: `out/<Comp>.mp4`, `out/<id>/<Comp>_en.srt`, and `out/<id>/picture.mp4` (no sound, for the languages).

---

## 10. Checks before the owner sees it

| Check | Command | Passes when |
|---|---|---|
| Length, black, frozen, flashes, silence, loudness, every clip on time | `render.sh <id> check` | `ALL GOOD` |
| The voice says what the script says | `../.venv/Scripts/python.exe scripts/film/hear.py <id>` | no missing or doubled words |
| Every page, three moments, large | `python scripts/film/look.py <id>` | you looked at every sheet |
| Facts | read the final script against the sources once more | nothing stronger than the source |

Claude can't watch or hear a film the way a person does; these checks stand in for that. Warmth, pace and feeling are
judged by the owner, so ask for exactly that when you hand it over.
Concorde passed with: 70,970 frames, no black and no silence, the worst clip 5 ms off, −14.2 LUFS, peak −1.4 dB.
The automatic checks found no layout faults; **looking** found two labels too near the edge.

Then give it to the owner and stop. Tell them what was checked, and wait for the yes.

---

## 11. Small fixes after the render

**A label or a drawing:** change the scene, then give the times:

```bash
bash scripts/film/render.sh <id> patch 10:47 27:02
```

Only the pieces with these moments are made again, joined and checked. Minutes, not an hour.
Give a time in every piece that shows the change: one piece is 100 seconds. Short films use smaller pieces.

**A sentence:** change the script, then `queue` (it sends only the changed clips), *Run all*, `import`, `render.sh <id> all`.
Every later page moves, so the whole picture is rendered again. That is why facts and wording are checked before Colab.

---

## 12. The other languages

Only after the owner's yes to the English video. The picture stays in English; voice and subtitles change.
Everything runs from `course_video_indic/`:

```bash
python tools/film_dub.py <id> src              # the English lines
# translate into out/<id>_tr/bl_<lang>.txt, rules: docs/FILM_DUB_RULES.md
python tools/film_dub.py <id> check es hi      # nothing missing, same number of sentences
python tools/film_dub.py <id> voice es hi      # Microsoft voices, free
python tools/film_dub.py <id> fit es hi        # which lines are too long (limit 1.14)
python tools/film_dub.py <id> track es hi      # voice over the music, -14 LUFS, subtitles
python tools/film_dub.py <id> pack             # one video with every language
python tools/film_dub.py <id> publish          # to Drive
```

In Git Bash put `PYTHONIOENCODING=utf8` in front, or non-Latin letters stop the program.

- The 21 codes: `en hi ta te mr kn bn ml es fr de ar zh pt id ur ru ja vi sw arz` (`arz` = Egyptian Arabic).
- **Sentences line up:** each one starts when its English sentence starts, so the voice fits the picture.
- Too long? `fit` names the lines. Shorten the text, record again. Only changed lines are recorded.
- Every translation gets a second, independent reader who translates it back without seeing the English.
- Vietnamese: the voice service refuses many sentences of the female voice HoaiMy. The tool then tries sentence by
  sentence. If some still fail, tell the owner. For an earlier video the owner chose: keep the female voice, leave those
  sentences silent, the subtitle still shows (`SKIP_OK` in `bl_dub.py`). `film_dub.py` has no such option yet.
  Worth testing first: the female voices `en-US-AvaMultilingualNeural` and `en-US-EmmaMultilingualNeural` never refused
  Vietnamese text in our try. How well they speak it is not checked.
- The packed video needs a player that can switch tracks, such as VLC. For YouTube, use the separate voice and subtitle files.

State of this tool: tested from start to finish on the starter lesson in Spanish and Hindi. Its parts come from the
tools that voiced 17 languages of Concorde and packed a 21-language video before.

---

## 13. Mistakes we made, so you don't

| What happened | What we do now |
|---|---|
| One of four long renders crashed near the end; its work was lost | small pieces, three tries, finished ones kept |
| Two renders at once disturbed each other | each worker has its own port and its own temp folder |
| Music got louder than the voice in long films | the renderer lists looping music once per loop: lay it down once |
| `loudnorm` made the quiet music pump up and down | one steady gain + limiter |
| A label touched the edge at 10:47 and 27:02; seen only in the finished film | `look.py`, and the 60-pixel rule |
| Changing two seconds meant a long render | `patch` |
| Pages opened on an empty background | `scan.mjs`, and rule 4 in section 6 |
| A script was edited while it was running and broke | wait, or copy it first |
| Hindi and German came out too long for the time | `fit` before `track`; write tight from the start |
| A picture sheet hung for minutes with the computer idle | every still has a time limit and is tried again (`STILL_SECONDS=60` on a slow computer) |
| The language mix could not open our 24-bit sound file | it is read through ffmpeg |
| On a new computer four parallel parts downloaded the drawing browser at the same time and crashed | `render.sh` fetches it once, before they start |
| Shell scripts broke after a fresh download on Windows | `.gitattributes` keeps their line endings |
| A true story is easy to find as someone else's film | make our own from the facts (section 4) |

---

## 14. How to make the next one better

Ideas, not tested yet. Try one or two per film, and compare with Concorde.

- **More depth:** slow camera moves and two or three background layers that shift against each other.
- **More sound from the place:** a quiet café, workshop or airport under the scene, at 0.05.
- **Test the first minute.** Show the owner the opening and one page before drawing the rest. It is the cheapest moment to change the style.
- **Bigger people** in the emotional moments: head and shoulders instead of the whole figure.
- **A return at the end:** the last picture repeats the first one, changed by what the viewer has learned.
- **Shorter cuts:** each part of 5–6 minutes already stands alone. It could be published as its own video.
- Write down what the owner liked and disliked in this guide after each film. That is how it keeps getting better.

---

## 15. Starter prompt for a new chat

> Read `CLAUDE.md`, then `course_video/docs/FILM_LESSON_GUIDE.md`, and follow it exactly. First set up this
> computer (section 2) and build the starter lesson until it says ALL GOOD. Then make a new film lesson about
> **<TOPIC OR EVENT>**, about **<N>** minutes long, in the style and quality of The Concorde Lesson or better.
> Check the facts in the primary source and list them with their sources. Show me the opening and one page before you
> draw the rest. Tell me when to click *Run all* in Colab. Give me the English video first and wait for my yes before
> you make other languages. Keep the script and my voice file off GitHub. Answer me in short, plain words.
