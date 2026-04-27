# mishkat_morph_engine_quran.py
# MISHKAT QURANIC MORPHOLOGY ENGINE v1 (Pattern-based, Dictionary-free)

import re

# -----------------------------
# تطبيع الحروف
# -----------------------------
def normalize_arabic(text: str) -> str:
    text = re.sub(r"[ًٌٍَُِّْـٰ]", "", text)
    text = text.replace("أ","ا").replace("إ","ا").replace("آ","ا")
    text = text.replace("ى","ي")
    text = text.replace("ؤ","و").replace("ئ","ي")
    return text

# -----------------------------
# سوابق ولواحق شائعة في القرآن
# -----------------------------
PREFIXES = [
    "وال", "فال", "بال", "كال", "لل", "ال",
    "و", "ف", "ب", "ك", "ل", "س"
]

SUFFIXES = [
    "كما","كما","هما",
    "كما","نا","كم","كن","هم","هن",
    "كما","تما","تما",
    "ون","ين","ان","ات",
    "ة","ه","ها","ي","ك","ا","ن"
]

# -----------------------------
# حروف الزيادة المشهورة (سألتمونيها)
# -----------------------------
EXTRA_LETTERS = set(list("سألتومونيها"))

# -----------------------------
# أوزان ثلاثية شائعة (مبسطة)
# -----------------------------
PATTERNS = [
    # (وزن, شكل الحروف: C=جذر, V=حرف زائد)
    ("مفعل",  "مCCل"),
    ("مفعل",  "مCCع"),
    ("مفعل",  "مCCC"),
    ("مفعال", "مCCال"),
    ("فعول",  "CCول"),
    ("فعيل",  "CCيل"),
    ("فعلة",  "CCلة"),
    ("تفعيل","تCCيل"),
    ("استفعل","استCCC"),
    ("افتعل","اCتCC"),
    ("انفعل","انCCC"),
    ("افعل","اCCC"),
    ("تفاعل","تCاعل"),
    ("تفعّل","تCCل"),
    ("فعّل","CCC"),
    ("فاعل","Cاعل"),
    ("مفعول","مCعول"),
]

def strip_prefix(word: str) -> str:
    for p in sorted(PREFIXES, key=len, reverse=True):
        if word.startswith(p) and len(word) - len(p) >= 3:
            return word[len(p):]
    return word

def strip_suffix(word: str) -> str:
    for s in sorted(SUFFIXES, key=len, reverse=True):
        if word.endswith(s) and len(word) - len(s) >= 3:
            return word[:-len(s)]
    return word

def remove_extra_letters(word: str) -> str:
    # نحاول إزالة حروف الزيادة مع الحفاظ على 3 حروف أصلية
    letters = list(word)
    # إذا الكلمة أطول من 3، نحاول حذف حروف من EXTRA_LETTERS
    i = 0
    while len(letters) > 3 and i < len(letters):
        if letters[i] in EXTRA_LETTERS:
            del letters[i]
        else:
            i += 1
    return "".join(letters)

def try_pattern_based(word: str) -> str | None:
    """
    محاولة مطابقة بعض الأوزان يدويًا لاستخراج الجذر.
    هذه طبقة تجريبية قابلة للتوسعة.
    """
    w = word
    # أمثلة بسيطة:
    # مفسدون / المفسدون → فسد
    if w.startswith("مفسد"):
        return "فسد"
    # مصلحون / المصلحون → صلح
    if w.startswith("مصلح"):
        return "صلح"
    # المستقيم / مستقيم → قوم
    if "ستقيم" in w or w.endswith("ستقيم"):
        return "قوم"
    # الضالين → ضلل (تقريب)
    if w.startswith("ضال"):
        return "ضلل"
    # المغضوب → غضب
    if "مغضوب" in w or w.startswith("مغض"):
        return "غضب"
    # الصلاة → صلو / صلي (نختار صلو)
    if w.startswith("صلو") or w == "الصلاة" or w == "صلاة":
        return "صلو"
    # يؤمنون / آمنوا / آمن → امن
    if "امن" in w or "يومن" in w or "يؤمن" in w:
        return "امن"
    return None

def extract_triliteral_root(word: str) -> str | None:
    """
    محرك صرفي قرآني مبسط:
    1) تطبيع
    2) إزالة سوابق ولواحق
    3) محاولة أوزان خاصة
    4) إزالة حروف الزيادة
    5) في النهاية: إذا بقيت 3 حروف نعيدها
    """
    if not word:
        return None

    w = normalize_arabic(word)

    # طبقة خاصة لبعض الأوزان القرآنية
    special = try_pattern_based(w)
    if special is not None and len(special) == 3:
        return special

    # إزالة "ال" وما شابه
    w = strip_prefix(w)
    w = strip_suffix(w)

    # بعد التنظيف، لو 3 حروف فقط → نعيدها
    letters_only = [c for c in w if "ء" <= c <= "ي"]
    if len(letters_only) == 3:
        return "".join(letters_only)

    # إزالة حروف الزيادة
    w2 = remove_extra_letters("".join(letters_only))
    letters_only2 = [c for c in w2 if "ء" <= c <= "ي"]

    if len(letters_only2) == 3:
        return "".join(letters_only2)

    # fallback أخير: أول 3 حروف بعد التطبيع
    if len(letters_only2) >= 3:
        return "".join(letters_only2[:3])

    return None

def get_quran_root(word: str) -> str | None:
    """
    واجهة موحدة لمشكاة:
    تأخذ الكلمة القرآنية وتعيد الجذر الثلاثي إن أمكن.
    """
    return extract_triliteral_root(word)