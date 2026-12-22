"""Make a Tamil/Telugu/Marathi/Kannada/Bengali/Malayalam/Spanish lesson from its Hindi one, so pages, visuals, icons and numbers stay identical.
Only the Hindi text is replaced; everything else is copied.

  python tools/translate_lesson.py dump    kaizen_hi            numbered Hindi strings -> stdout
  python tools/translate_lesson.py dump_en kaizen_hi            same numbers, the ENGLISH text at each place
                                                                (from ../course_video, read only; for es/fr/de)
  python tools/translate_lesson.py build   kaizen_hi ta file    file has "<n>|<translation>" lines

build stops without writing if a line is missing or a string's digits or English terms differ
from the Hindi. Latin-script languages (LATIN_SCRIPT: every word is Latin) check instead that each
English term of the Hindi line (SOP, Gemba, A3 ...) is still there, spelled the same, and that no
Indian script is left. It writes narration/<lesson>_<lang>.py and the component, and registers the
lesson in tools/gen_root.py (run that next, then lint, then tools/build_hindi.sh to voice it).
"""
import ast
import importlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "narration"))
sys.path.insert(0, str(ROOT / "tools"))
from lesson_terms import TERMS, GLOSSARY  # noqa: E402

LANGS = {"ta": ("Tamil", "ta-IN-PallaviNeural"), "te": ("Telugu", "te-IN-ShrutiNeural"),
         "mr": ("Marathi", "mr-IN-AarohiNeural"), "kn": ("Kannada", "kn-IN-SapnaNeural"),
         "bn": ("Bengali", "bn-IN-TanishaaNeural"), "ml": ("Malayalam", "ml-IN-SobhanaNeural"),
         "es": ("Spanish", "es-MX-DaliaNeural"), "fr": ("French", "fr-FR-DeniseNeural"),
         "de": ("German", "de-DE-KatjaNeural"),
         "ar": ("Arabic", "ar-SA-ZariyahNeural"),
         # world languages (27 Nov 2026): dub tracks only, translated from the ENGLISH (prep + build_dub)
         "zh": ("Chinese", "zh-CN-XiaoxiaoNeural"), "pt": ("Portuguese", "pt-BR-FranciscaNeural"),
         "id": ("Indonesian", "id-ID-GadisNeural"), "ur": ("Urdu", "ur-PK-UzmaNeural"),
         "ru": ("Russian", "ru-RU-SvetlanaNeural"), "ja": ("Japanese", "ja-JP-NanamiNeural"),
         "vi": ("Vietnamese", "vi-VN-HoaiMyNeural"), "sw": ("Swahili", "sw-KE-ZuriNeural"),
         "arz": ("Egyptian Arabic", "ar-EG-SalmaNeural")}
SAME_SCRIPT = {"mr"}  # Devanagari like Hindi: the "no Hindi left" checks cannot apply
LATIN_SCRIPT = {"es", "fr", "de", "pt", "id", "vi", "sw"}  # every word is Latin: check the English terms by name
# French/German write 4,8 and 12 000 (narrow no-break space) / 12.000: the check compares digits only
LOCAL_NUMBERS = {"fr", "de", "pt", "id", "vi", "ru"}
# Arabic: English terms stay Latin in the text (like the Indian languages) and say() voices them in
# Arabic letters; digits are Western, as in the Hindi. Only dub tracks: no Noto loader in indicFonts.ts
NO_FONT_LOADER = {"ar", "zh", "ja", "ur", "ru", "arz"}
# world languages: only the spoken lines are translated (prep -> build_dub); Chinese/Japanese/Russian
# may write a lean term in its local form (改善, кайдзен): lesson_terms.GLOSSARY
WORLD = {"zh", "pt", "id", "ur", "ru", "ja", "vi", "sw", "arz"}
CJK = {"zh", "ja"}
RTL_SRC = {"ur", "arz"}  # written with Latin , ? . like the Arabic scripts; fit_dub shows ، ؟ ۔
LOCAL_DIGITS = re.compile("\\d+(?:[.,\u202f]\\d+)*")
INDIC = re.compile("[ऀ-ॣ०-෿]")  # any Indian script (danda excluded), for LATIN_SCRIPT
DEVA = re.compile("[ऀ-ॣ०-ॿ]")  # Devanagari minus the danda । ॥ (Bengali uses it too)
TS_STR = re.compile(r'"((?:[^"\\\n]|\\.)*)"')
DIGITS = re.compile(r"\d+(?:[.,]\d+)*")
LATIN = re.compile(r"\d*[A-Za-z][A-Za-z0-9]*")
FSTRING_WORDS = {"स्टेशन": {"ta": "ஸ்டேஷன்", "te": "స్టేషన్", "mr": "स्टेशन", "kn": "ಸ್ಟೇಷನ್", "bn": "স্টেশন", "ml": "സ്റ്റേഷൻ", "es": "estación", "fr": "poste", "de": "Station", "ar": "المحطة",
                          "zh": "工位", "pt": "posto", "id": "stasiun", "ur": "اسٹیشن", "ru": "пост",
                          "ja": "工程", "vi": "trạm", "sw": "kituo", "arz": "المحطة"}}  # Hindi inside f"..." strings (Yamazumi)


def line_starts(src):
    starts, n = [0], 0
    for line in src.split("\n"):
        n += len(line.encode("utf-8")) + 1
        starts.append(n)
    return starts


def py_strings(src):
    """(start, end, value) in bytes for every Hindi string in the module, in source order."""
    tree, starts, out = ast.parse(src), line_starts(src), []
    doc = ast.get_docstring(tree, clean=False)
    spoken = next(n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "SPOKEN")
    skip = {id(n) for n in ast.walk(spoken)}
    for node in ast.walk(tree):
        if isinstance(node, ast.JoinedStr):  # words inside f-strings come from FSTRING_WORDS
            skip |= {id(n) for n in ast.walk(node)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and DEVA.search(node.value):
            if id(node) not in skip and node.value != doc:
                out.append((starts[node.lineno - 1] + node.col_offset,
                            starts[node.end_lineno - 1] + node.end_col_offset, node.value))
    return sorted(out)


def sources(mod_name):
    src = (ROOT / "narration" / f"{mod_name}.py").read_text(encoding="utf-8")
    lid = re.search(r'^ID = "(\w+)_hi"', src, re.M).group(1)
    tsx = next((ROOT / "src/lessons" / f"{lid}_hi").glob("*Hi.tsx"))
    return src, lid, tsx


def hindi_strings(mod_name):
    src, _, tsx = sources(mod_name)
    ts = [m.group(1) for m in TS_STR.finditer(tsx.read_text(encoding="utf-8")) if DEVA.search(m.group(1))]
    return [v for _, _, v in py_strings(src)] + ts


def wrap(text, indent):
    """A long string becomes implicit concatenation over several lines, like the Hindi modules."""
    if len(text) <= 88:
        return json.dumps(text, ensure_ascii=False)
    parts, cur = [], ""
    for w in text.split(" "):
        if cur and len(cur) + len(w) > 88:
            parts.append(cur)
            cur = ""
        cur += w + " "
    parts.append(cur[:-1])
    return ("\n" + " " * indent).join(json.dumps(p, ensure_ascii=False) for p in parts)


def term_count(term, text):
    return len(re.findall(rf"(?<![A-Za-z0-9]){re.escape(term)}(?![A-Za-z0-9])", text))


CJK_CHAR = re.compile("[぀-ヿ㐀-鿿豈-﫿]")
CJK_PUNCT = "。！？，、；："
OTHER_SCRIPT = {  # a world-language line must not carry another language's script
    "zh": re.compile("[぀-ヿЀ-ӿ؀-ۿ]"),   # no kana, Cyrillic, Arabic
    "ja": re.compile("[Ѐ-ӿ؀-ۿ]"),
    "ru": re.compile("[぀-鿿؀-ۿ]"),
    "ur": re.compile("[぀-鿿Ѐ-ӿ]"),
    "arz": re.compile("[぀-鿿Ѐ-ӿٹڈڑںھہے]"),  # no Urdu letters
}


def normalize_world(tr, lang):
    """House style of the source text, so translators can type naturally.
    zh/ja: full-width punctuation, one space after each mark (each clause is one caption "word"; the
    voice drops the spaces in pronounce.fix), no other spaces next to Han/kana.
    ur/arz: the Arabic-script marks become Latin , ? . (lesson_lib splits sentences on .!?; fit_dub
    shows ، ؟ ۔ again in the subtitles)."""
    tr = tr.strip()
    if lang in CJK:
        tr = re.sub(r"(?<=[^\x00-\x7f]),\s*", "，", tr)
        tr = re.sub(r"(?<=[^\x00-\x7f])\?\s*", "？", tr)
        tr = re.sub(r"(?<=[^\x00-\x7f])!\s*", "！", tr)
        tr = re.sub(r"(?<=[^\x00-\x7f])\.(?!\d)\s*", "。", tr)
        tr = tr.replace("(", "（").replace(")", "）")
        tr = re.sub(rf"\s*([{CJK_PUNCT}])\s*", r"\1 ", tr).strip()
        tr = re.sub(r"(?<=[぀-ヿ㐀-鿿（）「」])\s+(?=[぀-ヿ㐀-鿿（）「」])", "", tr)
        tr = re.sub(rf"([{CJK_PUNCT}])(?=\S)", r"\1 ", tr)  # a mark is always followed by a space
    if lang in RTL_SRC:
        tr = tr.replace("،", ",").replace("؟", "?").replace("۔", ".").replace("؛", ";")
        tr = re.sub(r"\s+([,?.;!])", r"\1", tr)
    return re.sub(r"\s{2,}", " ", tr)


def local_count(t, tr, lang):
    """How often term t is in the translation: as the English term, or as a GLOSSARY local form."""
    n = term_count(t, tr)
    low = tr.lower()
    for f in GLOSSARY.get(lang, {}).get(t, []):
        n += low.count(f.lower())
    return n


def check_world(hi, tr, n, lang):
    errs = []
    if lang in LOCAL_NUMBERS:
        got = Counter(re.sub(r"\D", "", d) for d in LOCAL_DIGITS.findall(tr))
        if Counter(re.sub(r"\D", "", d) for d in DIGITS.findall(hi)) != got:
            errs.append(f"{n}: digits differ: {DIGITS.findall(hi)} vs {LOCAL_DIGITS.findall(tr)}")
    elif Counter(DIGITS.findall(hi)) != Counter(DIGITS.findall(tr)):
        errs.append(f"{n}: digits differ: {DIGITS.findall(hi)} vs {DIGITS.findall(tr)}")
    # every English term of the Hindi line (TERMS keys + its Latin words) must be there, as the
    # English term or (zh/ja/ru) its glossary form; Latin languages: at least as often
    found = {t for t in TERMS[lang] if term_count(t, hi)}
    # a Latin word that is only part of a found term ("Poka" in "Poka Yoke") is checked as that term,
    # so a glossary form (防错) can stand for the whole term
    rest = LATIN.sub(" ", re.sub("|".join(re.escape(t) for t in sorted(found, key=len, reverse=True)), " ", hi))         if found else hi
    terms = sorted(found | (set(LATIN.findall(hi)) - {w for t in found for w in LATIN.findall(t)})
                   | set(LATIN.findall(rest)), key=len, reverse=True)
    for t in terms:
        want, got = term_count(t, hi), local_count(t, tr, lang)
        if got < want:
            local = GLOSSARY.get(lang, {}).get(t)
            errs.append(f"{n}: term {t!r} {want}x in the source, {got}x in the translation"
                        + (f" (write it as {t!r} or {' / '.join(local)})" if local else f" (keep {t!r} as written)"))
    if INDIC.search(tr) or DEVA.search(tr):
        errs.append(f"{n}: Indian script left in the translation")
    if lang not in LATIN_SCRIPT:
        # no English beyond the source's own Latin words (the voice would guess it)
        extra = sorted(set(LATIN.findall(tr)) - set(LATIN.findall(hi)) - {"Why", "X"})
        if extra:
            errs.append(f"{n}: Latin words not in the source: {extra} (write them in the language)")
        if lang in OTHER_SCRIPT and OTHER_SCRIPT[lang].search(tr):
            errs.append(f"{n}: wrong script in the translation")
    if lang in CJK and not CJK_CHAR.search(tr):
        errs.append(f"{n}: no Chinese/Japanese characters")
    return errs


def check(hi, tr, n, lang):
    if lang in WORLD:
        return check_world(hi, tr, n, lang)
    errs = []
    if lang in LOCAL_NUMBERS:
        # 4.8 -> 4,8 and 12,000 -> 12 000 / 12.000: compare the digits with the separators taken out
        got = Counter(re.sub(r"\D", "", d) for d in LOCAL_DIGITS.findall(tr))
        if Counter(re.sub(r"\D", "", d) for d in DIGITS.findall(hi)) != got:
            errs.append(f"{n}: digits differ: {DIGITS.findall(hi)} vs {LOCAL_DIGITS.findall(tr)}")
    elif Counter(DIGITS.findall(hi)) != Counter(DIGITS.findall(tr)):
        errs.append(f"{n}: digits differ: {DIGITS.findall(hi)} vs {DIGITS.findall(tr)}")
    if lang in LATIN_SCRIPT:
        # the Hindi line's Latin words are exactly its English terms; each must stay, same spelling
        # and count (a lone capital like "A" may also start a Spanish word, so only "at least" there)
        terms = sorted({t for t in TERMS[lang] if term_count(t, hi)} | set(LATIN.findall(hi)), key=len, reverse=True)
        for t in terms:
            # count inside longer terms too ("Poka Yoke" in "Poka Yokes"), the same way on both sides
            want, got = term_count(t, hi), term_count(t, tr)
            if got < want or (got > want and len(t) > 1):
                errs.append(f"{n}: English term {t!r} {want}x in the Hindi, {got}x in the translation")
        if INDIC.search(tr):
            errs.append(f"{n}: Indian script left in the translation")
        return errs
    if Counter(LATIN.findall(hi)) != Counter(LATIN.findall(tr)):
        errs.append(f"{n}: English differs: {LATIN.findall(hi)} vs {LATIN.findall(tr)}")
    if lang not in SAME_SCRIPT and DEVA.search(tr):
        errs.append(f"{n}: Hindi left in the translation")
    return errs


def read_lines(file):
    lines = {}
    for line in Path(file).read_text(encoding="utf-8-sig").splitlines():
        if line.strip() and not line.startswith("#"):
            k, _, v = line.partition("|")
            lines[int(k)] = v.rstrip()  # a leading space is meaningful (a suffix after a number)
    return lines


def build(mod_name, lang, file, lines=None, checked=None, register=True):
    src, lid, tsx = sources(mod_name)
    name, voice = LANGS[lang]
    hi = hindi_strings(mod_name)
    lines = read_lines(file) if lines is None else lines
    errs = [f"line {i} missing" for i in range(1, len(hi) + 1) if i not in lines]
    errs += [f"extra line {k}" for k in lines if not 1 <= k <= len(hi)]
    if not errs:
        for i, h in enumerate(hi, 1):
            if checked is None or i in checked:
                errs += check(h, lines[i], i, lang)
    if errs:
        sys.exit("NOT written:\n  " + "\n  ".join(errs))

    # module: replace each Hindi string in place, last first so the offsets stay valid
    b = src.encode("utf-8")
    strs = py_strings(src)
    for i, (s, e, _) in reversed(list(enumerate(strs, 1))):
        col = s - b.rfind(b"\n", 0, s) - 1
        b = b[:s] + wrap(lines[i], col).encode("utf-8") + b[e:]
    out = b.decode("utf-8")
    mod = importlib.import_module(mod_name)
    new_mod = f"{mod_name[:-3]}_{lang}"
    for en, hindi in mod.SPOKEN.items():
        if en not in TERMS[lang]:
            sys.exit(f"NOT written: add {en!r} to tools/lesson_terms.py")
        out = re.sub(rf'("{re.escape(en)}":\s*)"{re.escape(hindi)}"',
                     lambda m: m.group(1) + json.dumps(TERMS[lang][en], ensure_ascii=False), out)
    header = (f'"""{mod_name[:-3]} in {name}, made from the Hindi lesson with tools/translate_lesson.py:\n'
              f'same pages, visuals and numbers. Voice: Microsoft {name} neural female voice ({voice}).\n\n'
              f'  bash tools/build_hindi.sh {new_mod} --force     voice + level + sync\n"""')
    out = re.sub(r'\A""".*?"""', lambda _: header, out, count=1, flags=re.S)
    out = out.replace(f'ID = "{lid}_hi"', f'ID = "{lid}_{lang}"').replace(f'NAME = "{mod_name}"', f'NAME = "{new_mod}"')
    out = out.replace('LANG = "hi"', f'LANG = "{lang}"')
    for hindi, forms in FSTRING_WORDS.items():
        out = out.replace(hindi, forms[lang])
    out = re.sub(r"^VOICE = .*$", f'VOICE = "{voice}"   # female (user, 2 Nov 2026)', out, flags=re.M)
    out = out.replace(r'rf"\b{re.escape(en)}\b"', 'rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])"')
    out = out.replace('rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])"', 'rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])"')
    if lang not in SAME_SCRIPT:
        out = out.replace("Devanagari", f"{name} script")
    out = out.replace("Hindi", name).replace(f"from the {name} lesson", "from the Hindi lesson")
    m = lang not in SAME_SCRIPT and DEVA.search(out)
    if m:
        sys.exit("NOT written: Hindi left in the module near: " + out[max(0, m.start() - 60):m.start() + 60])

    # component: same order as the dump, after the module's strings
    t = tsx.read_text(encoding="utf-8")
    counter = iter(range(len(strs) + 1, len(hi) + 1))
    t = TS_STR.sub(lambda m: json.dumps(lines[next(counter)], ensure_ascii=False) if DEVA.search(m.group(1)) else m.group(0), t)
    comp = tsx.stem[:-2] + lang.capitalize()
    t = t.replace(tsx.stem, comp).replace(f"{lid}_hi", f"{lid}_{lang}").replace(mod_name, new_mod)
    t = t.replace('"hi"', f'"{lang}"').replace("_HI_DURATION", f"_{lang.upper()}_DURATION").replace("Hindi", name)
    t = re.sub(r"^// \w+ version of", f"// {name} version of", t, flags=re.M)
    if lang in LATIN_SCRIPT | NO_FONT_LOADER:  # Poppins/Inter (or the system Arabic font) draw it: no Noto loader
        t = t.replace('import { ensureIndicFont } from "../../indicFonts";\n', "")
        t = re.sub(r'^ *ensureIndicFont\("\w+"\);\n', "", t, flags=re.M)
    if lang not in SAME_SCRIPT and DEVA.search(t):
        sys.exit("NOT written: Hindi left in the component")
    dur = re.search(r"export const (\w+_DURATION)", t).group(1)

    (ROOT / "narration" / f"{new_mod}.py").write_text(out, encoding="utf-8")
    folder = ROOT / "src/lessons" / f"{lid}_{lang}"
    folder.mkdir(exist_ok=True)
    (folder / f"{comp}.tsx").write_text(t, encoding="utf-8")
    g = ROOT / "tools/gen_root.py"
    if not register:  # build_dub: lessons are registered in one go later (parallel translators)
        print(f"wrote {new_mod}.py and {comp}.tsx (not registered in gen_root.py)")
        return
    s = g.read_text(encoding="utf-8")
    entry = f'    ("{lid}_{lang}", "{comp}", "{dur}"),\n'
    if entry not in s:
        g.write_text(s.replace("]\n# A lesson joins Root", entry + "]\n# A lesson joins Root", 1), encoding="utf-8")
    print(f"wrote {new_mod}.py and {comp}.tsx")


ENGLISH = ROOT.parent / "course_video"  # READ ONLY: never written from here


def literals(path):
    """Top-level assignments of a module that are plain literals (PAGES, VISUALS, QUIZZES ...)."""
    out = {}
    for n in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name):
            try:
                out[n.targets[0].id] = ast.literal_eval(n.value)
            except ValueError:
                pass
    return out


def keyed_strings(tsx_text):
    """(key, k-th time that key appears) -> string, for the `key: "text"` pairs of a component."""
    seen, out = Counter(), {}
    for m in re.finditer(r'(\w+): "((?:[^"\\\n]|\\.)*)"', tsx_text):
        seen[m.group(1)] += 1
        out[(m.group(1), seen[m.group(1)])] = m.group(2)
    return out


def english_strings(mod_name):
    """The English text at the place of each dumped Hindi string ("??" where none was found)."""
    src, lid, tsx = sources(mod_name)
    en_mod = next(f for f in (ENGLISH / "narration").glob("*.py")
                  if re.search(rf'^ID = "{lid}"', f.read_text(encoding="utf-8"), re.M))
    H, E = literals(ROOT / "narration" / f"{mod_name}.py"), literals(en_mod)
    pairs = {}  # Hindi string -> English strings at its places, in source order (a string can repeat)

    def walk(h, e):
        if isinstance(h, str):
            if DEVA.search(h):
                pairs.setdefault(h, []).append(e if isinstance(e, str) else None)
        elif isinstance(h, (list, tuple)):
            for i, x in enumerate(h):
                walk(x, e[i] if isinstance(e, (list, tuple)) and i < len(e) else None)
        elif isinstance(h, dict):
            for k, x in h.items():
                walk(x, e.get(k) if isinstance(e, dict) else None)
    for k in H:
        if k != "SPOKEN":
            walk(H[k], E.get(k))
    en_tsx = keyed_strings((ENGLISH / "src/lessons" / lid / f"{tsx.stem[:-2]}.tsx").read_text(encoding="utf-8"))
    hi_tsx = {v: k for k, v in keyed_strings(tsx.read_text(encoding="utf-8")).items()}
    py = [v for _, _, v in py_strings(src)]
    out = [pairs[h].pop(0) if pairs.get(h) else None for h in py]
    out += [en_tsx.get(hi_tsx.get(h)) for h in hindi_strings(mod_name)[len(py):]]
    return [e if e is not None else "??" for e in out]


def spoken_roles(mod_name):
    """{dump number: role} for every string the voice says (scripts) or that must match a script
    word for word (point cues, example cues). Everything else is on-screen only."""
    mod = importlib.import_module(mod_name)
    hi = hindi_strings(mod_name)
    num = {}  # value -> dump numbers
    for i, h in enumerate(hi, 1):
        num.setdefault(h, []).append(i)
    scripts = {}  # role -> value
    scripts["intro"] = mod.INTRO_SCRIPT
    for p in mod.PAGES:
        scripts[p["key"]] = p["script"]
    for q in mod.QUIZZES:
        scripts[f"{q['key']}_q"], scripts[f"{q['key']}_a"] = q["q_script"], q["a_script"]
    scripts["outro"] = mod.OUTRO_SCRIPT
    roles = {}
    script_no = {}
    for role, v in scripts.items():
        for i in num.get(v, []):
            roles[i] = ("script", role)
            script_no.setdefault(role, i)
    # a page's cues sit in its own block of the dump (points, example_cue, then script): between the
    # previous page's script and this one. The same Hindi text elsewhere (a quiz option, a label) is
    # on-screen only.
    lo = 0
    for p in mod.PAGES:
        hi_no = script_no[p["key"]]
        for c in [c for _, c in p["points"]] + [p["example_cue"]]:
            for i in num.get(c, []):
                if lo < i < hi_no:
                    roles.setdefault(i, ("cue", p["key"]))
        lo = hi_no
    return roles, script_no


def prep(mod_name, lang):
    """What the translator gets: the spoken lines and cues only, in lesson order, English text,
    with the terms and numbers each line must keep."""
    hi = hindi_strings(mod_name)
    en = english_strings(mod_name)
    roles, script_no = spoken_roles(mod_name)
    order = list(script_no)  # lesson order of the clips
    out = [f"# {mod_name[:-3]} -> {LANGS[lang][0]}. Write '<n>|<translation>' for EVERY numbered line below."]
    for role in order:
        n = script_no[role]
        out.append(f"\n## {role}")
        out.append(f"{n}|{en[n - 1] if en[n - 1] != '??' else 'HINDI: ' + hi[n - 1]}")
        cues = [i for i, r in sorted(roles.items()) if r == ("cue", role)]
        for i in cues:
            e = en[i - 1] if en[i - 1] != "??" else "HINDI: " + hi[i - 1]
            out.append(f"{i}|{e}    <- CUE: copy these words exactly from your line {n}")
        for i in [n] + cues:
            need = sorted({t for t in TERMS[lang] if term_count(t, hi[i - 1])} | set(LATIN.findall(hi[i - 1])),
                          key=len, reverse=True)
            need = [t for t in need if not any(t != u and t in u for u in need)]  # longest only
            if need or DIGITS.findall(hi[i - 1]):
                gl = GLOSSARY.get(lang, {})
                terms = ", ".join(f"{t} (= {' / '.join(gl[t])})" if t in gl else t for t in need)
                out.append(f"#   {i} keeps: {terms}{'; numbers ' + ' '.join(DIGITS.findall(hi[i - 1])) if DIGITS.findall(hi[i - 1]) else ''}")
    # spoken strings outside the page/quiz order (repeats): list them too
    rest = sorted(set(roles) - {script_no[r] for r in order} - {i for i, r in roles.items() if r[0] == "cue"})
    for i in rest:
        out.append(f"\n## {roles[i][1]} (same text again)\n{i}|{en[i - 1]}")
    return "\n".join(out) + "\n"


def build_dub(mod_name, lang, file):
    """build() from a translation of the spoken lines only: on-screen strings (never shown in a dub
    track) take the English text, or the Hindi line's Latin words/digits where no English was found."""
    hi = hindi_strings(mod_name)
    en = english_strings(mod_name)
    roles, _ = spoken_roles(mod_name)
    tr = {k: normalize_world(v, lang) for k, v in read_lines(file).items()}
    errs = [f"line {i} missing" for i in sorted(roles) if i not in tr]
    errs += [f"line {k} is not a spoken line" for k in tr if k not in roles]
    if errs:
        sys.exit("NOT written:\n  " + "\n  ".join(errs))
    lines = {}
    for i, h in enumerate(hi, 1):
        if i in tr:
            lines[i] = tr[i]
        elif en[i - 1] != "??":
            lines[i] = en[i - 1]
        else:
            lines[i] = " ".join(LATIN.findall(h) + DIGITS.findall(h)) or "-"
    # each cue must be words of its own page script (lesson_lib.cue_index, as the lint checks)
    import lesson_lib
    _, script_no = spoken_roles(mod_name)
    cue_errs = []
    for i, (kind, role) in roles.items():
        if kind == "cue":
            try:
                lesson_lib.cue_index(lines[script_no[role]], lines[i])
            except ValueError:
                cue_errs.append(f"{i}: cue not found word for word in line {script_no[role]} ({role}): {lines[i]!r}")
    if cue_errs:
        sys.exit("NOT written:\n  " + "\n  ".join(cue_errs))
    build(mod_name, lang, None, lines=lines, checked=set(roles), register=False)


if __name__ == "__main__":
    if sys.argv[1] == "prep":
        sys.stdout.reconfigure(encoding="utf-8")
        print(prep(sys.argv[2], sys.argv[3]), end="")
    elif sys.argv[1] == "build_dub":
        build_dub(sys.argv[2], sys.argv[3], sys.argv[4])
    elif sys.argv[1] == "dump":
        for i, h in enumerate(hindi_strings(sys.argv[2]), 1):
            print(f"{i}|{h}")
    elif sys.argv[1] == "dump_en":
        for i, e in enumerate(english_strings(sys.argv[2]), 1):
            print(f"{i}|{e}")
    else:
        build(sys.argv[2], sys.argv[3], sys.argv[4])
