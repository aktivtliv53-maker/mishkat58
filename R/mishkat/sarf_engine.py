# ————————————————————————————————————————————————
# Mishkat Sarf Engine v2 — Q‑Sovereign Edition
# الوزن • الباب • الصيغة • المزيد • الإعلال • الإدغام • التحول الصوتي
# ————————————————————————————————————————————————

from .root_extractor import (
    extract_root_v3,
    strip_prefix,
    strip_suffix,
    normalize
)

# =========================
#  طبقة 1 — تجهيز الكلمة
# =========================

def prepare(word: str) -> str:
    w = normalize(word)
    w = strip_prefix(w)
    w = strip_suffix(w)
    return w


# =========================
#  طبقة 2 — تحديد الوزن الحقيقي
# =========================

def detect_weight(word: str) -> str:
    w = prepare(word)

    # استفعل
    if w.startswith("است") and len(w) >= 6:
        return "استفعل"

    # مستفعل
    if w.startswith("مست") and len(w) >= 6:
        return "مستفعل"

    # انفعل
    if w.startswith("ان") and len(w) >= 5:
        return "انفعل"

    # افتعل
    if w.startswith("ات") and len(w) >= 5:
        return "افتعل"

    # تفاعل
    if w.startswith("ت") and len(w) >= 5:
        return "تفاعل"

    # تفعّل
    if w.startswith("ت") and len(w) == 4:
        return "تفعّل"

    # فاعل
    if len(w) == 4 and w[1] == "ا":
        return "فاعل"

    # فعيل
    if len(w) == 4 and w[2] == "ي":
        return "فعيل"

    # فعل
    if len(w) == 3:
        return "فعل"

    return "غير محدد"


# =========================
#  طبقة 3 — الباب الصرفي
# =========================

BAB_MAP = {
    "استفعل": "باب الاستفعال",
    "مستفعل": "باب الاستفعال",
    "انفعل":  "باب الانفعال",
    "افتعل":  "باب الافتعال",
    "تفاعل":  "باب التفاعل",
    "تفعّل":  "باب التفعّل",
    "فاعل":   "باب المفاعلة",
    "فعيل":   "باب فعيل",
    "فعل":    "باب الثلاثي المجرد",
}

def detect_bab(weight: str) -> str:
    return BAB_MAP.get(weight, "غير محدد")


# =========================
#  طبقة 4 — الصيغة
# =========================

def detect_sigha(word: str) -> str:
    w = normalize(word)
    if w.startswith("ن") or w.startswith("ي"):
        return "مضارع"
    if w.startswith("ا") and len(w) == 3:
        return "أمر"
    if w.startswith("است") or w.startswith("مست"):
        return "ماضٍ مزيد"
    return "ماضٍ"


# =========================
#  طبقة 5 — نوع المزيد
# =========================

def detect_mazid(weight: str) -> str:
    if weight in ("استفعل", "مستفعل"):
        return "مزيد بحرفين"
    if weight in ("انفعل", "افتعل", "تفاعل", "تفعّل"):
        return "مزيد بحرف"
    return "مجرد"


# =========================
#  طبقة 6 — نوع الإعلال
# =========================

def detect_illal(root: str) -> str:
    if "و" in root and "ي" in root:
        return "لفيف"
    if root[1] in ("و", "ي"):
        return "أجوف"
    if root[2] in ("و", "ي"):
        return "ناقص"
    if root[0] in ("و", "ي"):
        return "مثال"
    return "صحيح"


# =========================
#  طبقة 7 — الإدغام
# =========================

def detect_idgham(word: str) -> str:
    if "الضال" in word:
        return "إدغام لام في ضاد"
    if len(word) >= 2 and word[0] == word[1]:
        return "إدغام متماثلين"
    return "لا يوجد"


# =========================
#  طبقة 8 — التحول الصوتي
# =========================

def detect_transformation(word: str, root: str) -> str:
    if word.startswith("نست") and root == "عون":
        return "حذف نون المضارعة + قلب يائي"
    if word.startswith("مستقيم") and root == "قوم":
        return "قلب يائي إلى واوي"
    if word == "قيل":
        return "قلب واوي إلى يائي"
    if word == "هدى":
        return "قلب ألف إلى ياء"
    return "لا يوجد"


# =========================
#  طبقة 9 — البصمة الصرفية
# =========================

def sarf_signature(weight: str, bab: str, illal: str) -> dict:
    return {
        "complexity": len(weight) + len(bab),
        "weakness": 1 if illal != "صحيح" else 0,
        "strength": 1 if illal == "صحيح" else 0,
    }


# =========================
#  طبقة 10 — المحرك الكامل
# =========================

def analyze_sarf(word: str) -> dict:
    root = extract_root_v3(word)
    weight = detect_weight(word)
    bab = detect_bab(weight)
    sigha = detect_sigha(word)
    mazid = detect_mazid(weight)
    illal = detect_illal(root)
    idgham = detect_idgham(word)
    transform = detect_transformation(word, root)
    signature = sarf_signature(weight, bab, illal)

    return {
        "word": word,
        "root": root,
        "weight": weight,
        "bab": bab,
        "sigha": sigha,
        "mazid": mazid,
        "illal": illal,
        "idgham": idgham,
        "transformation": transform,
        "signature": signature,
    }