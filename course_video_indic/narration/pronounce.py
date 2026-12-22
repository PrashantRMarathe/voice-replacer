"""Voice-only respellings, one list per language, shared by every lesson.

The screen and captions keep the correct spelling; only the text sent to the voice
changes. Add a word here when the user hears it said wrong, then re-voice the clips
that contain it (tools/revoice.py). tools/say_words.py makes the listening sample.
"""
import re
import unicodedata

PRON = {
    "hi": {
        # Swara says the nukta form oddly; the user picked the plain form (31 Oct 2026)
        "ज़रूरी": "जरूरी",
        # the user picked sample 4 of each (31 Oct 2026)
        "जाना-पहचान": "जाना पेहचान",
        "पहचान": "पेहचान",
        # the one word the user wanted in English letters, so Swara says it the English way
        "विज़ुअल": "visual",
    },
    "es": {
        # English shop-floor words Mexican plants use as they are; respelled so Dalia says
        # them the English way (proposed 17 Nov 2026, waiting for the user's word-sample check)
        "fixture": "fíkstur", "firmware": "férmuer", "Firmware": "Férmuer",
        "bypass": "báipas", "Bypass": "Báipas",
    },
}
# English terms stay in each lesson's SPOKEN (native-script forms): the user compared
# English-letter forms (S-O-P, A-three) in Swara's voice and found the old way better.

# words the voice may read in English letters (lint flags any other English left in)
LATIN_OK = {"hi": {"visual"}}


CJK = ("zh", "ja")
# Chinese/Japanese scripts put a space after every 。，、 so each clause is one caption "word";
# the voice gets the text without those spaces (a space can make it pause mid-phrase)
_CJK_SPACE = re.compile(r"(?<=[　-ヿ㐀-鿿＀-￯])\s+|\s+(?=[　-ヿ㐀-鿿＀-￯])")


def fix(text: str, lang: str) -> str:
    if lang in CJK:
        text = _CJK_SPACE.sub("", text)
    if lang == "ur":  # ur-PK-UzmaNeural returns no audio for a sentence ending in Latin . or ? (28 Nov 2026)
        text = re.sub(r"(?<!\d)\.(?!\d)", "۔", text).replace("?", "؟")
        text = re.sub(r",(?!\d)", "،", text)
    for word, spoken in PRON.get(lang, {}).items():
        # NFC keeps the scripts' nukta as two code points (ज + ़) whichever way it was typed here
        word, spoken = unicodedata.normalize("NFC", word), unicodedata.normalize("NFC", spoken)
        text = re.sub(rf"(?<!\w){re.escape(word)}", spoken, text)
    return text
