# Mishkat — Analyzer (Unified)
# ملف: mishkat/analyzer.py

from .root_engine_layers import analyze_layers
from mishkat_root_engine import extract_root   # 🔥 استدعاء المستخرج السيادي الحقيقي

def analyze_word(word):
    # طبقات الحروف
    layers, final_state = analyze_layers(word)

    # 🔥 استخراج الجذر الصحيح
    root = extract_root(word)

    return {
        "word": word,
        "root": root,
        "layers": layers,
        "result": final_state
    }