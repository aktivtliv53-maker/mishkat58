# -*- coding: utf-8 -*-
"""
مِشكاة — النظام الأصيل
الإصدار المستقر v1.1
القانون الأساسي: طاقة × مسار × نتيجة
"""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd

# ═══════════════════════════════════════════════════════════════════
# ║ القسم الأول: مصفوفة البيانات السيادية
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

# تعويض أشكال الحروف
for form in ["أ", "إ", "آ"]:
    LETTER_MEANINGS[form] = LETTER_MEANINGS["ا"]
for form in ["ؤ"]:
    LETTER_MEANINGS[form] = LETTER_MEANINGS["و"]
for form in ["ى", "ئ"]:
    LETTER_MEANINGS[form] = LETTER_MEANINGS["ي"]

LETTER_TYPES = {
    "علة": ["ا", "ح", "ه", "و", "ي"],
    "توليد": ["ب", "ج", "س", "ش", "ظ", "ع", "ل", "م"],
    "تكرار": ["ث", "ذ", "ر", "ض", "غ"],
    "غلق": ["ت", "خ", "د", "ز", "ص", "ط", "ف", "ق", "ك", "ن"],
}

LETTER_VALUES = {
    "ا": 0.9768, "ب": 0.9421, "ت": 0.94, "ث": 0.7486, "ج": 0.9489,
    "ح": 0.9473, "خ": 0.9517, "د": 0.9643, "ذ": 0.7, "ر": 0.9362,
    "ز": 0.951, "س": 0.9708, "ش": 0.9705, "ص": 0.9679, "ض": 0.8939,
    "ط": 0.9398, "ظ": 0.5846, "ع": 0.9539, "غ": 0.9096, "ف": 0.9483,
    "ق": 0.9534, "ك": 0.957, "ل": 0.9538, "م": 0.9498, "ن": 0.9693,
    "ه": 0.9092, "و": 0.8982, "ي": 0.908,
}

LETTER_DISTRIBUTION = {
    "ا": {"L1": 30.8, "L2": 8.1, "L3": 65.4}, "ب": {"L1": 23.6, "L2": 38.0, "L3": 42.4},
    "ت": {"L1": 19.0, "L2": 42.0, "L3": 44.0}, "ث": {"L1": 38.2, "L2": 36.4, "L3": 34.5},
    "ج": {"L1": 37.8, "L2": 40.0, "L3": 26.7}, "ح": {"L1": 44.6, "L2": 32.3, "L3": 24.7},
    "خ": {"L1": 70.4, "L2": 23.5, "L3": 6.1}, "د": {"L1": 20.6, "L2": 31.6, "L3": 55.7},
    "ذ": {"L1": 40.0, "L2": 38.0, "L3": 26.0}, "ر": {"L1": 20.2, "L2": 40.4, "L3": 43.1},
    "ز": {"L1": 38.8, "L2": 35.9, "L3": 29.1}, "س": {"L1": 48.2, "L2": 32.9, "L3": 25.4},
    "ش": {"L1": 69.0, "L2": 20.9, "L3": 11.6}, "ص": {"L1": 59.3, "L2": 30.3, "L3": 14.5},
    "ض": {"L1": 34.8, "L2": 33.7, "L3": 34.8}, "ط": {"L1": 32.5, "L2": 37.4, "L3": 32.5},
    "ظ": {"L1": 29.2, "L2": 37.5, "L3": 41.7}, "ع": {"L1": 47.3, "L2": 23.3, "L3": 30.2},
    "غ": {"L1": 68.5, "L2": 24.7, "L3": 7.9}, "ف": {"L1": 31.6, "L2": 39.0, "L3": 34.2},
    "ق": {"L1": 41.5, "L2": 26.9, "L3": 33.8}, "ك": {"L1": 51.3, "L2": 30.7, "L3": 20.7},
    "ل": {"L1": 22.1, "L2": 38.8, "L3": 46.2}, "م": {"L1": 23.8, "L2": 41.8, "L3": 41.0},
    "ن": {"L1": 50.0, "L2": 22.8, "L3": 31.0}, "ه": {"L1": 30.8, "L2": 56.2, "L3": 13.1},
    "و": {"L1": 22.4, "L2": 52.5, "L3": 22.7}, "ي": {"L1": 4.5, "L2": 38.2, "L3": 55.9},
}

# ═══════════════════════════════════════════════════════════════════
# ║ القسم الثاني: الدوال المساعدة
# ═══════════════════════════════════════════════════════════════════

def get_letter_type(letter: str) -> str:
    for t, letters in LETTER_TYPES.items():
        if letter in letters:
            return t
    return "توليد"

def get_letter_full_info(letter: str) -> dict:
    if letter not in LETTER_MEANINGS:
        return None
    return {
        "char": letter,
        "type": get_letter_type(letter),
        "value": LETTER_VALUES.get(letter, 0.9),
        "L1_meaning": LETTER_MEANINGS[letter][0],
        "L2_meaning": LETTER_MEANINGS[letter][1],
        "L3_meaning": LETTER_MEANINGS[letter][2],
        "description": LETTER_MEANINGS[letter][4],
        "dist": LETTER_DISTRIBUTION.get(letter, {"L1": 33, "L2": 33, "L3": 33}),
    }

def analyze_root(root: str) -> dict:
    if len(root) < 3:
        root = root.ljust(3, "ل")
    chars = root[:3]
    infos = []
    for i, c in enumerate(chars):
        if c in LETTER_MEANINGS:
            pos = f"L{i+1}"
            dist_key = f"L{i+1}"
            infos.append({
                "char": c,
                "type": get_letter_type(c),
                "value": LETTER_VALUES.get(c, 0.9),
                "meaning": LETTER_MEANINGS[c][i],
                "pwr": LETTER_DISTRIBUTION.get(c, {}).get(dist_key, 33) / 100.0
            })
        else:
            return None
    if len(infos) < 3:
        return None
    energy = sum(inf["value"] for inf in infos) / 3
    type_weights = {"علة": 1.2, "توليد": 1.0, "تكرار": 0.9, "غلق": 0.8}
    for inf in infos:
        energy *= type_weights.get(inf["type"], 1.0)
    final_val = sum(inf["value"] * inf["pwr"] for inf in infos) / 3
    final_val = max(0.5, min(1.2, final_val))
    mood_map = {
        "غلق": ("⚖️ استقرار", "مستقر ومختوم"),
        "تكرار": ("🌊 امتداد", "ممتد ومستمر"),
        "علة": ("🌀 تغير", "متجاوز ومتغير"),
        "توليد": ("✨ تشكل", "متشكل ومتحقق")
    }
    mood, state = mood_map.get(infos[2]["type"], ("✨ تشكل", "متشكل ومتحقق"))
    return {
        "root": root,
        "chars": infos,
        "energy": energy,
        "final_val": final_val,
        "mood": mood,
        "state": state
    }

# ═══════════════════════════════════════════════════════════════════
# ║ القسم الثالث: الواجهة
# ═══════════════════════════════════════════════════════════════════

st.set_page_config(page_title="مِشكاة", page_icon="🔷", layout="wide")

st.markdown("""
<style>
    .stApp { direction: rtl; background-color: #0a0c10; color: #e0e0e0; }
    .main-header { text-align: center; padding: 20px; background: linear-gradient(135deg, #1a1a2e, #16213e); border-radius: 20px; margin-bottom: 30px; }
    .char-card { background: #1e1e2e; border-radius: 15px; padding: 15px; text-align: center; border-right: 4px solid #FFD700; margin: 10px 0; cursor: pointer; transition: all 0.3s; }
    .char-card:hover { transform: translateY(-3px); box-shadow: 0 5px 20px rgba(255,215,0,0.2); }
    .big-char { font-size: 48px; font-weight: bold; color: #FFD700; }
    .type-badge { background: #2c2c3e; padding: 2px 12px; border-radius: 20px; font-size: 12px; display: inline-block; }
    .detail-card { background: linear-gradient(135deg, #1a1a2e, #16213e); border-radius: 20px; padding: 25px; margin-top: 20px; border: 1px solid #FFD70033; }
    .position-box { background: #0d1117; border-radius: 12px; padding: 15px; text-align: center; margin: 5px; border-right: 3px solid #FFD700; }
    .big-char-detail { font-size: 80px; font-weight: bold; color: #FFD700; text-align: center; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header"><h1>🔷 مِشكاة</h1><p>القانون الأساسي: طاقة × مسار × نتيجة</p></div>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🧭 القائمة")
    page = st.radio("", ["📖 باب معاني الحروف", "🏷️ بطاقات الحروف الوجودية", "🔬 مختبر تحليل الجذور", "⚖️ مقارنة الجذور"])
    st.markdown("---")
    st.caption("مِشكاة — النظام الأصيل v1.2")
    st.caption("خِت فِت")

# ═══════════════════════════════════════════════════════════════════
# صفحة 1: باب معاني الحروف (بطاقات صغيرة سريعة)
# ═══════════════════════════════════════════════════════════════════

if page == "📖 باب معاني الحروف":
    st.header("📖 باب معاني الحروف")
    st.markdown("معنى كل حرف بحسب موقعه في الجذر (L₁, L₂, L₃)")
    
    filter_type = st.selectbox("تصفية حسب النوع:", ["الكل", "علة", "توليد", "تكرار", "غلق"])
    
    cols = st.columns(4)
    for i, (letter, meaning) in enumerate(LETTER_MEANINGS.items()):
        if letter in ["أ", "إ", "آ", "ؤ", "ى", "ئ"]:
            continue
        letter_type = get_letter_type(letter)
        if filter_type != "الكل" and letter_type != filter_type:
            continue
        type_icon = {"علة": "🌀", "توليد": "✨", "تكرار": "🔁", "غلق": "🔒"}.get(letter_type, "⚙️")
        with cols[i % 4]:
            st.markdown(f"""
            <div class="char-card">
                <div class="big-char">{letter}</div>
                <div><span class="type-badge">{type_icon} {letter_type}</span></div>
                <div style="text-align: right; font-size: 11px; margin-top: 10px;">
                    <b>L₁:</b> {meaning[0]}<br>
                    <b>L₂:</b> {meaning[1]}<br>
                    <b>L₃:</b> {meaning[2]}
                </div>
                <div style="font-size: 10px; color: #aaa;">📊 {LETTER_VALUES.get(letter, 0):.4f}</div>
            </div>
            """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════
# صفحة 2: بطاقات الحروف الوجودية (شرح كامل لكل حرف)
# ═══════════════════════════════════════════════════════════════════

elif page == "🏷️ بطاقات الحروف الوجودية":
    st.header("🏷️ بطاقات الحروف الوجودية")
    st.markdown("اختر حرفاً لاستعراض معناه الكامل بحسب موقعه ووظيفته")
    
    # قائمة الحروف في صفوف بطاقات قابلة للنقر
    all_letters = [l for l in LETTER_MEANINGS.keys() if l not in ["أ", "إ", "آ", "ؤ", "ى", "ئ"]]
    
    # عرض الحروف كشبكة قابلة للنقر
    cols = st.columns(7)
    for i, letter in enumerate(sorted(all_letters)):
        with cols[i % 7]:
            if st.button(f"## {letter}", key=f"btn_{letter}", use_container_width=True):
                st.session_state['selected_letter'] = letter
    
    # الحرف المختار
    selected = st.session_state.get('selected_letter', 'ر')
    
    if selected and selected in LETTER_MEANINGS:
        info = get_letter_full_info(selected)
        if info:
            type_icon = {"علة": "🌀", "توليد": "✨", "تكرار": "🔁", "غلق": "🔒"}.get(info["type"], "⚙️")
            
            # البطاقة الكاملة
            st.markdown(f"""
            <div class="detail-card">
                <div class="big-char-detail">{selected}</div>
                <div style="text-align: center; margin-bottom: 20px;">
                    <span class="type-badge" style="background: #FFD70022; font-size: 16px;">{type_icon} {info["type"]}</span>
                </div>
                
                <div style="text-align: center; margin-bottom: 30px; padding: 0 40px;">
                    <i>{info["description"]}</i>
                </div>
                
                <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin-bottom: 30px;">
                    <div class="position-box">
                        <div style="font-size: 24px; color: #FFD700;">L₁</div>
                        <div style="font-size: 13px; color: #aaa;">جوهر الطاقة</div>
                        <div style="font-size: 16px; margin-top: 10px;"><b>{info["L1_meaning"]}</b></div>
                        <div style="font-size: 12px; color: #FFD700; margin-top: 8px;">📊 {info["dist"]["L1"]:.1f}%</div>
                    </div>
                    <div class="position-box">
                        <div style="font-size: 24px; color: #FFD700;">L₂</div>
                        <div style="font-size: 13px; color: #aaa;">شكل المسار</div>
                        <div style="font-size: 16px; margin-top: 10px;"><b>{info["L2_meaning"]}</b></div>
                        <div style="font-size: 12px; color: #FFD700; margin-top: 8px;">📊 {info["dist"]["L2"]:.1f}%</div>
                    </div>
                    <div class="position-box">
                        <div style="font-size: 24px; color: #FFD700;">L₃</div>
                        <div style="font-size: 13px; color: #aaa;">مآل النتيجة</div>
                        <div style="font-size: 16px; margin-top: 10px;"><b>{info["L3_meaning"]}</b></div>
                        <div style="font-size: 12px; color: #FFD700; margin-top: 8px;">📊 {info["dist"]["L3"]:.1f}%</div>
                    </div>
                </div>
                
                <div style="background: #0d1117; border-radius: 12px; padding: 15px; text-align: center;">
                    <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px;">
                        <div>
                            <div style="font-size: 12px; color: #aaa;">القيمة الوجودية</div>
                            <div style="font-size: 28px; color: #FFD700;">{info["value"]:.4f}</div>
                        </div>
                        <div>
                            <div style="font-size: 12px; color: #aaa;">الوظيفة الأساسية</div>
                            <div style="font-size: 18px;">{info["type"]}</div>
                        </div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # توزيع بياني
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=['L₁', 'L₂', 'L₃'],
                y=[info["dist"]["L1"], info["dist"]["L2"], info["dist"]["L3"]],
                marker_color=['#FFD700', '#FFA500', '#FF6B6B'],
                text=[f"{info['dist']['L1']:.1f}%", f"{info['dist']['L2']:.1f}%", f"{info['dist']['L3']:.1f}%"],
                textposition='auto'
            ))
            fig.update_layout(
                title="توزيع الحرف في المواقع الثلاثة",
                yaxis_title="النسبة المئوية",
                template="plotly_dark",
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)

# ═══════════════════════════════════════════════════════════════════
# صفحة 3: مختبر تحليل الجذور
# ═══════════════════════════════════════════════════════════════════

elif page == "🔬 مختبر تحليل الجذور":
    st.header("🔬 مختبر تحليل الجذور")
    st.markdown("أدخل جذراً ثلاثياً لتحليل طاقته ومساره ونتيجته")
    
    root_input = st.text_input("الجذر (3 أحرف):", "خلق", max_chars=3)
    
    if st.button("🔍 تحليل", use_container_width=True):
        result = analyze_root(root_input)
        if result:
            st.markdown(f"## 📌 جذر: {result['root']}")
            col1, col2, col3 = st.columns(3)
            for i, col in enumerate([col1, col2, col3]):
                with col:
                    st.markdown(f"""
                    <div class="position-box">
                        <div style="font-size: 36px; color: #FFD700;">{result['chars'][i]['char']}</div>
                        <div><span class="type-badge">{result['chars'][i]['type']}</span></div>
                        <div style="margin-top: 10px;"><b>L{i+1}</b></div>
                        <div style="font-size: 13px;">{result['chars'][i]['meaning']}</div>
                        <div style="font-size: 11px; color: #aaa;">القوة: {result['chars'][i]['pwr']:.1%}</div>
                    </div>
                    """, unsafe_allow_html=True)
            
            st.markdown("---")
            col_a, col_b, col_c = st.columns(3)
            col_a.metric("🔋 الطاقة", f"{result['energy']:.4f}")
            col_b.metric("⚖️ القيمة", f"{result['final_val']:.4f}")
            col_c.metric("🎭 الحالة", result['mood'])
            st.success(f"**المآل الوجودي:** {result['state']}")
        else:
            st.error("❌ الجذر غير صالح")

# ═══════════════════════════════════════════════════════════════════
# صفحة 4: مقارنة الجذور
# ═══════════════════════════════════════════════════════════════════

else:
    st.header("⚖️ مقارنة الجذور")
    col1, col2 = st.columns(2)
    with col1:
        root1 = st.text_input("الجذر الأول:", "خلق", max_chars=3)
    with col2:
        root2 = st.text_input("الجذر الثاني:", "نزل", max_chars=3)
    
    if st.button("⚖️ مقارنة", use_container_width=True):
        result1 = analyze_root(root1)
        result2 = analyze_root(root2)
        if result1 and result2:
            st.markdown("### 📊 المقارنة")
            comp_data = pd.DataFrame({
                "المقياس": ["الطاقة", "القيمة", "الحالة", "المآل"],
                result1['root']: [f"{result1['energy']:.4f}", f"{result1['final_val']:.4f}", result1['mood'], result1['state']],
                result2['root']: [f"{result2['energy']:.4f}", f"{result2['final_val']:.4f}", result2['mood'], result2['state']]
            })
            st.dataframe(comp_data, use_container_width=True)
            
            fig = go.Figure()
            fig.add_trace(go.Bar(name=result1['root'], x=['طاقة', 'قيمة'], y=[result1['energy'], result1['final_val']]))
            fig.add_trace(go.Bar(name=result2['root'], x=['طاقة', 'قيمة'], y=[result2['energy'], result2['final_val']]))
            fig.update_layout(title="مقارنة الطاقة والقيمة", barmode='group', template="plotly_dark", height=400)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.error("❌ أحد الجذرين غير صالح")