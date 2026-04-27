import re

ROOT_LEXICON = {
    "نعم","أمن","علم","كتب","ملك","عبد","هدى","هدي","دلل","ضلل","غضب","رحم",
    "قوم","قول","صدق","كذب","سجد","غفر","نصر","فتح","خلق","رزق","سير","عون"
}

PREFIXES = ["ال","وال","بال","كال","فال","لل","و","ف","ب","ك","ل","س"]
SUFFIXES = ["كما","هما","نا","كم","هم","هن","كن","ها","ه","ي","ك","ا","ان","ون","ين","ات","ة"]

PATTERNS = {
    "استفعل": (3,4,5),
    "افتعل": (2,3,4),
    "انفعل": (2,3,4),
    "تفاعل": (2,3,4),
    "فعّل": (0,1,3),
    "فاعل": (0,1,3),
    "مفعول": (1,2,4),
    "فعيل": (0,1,3),
    "فعول": (0,1,3),
    "فعل": (0,1,2)
}

def strip_affixes(w):
    for p in PREFIXES:
        if w.startswith(p) and len(w) > len(p)+2:
            w = w[len(p):]
    for s in SUFFIXES:
        if w.endswith(s) and len(w) > len(s)+2:
            w = w[:-len(s)]
    return w

def extract_by_pattern(w):
    for pat, idx in PATTERNS.items():
        if len(w) == len(pat):
            return w[idx[0]] + w[idx[1]] + w[idx[2]]
    return None

def extract_root(word):
    w = strip_affixes(word)
    r = extract_by_pattern(w)
    if r in ROOT_LEXICON:
        return r
    letters = [c for c in w if "ء" <= c <= "ي"]
    return "".join(letters[:3]) if len(letters) >= 3 else None

if __name__ == "__main__":
    print("✓ Step 4 جاهز")
    tests = ["أنعمت","يؤمنون","الضالين","هدى","المغضوب","نستعين"]
    for t in tests:
        print(t, "→", extract_root(t))