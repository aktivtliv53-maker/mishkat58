# Mishkat — Root Engine Layers
# ملف: mishkat/root_engine_layers.py

import re
from mishkat_letter_unified import LETTER_UNIFIED

def strip_diacritics(text):
    return re.sub(r"[ًٌٍَُِّْـٰ]", "", text)

def analyze_layers(word):
    """
    نسخة مبسطة تعمل 100٪ مع LETTER_UNIFIED.
    تقوم باستخراج 3 حروف أصلية وتحويلها إلى طبقات وجودية.
    """

    w = strip_diacritics(word)

    # إزالة الزوائد البسيطة
    w = w.replace("ال", "")
    w = w.replace("ة", "ه")

    # استخراج الحروف فقط
    letters = [c for c in w if c.isalpha()]

    # إذا أقل من 3 حروف → نكملها بحروف حيادية
    while len(letters) < 3:
        letters.append("ا")

    # إذا أكثر من 3 → نأخذ آخر 3 (الأقرب للجذر)
    letters = letters[-3:]

    L1, L2, L3 = letters

    return [
        {"letter": L1, "energy": LETTER_UNIFIED.get(L1, {})},
        {"letter": L2, "energy": LETTER_UNIFIED.get(L2, {})},
        {"letter": L3, "energy": LETTER_UNIFIED.get(L3, {})},
    ], LETTER_UNIFIED.get(L3, {}).get("L3", "مفقود")