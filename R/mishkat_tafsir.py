# -*- coding: utf-8 -*-
"""
Mishkat Tafsir Layer — ربط المحرك السيادي بالآية القرآنية
طبقة التفسير الوجودي: تحويل الأرقام إلى معنى + تفسير آيات + مقارنة وجودية
"""

import re
from mishkat_sovereign_v51 import run_sovereign_v51, LETTER_MODES


# ╔══════════════════════════════════════════════════════════════════╗
# ║  1 — تحويل الحالة العددية إلى معنى وجودي                        ║
# ╚══════════════════════════════════════════════════════════════════╝

def state_to_meaning(state):
    """
    تحويل المخرجات الرقمية للمحرك السيادي إلى معنى وجودي قابل للتفسير
    """
    meanings = []
    
    # الطاقة
    if state["energy"] > 1.3:
        meanings.append("طاقة فائضة 💥")
    elif state["energy"] > 1.1:
        meanings.append("طاقة نشطة ⚡")
    elif state["energy"] > 0.9:
        meanings.append("طاقة متوازنة 🌿")
    elif state["energy"] > 0.7:
        meanings.append("طاقة منخفضة 🌙")
    else:
        meanings.append("طاقة مستنزفة 🕯️")
    
    # القيمة الوجودية
    if state["value"] > 1.1:
        meanings.append("تضخم وجودي 📈")
    elif state["value"] > 0.95:
        meanings.append("ثبات وجودي 🪨")
    elif state["value"] > 0.8:
        meanings.append("تراجع وجودي 📉")
    else:
        meanings.append("انهيار وجودي 💔")
    
    # السيولة والقيد
    if state["flow"] > 1.2 and state["constraint"] < 0.3:
        meanings.append("انسياب مطلق 💧")
    elif state["flow"] > 1.0 and state["constraint"] < 0.5:
        meanings.append("حرية متحكمة 🦅")
    elif state["constraint"] > 0.8:
        meanings.append("قيد شديد 🔗")
    elif state["constraint"] > 0.5:
        meanings.append("قيد متوسط ⛓️")
    else:
        meanings.append("لا قيد 🕊️")
    
    # الامتداد والعمق
    if state["spread"] > 1.3 and state["depth"] > 1.2:
        meanings.append("امتداد عميق 🌊")
    elif state["spread"] > 1.2:
        meanings.append("امتداد واسع 🏜️")
    elif state["depth"] > 1.2:
        meanings.append("عمق كبير 🕳️")
    
    return " • ".join(meanings) if meanings else "حالة متوازنة ⚖️"


def extract_final_judgment(state):
    """
    استخراج الحكم الوجودي النهائي للجذر
    """
    score = (state["energy"] * 0.3 + 
             state["value"] * 0.3 + 
             state["flow"] * 0.2 + 
             (1.0 - min(1.0, state["constraint"])) * 0.1 +
             state["spread"] * 0.05 +
             state["depth"] * 0.05)
    
    if score > 1.1:
        return "إيجابي عالي 🌟", score
    elif score > 0.95:
        return "إيجابي متوسط ✨", score
    elif score > 0.8:
        return "محايد/متوازن ⚖️", score
    elif score > 0.65:
        return "سلبي متوسط 🌑", score
    else:
        return "سلبي عالي 💀", score


def get_root_signature_pattern(root_state):
    """
    استخراج نمط البصمة الوجودية للجذر
    """
    modes = []
    for sig in root_state["signature"]:
        if "EXPAND" in sig or "FLOW" in sig or "SCATTER" in sig:
            modes.append("توسع")
        elif "COMPRESS" in sig or "CONSTRICT" in sig or "BIND" in sig:
            modes.append("ضغط")
        elif "CUT" in sig or "SEPARATE" in sig:
            modes.append("قطع")
        elif "SHOCK" in sig:
            modes.append("صدمة")
        elif "CURVE" in sig or "ROTATE" in sig:
            modes.append("انحناء/دوران")
        elif "ANCHOR" in sig or "IMPRINT" in sig:
            modes.append("ترسيخ")
        elif "RELEASE" in sig or "VENT" in sig or "DISSIPATE" in sig:
            modes.append("تحرر")
        elif "MELT" in sig:
            modes.append("انصهار")
        elif "OSCILLATE" in sig:
            modes.append("تذبذب")
        elif "FORM" in sig or "CONTACT" in sig:
            modes.append("تشكل")
        elif "TIME" in sig:
            modes.append("زمن")
    
    if not modes:
        return "ثبات"
    
    from collections import Counter
    counter = Counter(modes)
    dominant = counter.most_common(1)[0][0]
    
    return f"{dominant} (الأغلب)"


# ╔══════════════════════════════════════════════════════════════════╗
# ║  2 — استخراج الجذر (بطريقة بسيطة قائمة على الحروف)              ║
# ╚══════════════════════════════════════════════════════════════════╝

def simple_root_extractor(word):
    """
    استخراج الجذر من الكلمة بطريقة بسيطة (للتجربة)
    في النسخة الكاملة، يجب ربطها بمستخرج الجذور الخاص بك
    """
    # إزالة التشكيل
    cleaned = re.sub(r"[ًٌٍَُِّْـ]", "", word)
    
    # استخراج الحروف الفريدة مع الحفاظ على الترتيب
    seen = set()
    root = []
    for ch in cleaned:
        if ch not in seen and ch.isalpha() and ch not in [" ", "َ", "ً", "ُ", "ٌ", "ِ", "ٍ", "ْ", "ّ", "ـ"]:
            if ch in "ابتثجحخدذرزسشصضطظعغفقكلمنهويأإآ":
                seen.add(ch)
                root.append(ch)
        if len(root) >= 3:
            break
    
    # إذا لم نحصل على 3 أحرف، نستخدم ما لدينا
    if len(root) < 3 and len(root) > 0:
        # نملأ بـ "ا" للحصول على 3 أحرف
        while len(root) < 3:
            root.append("ل")
    
    return "".join(root)[:3]


# ╔══════════════════════════════════════════════════════════════════╗
# ║  3 — تفسير كلمة واحدة                                            ║
# ╚══════════════════════════════════════════════════════════════════╝

def tafsir_word(word, root=None, custom_state=None, ayah_context=""):
    """
    تفسير كلمة واحدة في سياق آية
    """
    if root is None:
        root = simple_root_extractor(word)
    
    if custom_state:
        root_state = custom_state
    else:
        root_state = run_sovereign_v51(root)
    
    if not root_state:
        return None
    
    meaning = state_to_meaning(root_state)
    judgment, score = extract_final_judgment(root_state)
    pattern = get_root_signature_pattern(root_state)
    
    tafsir = f"""
╔══════════════════════════════════════════════════════════════════╗
║  📖 كلمة: {word}                                               ║
║  🌱 جذر: {root}                                                 ║
╠══════════════════════════════════════════════════════════════════╣
║  🔬 التحليل الوجودي:                                            ║
║     {meaning}                                                   ║
║                                                                 ║
║  📊 البصمة الإجرائية:                                           ║
║     {pattern}                                                   ║
║                                                                 ║
║  ⚖️ الحكم: {judgment} (القيمة: {score:.3f})                    ║
║                                                                 ║
║  🧾 التفاصيل:                                                   ║
║     • الطاقة: {root_state['energy']:.3f}                       ║
║     • القيمة: {root_state['value']:.3f}                        ║
║     • السيولة: {root_state['flow']:.3f}                        ║
║     • القيد: {root_state['constraint']:.3f}                    ║
║     • الامتداد: {root_state['spread']:.3f}                     ║
║     • العمق: {root_state['depth']:.3f}                         ║
╚══════════════════════════════════════════════════════════════════╝
"""
    return {
        "word": word,
        "root": root,
        "state": root_state,
        "judgment": judgment,
        "score": score,
        "meaning": meaning,
        "pattern": pattern,
        "tafsir_text": tafsir
    }


# ╔══════════════════════════════════════════════════════════════════╗
# ║  4 — تفسير آية كاملة                                             ║
# ╚══════════════════════════════════════════════════════════════════╝

def tafsir_ayah(ayah_text, verbose=True):
    """
    تفسير آية كاملة من خلال تحليل كل كلمة
    """
    # تقسيم الآية إلى كلمات
    words = re.findall(r'[\u0621-\u064A]+', ayah_text)
    results = []
    
    if verbose:
        print(f"\n{'='*70}")
        print(f"🔷 تفسير الآية: {ayah_text[:50]}...")
        print(f"{'='*70}\n")
    
    total_score = 0
    word_scores = []
    
    for word in words:
        if len(word) < 1:
            continue
        
        try:
            root = simple_root_extractor(word)
            if not root or len(root) < 1:
                if verbose:
                    print(f"⚠️ لا يمكن تحليل الكلمة: {word}")
                continue
            
            result = tafsir_word(word, root)
            if not result:
                continue
            
            if verbose:
                print(result["tafsir_text"])
            
            total_score += result["score"]
            word_scores.append({
                "word": word, 
                "score": result["score"], 
                "judgment": result["judgment"],
                "root": root
            })
            
            results.append(result)
            
        except Exception as e:
            if verbose:
                print(f"❌ خطأ في تحليل {word}: {e}")
    
    # تحليل الآية ككل
    if word_scores:
        avg_score = total_score / len(word_scores)
    else:
        avg_score = 0
    
    if verbose:
        print(f"\n{'='*70}")
        print(f"📊 التحليل الكلي للآية")
        print(f"{'='*70}")
        print(f"• عدد الكلمات المحللة: {len(word_scores)}")
        print(f"• مجموع القيم الوجودية: {total_score:.3f}")
        print(f"• متوسط القيمة: {avg_score:.3f}")
        
        if avg_score > 1.0:
            print(f"• طاقة الآية: مرتفعة جدًا 🔥")
        elif avg_score > 0.9:
            print(f"• طاقة الآية: مرتفعة ✨")
        elif avg_score > 0.8:
            print(f"• طاقة الآية: متوسطة 🌿")
        elif avg_score > 0.7:
            print(f"• طاقة الآية: منخفضة 🌙")
        else:
            print(f"• طاقة الآية: منخفضة جدًا 🕯️")
        
        if word_scores:
            strongest = max(word_scores, key=lambda x: x["score"])
            weakest = min(word_scores, key=lambda x: x["score"])
            print(f"\n• أقوى كلمة: {strongest['word']} ({strongest['score']:.3f}) [{strongest['root']}]")
            print(f"• أضعف كلمة: {weakest['word']} ({weakest['score']:.3f}) [{weakest['root']}]")
    
    return {
        "ayah": ayah_text,
        "words": results,
        "avg_score": avg_score,
        "total_score": total_score,
        "word_count": len(word_scores),
        "word_scores": word_scores
    }


# ╔══════════════════════════════════════════════════════════════════╗
# ║  5 — المقارنة الوجودية بين الآيات                                ║
# ╚══════════════════════════════════════════════════════════════════╝

def compare_ayahs(ayah1, ayah2, verbose=True):
    """
    مقارنة وجودية بين آيتين
    """
    if verbose:
        print(f"\n{'='*70}")
        print(f"🔷 المقارنة الوجودية بين آيتين")
        print(f"{'='*70}")
    
    result1 = tafsir_ayah(ayah1, verbose=verbose)
    result2 = tafsir_ayah(ayah2, verbose=verbose)
    
    avg1 = result1["avg_score"]
    avg2 = result2["avg_score"]
    
    if verbose:
        print(f"\n{'='*70}")
        print(f"📊 نتيجة المقارنة")
        print(f"{'='*70}")
        print(f"الآية الأولى (متوسط القيمة): {avg1:.3f}")
        print(f"الآية الثانية (متوسط القيمة): {avg2:.3f}")
    
    diff = avg1 - avg2
    if verbose:
        if diff > 0.1:
            print(f"الآية الأولى أكثر إيجابية/قوة من الثانية بفارق {diff:.3f}")
        elif diff < -0.1:
            print(f"الآية الثانية أكثر إيجابية/قوة من الأولى بفارق {abs(diff):.3f}")
        else:
            print(f"الآيتان متقاربتان في الطاقة الوجودية (فارق {abs(diff):.3f})")
    
    return {
        "ayah1_avg": avg1,
        "ayah2_avg": avg2,
        "difference": diff,
        "result1": result1,
        "result2": result2
    }


# ╔══════════════════════════════════════════════════════════════════╗
# ║  6 — تحليل البصمة الإجرائية للجذر                                ║
# ╚══════════════════════════════════════════════════════════════════╝

def analyze_root_semantics(root):
    """
    تحليل دلالي كامل لجذر واحد
    """
    state = run_sovereign_v51(root)
    if not state:
        return None
    
    return {
        "root": root,
        "energy": state["energy"],
        "value": state["value"],
        "flow": state["flow"],
        "constraint": state["constraint"],
        "spread": state["spread"],
        "depth": state["depth"],
        "meaning": state_to_meaning(state),
        "judgment": extract_final_judgment(state)[0],
        "judgment_score": extract_final_judgment(state)[1],
        "pattern": get_root_signature_pattern(state),
        "signature": state["signature"]
    }


# ╔══════════════════════════════════════════════════════════════════╗
# ║  7 — اختبارات                                                    ║
# ╚══════════════════════════════════════════════════════════════════╝

if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║         اختبار طبقة التفسير - Mishkat Tafsir Layer               ║")
    print("╚══════════════════════════════════════════════════════════════════╝")
    
    # اختبار تفسير آية
    tafsir_ayah("إياك نعبد وإياك نستعين")
    
    print("\n" + "="*70)
    print("اختبار المقارنة بين آيتين")
    print("="*70)
    
    compare_ayahs(
        "إياك نعبد وإياك نستعين",
        "تبت يدا أبي لهب وتب"
    )
    
    # اختبار تحليل جذور فردية
    print("\n" + "="*70)
    print("تحليل الجذور الفردية")
    print("="*70)
    
    test_roots = ["خلق", "علم", "كتب", "حسب", "ذكر", "نزل", "قال", "ربط"]
    for root in test_roots:
        analysis = analyze_root_semantics(root)
        if analysis:
            print(f"\n{root} → طاقة: {analysis['energy']:.3f} | قيمة: {analysis['value']:.3f} | "
                  f"حكم: {analysis['judgment']} | نمط: {analysis['pattern']}")