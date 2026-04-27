# Mishkat — True Root Extraction Engine (Universal)
# ملف: mishkat/root_engine.py

import re

def strip_diacritics(text: str) -> str:
    return re.sub(r"[ًٌٍَُِّْـٰ]", "", text)

def normalize_word(w: str) -> str:
    w = strip_diacritics(w)
    w = w.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")
    w = w.replace("ى", "ي")
    if w.endswith("ة"):
        w = w[:-1] + "ه"
    return w

def strip_affixes(w: str) -> str:
    if w.startswith("ال") and len(w) > 3:
        w = w[2:]
    if w[0] in ["ي", "ت", "ن", "ا"] and len(w) > 3:
        w = w[1:]
    if w.startswith("م") and len(w) > 3:
        w = w[1:]
    if w.startswith("س") and len(w) > 3:
        w = w[1:]
    return w

def normalize_weak(w: str) -> str:
    if len(w) > 3:
        w = w.replace("ا", "و")
    w = w.replace("او", "و").replace("اي", "ي")
    return w

def extract_root(word: str) -> str:
    w = normalize_word(word)
    w = strip_affixes(w)
    w = normalize_weak(w)

    letters = list(w)
    core = [c for c in letters if c not in ["ا", "و", "ي", "ه"]]

    if len(core) == 3:
        return "".join(core)

    if len(core) > 3:
        return "".join(core[-3:])

    if len(core) == 2:
        for c in letters:
            if c in ["ا", "و", "ي"]:
                core.append(c)
                break
        if len(core) == 3:
            return "".join(core)

    if len(letters) >= 3:
        return "".join(letters[-3:])

    return w

def get_root(word: str) -> str:
    return extract_root(word)