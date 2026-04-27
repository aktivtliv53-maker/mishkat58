# Mishkat — Quran Energy Terrain (Universal)
# ملف: quran_terrain_app.py

import streamlit as st
import plotly.graph_objects as go
from energy_pulse import compute_surah_pulses

def draw_energy_terrain(surah_name, ayah_labels, pulses):
    fig = go.Figure(data=[
        go.Bar(
            name='النبض الطاقي',
            x=ayah_labels,
            y=pulses,
            marker=dict(
                color=[
                    '#1e3a8a', '#1e40af', '#60a5fa',
                    '#7c2d12', '#f97316', '#fbbf24',
                    '#d97706', '#b91c1c', '#ef4444',
                    '#10b981', '#14b8a6', '#0ea5e9'
                ][:len(ayah_labels)],
                line=dict(color='white', width=1.5)
            )
        )
    ])

    fig.update_layout(
        title=f"🛡️ تضاريس الطاقة لسورة {surah_name}",
        yaxis_title="مستوى النبض الطاقي",
        xaxis_title="آيات السورة",
        template="plotly_dark",
        height=450
    )

    return fig

st.title("🔷 Mishkat — Quran Energy Terrain (Universal)")
st.write("حساب النبض الطاقي لكل آية ورسم تضاريس الطاقة لأي سورة.")

surah_name = st.text_input("اسم السورة:", "الفاتحة")

ayahs_text = st.text_area(
    "أدخل آيات السورة (كل آية في سطر):",
    ""
)

if st.button("حساب تضاريس الطاقة"):

    surah_ayahs = [l.strip() for l in ayahs_text.split("\n") if l.strip()]
    ayah_labels = [f"آية {i+1}" for i in range(len(surah_ayahs))]

    pulses = compute_surah_pulses(surah_ayahs)

    st.write("النبض الطاقي:", pulses)

    fig = draw_energy_terrain(surah_name, ayah_labels, pulses)
    st.plotly_chart(fig, use_container_width=True)