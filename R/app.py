# -*- coding: utf-8 -*-
"""
مِشكاة — النظام الأصيل v2.6 (العمل المؤكد)
القانون الأساسي: طاقة × مسار × نتيجة
"""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import re

# ═══════════════════════════════════════════════════════════════════
# ║ القسم الأول: معاني الحروف والبيانات السيادية
# ═══════════════════════════════════════════════════════════════════

LETTER_MEANINGS = {
    "ا": ["يفتح المسار", "لا تأثير (محور)", "يظهر النتيجة مباشرة", "علة", "محور الوجود — يفتح ولا يتحرك"],
    "ب": ["يطلق من نقطة", "يبني أثراً في المسار", "يختم بأثر باقٍ", "توليد", "نقطة البداية — يثبت الأثر"],
    "ت": ["لا يبدأ (ضعيف)", "يحدّ المسار ويوقفه", "يلزم النتيجة بحد", "غلق", "يحدد ويوقف — حرف حد"],
    "ث": ["يزرع الطاقة زمنياً", "يراكم الأثر عبر الزمن", "يتغير أو يثبت زمنياً", "تكرار", "يمدد الأثر في الزمن"],
    "ج": ["يشكل الطاقة", "يشكل المسار داخلياً", "تتشكل النتيجة بهيئة جديدة", "توليد", "يشكل ويوجه"],
    "ح": ["يفتح الطاقة", "يفتح المسار", "تنفتح النتيجة", "علة", "انفتاح وتوسع"],
    "خ": ["يحصر الطاقة", "يضيق المسار", "لا يختم (ضعيف)", "غلق", "حصر وتضييق"],
    "د": ["يطلق الطاقة بكثافة", "يزيد الكمية في المسار", "تقطع النتيجة وتثبت", "غلق", "كمية ثم قطع"],
    "ذ": ["يلامس الطاقة", "يلامس المسار", "تماس مباشر يُختم", "تكرار", "تماس ونقل"],
    "ر": ["يطلق امتداداً", "يمد المسار", "تمتد النتيجة", "تكرار", "امتداد واستمرار"],
    "ز": ["ينتزع الطاقة فجأة", "يضغط المسار مفاجأة", "ينتزع النتيجة", "غلق", "صدمة وانتزاع"],
    "س": ["يطلق انتشاراً", "يسرّع المسار", "تدخل النتيجة في شيء أكبر", "توليد", "انتشار وتسريع"],
    "ش": ["ينشر الطاقة", "ينشر المسار", "لا يختم (ضعيف)", "توليد", "انتشار واسع"],
    "ص": ["يحتوي الطاقة في نفسه", "يحتوي المسار", "لا يختم (ضعيف)", "غلق", "احتواء ذاتي"],
    "ض": ["يغير مستوى الطاقة", "يكثف المسار", "يتغير مستوى النتيجة", "تكرار", "تغير مستوى"],
    "ط": ["يحد الطاقة ويوجهها", "يحد المسار بقوة", "يفصل النتيجة بحد واضح", "غلق", "حد فاصل"],
    "ظ": ["يظهر الطاقة بقوة", "يوجه نحو الغلبة", "إطلاق ظاهر غالب", "توليد", "ظهور وغلبة"],
    "ع": ["يفاعل الطاقة", "يكشف المسار", "تتفاعل النتيجة", "توليد", "تفاعل وكشف"],
    "غ": ["يغوص في الطاقة", "يعمق المسار", "لا يختم (ضعيف)", "تكرار", "غوص وعمق"],
    "ف": ["يفصل الطاقة", "يفصل المسار", "تنفصل النتيجة", "غلق", "انفصال وقطع"],
    "ق": ["يضغط الطاقة", "يضغط المسار", "تبلغ النتيجة حدها", "غلق", "ضغط وحصر"],
    "ك": ["يحكم الطاقة", "يلتف المسار", "ينهار الإحكام أو يكتمل", "غلق", "إحكام والتفاف"],
    "ل": ["يطلق انتقالاً", "يحول المسار", "تتحول النتيجة", "توليد", "انتقال وتحويل"],
    "م": ["يطلق حركة", "يحرك المسار", "تغلق النتيجة وتحتوى", "توليد", "حركة واحتواء"],
    "ن": ["يرسخ الطاقة", "ضعيف في الوسط", "تترسخ النتيجة", "غلق", "ترسيخ وتثبيت"],
    "ه": ["يعلو بالطاقة", "يتجاوز المسار", "لا يختم (ضعيف)", "علة", "علو وتجاوز"],
    "و": ["ضعيف في البداية", "يصل المسار", "ضعيف في النهاية", "علة", "وصل وربط"],
    "ي": ["لا يبدأ (أضعف)", "يمد المسار للداخل", "يسحب النتيجة", "علة", "سحب وامتداد"],
}

# إضافة أشكال الحروف
for f in ["أ","إ","آ"]: LETTER_MEANINGS[f] = LETTER_MEANINGS["ا"]
for f in ["ؤ"]: LETTER_MEANINGS[f] = LETTER_MEANINGS["و"]
for f in ["ى","ئ"]: LETTER_MEANINGS[f] = LETTER_MEANINGS["ي"]

LETTER_TYPES = {
    "علة": ["ا","ح","ه","و","ي"],
    "توليد": ["ب","ج","س","ش","ظ","ع","ل","م"],
    "تكرار": ["ث","ذ","ر","ض","غ"],
    "غلق": ["ت","خ","د","ز","ص","ط","ف","ق","ك","ن"],
}

LETTER_VALUES = {
    "ا":0.9768,"ب":0.9421,"ت":0.94,"ث":0.7486,"ج":0.9489,"ح":0.9473,"خ":0.9517,"د":0.9643,"ذ":0.7,"ر":0.9362,
    "ز":0.951,"س":0.9708,"ش":0.9705,"ص":0.9679,"ض":0.8939,"ط":0.9398,"ظ":0.5846,"ع":0.9539,"غ":0.9096,"ف":0.9483,
    "ق":0.9534,"ك":0.957,"ل":0.9538,"م":0.9498,"ن":0.9693,"ه":0.9092,"و":0.8982,"ي":0.908,
}

LETTER_DIST = {
    "ا":{"L1":30.8,"L2":8.1,"L3":65.4},"ب":{"L1":23.6,"L2":38.0,"L3":42.4},
    "ت":{"L1":19.0,"L2":42.0,"L3":44.0},"ث":{"L1":38.2,"L2":36.4,"L3":34.5},
    "ج":{"L1":37.8,"L2":40.0,"L3":26.7},"ح":{"L1":44.6,"L2":32.3,"L3":24.7},
    "خ":{"L1":70.4,"L2":23.5,"L3":6.1},"د":{"L1":20.6,"L2":31.6,"L3":55.7},
    "ذ":{"L1":40.0,"L2":38.0,"L3":26.0},"ر":{"L1":20.2,"L2":40.4,"L3":43.1},
    "ز":{"L1":38.8,"L2":35.9,"L3":29.1},"س":{"L1":48.2,"L2":32.9,"L3":25.4},
    "ش":{"L1":69.0,"L2":20.9,"L3":11.6},"ص":{"L1":59.3,"L2":30.3,"L3":14.5},
    "ض":{"L1":34.8,"L2":33.7,"L3":34.8},"ط":{"L1":32.5,"L2":37.4,"L3":32.5},
    "ظ":{"L1":29.2,"L2":37.5,"L3":41.7},"ع":{"L1":47.3,"L2":23.3,"L3":30.2},
    "غ":{"L1":68.5,"L2":24.7,"L3":7.9},"ف":{"L1":31.6,"L2":39.0,"L3":34.2},
    "ق":{"L1":41.5,"L2":26.9,"L3":33.8},"ك":{"L1":51.3,"L2":30.7,"L3":20.7},
    "ل":{"L1":22.1,"L2":38.8,"L3":46.2},"م":{"L1":23.8,"L2":41.8,"L3":41.0},
    "ن":{"L1":50.0,"L2":22.8,"L3":31.0},"ه":{"L1":30.8,"L2":56.2,"L3":13.1},
    "و":{"L1":22.4,"L2":52.5,"L3":22.7},"ي":{"L1":4.5,"L2":38.2,"L3":55.9},
}

# ═══════════════════════════════════════════════════════════════════
# ║ القسم الثاني: دوال تحليل الجذر والكلمات
# ═══════════════════════════════════════════════════════════════════

TASHKEEL = re.compile(r'[\u064B-\u065F\u0670]')

def get_letter_type(letter: str) -> str:
    for t, letters in LETTER_TYPES.items():
        if letter in letters: return t
    return "توليد"

def analyze_root(root: str) -> dict:
    if not root: root = "عبد"
    chars = list(root[:3])
    while len(chars) < 3: chars.append("ل")
    for i,c in enumerate(chars):
        if c not in LETTER_MEANINGS: chars[i] = "ل"
    
    infos = []
    for i,c in enumerate(chars):
        pwr = LETTER_DIST.get(c,{}).get(f"L{i+1}",33)/100.0
        infos.append({
            "char":c,
            "type":get_letter_type(c),
            "value":LETTER_VALUES.get(c,0.9),
            "meaning":LETTER_MEANINGS[c][i],
            "pwr":pwr
        })
    
    energy = sum(inf["value"] for inf in infos) / 3
    tw = {"علة":1.2,"توليد":1.0,"تكرار":0.9,"غلق":0.8}
    for inf in infos: energy *= tw.get(inf["type"],1.0)
    
    final_val = sum(inf["value"] * inf["pwr"] for inf in infos) / 3
    final_val = max(0.3, min(1.2, final_val))
    
    flow = infos[1]["pwr"] * 0.8 + 0.4
    if infos[1]["type"]=="علة": flow *= 1.2
    flow = max(0.5, min(1.5, flow))
    
    constr = 0.1 + infos[2]["pwr"]*0.6
    if infos[2]["type"]=="غلق": constr += 0.2
    constr = min(1.0, constr)
    
    mood_map = {
        "غلق":("⚖️ استقرار","مستقر ومختوم"),
        "تكرار":("🌊 امتداد","ممتد ومستمر"),
        "علة":("🌀 تغير","متجاوز ومتغير"),
        "توليد":("✨ تشكل","متشكل ومتحقق")
    }
    mood, state = mood_map.get(infos[2]["type"],("✨ تشكل","متشكل ومتحقق"))
    
    return {
        "root":"".join(chars),
        "chars":infos,
        "energy":energy,
        "final_val":final_val,
        "flow":flow,
        "constraint":constr,
        "mood":mood,
        "state":state
    }

def interpret_metric(val, mtype):
    if mtype=="energy":
        if val<0.9: return "طاقة كامنة","تحتاج محفزاً للانطلاق","#6c757d"
        if val<=1.0: return "طاقة متزنة","مستقرة وجاهزة للعمل","#28a745"
        return "طاقة سيادية","مؤثرة وفائضة","#ffc107"
    if mtype=="value":
        if val<0.85: return "قيمة تأسيسية","بناء أولي","#17a2b8"
        if val<=0.95: return "قيمة وظيفية","تؤدي مهمة محددة","#28a745"
        return "قيمة جوهرية","أصل ثابت لا يتزعزع","#ffc107"
    if mtype=="flow":
        if val<0.8: return "جريان مقيد","تركيز عالٍ","#dc3545"
        if val<=1.0: return "جريان طبيعي","مرونة معتدلة","#28a745"
        return "فائض سيولة","تجاوز الحدود","#ffc107"
    if mtype=="constraint":
        if val<=0.05: return "تحرر كامل","انطلاق غير مقيد","#ffc107"
        return "مسار محكوم","انضباط هندسي","#17a2b8"
    return "مقياس","","#6c757d"

def simple_root(word: str) -> str:
    """مستخرج جذور محسن مع قاموس كامل للكلمات الشائعة"""
    cleaned = TASHKEEL.sub("", word)
    
    # ====================================================
    # 1. قاموس الكلمات الخاصة (جذورها لا تُستخرج آلياً)
    # ====================================================
    special_roots = {
        # كلمات الآية الأولى مع الواو وبدونها
        "نعبد": "عبد", "نَعْبُدُ": "عبد",
        "نستعين": "عون", "نَسْتَعِينُ": "عون",
        "إياك": "إيا", "إِيَّاكَ": "إيا",
        "وإياك": "إيا", "وَإِيَّاكَ": "إيا",
        "اهدنا": "هدي", "اهْدِنَا": "هدي",
        "الصراط": "صرط", "الصِّرَاطَ": "صرط",
        "المستقيم": "قوم", "الْمُسْتَقِيمَ": "قوم",
        "واياك": "إيا",
        
        # كلمات السورة الثانية
        "تبت": "تبب", "تَبَّتْ": "تبب",
        "يدا": "يدي", "يَدَا": "يدي",
        "أبي": "ابو", "أَبِي": "ابو",
        "لهب": "لهب", "لَهَبٍ": "لهب",
        "وتب": "تبب", "وَتَبَّ": "تبب",
        
        # أسماء الله الحسنى
        "الله": "اله", "اللَّهِ": "اله",
        "الرحمن": "رحم", "الرَّحْمَـٰنِ": "رحم",
        "الرحيم": "رحم", "الرَّحِيمِ": "رحم",
        "الملك": "ملك", "مَالِكِ": "ملك",
        
        # أفعال شائعة
        "قال": "قول", "يقول": "قول",
        "قام": "قوم", "يقوم": "قوم",
        "هدى": "هدي", "يهدي": "هدي",
        "رمى": "رمي", "يرمي": "رمي",
        "دعا": "دعو", "يدعو": "دعو",
        "مشى": "مشي", "يمشي": "مشي",
        "جاء": "جيا", "يجيء": "جيا",
        "شاء": "شيا", "يشاء": "شيا",
        "كان": "كون", "يكون": "كون",
        "علم": "علم", "يعلم": "علم",
        "عمل": "عمل", "يعمل": "عمل",
        "غفر": "غفر", "يغفر": "غفر",
        "نصر": "نصر", "ينصر": "نصر",
        "فتح": "فتح", "يفتح": "فتح",
        "ذكر": "ذكر", "يذكر": "ذكر",
        "شكر": "شكر", "يشكر": "شكر",
        "قدر": "قدر", "يقدر": "قدر",
        "كتب": "كتب", "يكتب": "كتب",
        "قرأ": "قرأ", "يقرأ": "قرأ",
        "رزق": "رزق", "يرزق": "رزق",
        "خلق": "خلق", "يخلق": "خلق",
        "رب": "ربب", "ربنا": "ربب",
    }
    
    if word in special_roots:
        return special_roots[word]
    
    # ====================================================
    # 2. إزالة حروف المعاني والزوائد
    # ====================================================
    special_prefixes = ["و", "ف", "ب", "ك", "ل", "ت", "س", "ق", "ا", "أ", "إ", "آ", "ما", "سوف", "س", "ي"]
    for p in special_prefixes:
        if cleaned.startswith(p):
            cleaned = cleaned[len(p):]
            # بعد إزالة البادئة، تحقق مرة أخرى من القاموس
            if cleaned in special_roots:
                return special_roots[cleaned]
            break
    
    # ====================================================
    # 3. إزالة "ال" التعريف
    # ====================================================
    if cleaned.startswith("ال"):
        cleaned = cleaned[2:]
        if cleaned in special_roots:
            return special_roots[cleaned]
    
    # ====================================================
    # 4. استخراج الحروف الصالحة
    # ====================================================
    valid_letters = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"
    letters = [c for c in cleaned if c in valid_letters]
    
    # ====================================================
    # 5. معالجة الحروف الناقصة (جذور ثنائية أو فردية)
    # ====================================================
    if len(letters) >= 3:
        return "".join(letters[:3])
    elif len(letters) == 2:
        return letters[0] + letters[1] + "ل"
    elif len(letters) == 1:
        return letters[0] + "لل"
    
    # ====================================================
    # 6. جذر افتراضي آمن
    # ====================================================
    return "عبد"

def extract_words(text: str) -> list:
    """استخراج الكلمات من النص بشكل آمن"""
    text = TASHKEEL.sub("", text)
    words = re.findall(r'[\u0621-\u064A]+', text)
    
    # حروف المعاني المنفردة التي يجب تجاهلها
    ignored = {"و","ف","ب","ك","ل","ت","س","ق","ا","أ","إ","آ","م","ن","ي"}
    
    result = []
    for w in words:
        if len(w) >= 2 and w not in ignored:
            result.append(w)
    
    # إزالة التكرار مع الحفاظ على الترتيب
    seen = set()
    unique = []
    for w in result:
        if w not in seen:
            seen.add(w)
            unique.append(w)
    
    return unique

def analyze_word(word: str) -> dict:
    root = simple_root(word)
    return analyze_root(root)# ═══════════════════════════════════════════════════════════════════
# ║ القسم الثالث: واجهة Streamlit
# ═══════════════════════════════════════════════════════════════════

st.set_page_config(page_title="مِشكاة", page_icon="🔷", layout="wide")

st.markdown("""
<style>
    .stApp { direction: rtl; background-color: #0a0c10; color: #e0e0e0; }
    .main-header { text-align: center; background: #1a1a2e; border-radius: 20px; padding: 20px; margin-bottom: 30px; }
    .char-card { background: #1e1e2e; border-radius: 15px; padding: 15px; text-align: center; border-right: 4px solid #FFD700; margin: 10px 0; cursor: pointer; }
    .big-char { font-size: 48px; color: #FFD700; }
    .type-badge { background: #2c2c3e; padding: 2px 12px; border-radius: 20px; font-size: 12px; }
    .detail-card { background: linear-gradient(135deg, #1a1a2e, #16213e); border-radius: 20px; padding: 25px; border: 1px solid #FFD70033; }
    .position-box { background: #0d1117; border-radius: 12px; padding: 15px; text-align: center; margin: 5px; border-right: 3px solid #FFD700; }
    .interpret-card { background: #1e1e2e; border-radius: 10px; padding: 8px 12px; margin-top: 8px; border-right: 4px solid; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header"><h1>🔷 مِشكاة</h1><p>طاقة × مسار × نتيجة</p></div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("🧭 القائمة")
    page = st.radio("", [
        "🏷️ بطاقات الحروف الوجودية",
        "🔬 تحليل جذر",
        "⚖️ مقارنة جذرين",
        "📖 تفسير آية",
        "⚖️ مقارنة آيتين"
    ])
    st.markdown("---")
    st.caption("مِشكاة v2.6 | خِت فِت")

# ─── صفحة 1: بطاقات الحروف ────────────────────────────────────────
if page == "🏷️ بطاقات الحروف الوجودية":
    st.header("🏷️ بطاقات الحروف الوجودية")
    letters = [l for l in LETTER_MEANINGS.keys() if l not in ["أ","إ","آ","ؤ","ى","ئ"]]
    cols = st.columns(7)
    for i,l in enumerate(sorted(letters)):
        if cols[i%7].button(l, key=f"btn_{l}"):
            st.session_state["selected_letter"] = l
    sel = st.session_state.get("selected_letter","ر")
    if sel in LETTER_MEANINGS:
        info = {
            "char":sel,
            "type":get_letter_type(sel),
            "val":LETTER_VALUES.get(sel,0),
            "L1":LETTER_MEANINGS[sel][0],
            "L2":LETTER_MEANINGS[sel][1],
            "L3":LETTER_MEANINGS[sel][2],
            "desc":LETTER_MEANINGS[sel][4],
            "dist":LETTER_DIST.get(sel,{"L1":33,"L2":33,"L3":33})
        }
        type_icon = {"علة":"🌀","توليد":"✨","تكرار":"🔁","غلق":"🔒"}.get(info["type"],"⚙️")
        st.markdown(f"""
        <div class="detail-card">
            <div style="font-size:80px; text-align:center; color:#FFD700;">{sel}</div>
            <div style="text-align:center;"><span class="type-badge" style="font-size:16px;">{type_icon} {info["type"]}</span></div>
            <div style="text-align:center; margin:15px 0;"><i>{info["desc"]}</i></div>
            <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:15px;">
                <div class="position-box"><div style="color:#FFD700;">L₁</div><div>{info["L1"]}</div><div>📊 {info["dist"]["L1"]:.1f}%</div></div>
                <div class="position-box"><div style="color:#FFD700;">L₂</div><div>{info["L2"]}</div><div>📊 {info["dist"]["L2"]:.1f}%</div></div>
                <div class="position-box"><div style="color:#FFD700;">L₃</div><div>{info["L3"]}</div><div>📊 {info["dist"]["L3"]:.1f}%</div></div>
            </div>
            <div style="background:#0d1117; border-radius:15px; padding:15px; margin-top:20px; text-align:center;">
                القيمة الوجودية: <b style="color:#FFD700;">{info["val"]:.4f}</b>
            </div>
        </div>
        """, unsafe_allow_html=True)
        fig = go.Figure(go.Bar(x=["L₁","L₂","L₃"], y=[info["dist"]["L1"],info["dist"]["L2"],info["dist"]["L3"]],
            marker_color=["#FFD700","#FFA500","#FF6B6B"]))
        fig.update_layout(title="توزيع الحرف", template="plotly_dark", height=300)
        st.plotly_chart(fig, use_container_width=True)

# ─── صفحة 2: تحليل جذر ────────────────────────────────────────────
elif page == "🔬 تحليل جذر":
    st.header("🔬 تحليل جذر")
    root_in = st.text_input("الجذر الثلاثي", "خلق", max_chars=3)
    if st.button("تحليل"):
        res = analyze_root(root_in)
        st.subheader(f"📌 {res['root']}")
        cols = st.columns(3)
        for i,col in enumerate(cols):
            col.markdown(f"""
            <div class="position-box">
                <div style="font-size:36px;">{res['chars'][i]['char']}</div>
                <div>{res['chars'][i]['type']}</div>
                <div><b>L{i+1}</b></div>
                <div>{res['chars'][i]['meaning']}</div>
                <div>قوة: {res['chars'][i]['pwr']:.1%}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("---")
        metrics = [("🔋 الطاقة",res['energy'],"energy"),
                   ("⚖️ القيمة",res['final_val'],"value"),
                   ("💧 السيولة",res['flow'],"flow"),
                   ("🔗 القيد",res['constraint'],"constraint")]
        mcols = st.columns(4)
        for i,(label,val,mtype) in enumerate(metrics):
            txt,desc,color = interpret_metric(val,mtype)
            with mcols[i]:
                st.metric(label, f"{val:.3f}")
                st.markdown(f"""
                <div class="interpret-card" style="border-right-color: {color};">
                    <b>{txt}</b><br><span style="font-size:12px;">{desc}</span>
                </div>
                """, unsafe_allow_html=True)
        st.success(f"**المآل الوجودي:** {res['state']} ({res['mood']})")

# ─── صفحة 3: مقارنة جذرين ─────────────────────────────────────────
elif page == "⚖️ مقارنة جذرين":
    st.header("⚖️ مقارنة جذرين")
    c1,c2 = st.columns(2)
    with c1: r1 = st.text_input("الجذر الأول","خلق",max_chars=3)
    with c2: r2 = st.text_input("الجذر الثاني","نزل",max_chars=3)
    if st.button("قارن"):
        res1,res2 = analyze_root(r1), analyze_root(r2)
        comp = []
        for m,key in [("الطاقة","energy"),("القيمة","final_val"),("السيولة","flow"),("القيد","constraint")]:
            v1,v2 = res1[key], res2[key]
            t1,d1,_ = interpret_metric(v1,key)
            t2,d2,_ = interpret_metric(v2,key)
            comp.append({"المقياس":m, res1['root']:f"{v1:.3f}\n{t1}", res2['root']:f"{v2:.3f}\n{t2}"})
        st.dataframe(pd.DataFrame(comp), use_container_width=True)
        fig = go.Figure()
        fig.add_trace(go.Bar(name=res1['root'], x=["طاقة","قيمة"], y=[res1['energy'],res1['final_val']]))
        fig.add_trace(go.Bar(name=res2['root'], x=["طاقة","قيمة"], y=[res2['energy'],res2['final_val']]))
        fig.update_layout(barmode="group", template="plotly_dark", height=400)
        st.plotly_chart(fig, use_container_width=True)
        if res1['energy']>res2['energy']:
            st.success(f"{res1['root']} أكثر طاقة من {res2['root']} بفارق {res1['energy']-res2['energy']:.3f}")
        else:
            st.success(f"{res2['root']} أكثر طاقة من {res1['root']} بفارق {res2['energy']-res1['energy']:.3f}")

# ─── صفحة 4: تفسير آية ────────────────────────────────────────────
elif page == "📖 تفسير آية":
    st.header("📖 التفسير الوجودي لآية")
    ayah = st.text_area("أدخل الآية:", "إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ", height=120)
    if st.button("تفسير الآية"):
        words = extract_words(ayah)
        if not words:
            st.warning("لم يتم العثور على كلمات صالحة")
        else:
            results = []
            for word in words:
                res = analyze_word(word)
                results.append({"word": word, "root": res["root"], "analysis": res})
            
            st.markdown(f"**عدد الكلمات المحللة:** {len(results)}")
            if results:
                roots_display = "، ".join([f"{r['word']} ← {r['root']}" for r in results])
                st.info(f"📖 الجذور المستخرجة: {roots_display}")
                energies = [r["analysis"]["energy"] for r in results]
                fig = go.Figure(go.Scatter(x=list(range(1,len(energies)+1)), y=energies, mode='lines+markers',
                    line=dict(color='#FFD700'), marker=dict(size=8)))
                fig.update_layout(title="منحنى الطاقة للآية", xaxis_title="ترتيب الكلمة", template="plotly_dark")
                st.plotly_chart(fig, use_container_width=True)
                for r in results:
                    ana = r["analysis"]
                    with st.expander(f"📌 {r['word']} (الجذر: {ana['root']})"):
                        col1, col2 = st.columns(2)
                        with col1:
                            st.write(f"**L₁:** {ana['chars'][0]['meaning']} ({ana['chars'][0]['type']})")
                            st.write(f"**L₂:** {ana['chars'][1]['meaning']} ({ana['chars'][1]['type']})")
                            st.write(f"**L₃:** {ana['chars'][2]['meaning']} ({ana['chars'][2]['type']})")
                        with col2:
                            for m,key in [("الطاقة",'energy'),("القيمة",'final_val'),("السيولة",'flow'),("القيد",'constraint')]:
                                val = ana[key]
                                txt,desc,_ = interpret_metric(val,key)
                                st.markdown(f"**{m}:** {val:.3f} — {txt}")
                        st.success(f"**المآل:** {ana['state']} ({ana['mood']})")
                avg_e = sum(r["analysis"]["energy"] for r in results)/len(results)
                st.info(f"**متوسط طاقة الآية:** {avg_e:.3f}")

# ─── صفحة 5: مقارنة آيتين ─────────────────────────────────────────
else:
    st.header("⚖️ مقارنة وجودية بين آيتين")
    col1, col2 = st.columns(2)
    with col1:
        ayah1 = st.text_area("الآية الأولى:", "إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ", height=100)
    with col2:
        ayah2 = st.text_area("الآية الثانية:", "تَبَّتْ يَدَا أَبِي لَهَبٍ وَتَبَّ", height=100)
    if st.button("مقارنة الآيتين"):
        def process(ayah):
            words = extract_words(ayah)
            if not words:
                return 0.8, 0.8, []
            res_list = []
            roots_list = []
            for w in words:
                ana = analyze_word(w)
                res_list.append(ana)
                roots_list.append(ana["root"])
            if not res_list:
                return 0.8, 0.8, []
            energies = [r["energy"] for r in res_list]
            values = [r["final_val"] for r in res_list]
            return sum(energies)/len(energies), sum(values)/len(values), roots_list
        e1, v1, roots1 = process(ayah1)
        e2, v2, roots2 = process(ayah2)
        st.subheader("مقارنة المتوسطات")
        st.dataframe(pd.DataFrame({
            "المقياس": ["الطاقة", "القيمة"],
            "الآية الأولى": [f"{e1:.3f}", f"{v1:.3f}"],
            "الآية الثانية": [f"{e2:.3f}", f"{v2:.3f}"]
        }), use_container_width=True)
        st.info(f"🔹 جذور الآية الأولى: {', '.join(roots1) if roots1 else 'لا توجد'}")
        st.info(f"🔹 جذور الآية الثانية: {', '.join(roots2) if roots2 else 'لا توجد'}")
        fig = go.Figure()
        fig.add_trace(go.Bar(name="الآية الأولى", x=["طاقة","قيمة"], y=[e1,v1]))
        fig.add_trace(go.Bar(name="الآية الثانية", x=["طاقة","قيمة"], y=[e2,v2]))
        fig.update_layout(barmode="group", template="plotly_dark", height=400)
        st.plotly_chart(fig, use_container_width=True)
        if e1 > e2:
            st.success(f"الآية الأولى أكثر طاقة من الثانية بفارق {e1-e2:.3f}")
        elif e2 > e1:
            st.success(f"الآية الثانية أكثر طاقة من الأولى بفارق {e2-e1:.3f}")
        else:
            st.info("الآيتان متساويتان في الطاقة تقريباً")