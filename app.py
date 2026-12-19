import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="JUNIOR — مصنع ملابس أطفالي", layout="wide", page_icon="👶")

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
    .stApp { background: #FFF8F0 !important; }
    [data-testid="InputInstructions"] { display: none !important; }

    /* ===== الواجهة اللي تبهر ===== */
    .hero {
        background: linear-gradient(135deg, #0F766E 0%, #14B8A6 35%, #F4A261 70%, #E5989B 100%);
        border-radius: 28px; padding: 0; overflow: hidden;
        box-shadow: 0 20px 50px rgba(15,118,110,0.35);
        margin-bottom: 18px; position: relative;
    }
    .hero-inner { display: flex; align-items: center; gap: 0; }
    .hero-text { flex: 1.2; padding: 28px 26px; text-align: right !important; }
    .hero-badge {
        background: rgba(255,255,255,0.25) !important; color: white !important;
        font-size: 14px !important; font-weight: 900 !important;
        padding: 7px 14px !important; border-radius: 999px !important; display: inline-block !important;
    }
    .hero-title {
        color: white !important; font-size: 58px !important; font-weight: 900 !important;
        letter-spacing: 6px !important; margin: 12px 0 0 0 !important; line-height: 1 !important;
        text-shadow: 0 4px 20px rgba(0,0,0,0.25) !important; text-align: right !important;
    }
    .hero-sub { color: white !important; font-size: 22px !important; font-weight: 900 !important; margin: 8px 0 0 0 !important; text-align: right !important; }
    .hero-desc { color: rgba(255,255,255,0.95) !important; font-size: 16px !important; font-weight: 700 !important; margin: 10px 0 16px 0 !important; text-align: right !important; line-height: 1.6 !important; }
    .hero-pills { display: flex; gap: 8px; flex-wrap: wrap; justify-content: flex-end; }
    .hero-pill {
        background: white !important; color: #0F766E !important; font-size: 14px !important; font-weight: 900 !important;
        padding: 8px 12px !important; border-radius: 999px !important; box-shadow: 0 4px 12px rgba(0,0,0,0.15) !important;
    }
    .hero-img { flex: 1; height: 320px; }
    .hero-img img { width: 100% !important; height: 320px !important; object-fit: cover !important; }
    /* كروت إحصائيات فخمة */
    .stat-card {
        background: white !important; border-radius: 20px !important; padding: 16px 12px !important;
        text-align: center !important; box-shadow: 0 8px 24px rgba(0,0,0,0.08) !important;
        border-top: 5px solid #14B8A6 !important;
    }
    .stat-card .emoji { font-size: 30px !important; }
    .stat-card .label { color: #888 !important; font-size: 14px !important; font-weight: 800 !important; margin-top: 6px !important; }
    .stat-card .value { color: #0F766E !important; font-size: 24px !important; font-weight: 900 !important; margin-top: 2px !important; }
    .stat-card .unit { color: #E5989B !important; font-size: 13px !important; font-weight: 900 !important; }

    .head-cell { background: #0F766E !important; color: white !important; font-weight: 900 !important; font-size: 16px !important; padding: 10px 2px !important; border-radius: 10px !important; text-align: center !important; white-space: nowrap !important; }
    .head-cell * { color: white !important; }
    .cell-box { font-size: 16px !important; font-weight: 800 !important; color: #111111 !important; text-align: center !important; word-break: break-word !important; white-space: normal !important; line-height: 1.4 !important; padding: 6px 1px !important; }
    h1, h2, h3 { color: #0F766E !important; font-weight: 900 !important; text-align: center !important; }
    p, label, span { color: #111111 !important; font-size: 17px !important; font-weight: 700 !important; text-align: center !important; }
    div.stButton > button { background: linear-gradient(90deg, #E5989B, #F4A261) !important; color: white !important; font-weight: 900 !important; border-radius: 14px !important; border: none !important; font-size: 16px !important; box-shadow: 0 6px 16px rgba(229,152,155,0.4) !important; }
    div[data-testid="stVerticalBlockBorderWrapper"] { background: white !important; border-radius: 18px !important; border: 2px solid #FFE0D6 !important; box-shadow: 0 6px 18px rgba(0,0,0,0.05) !important; }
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
    /* التبويبات شيك */
    button[data-baseweb="tab"] { font-size: 18px !important; font-weight: 900 !important; color: #0F766E !important; background: white !important; border-radius: 12px 12px 0 0 !important; }
    button[data-baseweb="tab"][aria-selected="true"] { background: #0F766E !important; color: white !important; }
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

# ===== الواجهة اللي تبهر =====
fab_total = fmt(fab0['آخر المدة'].sum() if not fab0.empty else 0)
rolls_total = fmt(fab0['أتواب'].sum() if not fab0.empty else 0)
yarn_total = fmt(yarn0['آخر المدة'].sum() if not yarn0.empty else 0)
work_total = fmt(work0['الإجمالي'].sum() if not work0.empty else 0)

st.markdown(f"""
<div class="hero">
  <div class="hero-inner">
    <div class="hero-text">
      <span class="hero-badge">✦ مصنع ملابس أطفالي — جودة تستاهل ولادنا ✦</span>
      <div class="hero-title">JUNIOR</div>
      <div class="hero-sub">👶 ولادنا لابسين من JUNIOR</div>
      <div class="hero-desc">قماش، غزل، وورش — كل حاجة في مكان واحد، بأرقام دقيقة بالكسور، وبحث سريع. شغلك كله مظبوط قدام عينك.</div>
      <div class="hero-pills">
        <span class="hero-pill">🧵 قماش {fab_total} متر</span>
        <span class="hero-pill">🧶 أتواب {rolls_total}</span>
        <span class="hero-pill">🧶 غزل {yarn_total} كيلو</span>
        <span class="hero-pill">🏭 عند الورش {work_total}</span>
      </div>
    </div>
    <div class="hero-img"><img src="https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?q=80&w=900&auto=format&fit=crop" /></div>
  </div>
</div>
""", unsafe_allow_html=True)

c1,c2,c3,c4 = st.columns(4)
with c1: st.markdown(f"<div class='stat-card'><div class='emoji'>🧵</div><div class='label'>إجمالي القماش</div><div class='value'>{fab_total}</div><div class='unit'>متر</div></div>", unsafe_allow_html=True)
with c2: st.markdown(f"<div class='stat-card'><div class='emoji'>🧶</div><div class='label'>إجمالي الأتواب</div><div class='value'>{rolls_total}</div><div class='unit'>توب</div></div>", unsafe_allow_html=True)
with c3: st.markdown(f"<div class='stat-card'><div class='emoji'>🧶</div><div class='label'>إجمالي الغزل</div><div class='value'>{yarn_total}</div><div class='unit'>كيلو</div></div>", unsafe_allow_html=True)
with c4: st.markdown(f"<div class='stat-card'><div class='emoji'>🏭</div><div class='label'>لسه عند الورش</div><div class='value'>{work_total}</div><div class='unit'>قطعة / متر</div></div>", unsafe_allow_html=True)

st.write("")

tab1, tab2, tab3, tab4 = st.tabs(["🧵 قماش", "🧶 غزل", "🏭 ورش", "📊 تقارير"])
with tab1:
    st.subheader("إضافة قماش")
    fab = load(FAB_FILE, fab_cols)
    with st.container(border=True):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد", key="f_sup", placeholder=""); code = c2.text_input("الكود", key="f_code", placeholder=""); item = c3.text_input("الصنف", key="f_item", placeholder=""); color = c4.text_input("اللون", key="f_color", placeholder="")
        c5,c6,c7,c8 = st.columns(4)
        opening = c5.number_input("أول المدة", value=0.0, key="f_open", step=0.01, format="%.2f"); inc = c6.number_input("وارد", value=0.0, key="f_inc", step=0.01, format="%.2f"); out = c7.number_input("صرف", value=0.0, key="f_out", step=0.01, format="%.2f"); rolls = c8.number_input("أتواب", value=0.0, step=0.01, format="%.2f", key="f_rolls")
        if st.button("✨ إضافة", use_container_width=True, key="f_add"):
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
    st.subheader("إضافة غزل")
    yarn = load(YARN_FILE, yarn_cols)
    with st.container(border=True):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup", placeholder=""); code = c2.text_input("الكود ", key="y_code", placeholder=""); item = c3.text_input("الصنف", key="y_item", placeholder=""); color = c4.text_input("اللون ", key="y_color", placeholder="")
        c5,c6,c7 = st.columns(3)
        opening = c5.number_input("أول المدة ", value=0.0, key="y_open", step=0.01, format="%.2f"); inc = c6.number_input("وارد ", value=0.0, key="y_inc", step=0.01, format="%.2f"); out = c7.number_input("صرف ", value=0.0, key="y_out", step=0.01, format="%.2f")
        if st.button("✨ إضافة", use_container_width=True, key="y_add"):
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
    st.subheader("إضافة ورشة")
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
    st.subheader("تقارير المصنع")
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
<div style="text-align:center !important; margin-top:30px !important; padding:18px !important; background:white !important; border-radius:18px !important;">
  <div style="color:#0F766E !important; font-size:20px !important; font-weight:900 !important;">👶 JUNIOR — ولادنا لابسين من JUNIOR</div>
  <div style="color:#888 !important; font-size:14px !important; font-weight:700 !important; margin-top:6px !important;">مصنع ملابس أطفالي • جودة • دقة • حب</div>
</div>
""", unsafe_allow_html=True)
