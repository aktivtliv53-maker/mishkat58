# ————————————————————————————————————————————————
# Mishkat Root Extractor v3 — Q‑Sovereign Edition
# ————————————————————————————————————————————————

import re

# =========================
#  طبقة 1: التطبيع
# =========================

NORM_MAP = {
    "أ": "ا", "إ": "ا", "آ": "ا",
    "ؤ": "و", "ئ": "ي",
    "ة": "ه",
    "ى": "ي",
    "ء": "ا",
}

TASHKEEL = re.compile(r'[\u064B-\u065F\u0670]')

def normalize(text: str) -> str:
    text = TASHKEEL.sub("", text)
    return "".join(NORM_MAP.get(c, c) for c in text)


# =========================
#  طبقة 2: الزوائد
# =========================

PREFIXES = [
    "وال", "فال", "بال", "كال", "لل", "ال",
    "و", "ف", "ب", "ك", "ل",
    "است", "مست", "ست",
    "ان", "ا",
    "ت", "ن", "ي", "م", "س"
]

SUFFIXES = [
    "كما", "هما", "تمون", "تموه",
    "تون", "تين", "تما",
    "ون", "ين", "ان", "ات",
    "هم", "هن", "كم", "كن", "نا", "ني",
    "ها", "هو", "هي",
    "ة", "ه", "ي", "ا", "ت"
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


# =========================
#  طبقة 3: الأوزان العامة
# =========================

def pattern_root(w: str) -> str | None:
    if w.startswith("است") and len(w) >= 6:
        core = w[3:]
        if len(core) == 3:
            return core

    if w.startswith("مست") and len(w) >= 6:
        core = w[3:]
        if core == "قيم":
            return "قوم"
        if len(core) == 3:
            return core

    if w.startswith("ان") and len(w) >= 5:
        core = w[2:]
        if len(core) == 3:
            return core

    if w.startswith("ا") and len(w) >= 5 and w[2] == "ت":
        core = w[1] + w[3:]
        if core == "خذ":
            return "أخذ"
        if len(core) == 3:
            return core

    if w.startswith("ت") and len(w) >= 4:
        core = w[1:]
        if len(core) == 3:
            return core

    if len(w) == 4 and w[1] == "ا":
        return w[0] + w[2] + w[3]

    if len(w) == 4 and w[2] == "ي":
        return w[0] + w[1] + w[3]

    return None


# =========================
#  طبقة 4: الإعلال العميق
# =========================

def deep_weak(root: str) -> str:
    if root == "قيل":
        return "قول"

    if root.endswith("ى"):
        return root[:-1] + "ي"

    if root.startswith("تق") and len(root) == 3:
        return "وقى"

    if root.startswith("يق") and len(root) >= 3:
        return "يقن"

    if root in ("امن", "ؤمن"):
        return "أمن"

    return root


# =========================
#  طبقة 5: الإدغام والقلب
# =========================

def handle_idgham_and_reorder(w: str) -> str:
    if "ضا" in w or "ضال" in w:
        return "ضلل"

    if len(w) == 2 and w[0] == w[1]:
        return w[0] * 3

    return w


# =========================
#  طبقة 6: المستخرج السيادي
# =========================

def extract_root_v3(word: str) -> str | None:
    orig = normalize(word)
    w = orig

    if orig.startswith("نست") and orig.endswith("عين"):
        return "عون"

    w = strip_prefix(orig)
    w = strip_suffix(w)

    if w.startswith("است"):
        core = w[3:]
        if len(core) == 3:
            return core

    if w.startswith("مست") and len(w) >= 6:
        core = w[3:]
        if core == "قيم":
            return "قوم"
        if len(core) == 3:
            w = core

    if w.startswith("ان") and len(w) >= 5:
        core = w[2:]
        if len(core) == 3:
            w = core

    if w.startswith("ا") and len(w) >= 5 and w[2] == "ت":
        core = w[1] + w[3:]
        if core == "خذ":
            return "أخذ"
        if len(core) == 3:
            w = core

    if w.startswith("ت") and len(w) >= 4:
        core = w[1:]
        if len(core) == 3:
            w = core

    pr = pattern_root(w)
    if pr:
        w = pr

    w = handle_idgham_and_reorder(w)
    w = deep_weak(w)

    if len(w) == 3:
        return w

    letters = [c for c in w if "ا" <= c <= "ي"]
    if len(letters) >= 3:
        return "".join(letters[:3])

    return None