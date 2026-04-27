# mishkat_root_position_analysis.py
import csv
import re

from mishkat_root_engine import analyze_root
from mishkat_morph_engine_quran import get_quran_root

# -----------------------------
# تنظيف النص
# -----------------------------
def clean_text(text: str) -> str:
    text = re.sub(r"[ًٌٍَُِّْـ]", "", text)
    text = text.replace("ٰ", "")
    text = re.sub(r"[ۛۚۗۙۘۜ۝۞۩]", "", text)
    text = re.sub(r"[^ء-ي\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def tokenize(text: str):
    return text.split()

def read_quran_csv(path: str):
    verses = []
    with open(path, "r", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = None
        for row in reader:
            if not row or len(row) < 3:
                continue
            if header is None:
                header = row
                continue
            surah_raw, ayah_raw, text_raw = row
            if not surah_raw.isdigit() or not ayah_raw.isdigit():
                continue
            surah = int(surah_raw)
            ayah = int(ayah_raw)
            text = clean_text(text_raw)
            words = tokenize(text)
            verses.append({
                "surah": surah,
                "ayah": ayah,
                "text": text,
                "words": words
            })
    return verses

# -----------------------------
# التشغيل
# -----------------------------
if __name__ == "__main__":
    print("✓ Mishkat Quranic Morphology + Root Position Analysis — جاهز")

    verses = read_quran_csv("quran.csv")

    # عدّل المدى كما تريد
    for v in verses[:20]:
        print("\nسورة:", v["surah"], "آية:", v["ayah"])
        print("النص:", v["text"])

        for w in v["words"]:
            root = get_quran_root(w)

            if not root or len(root) != 3:
                print(f"  {w} → لا جذر ثلاثي صالح")
                continue

            try:
                analysis = analyze_root(root)

                print(f"\n  الكلمة: {w}")
                print(f"  الجذر: {root}")

                for letter_info in analysis["letters"]:
                    print(
                        f"    {letter_info['position']} → "
                        f"{letter_info['letter']} → "
                        f"{letter_info['core_function']} → "
                        f"{letter_info['existential_quality']}"
                    )

                print(f"  البصمة الوجودية للجذر: {analysis['root_signature']['dominant_quality']}")

            except Exception as e:
                print(f"  {w} → {root} → خطأ في التحليل: {e}")