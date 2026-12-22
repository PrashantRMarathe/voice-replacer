"""Voice forms + local-term glossary for the 9 world languages added 27 Nov 2026
(zh pt id ur ru ja vi sw arz), merged into lesson_terms.TERMS at import.

TERMS[lang][english] = what the voice says when the English term is left in the text (Latin).
GLOSSARY[lang][english] = the local written forms a translation may use INSTEAD of the English
term (Chinese/Japanese/Russian shop floors write Kaizen as 改善 / 改善 / кайдзен). The build
check counts an English term as present when the term or one of these forms is there
(case-insensitive substring, so a Russian stem like "гемб" covers гемба/гембе/гембу).
Latin-script languages (pt id vi sw) and ur/arz keep the English term in the text, as es/fr/de/ar.
"""

DIGITS = {
    "pt": {"2": "dois", "3": "três", "5": "cinco"},
    "id": {"2": "dua", "3": "tiga", "5": "lima"},
    "vi": {"2": "hai", "3": "ba", "5": "năm"},
    "sw": {"2": "mbili", "3": "tatu", "5": "tano"},
    "ru": {"2": "два", "3": "три", "5": "пять"},
    "ur": {"2": "ٹو", "3": "تھری", "5": "فائیو"},
}
LETTERS = {
    # Brazilian letter names, as Brazilian plants spell acronyms (ésse ó pê)
    "pt": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                   "á bê cê dê é éfe gê agá i jota cá éle ême êne ó pê quê érre ésse tê u vê dáblio xis ípsilon zê".split())),
    # Indonesian letter names (ka pe i)
    "id": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                   "a be ce de e ef ge ha i je ka el em en o pe ki er es te u ve we eks ye zet".split())),
    # Vietnamese letter names as used for abbreviations (ét ô pê)
    "vi": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                   "a bê xê đê e ép giê hát i gi ca e-lờ em-mờ en-nờ ô pê quy e-rờ ét tê u vê vê-kép ích i-dài dét".split())),
    # Kenyan plants say acronyms with the English letter names: respelled for Swahili reading
    "sw": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                   "ei bii sii dii ii efu jii eichi ai jei kei eli emu eni ou pii kyuu aa esi tii yuu vii dabliyuu eksi wai zedi".split())),
    # English letter names in Cyrillic (эс-о-пи is also common; Whisper sample decides)
    "ru": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                   "эй би си ди и эф джи эйч ай джей кей эл эм эн о пи кью ар эс ти ю ви дабл-ю экс уай зед".split())),
    # English letter names in Urdu script (Pakistani plants use the English acronyms)
    "ur": dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                   "اے بی سی ڈی ای ایف جی ایچ آئی جے کے ایل ایم این او پی کیو آر ایس ٹی یو وی ڈبلیو ایکس وائی زیڈ".split())),
}
SEP = {"pt": " ", "id": " ", "vi": " ", "sw": " ", "ru": "-", "ur": " "}

ACRONYMS = ["3G", "3M", "5G", "5S", "5W2H", "A", "A3", "AOI", "B", "BOM", "C", "CCTV", "CTQ", "Cp", "Cpk",
            "D", "DOE", "DPMO", "ECRS", "EPEI", "ESD", "FMEA", "FPY", "G", "HDMI", "IT", "KPI", "LCA",
            "LED", "M", "MES", "MSA", "NVR", "OPL", "PCB", "PDCA", "PFMEA", "PPE", "PPM", "QRQC", "RCA",
            "RF", "RPN", "SDCA", "SKU", "SMT", "SOP", "TPM", "TV", "UPH", "UPPH", "WIP"]


def spell(acr, lang):
    return SEP[lang].join(DIGITS[lang][c] if c.isdigit() else LETTERS[lang][c.upper()] for c in acr)


# words and phrases (not spelled letter by letter), per language
WORDS = {
    "pt": {  # pt-BR-FranciscaNeural: respelled so Brazilian rules keep the Japanese / English sound
        "Act": "éct", "Andon": "Ándon", "Burn Down Chart": "bârn dáun tchárt", "Check": "tchéc",
        "Crosby": "Crósbi", "Cycle Time Study": "sáicou táim stâdi", "Design Thinking": "dizáin tínkin",
        "Do": "dú", "Dojo": "Dôdjo", "Elimination of Waste": "eliminêichon óv uêist",
        "Five Whys": "fáiv uáis", "Gemba": "Guêmba", "Genbutsu": "Guenbútsu", "Genjitsu": "Guendjítsu",
        "Hancho": "Rántcho", "Heijunka": "Reidjúnca", "Hoshin Kanri": "Rôshin Cánri", "Ishikawa": "Ishicáua",
        "Jidoka": "Djidôca", "Kaizen": "Káizen", "Kanban": "Cánban", "Kaoru Ishikawa": "Caôru Ishicáua",
        "Low Cost Automation": "lôu cóst ótomêichon", "Muda": "Múda", "Mura": "Múra", "Muri": "Múri",
        "Next Inspection": "nékst inspékchon", "One Point Lesson": "uân póint léssom", "Pareto": "Paréto",
        "Plan": "plén", "Poka Yoke": "Pôca Iôque", "Poka Yokes": "Pôca Iôque", "RACI": "rássi",
        "Root Cause Analysis": "rút cóz análisis", "SCAMPER": "scâmper", "SMED": "esméd",
        "Sakichi Toyoda": "Sakítchi Toiôda", "Shigeo Shingo": "Shiguêo Shíngo",
        "Skill Training Matrix": "squíl trêinin mêitrix", "TAKT": "táct", "TIMWOODS": "tim uúds",
        "Uniform Production": "iúniform prodâkchon", "Value Stream Mapping": "véliu strím mépin",
        "Why-Why": "uái uái", "X-Matrix": "écs mêitrix", "Yamazumi": "Iamazúmi", "Zero Defects": "zírou difécts",
        "LED": "léd",
    },
    "id": {  # id-ID-GadisNeural: Indonesian spelling rules (c = ch, j = j, y = y)
        "Act": "ekt", "Andon": "Andon", "Burn Down Chart": "bern daun cart", "Check": "cek",
        "Crosby": "Krosbi", "Cycle Time Study": "saikel taim stadi", "Design Thinking": "disain tingking",
        "Do": "du", "Dojo": "Dojo", "Elimination of Waste": "eliminesyen of weist",
        "Five Whys": "faif wais", "Gemba": "Gemba", "Genbutsu": "Genbutsu", "Genjitsu": "Genjitsu",
        "Hancho": "Hanco", "Heijunka": "Heijunka", "Hoshin Kanri": "Hosin Kanri", "Ishikawa": "Isikawa",
        "Jidoka": "Jidoka", "Kaizen": "Kaizen", "Kanban": "Kanban", "Kaoru Ishikawa": "Kaoru Isikawa",
        "Low Cost Automation": "lou kost otomesyen", "Muda": "Muda", "Mura": "Mura", "Muri": "Muri",
        "Next Inspection": "nekst inspeksyen", "One Point Lesson": "wan poin leson", "Pareto": "Pareto",
        "Plan": "plen", "Poka Yoke": "Poka Yoke", "Poka Yokes": "Poka Yoke", "RACI": "resi",
        "Root Cause Analysis": "rut kos analisis", "SCAMPER": "skemper", "SMED": "esmed",
        "Sakichi Toyoda": "Sakici Toyoda", "Shigeo Shingo": "Sigeo Singo",
        "Skill Training Matrix": "skil treining metriks", "TAKT": "takt", "TIMWOODS": "tim wuds",
        "Uniform Production": "yuniform prodaksyen", "Value Stream Mapping": "velyu strim meping",
        "Why-Why": "wai wai", "X-Matrix": "eks metriks", "Yamazumi": "Yamazumi", "Zero Defects": "ziro difeks",
        "LED": "el e de",
    },
    "vi": {  # vi-VN-HoaiMyNeural: respelled with Vietnamese syllables
        "Act": "ác", "Andon": "An-đôn", "Burn Down Chart": "bơn đao chát", "Check": "chéc",
        "Crosby": "Cờ-rốt-bi", "Cycle Time Study": "sai-cồ thai xờ-ta-đi", "Design Thinking": "đi-zai thinh-kinh",
        "Do": "đu", "Dojo": "Đô-giô", "Elimination of Waste": "i-li-mi-nây-sần ộp guết",
        "Five Whys": "phai quai", "Gemba": "Ghem-ba", "Genbutsu": "Ghen-bút-xư", "Genjitsu": "Ghen-dzít-xư",
        "Hancho": "Han-chô", "Heijunka": "Hây-dzun-ca", "Hoshin Kanri": "Hô-sin Can-ri", "Ishikawa": "I-si-ca-oa",
        "Jidoka": "Dzi-đô-ca", "Kaizen": "Cai-zen", "Kanban": "Can-ban", "Kaoru Ishikawa": "Ca-ô-ru I-si-ca-oa",
        "Low Cost Automation": "lâu cốt o-tô-mây-sần", "Muda": "Mu-đa", "Mura": "Mu-ra", "Muri": "Mu-ri",
        "Next Inspection": "nếch in-xpéc-sần", "One Point Lesson": "oan poi lét-xần", "Pareto": "Pa-rê-tô",
        "Plan": "pờ-len", "Poka Yoke": "Pô-ca Dô-kê", "Poka Yokes": "Pô-ca Dô-kê", "RACI": "rây-xi",
        "Root Cause Analysis": "rút cốt a-na-li-xít", "SCAMPER": "xờ-cam-pơ", "SMED": "ét-mét",
        "Sakichi Toyoda": "Xa-ki-chi Tô-dô-đa", "Shigeo Shingo": "Si-ghê-ô Sin-gô",
        "Skill Training Matrix": "xờ-kiu tờ-rây-ninh mây-tríc", "TAKT": "tắc", "TIMWOODS": "tim-gút",
        "Uniform Production": "diu-ni-phom pờ-rô-đắc-sần", "Value Stream Mapping": "va-liu xờ-trim mép-pinh",
        "Why-Why": "quai quai", "X-Matrix": "ích mây-tríc", "Yamazumi": "Da-ma-zu-mi", "Zero Defects": "zia-rô đi-phéc",
        "LED": "lét",
    },
    "sw": {  # sw-KE-ZuriNeural: Swahili spelling rules (ch, j, sh as in Swahili)
        "Act": "akti", "Andon": "Andon", "Burn Down Chart": "ben daun chati", "Check": "cheki",
        "Crosby": "Krosbi", "Cycle Time Study": "saiko taimu stadi", "Design Thinking": "dizaini thinking",
        "Do": "du", "Dojo": "Dojo", "Elimination of Waste": "elimineshon ov weisti",
        "Five Whys": "faivu wais", "Gemba": "Gemba", "Genbutsu": "Genbutsu", "Genjitsu": "Genjitsu",
        "Hancho": "Hancho", "Heijunka": "Heijunka", "Hoshin Kanri": "Hoshin Kanri", "Ishikawa": "Ishikawa",
        "Jidoka": "Jidoka", "Kaizen": "Kaizen", "Kanban": "Kanban", "Kaoru Ishikawa": "Kaoru Ishikawa",
        "Low Cost Automation": "lou kosti otomeshon", "Muda": "Muda", "Mura": "Mura", "Muri": "Muri",
        "Next Inspection": "neksti inspekshon", "One Point Lesson": "wan pointi lesoni", "Pareto": "Pareto",
        "Plan": "plani", "Poka Yoke": "Poka Yoke", "Poka Yokes": "Poka Yoke", "RACI": "reisi",
        "Root Cause Analysis": "ruti kozi analisisi", "SCAMPER": "skampa", "SMED": "esmedi",
        "Sakichi Toyoda": "Sakichi Toyoda", "Shigeo Shingo": "Shigeo Shingo",
        "Skill Training Matrix": "skili treining meitriksi", "TAKT": "takti", "TIMWOODS": "tim wudsi",
        "Uniform Production": "yuniform prodakshon", "Value Stream Mapping": "valyu strimu mapingi",
        "Why-Why": "wai wai", "X-Matrix": "eksi meitriksi", "Yamazumi": "Yamazumi", "Zero Defects": "ziro difekti",
        "LED": "eli ii dii",
    },
    "ru": {  # ru-RU-SvetlanaNeural: the Russian lean spellings (Polivanov system for Japanese)
        "Act": "акт", "Andon": "андон", "Burn Down Chart": "бёрн-даун чарт", "Check": "чек",
        "Crosby": "Кросби", "Cycle Time Study": "сайкл тайм стади", "Design Thinking": "дизайн-мышление",
        "Do": "ду", "Dojo": "додзё", "Elimination of Waste": "устранение потерь",
        "Five Whys": "пять почему", "Gemba": "гемба", "Genbutsu": "гэмбуцу", "Genjitsu": "гэндзицу",
        "Hancho": "ханчо", "Heijunka": "хэйдзунка", "Hoshin Kanri": "хосин канри", "Ishikawa": "Исикава",
        "Jidoka": "дзидока", "Kaizen": "кайдзен", "Kanban": "канбан", "Kaoru Ishikawa": "Каору Исикава",
        "Low Cost Automation": "малозатратная автоматизация", "Muda": "муда", "Mura": "мура", "Muri": "мури",
        "Next Inspection": "некст инспекшн", "One Point Lesson": "уан пойнт лессон", "Pareto": "Парето",
        "Plan": "план", "Poka Yoke": "пока-ёкэ", "Poka Yokes": "пока-ёкэ", "RACI": "раси",
        "Root Cause Analysis": "анализ коренных причин", "SCAMPER": "скампер", "SMED": "смед",
        "Sakichi Toyoda": "Сакити Тоёда", "Shigeo Shingo": "Сигео Синго",
        "Skill Training Matrix": "матрица навыков", "TAKT": "такт", "TIMWOODS": "тим вудс",
        "Uniform Production": "равномерное производство", "Value Stream Mapping": "картирование потока ценности",
        "Why-Why": "почему-почему", "X-Matrix": "икс-матрица", "Yamazumi": "ямадзуми", "Zero Defects": "ноль дефектов",
        "LED": "светодиод",
    },
    "ur": {  # ur-PK-UzmaNeural: English and Japanese words in Urdu script
        "Act": "ایکٹ", "Andon": "اینڈون", "Burn Down Chart": "برن ڈاؤن چارٹ", "Check": "چیک",
        "Crosby": "کروسبی", "Cycle Time Study": "سائیکل ٹائم اسٹڈی", "Design Thinking": "ڈیزائن تھنکنگ",
        "Do": "ڈو", "Dojo": "ڈوجو", "Elimination of Waste": "ایلیمینیشن آف ویسٹ",
        "Five Whys": "فائیو وائیز", "Gemba": "گیمبا", "Genbutsu": "گینبوتسو", "Genjitsu": "گینجتسو",
        "Hancho": "ہانچو", "Heijunka": "ہیجونکا", "Hoshin Kanri": "ہوشن کانری", "Ishikawa": "اشیکاوا",
        "Jidoka": "جیدوکا", "Kaizen": "کائیزن", "Kanban": "کانبان", "Kaoru Ishikawa": "کاؤرو اشیکاوا",
        "Low Cost Automation": "لو کاسٹ آٹومیشن", "Muda": "مُودا", "Mura": "مُورا", "Muri": "مُوری",
        "Next Inspection": "نیکسٹ انسپیکشن", "One Point Lesson": "ون پوائنٹ لیسن", "Pareto": "پیریٹو",
        "Plan": "پلان", "Poka Yoke": "پوکا یوکے", "Poka Yokes": "پوکا یوکے", "RACI": "ریسی",
        "Root Cause Analysis": "روٹ کاز اینالیسس", "SCAMPER": "اسکیمپر", "SMED": "ایس میڈ",
        "Sakichi Toyoda": "ساکیچی ٹویوڈا", "Shigeo Shingo": "شیگیو شنگو",
        "Skill Training Matrix": "اسکل ٹریننگ میٹرکس", "TAKT": "ٹیکٹ", "TIMWOODS": "ٹم ووڈز",
        "Uniform Production": "یونیفارم پروڈکشن", "Value Stream Mapping": "ویلیو اسٹریم میپنگ",
        "Why-Why": "وائی وائی", "X-Matrix": "ایکس میٹرکس", "Yamazumi": "یامازومی", "Zero Defects": "زیرو ڈیفیکٹس",
        "LED": "ایل ای ڈی",
    },
}

# Chinese / Japanese: the voice reads Latin acronyms itself (letter by letter, as Chinese and
# Japanese engineers say them); words get the local form. Text should already use GLOSSARY forms.
CJK_WORDS = {
    "zh": {
        "Act": "处置", "Andon": "安灯", "Burn Down Chart": "燃尽图", "Check": "检查", "Crosby": "克劳士比",
        "Cycle Time Study": "周期时间研究", "Design Thinking": "设计思维", "Do": "执行", "Dojo": "道场",
        "Elimination of Waste": "消除浪费", "Five Whys": "五个为什么", "Gemba": "现场", "Genbutsu": "现物",
        "Genjitsu": "现实", "Hancho": "班长", "Heijunka": "均衡化", "Hoshin Kanri": "方针管理",
        "Ishikawa": "石川", "Jidoka": "自働化", "Kaizen": "改善", "Kanban": "看板", "Kaoru Ishikawa": "石川馨",
        "Low Cost Automation": "低成本自动化", "Muda": "穆达", "Mura": "穆拉", "Muri": "穆里",
        "Next Inspection": "下工序检查", "One Point Lesson": "单点课程", "Pareto": "帕累托", "Plan": "计划",
        "Poka Yoke": "防错", "Poka Yokes": "防错", "RACI": "RACI", "Root Cause Analysis": "根本原因分析",
        "SCAMPER": "奔驰法", "SMED": "快速换模", "Sakichi Toyoda": "丰田佐吉", "Shigeo Shingo": "新乡重夫",
        "Skill Training Matrix": "技能培训矩阵", "TAKT": "节拍", "TIMWOODS": "TIMWOODS",
        "Uniform Production": "均衡生产", "Value Stream Mapping": "价值流图", "Why-Why": "为什么-为什么",
        "X-Matrix": "X矩阵", "Yamazumi": "山积图", "Zero Defects": "零缺陷", "TV": "电视",
    },
    "ja": {
        "Act": "改善", "Andon": "アンドン", "Burn Down Chart": "バーンダウンチャート", "Check": "評価",
        "Crosby": "クロスビー", "Cycle Time Study": "サイクルタイム分析", "Design Thinking": "デザイン思考",
        "Do": "実行", "Dojo": "道場", "Elimination of Waste": "ムダ取り", "Five Whys": "なぜなぜ",
        "Gemba": "現場", "Genbutsu": "現物", "Genjitsu": "現実", "Hancho": "班長", "Heijunka": "平準化",
        "Hoshin Kanri": "方針管理", "Ishikawa": "石川", "Jidoka": "自働化", "Kaizen": "改善", "Kanban": "かんばん",
        "Kaoru Ishikawa": "石川馨", "Low Cost Automation": "ローコストオートメーション", "Muda": "ムダ",
        "Mura": "ムラ", "Muri": "ムリ", "Next Inspection": "次工程検査", "One Point Lesson": "ワンポイントレッスン",
        "Pareto": "パレート", "Plan": "計画", "Poka Yoke": "ポカヨケ", "Poka Yokes": "ポカヨケ", "RACI": "レイシー",
        "Root Cause Analysis": "根本原因分析", "SCAMPER": "スキャンパー", "SMED": "シングル段取り",
        "Sakichi Toyoda": "豊田佐吉", "Shigeo Shingo": "新郷重夫", "Skill Training Matrix": "スキルマトリックス",
        "TAKT": "タクト", "TIMWOODS": "ティムウッズ", "Uniform Production": "平準化生産",
        "Value Stream Mapping": "バリューストリームマッピング", "Why-Why": "なぜなぜ", "X-Matrix": "Xマトリックス",
        "Yamazumi": "山積み", "Zero Defects": "ゼロディフェクト", "TV": "テレビ",
    },
}

# local written forms accepted in place of the English term (build check + glossary check)
GLOSSARY = {
    "zh": {
        "Kaizen": ["改善"], "Gemba": ["现场"], "Genbutsu": ["现物"], "Genjitsu": ["现实"],
        "Poka Yoke": ["防错"], "Poka Yokes": ["防错"], "Jidoka": ["自働化"], "Andon": ["安灯"],
        "Kanban": ["看板"], "Heijunka": ["均衡化"], "Hancho": ["班长"], "Yamazumi": ["山积图", "山积"],
        "Muda": ["浪费"], "Mura": ["不均衡"], "Muri": ["过载"], "Hoshin Kanri": ["方针管理"], "Dojo": ["道场"],
        "Ishikawa": ["石川"], "Kaoru Ishikawa": ["石川馨"], "Shigeo Shingo": ["新乡重夫"],
        "Sakichi Toyoda": ["丰田佐吉"], "Pareto": ["帕累托"], "Crosby": ["克劳士比"], "Zero Defects": ["零缺陷"],
        "Value Stream Mapping": ["价值流图"], "Design Thinking": ["设计思维"],
        "Root Cause Analysis": ["根本原因分析", "根因分析"], "One Point Lesson": ["单点课程"],
        "Low Cost Automation": ["低成本自动化"], "Cycle Time Study": ["周期时间研究"],
        "Skill Training Matrix": ["技能培训矩阵", "技能矩阵"], "Burn Down Chart": ["燃尽图"],
        "Uniform Production": ["均衡生产"], "Next Inspection": ["下工序检查"], "Elimination of Waste": ["消除浪费"],
        "Five Whys": ["五个为什么"], "Why-Why": ["为什么-为什么", "Why-Why"], "X-Matrix": ["X矩阵"],
        "TAKT": ["节拍"], "Plan": ["计划"], "Do": ["执行"], "Check": ["检查"], "Act": ["处置", "改进"],
        "TV": ["电视"], "SMED": ["快速换模"], "PPE": ["劳保用品", "防护用品"], "WIP": ["在制品"],
        "BOM": ["物料清单"], "CCTV": ["监控"], "SCAMPER": ["奔驰法"],
    },
    "ja": {
        "Kaizen": ["改善", "カイゼン"], "Gemba": ["現場"], "Genbutsu": ["現物"], "Genjitsu": ["現実"],
        "Poka Yoke": ["ポカヨケ"], "Poka Yokes": ["ポカヨケ"], "Jidoka": ["自働化"], "Andon": ["アンドン"],
        "Kanban": ["かんばん", "カンバン", "看板"], "Heijunka": ["平準化"], "Hancho": ["班長"],
        "Yamazumi": ["山積み", "ヤマズミ"], "Muda": ["ムダ"], "Mura": ["ムラ"], "Muri": ["ムリ"],
        "Hoshin Kanri": ["方針管理"], "Dojo": ["道場"], "Ishikawa": ["石川"], "Kaoru Ishikawa": ["石川馨"],
        "Shigeo Shingo": ["新郷重夫"], "Sakichi Toyoda": ["豊田佐吉"], "Pareto": ["パレート"],
        "Crosby": ["クロスビー"], "Zero Defects": ["ゼロディフェクト", "無欠陥", "ゼロ・ディフェクト"],
        "Value Stream Mapping": ["バリューストリームマッピング", "価値流れ図"], "Design Thinking": ["デザイン思考"],
        "Root Cause Analysis": ["根本原因分析"], "One Point Lesson": ["ワンポイントレッスン"],
        "Low Cost Automation": ["ローコストオートメーション", "低コスト自動化"],
        "Cycle Time Study": ["サイクルタイム分析", "サイクルタイム調査"],
        "Skill Training Matrix": ["スキルマトリックス", "スキル訓練マトリックス"],
        "Burn Down Chart": ["バーンダウンチャート"], "Uniform Production": ["平準化生産", "均一生産"],
        "Next Inspection": ["次工程検査", "次工程での検査"], "Elimination of Waste": ["ムダ取り", "ムダの排除"],
        "Five Whys": ["なぜなぜ"], "Why-Why": ["なぜなぜ"], "X-Matrix": ["Xマトリックス"], "TAKT": ["タクト"],
        "Plan": ["計画"], "Do": ["実行"], "Check": ["評価", "確認", "チェック"], "Act": ["改善", "処置", "アクション"],
        "TV": ["テレビ"], "SMED": ["段取り"], "PPE": ["保護具"], "WIP": ["仕掛品", "仕掛り"], "BOM": ["部品表"],
        "CCTV": ["監視カメラ"], "SCAMPER": ["スキャンパー"], "TIMWOODS": ["ティムウッズ"], "RACI": ["レイシー"],
    },
    "ru": {
        "Kaizen": ["кайдзен"], "Gemba": ["гемб"], "Genbutsu": ["гэмбуц", "генбуц"], "Genjitsu": ["гэндзиц", "генджиц"],
        "Poka Yoke": ["пока-ёк"], "Poka Yokes": ["пока-ёк"], "Jidoka": ["дзидок"], "Andon": ["андон"],
        "Kanban": ["канбан"], "Heijunka": ["хэйдзунк", "хейдзунк"], "Hancho": ["ханчо"], "Yamazumi": ["ямадзуми"],
        "Muda": ["муда", "муды", "муду", "мудой", "муде"], "Mura": ["мура", "муры", "муру", "мурой", "муре"],
        "Muri": ["мури"], "Hoshin Kanri": ["хосин канри"], "Dojo": ["додзё"], "Ishikawa": ["исикав"],
        "Kaoru Ishikawa": ["каору исикав"], "Shigeo Shingo": ["сигео синго"], "Sakichi Toyoda": ["сакити тоёд"],
        "Pareto": ["парето"], "Crosby": ["кросби"], "Zero Defects": ["ноль дефектов", "нулевых дефектов", "бездефектн"],
        "Value Stream Mapping": ["картировани"], "Design Thinking": ["дизайн-мышлени"],
        "Root Cause Analysis": ["анализ коренн", "анализа коренн", "анализу коренн", "анализом коренн"],
        "One Point Lesson": ["одноточечн", "урок одного пункта", "урок одной темы"],
        "Low Cost Automation": ["малозатратн"], "Cycle Time Study": ["времени цикла", "время цикла"],
        "Skill Training Matrix": ["матриц"], "Burn Down Chart": ["диаграмм сгорания", "диаграмма сгорания"],
        "Uniform Production": ["равномерн"], "Next Inspection": ["следующ"], "Elimination of Waste": ["потер"],
        "Five Whys": ["пять почему"], "Why-Why": ["почему-почему"], "X-Matrix": ["x-матриц"], "TAKT": ["такт"],
        "Plan": ["план"], "Do": ["делай", "выполн"], "Check": ["провер"], "Act": ["действ", "воздейств"],
        "TV": ["телевизор"], "SMED": ["переналадк"], "PPE": ["сиз", "средств индивидуальной защиты"],
        "WIP": ["незавершённ", "незаверш"], "BOM": ["спецификац"], "CCTV": ["видеонаблюдени"],
    },
}


def add(TERMS):
    keys = list(TERMS["es"])
    for lang in ("pt", "id", "vi", "sw", "ru", "ur"):
        t = {}
        for k in keys:
            t[k] = WORDS[lang].get(k) or (spell(k, lang) if k in ACRONYMS else None)
            assert t[k], (lang, k)
        TERMS[lang] = t
    for lang in ("zh", "ja"):
        TERMS[lang] = {k: CJK_WORDS[lang].get(k, k) for k in keys}
    TERMS["arz"] = dict(TERMS["ar"])  # Egyptian voice; respellings fixed after the Whisper word sample

# a plural English term may be written in its singular form (Indonesian, Swahili ... have no
# English-style plural; "Poka Yokes" -> "Poka Yoke")
for _lang in ("pt", "id", "vi", "sw", "ur", "arz"):
    GLOSSARY.setdefault(_lang, {})["Poka Yokes"] = ["Poka Yoke"]
