import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="JUNIOR ✨ عالم الأطفال", layout="wide", page_icon="👶")

FAB_FILE = "fabric.csv"
YARN_FILE = "yarn.csv"
WORK_FILE = "workshops.csv"
fab_cols = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","أتواب","آخر المدة"]
yarn_cols = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة"]
work_cols = ["اسم الورشة","الصنف","اللون","الكمية المرسلة","الكمية المستلمة","الإجمالي","ملاحظات"]

def fmt(x):
    try: return f"{float(x):,.2f}"
    except: return str(x)
def load(path, cols):
    if os.path.exists(path):
        try:
            df = pd.read_csv(path)
            for c in cols:
                if c not in df.columns: df[c] = ""
            for c in ["أول المدة","وارد","صرف","أتواب","آخر المدة","الكمية المرسلة","الكمية المستلمة","الإجمالي"]:
                if c in df.columns: df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0).astype(float)
            return df
        except: return pd.DataFrame(columns=cols)
    return pd.DataFrame(columns=cols)
def save(df, path): df.to_csv(path, index=False)
def get_cats(df):
    if df.empty or "الصنف" not in df.columns: return []
    return sorted([str(x).strip() for x in df["الصنف"].dropna().unique().tolist() if str(x).strip() != ""])
def get_sups(df):
    if df.empty or "المورد" not in df.columns: return []
    return sorted([str(x).strip() for x in df["المورد"].dropna().unique().tolist() if str(x).strip() != ""])
def get_works(df):
    if df.empty or "اسم الورشة" not in df.columns: return []
    return sorted([str(x).strip() for x in df["اسم الورشة"].dropna().unique().tolist() if str(x).strip() != ""])
def header_row(titles, widths):
    cols = st.columns(widths)
    for c, t in zip(cols, titles):
        c.markdown(f"<div class='head-cell'>{t}</div>", unsafe_allow_html=True)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@700;900&display=swap');
    * { font-family: 'Cairo', sans-serif !important; }
    .stApp { background: linear-gradient(180deg, #FFF8F0 0%, #FFE8E0 30%, #E0F7F3 70%, #FFF8F0 100%) !important; }
    [data-testid="InputInstructions"] { display: none !important; }
    @keyframes floaty { 0%{transform:translateY(0px)} 50%{transform:translateY(-12px)} 100%{transform:translateY(0px)} }
    @keyframes shine { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }
    @keyframes pop { 0%{transform:scale(0.9); opacity:0} 100%{transform:scale(1); opacity:1} }
    @keyframes marquee { 0%{transform:translateX(0)} 100%{transform:translateX(-50%)} }

    /* ===== شريط متحرك فوق ===== */
    .top-marquee {
        background: #111111 !important; border-radius: 999px !important;
        overflow: hidden !important; padding: 8px 0 !important; margin-bottom: 14px !important;
        white-space: nowrap !important;
    }
    .top-marquee-inner { display: inline-block !important; animation: marquee 22s linear infinite !important; color: white !important; font-size: 15px !important; font-weight: 900 !important; }
    .top-marquee-inner span { margin: 0 18px !important; color: white !important; }

    /* ===== الهيرو الخيالي ===== */
    .hero {
        background: linear-gradient(120deg, #0F766E, #14B8A6, #F4A261, #E5989B, #0F766E);
        background-size: 300% 300% !important; animation: shine 8s ease infinite !important;
        border-radius: 32px !important; overflow: hidden !important;
        box-shadow: 0 30px 60px rgba(15,118,110,0.4) !important;
        position: relative !important; margin-bottom: 16px !important;
    }
    .hero::before {
        content: "🧸 ✨ 🌈 👶 🎈 ⭐"; position: absolute !important; top: 12px !important; left: 18px !important;
        font-size: 22px !important; opacity: 0.9 !important;
    }
    .hero-inner { display: flex !important; align-items: stretch !important; }
    .hero-text { flex: 1.25 !important; padding: 34px 28px 26px 28px !important; text-align: right !important; animation: pop 0.7s ease !important; }
    .hero-badge {
        background: rgba(255,255,255,0.28) !important; color: white !important; backdrop-filter: blur(8px) !important;
        font-size: 14px !important; font-weight: 900 !important; padding: 8px 16px !important;
        border-radius: 999px !important; display: inline-block !important; border: 1px solid rgba(255,255,255,0.4) !important;
    }
    .hero-title {
        color: white !important; font-size: 72px !important; font-weight: 900 !important;
        letter-spacing: 8px !important; margin: 10px 0 0 0 !important; line-height: 0.95 !important;
        text-shadow: 0 6px 0 rgba(0,0,0,0.12), 0 12px 30px rgba(0,0,0,0.3) !important; text-align: right !important;
    }
    .hero-sub { color: #FFF7CC !important; font-size: 26px !important; font-weight: 900 !important; margin: 8px 0 0 0 !important; text-align: right !important; }
    .hero-desc { color: rgba(255,255,255,0.98) !important; font-size: 17px !important; font-weight: 700 !important; margin: 12px 0 18px 0 !important; text-align: right !important; line-height: 1.7 !important; }
    .hero-pills { display: flex !important; gap: 8px !important; flex-wrap: wrap !important; justify-content: flex-end !important; }
    .hero-pill {
        background: white !important; color: #0F766E !important; font-size: 14px !important; font-weight: 900 !important;
        padding: 9px 14px !important; border-radius: 999px !important; box-shadow: 0 8px 20px rgba(0,0,0,0.2) !important;
    }
    .hero-img-wrap { flex: 1 !important; position: relative !important; min-height: 360px !important; overflow: hidden !important; }
    .hero-img-wrap img { width: 100% !important; height: 360px !important; object-fit: cover !important; }
    .hero-img-wrap::after { content: "" !important; position: absolute !important; inset: 0 !important; background: linear-gradient(90deg, rgba(15,118,110,0.15), transparent 40%) !important; }
    .hero-float {
        position: absolute !important; bottom: 16px !important; right: 16px !important; z-index: 2 !important;
        background: rgba(255,255,255,0.95) !important; border-radius: 18px !important; padding: 12px 14px !important;
        box-shadow: 0 12px 30px rgba(0,0,0,0.25) !important; animation: floaty 3s ease-in-out infinite !important;
        text-align: center !important;
    }
    .hero-float b { color: #0F766E !important; font-size: 18px !important; }
    .hero-float span { color: #888 !important; font-size: 12px !important; font-weight: 800 !important; }

    /* ===== كروت زجاجية بتطير ===== */
    .glass-row { display: flex !important; gap: 12px !important; margin: 6px 0 18px 0 !important; }
    .glass-card {
        flex: 1 !important; background: rgba(255,255,255,0.85) !important; backdrop-filter: blur(12px) !important;
        border-radius: 24px !important; padding: 18px 10px !important; text-align: center !important;
        box-shadow: 0 12px 30px rgba(0,0,0,0.1) !important; border: 1px solid white !important;
        transition: transform 0.2s !important;
    }
    .glass-card:hover { transform: translateY(-6px) !important; }
    .glass-card .big-emoji { font-size: 38px !important; animation: floaty 3s ease-in-out infinite !important; display: block !important; }
    .glass-card .g-label { color: #999 !important; font-size: 13px !important; font-weight: 800 !important; margin-top: 6px !important; }
    .glass-card .g-value { color: #0F766E !important; font-size: 28px !important; font-weight: 900 !important; line-height: 1.1 !important; }
    .glass-card .g-unit { color: #E5989B !important; font-size: 13px !important; font-weight: 900 !important; }
    .glass-1 { border-top: 6px solid #14B8A6 !important; }
    .glass-2 { border-top: 6px solid #F4A261 !important; }
    .glass-3 { border-top: 6px solid #E5989B !important; }
    .glass-4 { border-top: 6px solid #0F766E !important; }

    /* ===== قسم ليه JUNIOR ===== */
    .why-box {
        background: white !important; border-radius: 24px !important; padding: 18px !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.08) !important; margin-bottom: 16px !important; text-align: center !important;
    }
    .why-title { color: #0F766E !important; font-size: 22px !important; font-weight: 900 !important; }
    .why-sub { color: #888 !important; font-size: 14px !important; font-weight: 700 !important; margin-top: 4px !important; }
    .why-pills { display: flex !important; gap: 10px !important; justify-content: center !important; flex-wrap: wrap !important; margin-top: 14px !important; }
    .why-pill {
        background: #FFF8F0 !important; border: 2px solid #FFE0D6 !important; border-radius: 16px !important;
        padding: 10px 14px !important; font-size: 14px !important; font-weight: 900 !important; color: #111 !important;
    }

    .head-cell { background: linear-gradient(90deg, #0F766E, #14B8A6) !important; color: white !important; font-weight: 900 !important; font-size: 16px !important; padding: 11px 2px !important; border-radius: 12px !important; text-align: center !important; white-space: nowrap !important; box-shadow: 0 4px 12px rgba(15,118,110,0.25) !important; }
    .head-cell * { color: white !important; }
    .cell-box { font-size: 16px !important; font-weight: 800 !important; color: #111111 !important; text-align: center !important; word-break: break-word !important; white-space: normal !important; line-height: 1.4 !important; padding: 6px 1px !important; }
    h1, h2, h3 { color: #0F766E !important; font-weight: 900 !important; text-align: center !important; }
    p, label, span { color: #111111 !important; font-size: 17px !important; font-weight: 700 !important; text-align: center !important; }
    div.stButton > button {
        background: linear-gradient(90deg, #E5989B, #F4A261, #E5989B) !important; background-size: 200% 100% !important;
        color: white !important; font-weight: 900 !important; border-radius: 16px !important; border: none !important;
        font-size: 17px !important; box-shadow: 0 10px 22px rgba(229,152,155,0.45) !important; padding: 10px 0 !important;
    }
    div.stButton > button:hover { background-position: 100% 0 !important; }
    div[data-testid="stVerticalBlockBorderWrapper"] { background: white !important; border-radius: 20px !important; border: 2px solid #FFE0D6 !important; box-shadow: 0 8px 20px rgba(0,0,0,0.06) !important; }
    input, textarea { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; text-align: center !important; border: 2px solid #0F766E !important; border-radius: 12px !important; }
    [data-testid="stSelectbox"] { background: white !important; }
    [data-testid="stSelectbox"] * { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; }
    [data-baseweb="select"] { background: white !important; border: 2px solid #0F766E !important; border-radius: 12px !important; }
    [data-baseweb="select"] * { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; }
    [data-baseweb="popover"] { background: white !important; }
    [data-baseweb="popover"] * { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; }
    [data-baseweb="menu"] { background: white !important; }
    [data-baseweb="menu"] * { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; }
    [role="option"] { color: black !important; background: white !important; }
    div[data-testid="stDialog"] { background: white !important; }
    div[data-testid="stDialog"] * { color: black !important; }
    button[data-baseweb="tab"] { font-size: 19px !important; font-weight: 900 !important; color: #0F766E !important; background: white !important; border-radius: 16px 16px 0 0 !important; padding: 12px 18px !important; }
    button[data-baseweb="tab"][aria-selected="true"] { background: linear-gradient(90deg, #0F766E, #14B8A6) !important; color: white !important; }
</style>
""", unsafe_allow_html=True)

fab0 = load(FAB_FILE, fab_cols); yarn0 = load(YARN_FILE, yarn_cols); work0 = load(WORK_FILE, work_cols)

@st.dialog("تعديل قماش")
def edit_fab_dialog():
    fab = load(FAB_FILE, fab_cols); ei = st.session_state.edit_fab
    if ei not in fab.index: st.warning("السطر ده مش موجود"); return
    r = fab.loc[ei]; st.write(f"بتعدل: {r['الكود']} — {r['الصنف']}")
    e_sup = st.text_input("المورد", value=str(r["المورد"]), placeholder="")
    e_code = st.text_input("الكود", value=str(r["الكود"]), placeholder="")
    e_item = st.text_input("الصنف", value=str(r["الصنف"]), placeholder="")
    e_color = st.text_input("اللون", value=str(r["اللون"]), placeholder="")
    e_open = st.number_input("أول المدة", value=float(r["أول المدة"] or 0), step=0.01, format="%.2f")
    e_inc = st.number_input("وارد", value=float(r["وارد"] or 0), step=0.01, format="%.2f")
    e_out = st.number_input("صرف", value=float(r["صرف"] or 0), step=0.01, format="%.2f")
    e_rolls = st.number_input("أتواب", value=float(r["أتواب"] or 0), step=0.01, format="%.2f")
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        fab.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_rolls), float(e_open+e_inc-e_out)]
        save(fab, FAB_FILE); st.session_state.edit_fab = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_fab = None; st.rerun()

@st.dialog("تعديل غزل")
def edit_yarn_dialog():
    yarn = load(YARN_FILE, yarn_cols); ei = st.session_state.edit_yarn
    if ei not in yarn.index: st.warning("السطر ده مش موجود"); return
    r = yarn.loc[ei]; st.write(f"بتعدل: {r['الكود']} — {r['الصنف']}")
    e_sup = st.text_input("المورد", value=str(r["المورد"]), placeholder="")
    e_code = st.text_input("الكود", value=str(r["الكود"]), placeholder="")
    e_item = st.text_input("الصنف", value=str(r["الصنف"]), placeholder="")
    e_color = st.text_input("اللون", value=str(r["اللون"]), placeholder="")
    e_open = st.number_input("أول المدة", value=float(r["أول المدة"] or 0), step=0.01, format="%.2f")
    e_inc = st.number_input("وارد", value=float(r["وارد"] or 0), step=0.01, format="%.2f")
    e_out = st.number_input("صرف", value=float(r["صرف"] or 0), step=0.01, format="%.2f")
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        yarn.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_open+e_inc-e_out)]
        save(yarn, YARN_FILE); st.session_state.edit_yarn = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_yarn = None; st.rerun()

@st.dialog("تعديل ورشة")
def edit_work_dialog():
    work = load(WORK_FILE, work_cols); ei = st.session_state.edit_work
    if ei not in work.index: st.warning("السطر ده مش موجود"); return
    r = work.loc[ei]; st.write(f"بتعدل: {r['اسم الورشة']} — {r['الصنف']}")
    e_w = st.text_input("اسم الورشة", value=str(r["اسم الورشة"]), placeholder="")
    e_item = st.text_input("الصنف", value=str(r["الصنف"]), placeholder="")
    e_color = st.text_input("اللون", value=str(r["اللون"]), placeholder="")
    e_sent = st.number_input("الكمية المرسلة", value=float(r["الكمية المرسلة"] or 0), step=0.01, format="%.2f")
    e_rec = st.number_input("الكمية المستلمة", value=float(r["الكمية المستلمة"] or 0), step=0.01, format="%.2f")
    e_notes = st.text_input("ملاحظات", value=str(r["ملاحظات"] or ""), placeholder="")
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        work.loc[ei] = [e_w, e_item, e_color, float(e_sent), float(e_rec), float(e_sent-e_rec), e_notes]
        save(work, WORK_FILE); st.session_state.edit_work = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_work = None; st.rerun()

if "edit_fab" in st.session_state and st.session_state.edit_fab is not None: edit_fab_dialog()
if "edit_yarn" in st.session_state and st.session_state.edit_yarn is not None: edit_yarn_dialog()
if "edit_work" in st.session_state and st.session_state.edit_work is not None: edit_work_dialog()

fab_total = fmt(fab0['آخر المدة'].sum() if not fab0.empty else 0)
rolls_total = fmt(fab0['أتواب'].sum() if not fab0.empty else 0)
yarn_total = fmt(yarn0['آخر المدة'].sum() if not yarn0.empty else 0)
work_total = fmt(work0['الإجمالي'].sum() if not work0.empty else 0)

# شريط متحرك يبهر
st.markdown("""
<div class="top-marquee"><div class="top-marquee-inner">
<span>✨ JUNIOR — عالم الأطفال ✨</span><span>👶 ولادنا لابسين من JUNIOR 👶</span><span>🧵 خامات أصلية 100% 🧵</span><span>🌈 ألوان تفرح 🌈</span><span>✨ JUNIOR — عالم الأطفال ✨</span><span>👶 ولادنا لابسين من JUNIOR 👶</span><span>🧵 خامات أصلية 100% 🧵</span><span>🌈 ألوان تفرح 🌈</span>
</div></div>
""", unsafe_allow_html=True)

# الهيرو الخيالي
st.markdown(f"""
<div class="hero">
  <div class="hero-inner">
    <div class="hero-text">
      <span class="hero-badge">✦ مصنع ملابس أطفالي • من قلب مصر ✦</span>
      <div class="hero-title">JUNIOR</div>
      <div class="hero-sub">👶 ولادنا لابسين من JUNIOR 👶</div>
      <div class="hero-desc">مش مجرد مصنع — ده عالم أطفال كامل 🌈<br>قماش ناعم، غزل أصلي، وورش بتحب شغلها. كل متر وكل كيلو محسوب بالمللي، عشان ولادنا يلبسوا أحلى حاجة.</div>
      <div class="hero-pills">
        <span class="hero-pill">🧵 {fab_total} متر قماش</span>
        <span class="hero-pill">🧶 {rolls_total} توب</span>
        <span class="hero-pill">🧶 {yarn_total} كيلو غزل</span>
        <span class="hero-pill">🏭 {work_total} عند الورش</span>
      </div>
    </div>
    <div class="hero-img-wrap">
      <img src="https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?q=80&w=1000&auto=format&fit=crop" />
      <div class="hero-float"><b>⭐ 100% قطن</b><br><span>خامة تلمس قلب ماما</span></div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# كروت زجاجية
st.markdown(f"""
<div class="glass-row">
  <div class="glass-card glass-1"><span class="big-emoji">🧵</span><div class="g-label">إجمالي القماش</div><div class="g-value">{fab_total}</div><div class="g-unit">متر • ناعم وأصلي</div></div>
  <div class="glass-card glass-2"><span class="big-emoji">🧶</span><div class="g-label">إجمالي الأتواب</div><div class="g-value">{rolls_total}</div><div class="g-unit">توب • جاهز للقص</div></div>
  <div class="glass-card glass-3"><span class="big-emoji">🧵</span><div class="g-label">إجمالي الغزل</div><div class="g-value">{yarn_total}</div><div class="g-unit">كيلو • خامة فاخرة</div></div>
  <div class="glass-card glass-4"><span class="big-emoji">🏭</span><div class="g-label">لسه عند الورش</div><div class="g-value">{work_total}</div><div class="g-unit">بيتخيط بحب ❤️</div></div>
</div>
""", unsafe_allow_html=True)

# ليه JUNIOR
st.markdown("""
<div class="why-box">
  <div class="why-title">ليه الكل بيحب JUNIOR ؟ 💖</div>
  <div class="why-sub">عشان احنا مش بنبيع لبس — احنا بنلبس ولادنا أحلى حاجة</div>
  <div class="why-pills">
    <span class="why-pill">🧸 خامة قطن 100%</span>
    <span class="why-pill">🌈 ألوان ثابتة ومبهجة</span>
    <span class="why-pill">✂️ قص وتقفيل نضيف</span>
    <span class="why-pill">❤️ معمول بحب</span>
    <span class="why-pill">📦 تسليم في المعاد</span>
  </div>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(["🧵 قماش", "🧶 غزل", "🏭 ورش", "📊 تقارير"])
with tab1:
    st.subheader("✨ إضافة قماش")
    fab = load(FAB_FILE, fab_cols)
    with st.container(border=True):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد", key="f_sup", placeholder=""); code = c2.text_input("الكود", key="f_code", placeholder=""); item = c3.text_input("الصنف", key="f_item", placeholder=""); color = c4.text_input("اللون", key="f_color", placeholder="")
        c5,c6,c7,c8 = st.columns(4)
        opening = c5.number_input("أول المدة", value=0.0, key="f_open", step=0.01, format="%.2f"); inc = c6.number_input("وارد", value=0.0, key="f_inc", step=0.01, format="%.2f"); out = c7.number_input("صرف", value=0.0, key="f_out", step=0.01, format="%.2f"); rolls = c8.number_input("أتواب", value=0.0, step=0.01, format="%.2f", key="f_rolls")
        if st.button("✨ إضافة قماش", use_container_width=True, key="f_add"):
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,float(rolls),float(ending)]], columns=fab_cols)
                fab = pd.concat([fab, new], ignore_index=True); save(fab, FAB_FILE); st.success("تمت الإضافة"); st.rerun()
            else: st.warning("اكمل المورد والكود والصنف")
    s1,s2 = st.columns(2)
    cats = get_cats(fab); sups = get_sups(fab)
    sel_cat = s1.selectbox("اختار الصنف — اختار منها", ["الكل"] + cats, key="f_cat")
    sel_sup = s2.selectbox("اختار المورد — اختار منها", ["الكل"] + sups, key="f_sup_f")
    fab_show = fab.copy()
    if sel_cat != "الكل": fab_show = fab_show[fab_show["الصنف"] == sel_cat]
    if sel_sup != "الكل": fab_show = fab_show[fab_show["المورد"] == sel_sup]
    st.divider()
    FAB_W = [1.1,1.3,1.0,1.4,1.2,0.9,0.9,0.9,1.2,0.8,0.8]
    header_row(["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","أتواب","آخر المدة","تعديل","حذف"], FAB_W)
    for idx, r in fab_show.iterrows():
        with st.container(border=True):
            cols = st.columns(FAB_W)
            vals = [str(r["المورد"]), str(r["الكود"]), str(r["الصنف"]), str(r["اللون"]), fmt(r['أول المدة']), fmt(r['وارد']), fmt(r['صرف']), fmt(r['أتواب']), fmt(r['آخر المدة'])]
            for i, v in enumerate(vals):
                cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            if cols[9].button("تعديل", key=f"ef_{idx}", use_container_width=True): st.session_state.edit_fab = int(idx); st.rerun()
            if cols[10].button("حذف", key=f"df_{idx}", use_container_width=True): fab = fab.drop(idx).reset_index(drop=True); save(fab, FAB_FILE); st.success("تم الحذف"); st.rerun()
with tab2:
    st.subheader("✨ إضافة غزل")
    yarn = load(YARN_FILE, yarn_cols)
    with st.container(border=True):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup", placeholder=""); code = c2.text_input("الكود ", key="y_code", placeholder=""); item = c3.text_input("الصنف", key="y_item", placeholder=""); color = c4.text_input("اللون ", key="y_color", placeholder="")
        c5,c6,c7 = st.columns(3)
        opening = c5.number_input("أول المدة ", value=0.0, key="y_open", step=0.01, format="%.2f"); inc = c6.number_input("وارد ", value=0.0, key="y_inc", step=0.01, format="%.2f"); out = c7.number_input("صرف ", value=0.0, key="y_out", step=0.01, format="%.2f")
        if st.button("✨ إضافة غزل", use_container_width=True, key="y_add"):
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,ending]], columns=yarn_cols)
                yarn = pd.concat([yarn, new], ignore_index=True); save(yarn, YARN_FILE); st.success("تمت الإضافة"); st.rerun()
            else: st.warning("اكمل المورد والكود والصنف")
    s1,s2 = st.columns(2)
    cats_y = get_cats(yarn); sups_y = get_sups(yarn)
    sel_cat_y = s1.selectbox("اختار الصنف — اختار منها", ["الكل"] + cats_y, key="y_cat")
    sel_sup_y = s2.selectbox("اختار المورد — اختار منها", ["الكل"] + sups_y, key="y_sup_f")
    yarn_show = yarn.copy()
    if sel_cat_y != "الكل": yarn_show = yarn_show[yarn_show["الصنف"] == sel_cat_y]
    if sel_sup_y != "الكل": yarn_show = yarn_show[yarn_show["المورد"] == sel_sup_y]
    st.divider()
    YARN_W = [1.1,1.3,1.0,1.4,1.2,0.9,0.9,1.2,0.8,0.8]
    header_row(["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة","تعديل","حذف"], YARN_W)
    for idx, r in yarn_show.iterrows():
        with st.container(border=True):
            cols = st.columns(YARN_W)
            vals = [str(r["المورد"]), str(r["الكود"]), str(r["الصنف"]), str(r["اللون"]), fmt(r['أول المدة']), fmt(r['وارد']), fmt(r['صرف']), fmt(r['آخر المدة'])]
            for i, v in enumerate(vals):
                cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            if cols[8].button("تعديل", key=f"ey_{idx}", use_container_width=True): st.session_state.edit_yarn = int(idx); st.rerun()
            if cols[9].button("حذف", key=f"dy_{idx}", use_container_width=True): yarn = yarn.drop(idx).reset_index(drop=True); save(yarn, YARN_FILE); st.success("تم الحذف"); st.rerun()
with tab3:
    st.subheader("✨ إضافة ورشة")
    work = load(WORK_FILE, work_cols)
    with st.container(border=True):
        c1,c2,c3 = st.columns(3)
        w_name = c1.text_input("اسم الورشة", key="w_name", placeholder=""); w_item = c2.text_input("الصنف", key="w_item", placeholder=""); w_color = c3.text_input("اللون", key="w_color", placeholder="")
        c4,c5,c6 = st.columns(3)
        w_sent = c4.number_input("الكمية المرسلة", value=0.0, key="w_sent", step=0.01, format="%.2f"); w_rec = c5.number_input("الكمية المستلمة", value=0.0, key="w_rec", step=0.01, format="%.2f"); w_notes = c6.text_input("ملاحظات", key="w_notes", placeholder="")
        st.info(f"الإجمالي اللي لسه عند الورشة = {fmt(w_sent - w_rec)}")
        if st.button("✨ إضافة للورشة", use_container_width=True, key="w_add"):
            if w_name and w_item:
                total = w_sent - w_rec
                new = pd.DataFrame([[w_name,w_item,w_color,w_sent,w_rec,total,w_notes]], columns=work_cols)
                work = pd.concat([work, new], ignore_index=True); save(work, WORK_FILE); st.success("تمت الإضافة للورشة"); st.rerun()
            else: st.warning("اكمل اسم الورشة والصنف")
    s1,s2 = st.columns(2)
    works_list = get_works(work); cats_w = get_cats(work)
    sel_work = s1.selectbox("اختار الورشة — اختار منها", ["الكل"] + works_list, key="w_filt")
    sel_cat_w = s2.selectbox("اختار الصنف — اختار منها", ["الكل"] + cats_w, key="w_cat")
    work_show = work.copy()
    if sel_work != "الكل": work_show = work_show[work_show["اسم الورشة"] == sel_work]
    if sel_cat_w != "الكل": work_show = work_show[work_show["الصنف"] == sel_cat_w]
    k1,k2,k3 = st.columns(3)
    k1.metric("إجمالي مرسل", fmt(work_show['الكمية المرسلة'].sum() if not work_show.empty else 0))
    k2.metric("إجمالي مستلم", fmt(work_show['الكمية المستلمة'].sum() if not work_show.empty else 0))
    k3.metric("لسه عند الورش", fmt(work_show['الإجمالي'].sum() if not work_show.empty else 0))
    st.divider()
    WORK_W = [1.2,1.0,1.3,1.0,1.0,1.0,1.3,0.8,0.8]
    header_row(["اسم الورشة","الصنف","اللون","مرسلة","مستلمة","الإجمالي","ملاحظات","تعديل","حذف"], WORK_W)
    for idx, r in work_show.iterrows():
        with st.container(border=True):
            cols = st.columns(WORK_W)
            vals = [str(r["اسم الورشة"]), str(r["الصنف"]), str(r["اللون"]), fmt(r['الكمية المرسلة']), fmt(r['الكمية المستلمة']), fmt(r['الإجمالي']), str(r["ملاحظات"] or "")]
            for i, v in enumerate(vals):
                cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            if cols[7].button("تعديل", key=f"ew_{idx}", use_container_width=True): st.session_state.edit_work = int(idx); st.rerun()
            if cols[8].button("حذف", key=f"dw_{idx}", use_container_width=True): work = work.drop(idx).reset_index(drop=True); save(work, WORK_FILE); st.success("تم الحذف"); st.rerun()
with tab4:
    st.subheader("📊 تقارير المصنع")
    fab = load(FAB_FILE, fab_cols); yarn = load(YARN_FILE, yarn_cols); work = load(WORK_FILE, work_cols)
    r1,r2 = st.columns(2)
    all_cats = sorted(list(set(get_cats(fab)+get_cats(yarn)+get_cats(work))))
    all_sups = sorted(list(set(get_sups(fab)+get_sups(yarn)+get_works(work))))
    rcat = r1.selectbox("اختار الصنف — اختار منها", ["الكل"]+all_cats, key="rep_cat")
    rsup = r2.selectbox("اختار المورد / الورشة — اختار منها", ["الكل"]+all_sups, key="rep_sup")
    f = fab.copy(); y = yarn.copy(); w = work.copy()
    if rcat != "الكل":
        f = f[f["الصنف"]==rcat] if not f.empty else f; y = y[y["الصنف"]==rcat] if not y.empty else y; w = w[w["الصنف"]==rcat] if not w.empty else w
    if rsup != "الكل":
        f = f[f["المورد"]==rsup] if not f.empty else f; y = y[y["المورد"]==rsup] if not y.empty else y; w = w[w["اسم الورشة"]==rsup] if not w.empty else w
    k1,k2,k3,k4 = st.columns(4)
    k1.metric("قماش", f"{fmt(f['آخر المدة'].sum() if not f.empty else 0)} متر")
    k2.metric("أتواب", fmt(f['أتواب'].sum() if not f.empty else 0))
    k3.metric("غزل", f"{fmt(y['آخر المدة'].sum() if not y.empty else 0)} كيلو")
    k4.metric("عند الورش", fmt(w['الإجمالي'].sum() if not w.empty else 0))
    st.write("تقرير القماش"); st.dataframe(f, use_container_width=True)
    st.write("تقرير الغزل"); st.dataframe(y, use_container_width=True)
    st.write("تقرير الورش"); st.dataframe(w, use_container_width=True)

st.markdown("""
<div style="text-align:center !important; margin-top:26px !important; padding:22px !important; background: linear-gradient(90deg, #0F766E, #14B8A6, #F4A261) !important; border-radius:22px !important; box-shadow: 0 12px 30px rgba(15,118,110,0.3) !important;">
  <div style="color:white !important; font-size:26px !important; font-weight:900 !important;">👶 JUNIOR — ولادنا لابسين من JUNIOR ✨</div>
  <div style="color:rgba(255,255,255,0.9) !important; font-size:15px !important; font-weight:700 !important; margin-top:6px !important;">🧸 مصنع ملابس أطفالي • جودة • دقة • حب • معمول بحب في مصر ❤️</div>
  <div style="color:white !important; font-size:14px !important; font-weight:800 !important; margin-top:10px !important; background: rgba(255,255,255,0.2) !important; display:inline-block !important; padding:6px 14px !important; border-radius:999px !important;">🌈 خلي ولادك يلبسوا أحلى حاجة 🌈</div>
</div>
""", unsafe_allow_html=True)
