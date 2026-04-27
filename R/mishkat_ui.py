# -*- coding: utf-8 -*-
"""
Mishkat Sovereign UI — Nibras Dashboard (ملف واحد مدمج)
المحرك السيادي v5.1 + طبقة التفسير + واجهة Streamlit

لتشغيل الواجهة:
streamlit run mishkat_ui.py
"""

import re
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from collections import Counter

# ═══════════════════════════════════════════════════════════════════
# ║  الجزء 1: المحرك السيادي v5.1 (المحتوى المعلوماتي + العمليات)   
# ═══════════════════════════════════════════════════════════════════

LETTERS = {
    "ا": {"L0":"AXIS_START","L1":"EXPAND_START","L2":"NO_EFFECT","L3":"REVEAL","val":0.9768,"dist":{"L0":100.0,"L1":30.8,"L2":8.1,"L3":65.4}},
    "ر": {"L1":"EXPAND_START","L2":"EXPAND","L3":"SUSTAIN","val":0.9362,"dist":{"L1":20.2,"L2":40.4,"L3":43.1}},
    "س": {"L1":"FLOW_START","L2":"FLOW_ACCEL","L3":"MERGE","val":0.9708,"dist":{"L1":48.2,"L2":32.9,"L3":25.4}},
    "ش": {"L1":"SCATTER_START","L2":"SCATTER","L3":"NO_EFFECT","val":0.9705,"dist":{"L1":69.0,"L2":20.9,"L3":11.6}},
    "ظ": {"L1":"EMERGE_START","L2":"ELEVATE","L3":"MANIFEST","val":0.5846,"dist":{"L1":29.2,"L2":37.5,"L3":41.7}},
    "ي": {"L1":"NO_START","L2":"PULL_IN","L3":"PULL_OUT","val":0.908,"dist":{"L1":4.5,"L2":38.2,"L3":55.9}},
    "ب": {"L1":"IMPRINT_START","L2":"IMPRINT_BUILD","L3":"IMPRINT_SEAL","val":0.9421,"dist":{"L1":23.6,"L2":38.0,"L3":42.4}},
    "ث": {"L1":"TIME_START","L2":"TIME_ACCUM","L3":"TIME_SHIFT","val":0.7486,"dist":{"L1":38.2,"L2":36.4,"L3":34.5}},
    "ج": {"L1":"FORM_START","L2":"FORM_INNER","L3":"FORM_FIX","val":0.9489,"dist":{"L1":37.8,"L2":40.0,"L3":26.7}},
    "ذ": {"L1":"CONTACT_START","L2":"CONTACT_TRANSFER","L3":"CONTACT_SEAL","val":0.7,"dist":{"L1":40.0,"L2":38.0,"L3":26.0}},
    "ع": {"L1":"INTERACT_START","L2":"EXPOSE","L3":"EXCHANGE","val":0.9539,"dist":{"L1":47.3,"L2":23.3,"L3":30.2}},
    "غ": {"L1":"DEPTH_START","L2":"DEPTH_INCREASE","L3":"NO_EFFECT","val":0.9096,"dist":{"L1":68.5,"L2":24.7,"L3":7.9}},
    "ل": {"L1":"VECTOR_START","L2":"REDIRECT","L3":"TRANSFORM","val":0.9538,"dist":{"L1":22.1,"L2":38.8,"L3":46.2}},
    "م": {"L1":"AGGREGATE_START","L2":"MOVE_IN","L3":"CONTAIN","val":0.9498,"dist":{"L1":23.8,"L2":41.8,"L3":41.0}},
    "و": {"L1":"NO_START","L2":"LINK","L3":"NO_EFFECT","val":0.8982,"dist":{"L1":22.4,"L2":52.5,"L3":22.7}},
    "ض": {"L1":"SHIFT_START","L2":"INTENSIFY","L3":"RELEVEL","val":0.8939,"dist":{"L1":34.8,"L2":33.7,"L3":34.8}},
    "ت": {"L1":"NO_START","L2":"BIND_TIGHT","L3":"LOCK","val":0.94,"dist":{"L1":19.0,"L2":42.0,"L3":44.0}},
    "خ": {"L1":"CONSTRICT_START","L2":"CONSTRICT_INNER","L3":"NO_EFFECT","val":0.9517,"dist":{"L1":70.4,"L2":23.5,"L3":6.1}},
    "ص": {"L1":"CONTAIN_START","L2":"CONTAIN_TIGHT","L3":"NO_EFFECT","val":0.9679,"dist":{"L1":59.3,"L2":30.3,"L3":14.5}},
    "ط": {"L1":"BOUNDARY_START","L2":"BOUNDARY_DIRECT","L3":"BOUNDARY_SEPARATE","val":0.9398,"dist":{"L1":32.5,"L2":37.4,"L3":32.5}},
    "ق": {"L1":"COMPRESS_START","L2":"COMPRESS_INNER","L3":"COMPRESS_CRITICAL","val":0.9534,"dist":{"L1":41.5,"L2":26.9,"L3":33.8}},
    "ك": {"L1":"CURVE_START","L2":"CURVE_WRAP","L3":"CURVE_CLOSE","val":0.957,"dist":{"L1":51.3,"L2":30.7,"L3":20.7}},
    "ح": {"L1":"VENT_START","L2":"VENT_RELIEF","L3":"VENT_DISSIPATE","val":0.9473,"dist":{"L1":44.6,"L2":32.3,"L3":24.7}},
    "د": {"L1":"CUT_START","L2":"CUT_QUANTIZE","L3":"CUT_END","val":0.9643,"dist":{"L1":20.6,"L2":31.6,"L3":55.7}},
    "ز": {"L1":"SHOCK_START","L2":"SHOCK_PRESS","L3":"SHOCK_BREAK","val":0.951,"dist":{"L1":38.8,"L2":35.9,"L3":29.1}},
    "ف": {"L1":"SEPARATE_START","L2":"SEPARATE_SPLIT","L3":"SEPARATE_RELEASE","val":0.9483,"dist":{"L1":31.6,"L2":39.0,"L3":34.2}},
    "ن": {"L1":"ANCHOR_START","L2":"NO_EFFECT","L3":"ANCHOR_FIX","val":0.9693,"dist":{"L1":50.0,"L2":22.8,"L3":31.0}},
    "ه": {"L1":"DISSIPATE_START","L2":"DISSIPATE_THIN","L3":"NO_EFFECT","val":0.9092,"dist":{"L1":30.8,"L2":56.2,"L3":13.1}},
}

LETTER_MODES = {
    "ا":"AXIS", "ر":"EXPANSION", "س":"EXPANSION", "ش":"EXPANSION", "ظ":"EXPANSION", "ي":"EXPANSION",
    "ب":"TRANSFORM", "ث":"TRANSFORM", "ج":"TRANSFORM", "ذ":"TRANSFORM", "ع":"TRANSFORM", "غ":"TRANSFORM",
    "ل":"TRANSFORM", "م":"TRANSFORM", "و":"TRANSFORM", "ض":"TRANSFORM",
    "ت":"BINDING", "خ":"BINDING", "ص":"BINDING", "ط":"BINDING", "ق":"BINDING", "ك":"BINDING",
    "ح":"RELEASE", "د":"RELEASE", "ز":"RELEASE", "ف":"RELEASE", "ن":"RELEASE", "ه":"RELEASE"
}

POSITION_LEADERS = {
    "L1": {"خ": 70.4, "ش": 69.0, "غ": 68.5},
    "L2": {"ه": 56.2, "و": 52.5},
    "L3": {"ا": 65.4, "ي": 55.9, "د": 55.7},
    "L0": {"ا": 100.0},
}

VOWEL_LEADERS = {
    "ا": {"target": "spread", "f": 1.25, "leadership": 1.2},
    "و": {"target": "flow", "f": 1.20, "leadership": 1.15},
    "ي": {"target": "depth", "f": 1.30, "leadership": 1.25}
}

VOWELS = {
    "ا": {"target": "spread", "f": 1.25},
    "و": {"target": "flow", "f": 1.20},
    "ي": {"target": "depth", "f": 1.30}
}


# العمليات الفيزيائية الأساسية
def op_expand(s, l, p, pwr):
    energy_factor = s["energy"]
    s["value"] *= (1.0 + pwr * 0.15 * energy_factor)
    s["spread"] *= 1.1
    s["energy"] += 0.05 * pwr
    s["energy_log"].append(f"EXPAND:+{0.05 * pwr:.3f}")
    return s

def op_compress(s, l, p, pwr):
    energy_factor = s["energy"]
    s["value"] *= (1.0 + pwr * 0.12 * energy_factor)
    s["constraint"] += 0.3 * pwr * energy_factor
    s["energy"] += 0.1 * pwr
    s["energy_log"].append(f"COMPRESS:+{0.1 * pwr:.3f}")
    return s

def op_cut(s, l, p, pwr):
    s["value"] *= 0.75
    s["flow"] *= 0.6
    s["constraint"] += 0.2
    s["energy"] -= 0.05 * pwr
    s["energy_log"].append(f"CUT:-{0.05 * pwr:.3f}")
    return s

def op_shock(s, l, p, pwr):
    s["energy"] += 0.2 * pwr
    s["value"] *= 1.15
    s["flow"] *= 1.1
    s["energy_log"].append(f"SHOCK:+{0.2 * pwr:.3f}")
    return s

def op_curve(s, l, p, pwr):
    s["constraint"] += 0.4 * pwr
    s["depth"] *= 1.1
    s["energy"] -= 0.02 * pwr
    s["energy_log"].append(f"CURVE:-{0.02 * pwr:.3f}")
    return s

def op_separate(s, l, p, pwr):
    s["spread"] *= 1.2
    s["constraint"] *= 0.8
    s["energy"] += 0.05 * pwr
    s["energy_log"].append(f"SEPARATE:+{0.05 * pwr:.3f}")
    return s

def op_anchor(s, l, p, pwr):
    s["depth"] *= (1.0 + pwr * 0.2)
    s["flow"] *= 0.9
    s["energy"] += 0.05 * pwr
    s["energy_log"].append(f"ANCHOR:+{0.05 * pwr:.3f}")
    return s

def op_bind(s, l, p, pwr):
    s["constraint"] += 0.5 * pwr
    s["spread"] *= 0.9
    s["energy"] -= 0.03 * pwr
    s["energy_log"].append(f"BIND:-{0.03 * pwr:.3f}")
    return s

def op_release(s, l, p, pwr):
    s["value"] *= 0.92
    s["constraint"] *= 0.85
    s["energy"] -= 0.02 * pwr
    s["energy_log"].append(f"RELEASE:-{0.02 * pwr:.3f}")
    return s

def op_rotate(s, l, p, pwr):
    s["flow"] *= 1.15
    s["spread"] *= 1.1
    s["depth"] *= 0.95
    s["energy"] += 0.03 * pwr
    s["energy_log"].append(f"ROTATE:+{0.03 * pwr:.3f}")
    return s

def op_oscillate(s, l, p, pwr):
    s["value"] *= (1.0 + pwr * 0.08)
    s["energy"] += 0.1 * pwr
    s["constraint"] -= 0.1 * pwr
    s["energy_log"].append(f"OSCILLATE:+{0.1 * pwr:.3f}")
    return s

def op_melt(s, l, p, pwr):
    s["value"] *= 0.95
    s["constraint"] *= 0.7
    s["flow"] *= 1.2
    s["energy"] -= 0.08 * pwr
    s["energy_log"].append(f"MELT:-{0.08 * pwr:.3f}")
    return s

def op_flow_accel(s, l, p, pwr):
    s["flow"] *= (1.0 + pwr * 0.2)
    s["energy"] += 0.04 * pwr
    s["energy_log"].append(f"FLOW_ACCEL:+{0.04 * pwr:.3f}")
    return s

def op_scatter(s, l, p, pwr):
    s["spread"] *= (1.0 + pwr * 0.25)
    s["energy"] -= 0.01 * pwr
    s["energy_log"].append(f"SCATTER:-{0.01 * pwr:.3f}")
    return s

def op_merge(s, l, p, pwr):
    s["value"] *= (1.0 + pwr * 0.1)
    s["constraint"] *= 0.9
    s["energy_log"].append(f"MERGE:+{0.0:.3f}")
    return s

def op_elevate(s, l, p, pwr):
    s["value"] *= (1.0 + pwr * 0.18)
    s["energy"] += 0.08 * pwr
    s["energy_log"].append(f"ELEVATE:+{0.08 * pwr:.3f}")
    return s

def op_manifest(s, l, p, pwr):
    s["spread"] *= 1.15
    s["value"] *= 1.05
    s["energy_log"].append(f"MANIFEST:+{0.0:.3f}")
    return s

def op_imprint_start(s, l, p, pwr):
    s["depth"] *= 1.1
    s["constraint"] += 0.1 * pwr
    s["energy_log"].append(f"IMPRINT:+{0.0:.3f}")
    return s

def op_imprint_build(s, l, p, pwr):
    s["depth"] *= 1.15
    s["constraint"] += 0.15 * pwr
    s["energy"] -= 0.02 * pwr
    s["energy_log"].append(f"IMPRINT_BUILD:-{0.02 * pwr:.3f}")
    return s

def op_imprint_seal(s, l, p, pwr):
    s["constraint"] += 0.2 * pwr
    s["value"] *= 0.98
    s["energy_log"].append(f"IMPRINT_SEAL:+{0.0:.3f}")
    return s

def op_time_start(s, l, p, pwr):
    s["energy"] *= 0.98
    s["energy_log"].append(f"TIME_START:-{0.02:.3f}")
    return s

def op_time_accum(s, l, p, pwr):
    s["depth"] *= 1.05
    s["energy_log"].append(f"TIME_ACCUM:+{0.0:.3f}")
    return s

def op_time_shift(s, l, p, pwr):
    s["value"] *= 0.97
    s["flow"] *= 0.95
    s["energy_log"].append(f"TIME_SHIFT:-{0.0:.3f}")
    return s

def op_form_start(s, l, p, pwr):
    s["constraint"] += 0.1 * pwr
    s["energy_log"].append(f"FORM_START:+{0.0:.3f}")
    return s

def op_form_inner(s, l, p, pwr):
    s["depth"] *= 1.1
    s["constraint"] += 0.1 * pwr
    s["energy_log"].append(f"FORM_INNER:+{0.0:.3f}")
    return s

def op_form_fix(s, l, p, pwr):
    s["constraint"] += 0.15 * pwr
    s["value"] *= 0.99
    s["energy_log"].append(f"FORM_FIX:+{0.0:.3f}")
    return s

def op_contact_start(s, l, p, pwr):
    s["spread"] *= 1.05
    s["energy_log"].append(f"CONTACT_START:+{0.0:.3f}")
    return s

def op_contact_transfer(s, l, p, pwr):
    s["flow"] *= 1.1
    s["energy"] += 0.02 * pwr
    s["energy_log"].append(f"CONTACT_TRANSFER:+{0.02 * pwr:.3f}")
    return s

def op_contact_seal(s, l, p, pwr):
    s["constraint"] += 0.1 * pwr
    s["energy_log"].append(f"CONTACT_SEAL:+{0.0:.3f}")
    return s

def op_interact_start(s, l, p, pwr):
    s["energy"] += 0.05 * pwr
    s["energy_log"].append(f"INTERACT_START:+{0.05 * pwr:.3f}")
    return s

def op_expose(s, l, p, pwr):
    s["spread"] *= 1.1
    s["value"] *= 1.02
    s["energy_log"].append(f"EXPOSE:+{0.0:.3f}")
    return s

def op_exchange(s, l, p, pwr):
    s["flow"] *= 1.05
    s["energy"] += 0.03 * pwr
    s["energy_log"].append(f"EXCHANGE:+{0.03 * pwr:.3f}")
    return s

def op_depth_start(s, l, p, pwr):
    s["depth"] *= 1.2
    s["energy"] -= 0.03 * pwr
    s["energy_log"].append(f"DEPTH_START:-{0.03 * pwr:.3f}")
    return s

def op_depth_increase(s, l, p, pwr):
    s["depth"] *= 1.15
    s["energy"] -= 0.02 * pwr
    s["energy_log"].append(f"DEPTH_INCREASE:-{0.02 * pwr:.3f}")
    return s

def op_vector_start(s, l, p, pwr):
    s["flow"] *= 1.1
    s["energy_log"].append(f"VECTOR_START:+{0.0:.3f}")
    return s

def op_redirect(s, l, p, pwr):
    s["value"] *= 0.98
    s["flow"] *= 1.05
    s["energy_log"].append(f"REDIRECT:+{0.0:.3f}")
    return s

def op_transform(s, l, p, pwr):
    s["value"] *= 1.02
    s["constraint"] *= 0.95
    s["energy"] += 0.02 * pwr
    s["energy_log"].append(f"TRANSFORM:+{0.02 * pwr:.3f}")
    return s

def op_aggregate_start(s, l, p, pwr):
    s["constraint"] += 0.1 * pwr
    s["energy_log"].append(f"AGGREGATE_START:+{0.0:.3f}")
    return s

def op_move_in(s, l, p, pwr):
    s["depth"] *= 1.1
    s["flow"] *= 0.95
    s["energy_log"].append(f"MOVE_IN:+{0.0:.3f}")
    return s

def op_contain(s, l, p, pwr):
    s["constraint"] += 0.15 * pwr
    s["spread"] *= 0.95
    s["energy_log"].append(f"CONTAIN:+{0.0:.3f}")
    return s

def op_link(s, l, p, pwr):
    s["flow"] *= 1.08
    s["constraint"] += 0.05 * pwr
    s["energy_log"].append(f"LINK:+{0.0:.3f}")
    return s

def op_shift_start(s, l, p, pwr):
    s["value"] *= 0.98
    s["energy_log"].append(f"SHIFT_START:+{0.0:.3f}")
    return s

def op_intensify(s, l, p, pwr):
    s["constraint"] += 0.2 * pwr
    s["energy"] -= 0.03 * pwr
    s["energy_log"].append(f"INTENSIFY:-{0.03 * pwr:.3f}")
    return s

def op_relevel(s, l, p, pwr):
    s["value"] *= 0.99
    s["constraint"] *= 0.98
    s["energy_log"].append(f"RELEVEL:+{0.0:.3f}")
    return s

def op_bind_tight(s, l, p, pwr):
    s["constraint"] += 0.4 * pwr
    s["flow"] *= 0.85
    s["energy"] -= 0.04 * pwr
    s["energy_log"].append(f"BIND_TIGHT:-{0.04 * pwr:.3f}")
    return s

def op_lock(s, l, p, pwr):
    s["constraint"] += 0.3 * pwr
    s["value"] *= 0.97
    s["energy_log"].append(f"LOCK:+{0.0:.3f}")
    return s

def op_constrict_start(s, l, p, pwr):
    s["constraint"] += 0.5 * pwr
    s["spread"] *= 0.85
    s["energy"] -= 0.06 * pwr
    s["energy_log"].append(f"CONSTRICT_START:-{0.06 * pwr:.3f}")
    return s

def op_constrict_inner(s, l, p, pwr):
    s["constraint"] += 0.3 * pwr
    s["depth"] *= 0.95
    s["energy"] -= 0.04 * pwr
    s["energy_log"].append(f"CONSTRICT_INNER:-{0.04 * pwr:.3f}")
    return s

def op_contain_tight(s, l, p, pwr):
    s["constraint"] += 0.4 * pwr
    s["spread"] *= 0.9
    s["energy"] -= 0.03 * pwr
    s["energy_log"].append(f"CONTAIN_TIGHT:-{0.03 * pwr:.3f}")
    return s

def op_boundary_start(s, l, p, pwr):
    s["constraint"] += 0.2 * pwr
    s["energy_log"].append(f"BOUNDARY_START:+{0.0:.3f}")
    return s

def op_boundary_direct(s, l, p, pwr):
    s["value"] *= 1.02
    s["constraint"] += 0.1 * pwr
    s["energy_log"].append(f"BOUNDARY_DIRECT:+{0.0:.3f}")
    return s

def op_boundary_separate(s, l, p, pwr):
    s["spread"] *= 0.95
    s["constraint"] += 0.1 * pwr
    s["energy_log"].append(f"BOUNDARY_SEPARATE:+{0.0:.3f}")
    return s

def op_compress_inner(s, l, p, pwr):
    s["constraint"] += 0.25 * pwr
    s["value"] *= 1.05
    s["energy"] += 0.05 * pwr
    s["energy_log"].append(f"COMPRESS_INNER:+{0.05 * pwr:.3f}")
    return s

def op_compress_critical(s, l, p, pwr):
    s["constraint"] += 0.3 * pwr
    s["value"] *= 1.08
    s["energy"] += 0.08 * pwr
    s["energy_log"].append(f"COMPRESS_CRITICAL:+{0.08 * pwr:.3f}")
    return s

def op_curve_wrap(s, l, p, pwr):
    s["constraint"] += 0.3 * pwr
    s["depth"] *= 1.05
    s["energy"] -= 0.03 * pwr
    s["energy_log"].append(f"CURVE_WRAP:-{0.03 * pwr:.3f}")
    return s

def op_curve_close(s, l, p, pwr):
    s["constraint"] += 0.2 * pwr
    s["value"] *= 0.98
    s["energy_log"].append(f"CURVE_CLOSE:+{0.0:.3f}")
    return s

def op_separate_split(s, l, p, pwr):
    s["spread"] *= 1.15
    s["constraint"] *= 0.85
    s["energy"] += 0.04 * pwr
    s["energy_log"].append(f"SEPARATE_SPLIT:+{0.04 * pwr:.3f}")
    return s

def op_separate_release(s, l, p, pwr):
    s["value"] *= 0.98
    s["constraint"] *= 0.9
    s["energy_log"].append(f"SEPARATE_RELEASE:+{0.0:.3f}")
    return s

def op_anchor_fix(s, l, p, pwr):
    s["depth"] *= 1.1
    s["constraint"] += 0.1 * pwr
    s["energy_log"].append(f"ANCHOR_FIX:+{0.0:.3f}")
    return s

def op_pull_in(s, l, p, pwr):
    s["depth"] *= 1.15
    s["value"] *= 0.98
    s["energy_log"].append(f"PULL_IN:+{0.0:.3f}")
    return s

def op_pull_out(s, l, p, pwr):
    s["spread"] *= 1.15
    s["value"] *= 1.02
    s["energy_log"].append(f"PULL_OUT:+{0.0:.3f}")
    return s

def op_dissipate_start(s, l, p, pwr):
    s["energy"] -= 0.04 * pwr
    s["value"] *= 0.98
    s["energy_log"].append(f"DISSIPATE_START:-{0.04 * pwr:.3f}")
    return s

def op_dissipate_thin(s, l, p, pwr):
    s["spread"] *= 0.95
    s["energy"] -= 0.03 * pwr
    s["energy_log"].append(f"DISSIPATE_THIN:-{0.03 * pwr:.3f}")
    return s

def op_vent_start(s, l, p, pwr):
    s["energy"] -= 0.03 * pwr
    s["value"] *= 0.99
    s["energy_log"].append(f"VENT_START:-{0.03 * pwr:.3f}")
    return s

def op_vent_relief(s, l, p, pwr):
    s["constraint"] *= 0.9
    s["energy"] -= 0.02 * pwr
    s["energy_log"].append(f"VENT_RELIEF:-{0.02 * pwr:.3f}")
    return s

def op_vent_dissipate(s, l, p, pwr):
    s["energy"] -= 0.05 * pwr
    s["value"] *= 0.97
    s["energy_log"].append(f"VENT_DISSIPATE:-{0.05 * pwr:.3f}")
    return s

def op_cut_quantize(s, l, p, pwr):
    s["value"] *= 0.98
    s["constraint"] += 0.1 * pwr
    s["energy_log"].append(f"CUT_QUANTIZE:+{0.0:.3f}")
    return s

def op_cut_end(s, l, p, pwr):
    s["value"] *= 0.95
    s["flow"] *= 0.9
    s["energy"] -= 0.03 * pwr
    s["energy_log"].append(f"CUT_END:-{0.03 * pwr:.3f}")
    return s

def op_shock_press(s, l, p, pwr):
    s["constraint"] += 0.2 * pwr
    s["energy"] += 0.1 * pwr
    s["energy_log"].append(f"SHOCK_PRESS:+{0.1 * pwr:.3f}")
    return s

def op_shock_break(s, l, p, pwr):
    s["value"] *= 0.92
    s["spread"] *= 1.1
    s["energy_log"].append(f"SHOCK_BREAK:+{0.0:.3f}")
    return s

def op_emerge_start(s, l, p, pwr):
    s["value"] *= 1.05
    s["energy"] += 0.05 * pwr
    s["energy_log"].append(f"EMERGE_START:+{0.05 * pwr:.3f}")
    return s

def op_no_effect(s, *args):
    return s

def op_no_start(s, *args):
    return s

def op_axis_start(s, *args):
    return s

OPS = {
    "EXPAND_START": op_expand, "EXPAND": op_expand, "REVEAL": op_expand,
    "ELEVATE": op_elevate, "MANIFEST": op_manifest,
    "SHOCK_START": op_shock, "SHOCK_BREAK": op_shock_break, "SHOCK_PRESS": op_shock_press,
    "CUT_START": op_cut, "CUT_END": op_cut_end, "CUT_QUANTIZE": op_cut_quantize,
    "BOUNDARY_SEPARATE": op_boundary_separate,
    "COMPRESS_START": op_compress, "COMPRESS_INNER": op_compress_inner, "COMPRESS_CRITICAL": op_compress_critical,
    "CURVE_START": op_curve, "CURVE_WRAP": op_curve_wrap, "CURVE_CLOSE": op_curve_close,
    "SEPARATE_START": op_separate, "SEPARATE_SPLIT": op_separate_split, "SEPARATE_RELEASE": op_separate_release,
    "ANCHOR_START": op_anchor, "ANCHOR_FIX": op_anchor_fix,
    "PULL_IN": op_pull_in, "PULL_OUT": op_pull_out,
    "BIND_TIGHT": op_bind_tight, "LOCK": op_lock,
    "CONTAIN": op_contain, "CONTAIN_TIGHT": op_contain_tight,
    "FORM_FIX": op_form_fix,
    "VENT_START": op_vent_start, "VENT_RELIEF": op_vent_relief, "VENT_DISSIPATE": op_vent_dissipate,
    "AXIS_START": op_axis_start,
    "ROTATE": op_rotate, "OSCILLATE": op_oscillate, "MELT": op_melt,
    "FLOW_START": op_flow_accel, "FLOW_ACCEL": op_flow_accel, "MERGE": op_merge,
    "SCATTER_START": op_scatter, "SCATTER": op_scatter,
    "IMPRINT_START": op_imprint_start, "IMPRINT_BUILD": op_imprint_build, "IMPRINT_SEAL": op_imprint_seal,
    "TIME_START": op_time_start, "TIME_ACCUM": op_time_accum, "TIME_SHIFT": op_time_shift,
    "FORM_START": op_form_start, "FORM_INNER": op_form_inner,
    "CONTACT_START": op_contact_start, "CONTACT_TRANSFER": op_contact_transfer, "CONTACT_SEAL": op_contact_seal,
    "INTERACT_START": op_interact_start, "EXPOSE": op_expose, "EXCHANGE": op_exchange,
    "DEPTH_START": op_depth_start, "DEPTH_INCREASE": op_depth_increase,
    "VECTOR_START": op_vector_start, "REDIRECT": op_redirect, "TRANSFORM": op_transform,
    "AGGREGATE_START": op_aggregate_start, "MOVE_IN": op_move_in,
    "LINK": op_link,
    "SHIFT_START": op_shift_start, "INTENSIFY": op_intensify, "RELEVEL": op_relevel,
    "CONSTRICT_START": op_constrict_start, "CONSTRICT_INNER": op_constrict_inner,
    "BOUNDARY_START": op_boundary_start, "BOUNDARY_DIRECT": op_boundary_direct,
    "DISSIPATE_START": op_dissipate_start, "DISSIPATE_THIN": op_dissipate_thin,
    "NO_EFFECT": op_no_effect, "NO_START": op_no_start,
    "SUSTAIN": op_no_effect,
}


def apply_interaction(state, current_mode):
    last = state["last_mode"]
    if not last:
        return state
    
    rules = {
        ("EXPANSION", "BINDING"): lambda s: (
            s.update({"energy": s["energy"] * 1.1, 
                      "constraint": s["constraint"] + 0.1,
                      "energy_log": s["energy_log"] + ["INTERACT:EXPAND→BIND"]})
        ),
        ("BINDING", "RELEASE"): lambda s: (
            s.update({"value": s["value"] * 1.2, 
                      "energy": s["energy"] + 0.15,
                      "energy_log": s["energy_log"] + ["INTERACT:BIND→RELEASE"]})
        ),
        ("TRANSFORM", "EXPANSION"): lambda s: (
            s.update({"spread": s["spread"] * 1.15, 
                      "depth": s["depth"] * 1.1,
                      "energy_log": s["energy_log"] + ["INTERACT:TRANSFORM→EXPAND"]})
        ),
        ("EXPANSION", "EXPANSION"): lambda s: (
            s.update({"value": s["value"] * 1.1, 
                      "spread": s["spread"] * 1.2,
                      "energy_log": s["energy_log"] + ["INTERACT:EXPAND→EXPAND"]})
        ),
        ("AXIS", "EXPANSION"): lambda s: (
            s.update({"spread": s["spread"] * 1.3,
                      "energy": s["energy"] * 1.2,
                      "energy_log": s["energy_log"] + ["INTERACT:AXIS→EXPAND"]})
        ),
    }
    
    action = rules.get((last, current_mode))
    if action:
        action(state)
    return state


def run_sovereign_v51(root):
    if not root or len(root) < 1:
        return None
    
    first = root[0]
    data = LETTERS.get(first, LETTERS.get("ا", {"val": 0.95}))
    
    state = {
        "value": data.get("val", 0.95),
        "spread": 1.0,
        "depth": 1.0,
        "flow": 1.0,
        "constraint": 0.0,
        "energy": 1.0,
        "history": [],
        "signature": [],
        "energy_log": [],
        "last_mode": None
    }
    
    # L0 للألف
    if first == "ا" and "L0" in data:
        op_code = data["L0"]
        func = OPS.get(op_code, op_no_effect)
        state = func(state, first, "L0", 1.0)
        state["signature"].append(f"L0:{op_code}")
        state["last_mode"] = LETTER_MODES.get(first, "AXIS")
    
    positions = ["L1", "L2", "L3"]
    for i, (letter, pos) in enumerate(zip(root, positions)):
        if letter not in LETTERS:
            continue
        
        # حروف العلة القيادية
        if letter in VOWEL_LEADERS:
            mod = VOWEL_LEADERS[letter]
            state[mod["target"]] *= mod["f"]
            state["energy"] *= mod["leadership"]
            state["energy_log"].append(f"VOWEL_LEADER:{letter}")
        
        elif letter in VOWELS and i > 0:
            mod = VOWELS[letter]
            state[mod["target"]] *= mod["f"]
            state["energy"] *= 1.1
            state["energy_log"].append(f"VOWEL_MOD:{letter}")
        
        # تفاعل الأنماط
        current_mode = LETTER_MODES.get(letter, "TRANSFORM")
        state = apply_interaction(state, current_mode)
        
        # تنفيذ العملية
        if letter in LETTERS:
            op_code = LETTERS[letter].get(pos, "NO_EFFECT")
            base_pwr = LETTERS[letter]["dist"].get(pos, 33.0) / 100.0
            
            if letter in POSITION_LEADERS.get(pos, {}):
                base_pwr *= 1.15
            
            pwr = base_pwr * max(0.3, min(3.0, state["energy"]))
            
            func = OPS.get(op_code, op_no_effect)
            state = func(state, letter, pos, pwr)
            
            state["last_mode"] = current_mode
            state["signature"].append(f"{pos}:{op_code}")
    
    state["energy"] = max(0.3, min(3.0, state["energy"]))
    state["value"] = max(0.4, min(1.5, state["value"]))
    
    return state


def analyze_root_semantics(root):
    state = run_sovereign_v51(root)
    if not state:
        return None
    
    # حساب الحكم الوجودي
    score = (state["energy"] * 0.3 + state["value"] * 0.3 + state["flow"] * 0.2 + 
             (1.0 - min(1.0, state["constraint"])) * 0.1 + state["spread"] * 0.05 + state["depth"] * 0.05)
    
    if score > 1.1:
        judgment = "إيجابي عالي 🌟"
    elif score > 0.95:
        judgment = "إيجابي متوسط ✨"
    elif score > 0.8:
        judgment = "محايد/متوازن ⚖️"
    elif score > 0.65:
        judgment = "سلبي متوسط 🌑"
    else:
        judgment = "سلبي عالي 💀"
    
    # المعنى الوجودي
    meanings = []
    if state["energy"] > 1.3:
        meanings.append("طاقة فائضة 💥")
    elif state["energy"] > 1.1:
        meanings.append("طاقة نشطة ⚡")
    elif state["energy"] > 0.9:
        meanings.append("طاقة متوازنة 🌿")
    else:
        meanings.append("طاقة منخفضة 🌙")
    
    meaning = " • ".join(meanings)
    
    return {
        "root": root,
        "energy": state["energy"],
        "value": state["value"],
        "flow": state["flow"],
        "constraint": state["constraint"],
        "spread": state["spread"],
        "depth": state["depth"],
        "meaning": meaning,
        "judgment": judgment,
        "judgment_score": score,
        "signature": state["signature"]
    }


def simple_root_extractor(word):
    cleaned = re.sub(r"[ًٌٍَُِّْـ]", "", word)
    root = []
    for ch in cleaned:
        if ch in "ابتثجحخدذرزسشصضطظعغفقكلمنهويأإآ":
            if ch not in root:
                root.append(ch)
        if len(root) >= 3:
            break
    if len(root) < 3 and len(root) > 0:
        while len(root) < 3:
            root.append("ل")
    return "".join(root)[:3]


def tafsir_ayah(ayah_text):
    words = re.findall(r'[\u0621-\u064A]+', ayah_text)
    results = []
    
    for word in words:
        if len(word) < 1:
            continue
        root = simple_root_extractor(word)
        state = run_sovereign_v51(root)
        if state:
            score = (state["energy"] * 0.3 + state["value"] * 0.3 + state["flow"] * 0.2 + 
                     (1.0 - min(1.0, state["constraint"])) * 0.1 + state["spread"] * 0.05 + state["depth"] * 0.05)
            results.append({
                "word": word,
                "root": root,
                "score": score,
                "energy": state["energy"],
                "value": state["value"],
                "flow": state["flow"],
                "constraint": state["constraint"],
                "spread": state["spread"],
                "depth": state["depth"],
                "state": state
            })
    
    if results:
        avg_score = sum(r["score"] for r in results) / len(results)
    else:
        avg_score = 0
    
    return {
        "ayah": ayah_text,
        "words": results,
        "avg_score": avg_score,
        "total_score": sum(r["score"] for r in results),
        "word_count": len(results),
        "word_scores": [{"word": r["word"], "score": r["score"], "root": r["root"]} for r in results]
    }


# ═══════════════════════════════════════════════════════════════════
# ║  الجزء 2: واجهة Streamlit
# ═══════════════════════════════════════════════════════════════════

st.set_page_config(
    page_title="مِشكاة - التفسير السيادي",
    page_icon="🔷",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .reportview-container .main .block-container {
        direction: rtl;
        text-align: right;
    }
    .stApp {
        direction: rtl;
    }
    h1, h2, h3, h4, h5, h6, p, div {
        direction: rtl;
    }
    .stButton button {
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.title("🔷 مِشكاة")
    st.markdown("### المحرك السيادي للتفسير الوجودي")
    st.markdown("---")
    
    mode = st.radio(
        "اختر وضع التشغيل:",
        ["📖 تفسير آية", "🔬 تحليل جذر", "⚖️ مقارنة آيتين", "📊 إحصاءات الحروف"]
    )
    
    st.markdown("---")
    st.caption("Mishkat Sovereign Engine v5.1")
    st.caption("النسخة المدمجة - ملف واحد")


# وضع تفسير آية
if mode == "📖 تفسير آية":
    st.title("📖 التفسير الوجودي للآية")
    
    ayah_input = st.text_area(
        "الآية الكريمة:",
        "إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ",
        height=100
    )
    
    if st.button("🔍 تشغيل التفسير", use_container_width=True):
        with st.spinner("جاري تحليل الآية..."):
            result = tafsir_ayah(ayah_input)
        
        if result and result["words"]:
            st.success(f"✅ تم تحليل {result['word_count']} كلمة")
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("عدد الكلمات", result["word_count"])
            with col2:
                st.metric("متوسط القيمة", f"{result['avg_score']:.3f}")
            with col3:
                mood = "مرتفع 🔥" if result["avg_score"] > 0.95 else "متوسط 🌿" if result["avg_score"] > 0.8 else "منخفض 🌙"
                st.metric("طاقة الآية", mood)
            with col4:
                if result["word_scores"]:
                    strongest = max(result["word_scores"], key=lambda x: x["score"])
                    st.metric("أقوى كلمة", f"{strongest['word']} ({strongest['score']:.2f})")
            
            # منحنى الطاقة
            st.markdown("### 📈 منحنى الطاقة الوجودية")
            scores = [ws["score"] for ws in result["word_scores"]]
            words = [ws["word"] for ws in result["word_scores"]]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=list(range(1, len(scores) + 1)),
                y=scores,
                mode='lines+markers',
                line=dict(color='#FFD700', width=3),
                marker=dict(size=10, color='#FF6B6B'),
                text=words,
                hovertemplate='<b>%{text}</b><br>القيمة: %{y:.3f}<extra></extra>'
            ))
            fig.update_layout(template="plotly_dark", height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            # تفاصيل الكلمات
            st.markdown("### 📚 تفاصيل الكلمات")
            for wr in result["words"]:
                with st.expander(f"🔹 {wr['word']} — الجذر: {wr['root']}"):
                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.metric("الطاقة", f"{wr['energy']:.3f}")
                        st.metric("القيمة", f"{wr['value']:.3f}")
                    with col_b:
                        st.metric("السيولة", f"{wr['flow']:.3f}")
                        st.metric("القيد", f"{wr['constraint']:.3f}")
        else:
            st.error("❌ لم يتم تحليل أي كلمة")


# وضع تحليل جذر
elif mode == "🔬 تحليل جذر":
    st.title("🔬 التحليل الوجودي للجذر")
    
    root_input = st.text_input("الجذر (2-3 أحرف):", "خلق", max_chars=3)
    
    if st.button("🔍 تحليل الجذر", use_container_width=True):
        if len(root_input) >= 2:
            analysis = analyze_root_semantics(root_input)
            if analysis:
                st.success(f"✅ تم تحليل الجذر: {analysis['root']}")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("🔋 الطاقة", f"{analysis['energy']:.3f}")
                    st.metric("📈 القيمة", f"{analysis['value']:.3f}")
                with col2:
                    st.metric("💧 السيولة", f"{analysis['flow']:.3f}")
                    st.metric("🔗 القيد", f"{analysis['constraint']:.3f}")
                with col3:
                    st.metric("📐 الامتداد", f"{analysis['spread']:.3f}")
                    st.metric("⛏️ العمق", f"{analysis['depth']:.3f}")
                
                # رادار
                st.markdown("### 🎯 بصمة الجذر")
                categories = ['الطاقة', 'القيمة', 'السيولة', 'الحرية', 'الامتداد', 'العمق']
                values = [
                    analysis['energy'] * 50,
                    analysis['value'] * 50,
                    analysis['flow'] * 50,
                    (1 - min(1, analysis['constraint'])) * 50,
                    analysis['spread'] * 50,
                    analysis['depth'] * 50
                ]
                
                fig = go.Figure(data=go.Scatterpolar(
                    r=values, theta=categories, fill='toself',
                    line=dict(color='#FFD700', width=2)
                ))
                fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 60])), template="plotly_dark", height=400)
                st.plotly_chart(fig, use_container_width=True)
                
                st.info(f"**المعنى:** {analysis['meaning']}")
                st.success(f"**الحكم:** {analysis['judgment']}")
                st.code(" → ".join(analysis['signature'][:5]), language="text")
            else:
                st.error("❌ الجذر غير صالح")
        else:
            st.warning("⚠️ أدخل جذراً من 2-3 أحرف")


# وضع مقارنة آيتين
elif mode == "⚖️ مقارنة آيتين":
    st.title("⚖️ المقارنة الوجودية بين آيتين")
    
    col1, col2 = st.columns(2)
    with col1:
        ayah1 = st.text_area("الآية الأولى:", "إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ", height=100)
    with col2:
        ayah2 = st.text_area("الآية الثانية:", "تَبَّتْ يَدَا أَبِي لَهَبٍ وَتَبَّ", height=100)
    
    if st.button("⚖️ بدء المقارنة", use_container_width=True):
        result1 = tafsir_ayah(ayah1)
        result2 = tafsir_ayah(ayah2)
        
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.metric("الآية الأولى", f"{result1['avg_score']:.3f}")
        with col_b:
            st.metric("الآية الثانية", f"{result2['avg_score']:.3f}")
        with col_c:
            diff = result1['avg_score'] - result2['avg_score']
            st.metric("الفارق", f"{abs(diff):.3f}", delta=f"{'+' if diff>0 else ''}{diff:.3f}")
        
        # منحنيات المقارنة
        if result1['word_scores'] and result2['word_scores']:
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                y=[ws["score"] for ws in result1['word_scores']],
                name="الآية الأولى", line=dict(color='#00BFFF', width=3)
            ))
            fig.add_trace(go.Scatter(
                y=[ws["score"] for ws in result2['word_scores']],
                name="الآية الثانية", line=dict(color='#FF6347', width=3)
            ))
            fig.update_layout(template="plotly_dark", height=400)
            st.plotly_chart(fig, use_container_width=True)


# وضع إحصاءات الحروف
else:
    st.title("📊 إحصاءات الحروف الوجودية")
    
    st.subheader("👑 قادة المواقع")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**L1 - البداية**")
        for l, p in {"خ": 70.4, "ش": 69.0, "غ": 68.5}.items():
            st.write(f"• {l}: {p}%")
    with col2:
        st.markdown("**L2 - الوسط**")
        for l, p in {"ه": 56.2, "و": 52.5}.items():
            st.write(f"• {l}: {p}%")
    with col3:
        st.markdown("**L3 - النهاية**")
        for l, p in {"ا": 65.4, "ي": 55.9, "د": 55.7}.items():
            st.write(f"• {l}: {p}%")
    
    st.subheader("🎭 توزيع الأنماط")
    mode_counts = Counter(LETTER_MODES.values())
    fig = go.Figure(data=[go.Pie(
        labels=list(mode_counts.keys()),
        values=list(mode_counts.values()),
        hole=0.3
    )])
    fig.update_layout(template="plotly_dark", height=400)
    st.plotly_chart(fig, use_container_width=True)


st.markdown("---")
st.caption("🔷 مِشكاة - نظام التشغيل السيادي | التفسير الوجودي | v5.1")