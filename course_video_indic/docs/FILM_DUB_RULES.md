# Translating a film lesson

For whoever (person or Claude) writes `out/<id>_tr/bl_<lang>.txt`. The voice reads these lines and the
subtitles show them, over the unchanged English picture. Fill in the two lines marked ▶ for each lesson.

▶ **This lesson:** what it is about, its tone, what must never be said stronger than in the English.
▶ **Names and special words:** how each one is written and spoken in the language.

## The file
- `python tools/film_dub.py <id> src` writes the English lines: `key|text`.
- Write the same keys, in the same order, one line each: `key|translation`. Nothing else in the file.
- **One sentence for every English sentence, in the same order.** Each sentence is placed where the
  English one starts, so the picture fits the words. `film_dub.py <id> check <lang>` counts them.

## Meaning
- Keep every number, date and unit. Digits are fine if the voice reads them well.
- Do not add, drop or strengthen a fact. "May have", "the investigators said" stay exactly as careful.
- Keep every question to the viewer: they keep people watching.
- What the picture shows in English (labels, signs): stay close enough to recognise it.

## Voice and style
- A warm, clear teacher speaking to working adults in any field: factory, hospital, hotel, office, bank.
- Natural **spoken** language, as a good local trainer says it, never word for word. Use the polite "you"
  that adult training uses (vous, Sie, आप, usted or tú by region …). Respect every language and its people.
- Terms: the word local quality trainers really use. An English loanword in the local script is fine.
- Outside Latin-letter languages, write letters the way they are spoken (Hindi: एफ-एम-ई-ए). A word that must
  stay Latin in the subtitle needs a voice form: `out/<id>_tr/voice_forms.json`.

## Length: the rule that costs the most work
The line has to fit the English time. The voice may be read at most **14% faster**; `film_dub.py <id> fit <lang>`
names every line over that. Shorten the wording, never the meaning, and write tight from the start:

| Language | Length to aim for, against the English |
|---|---|
| Hindi, Marathi | short words, drop fillers: they run 10–15% long when spoken |
| German | runs about 15% long: tight sentences |
| Egyptian Arabic | at most 0.80–0.85 of the characters |
| Indonesian | at most 0.95 |
| Swahili | at most 1.0 |
| Japanese | at most about 0.44 of the characters |
| Others | at most 1.05 |

## Punctuation the tools need
- End sentences with `.` `?` `!`. Hindi and Bengali use `।`.
- Chinese and Japanese: a space after every `。` `，` `、`, and 4–20 characters between two marks.
- Urdu and Arabic: write `.` `,` `?`; the tools turn them into `۔` `،` `؟` where the language needs it.

## Before the voice is made
1. A second, independent reader translates the text back into English **without seeing the original** and compares.
   This regularly finds wrong prices and reversed meanings.
2. `film_dub.py <id> check <lang>`: no missing line, no Latin word without a voice form, equal sentence counts.
3. Every voice is female. The voices are in `tools/translate_lesson.py` (`LANGS`).
