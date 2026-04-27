# Mishkat — Tafsir Engine Core
# ملف: tafsir_engine.py

from mishkat_letter_energy import LETTER_ENERGY
import re

def clean_letter(l: str) -> str:
    l = re.sub(r"[ًٌٍَُِّْـ]", "", l)
    l = l.strip()
    mapping = {
        "ﺣ": "ح", "ﺤ": "ح", "ﺢ": "ح", "حـ": "ح", "ـح": "ح", "ـحـ": "ح",
        "ﺱ": "س", "ﺲ": "س", "سـ": "س", "ـس": "س", "ـسـ": "س",
        "ﺹ": "ص", "ﺺ": "ص", "صـ": "ص", "ـص": "ص", "ـصـ": "ص",
        "ﺽ": "ض", "ﺾ": "ض", "ضـ": "ض", "ـض": "ض", "ـضـ": "ض",
        "ﻉ": "ع", "ﻊ": "ع", "عـ": "ع", "ـع": "ع", "ـعـ": "ع",
        "ﻕ": "ق", "ﻖ": "ق", "قـ": "ق", "ـق": "ق", "ـقـ": "ق",
        "ﻙ": "ك", "ﻚ": "ك", "كـ": "ك", "ـك": "ك", "ـكـ": "ك",
        "ﻝ": "ل", "ﻞ": "ل", "لـ": "ل", "ـل": "ل", "ـلـ": "ل",
        "ﻡ": "م", "ﻢ": "م", "مـ": "م", "ـم": "م", "ـمـ": "م",
        "ﻥ": "ن", "ﻦ": "ن", "نـ": "ن", "ـن": "ن", "ـنـ": "ن",
        "ﻭ": "و", "ﻮ": "و",
        "ﻱ": "ي", "ﻲ": "ي", "يـ": "ي", "ـي": "ي", "ـيـ": "ي",
    }
    return mapping.get(l, l)

def full_root_meaning(L1, L2, L3, E1, E2, E3, final_state):
    return (
        f"هذا الجذر يصف طاقة {E1['L1']} "
        f"تتحول عبر {E2['L2']} "
        f"وتُختم بـ {E3['L3']}، "
        f"مما ينتج حالة: {final_state}"
    )

def root_event(E1, E2, E3):
    return f"تحول {E1['L1']} عبر {E2['L2']} وصولًا إلى {E3['L3']}."

def root_dynamics(E1, E2, E3):
    return (
        f"ديناميكية الجذر تبدأ بـ {E1['L1']}، "
        f"ثم تتحرك بطاقة {E2['L2']}، "
        f"وتستقر في {E3['L3']}."
    )

def root_geometry(E1, E2, E3):
    if E1['L1'] in ["انضغاط", "انقباض"]:
        start = "انضغاطي"
    elif E1['L1'] in ["انسياب", "لين"]:
        start = "موجي"
    else:
        start = "خطي"

    if E2['L2'] in ["تسريع", "تنشيط"]:
        mid = "متسارع"
    elif E2['L2'] in ["تحويل المسار", "توجيه"]:
        mid = "منحني"
    else:
        mid = "مستقيم"

    if E3['L3'] in ["تلاشي", "تبديد"]:
        end = "متلاشي"
    elif E3['L3'] in ["تثبيت", "إحكام"]:
        end = "مغلق"
    else:
        end = "مفتوح"

    return f"الهندسة: {start} → {mid} → {end}"

def root_field(E1, E2, E3):
    if E1['L1'] in ["احتواء", "انضغاط", "تفاعل"]:
        return "مجال داخلي"
    if E2['L2'] in ["توجيه", "تحويل المسار"]:
        return "مجال حركي"
    if E3['L3'] in ["انتشار", "تحرر"]:
        return "مجال خارجي"
    return "مجال عام"

def root_signature(event, geometry, field):
    return f"{event} • {geometry} • {field}"

def tafsir_line(word, root, final_state, event, field):
    return (
        f"في كلمة «{word}» يظهر الجذر «{root}» كحركة وجودية "
        f"تنتج حالة «{final_state}»، "
        f"ويعمل هذا الجذر في {field}، "
        f"ويمكن تلخيص حدثه في: {event}"
    )

def analyze_root_from_layers(layers, final_state, root, word):
    if len(layers) != 3:
        return None

    L1 = clean_letter(layers[0]["letter"])
    L2 = clean_letter(layers[1]["letter"])
    L3 = clean_letter(layers[2]["letter"])

    E1 = LETTER_ENERGY[L1]
    E2 = LETTER_ENERGY[L2]
    E3 = LETTER_ENERGY[L3]

    meaning = full_root_meaning(L1, L2, L3, E1, E2, E3, final_state)
    event = root_event(E1, E2, E3)
    dynamics = root_dynamics(E1, E2, E3)
    geometry = root_geometry(E1, E2, E3)
    field = root_field(E1, E2, E3)
    signature = root_signature(event, geometry, field)
    tafsir = tafsir_line(word, root, final_state, event, field)

    return {
        "L1": L1,
        "L2": L2,
        "L3": L3,
        "E1": E1,
        "E2": E2,
        "E3": E3,
        "final_state": final_state,
        "root": root,
        "meaning": meaning,
        "event": event,
        "dynamics": dynamics,
        "geometry": geometry,
        "field": field,
        "signature": signature,
        "tafsir": tafsir,
    }