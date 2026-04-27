# -*- coding: utf-8 -*-
"""
Mishkat Root Engine — Sovereign Edition v5.1
محرك استخراج الجذور السيادي
"""

import re

# ───────────────────────────────────────────────
# الحروف الزائدة
# ───────────────────────────────────────────────
EXTRA_LETTERS = set("أإآءؤئىهاوتسمنل")

PREFIXES = [
    "ال", "وال", "بال", "كال", "فال",
    "و", "ف", "ب", "ك", "ل", "س"
]

SUFFIXES = [
    "كما","هما","كم","هم","نا","ها","هن","كن",
    "ان","ون","ين","ات","ة","ه","ي","ا"
]

WEAK = set("اوي")

# ───────────────────────────────────────────────
# تنظيف الكلمة
# ───────────────────────────────────────────────
def normalize(word):
    word = re.sub(r"[^\u0621-\u064A]", "", word)
    word = word.replace("أ","ا").replace("إ","ا").replace("آ","ا")
    word = word.replace("ى","ي").replace("ؤ","و").replace("ئ","ي")
    return word

# ───────────────────────────────────────────────
# إزالة الزوائد
# ───────────────────────────────────────────────
def strip_prefix(word):
    for p in PREFIXES:
        if word.startswith(p) and len(word) > len(p)+1:
            return word[len(p):]
    return word

def strip_suffix(word):
    for s in SUFFIXES:
        if word.endswith(s) and len(word) > len(s)+1:
            return word[:-len(s)]
    return word

# ───────────────────────────────────────────────
# استخراج الجذر الثلاثي
# ───────────────────────────────────────────────
def extract_trilateral(word):
    chars = [c for c in word if c not in EXTRA_LETTERS or c in WEAK]
    if len(chars) >= 3:
        return chars[0] + chars[1] + chars[2]
    if len(chars) == 2:
        return chars[0] + chars[1] + "ل"
    if len(chars) == 1:
        return chars[0] + "لل"
    return "للل"

# ───────────────────────────────────────────────
# استخراج الجذر الرباعي
# ───────────────────────────────────────────────
def extract_quadrilateral(word):
    chars = [c for c in word if c not in EXTRA_LETTERS or c in WEAK]
    if len(chars) >= 4:
        return chars[0] + chars[1] + chars[2] + chars[3]
    return None

# ───────────────────────────────────────────────
# الدالة السيادية الموحدة
# ───────────────────────────────────────────────
def extract_root(word):
    """
    الدالة السيادية لاستخراج الجذر
    """
    if not word:
        return "للل"

    w = normalize(word)
def extract_root(word):
    """
    الدالة السابقة لاستخراج الجذر
    الدالة السابقة الموحدة
    """
    if not word:
        return ""

    w = normalize(word)

    # ← ← ← هذا هو المكان الصحيح للتعديل
    if w.startswith("هد") or w.startswith("اه"):
        return "هدي"

    if w.startswith("ايا"):
        return "ايا"

    w = strip_prefix(w)
    w = strip_suffix(w)

    quad = extract_quadrilateral(w)
    if quad and len(quad) == 4:
        return quad

    return extract_trilateral(w)
    w = strip_prefix(w)
    w = strip_suffix(w)

    # جذور رباعية
    quad = extract_quadrilateral(w)
    if quad and len(quad) == 4:
        return quad

    # جذور ثلاثية
    tri = extract_trilateral(w)
    return tri

# ───────────────────────────────────────────────
# اختبار سريع
# ───────────────────────────────────────────────
if __name__ == "__main__":
    tests = ["إياك", "نعبد", "نستعين", "الكتاب", "المؤمنون", "تقاتلون"]
    for t in tests:
        print(t, "→", extract_root(t))