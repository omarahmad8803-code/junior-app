import streamlit as st
import pandas as pd
import os
import time
import uuid

st.set_page_config(page_title="JUNIOR - عالم الأطفال", layout="wide", page_icon="👶")

FAB_FILE = "fabric.csv"
YARN_FILE = "yarn.csv"
WORK_FILE = "workshops.csv"
IMG_DIR = "color_images"
os.makedirs(IMG_DIR, exist_ok=True)

fab_cols = ["المورد","الكود","الصنف","النوع","اللون","أول المدة","الوحدة","وارد","صرف","أتواب","آخر المدة","صورة اللون"]
yarn_cols = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة"]
work_cols = ["اسم الورشة","الصنف","اللون","الكمية المرسلة","الكمية المستلمة","الإجمالي","ملاحظات"]

def fmt(x):
    try: return f"{float(x):,.2f}"
    except: return str(x)

def save_uploaded_image(uploaded):
    if uploaded is None: return ""
    ext = os.path.splitext(uploaded.name)[1].lower()
    if ext not in [".jpg",".jpeg",".png",".webp"]: ext = ".jpg"
    fname = f"{int(time.time())}_{uuid.uuid4().hex[:6]}{ext}"
    path = os.path.join(IMG_DIR, fname)
    with open(path, "wb") as f: f.write(uploaded.getbuffer())
    return path

def load(file, cols):
    if not os.path.exists(file):
        return pd.DataFrame(columns=cols)
    try:
        df = pd.read_csv(file)
        for c in cols:
            if c not in df.columns:
                if c == "النوع": df[c] = "شتوي"
                elif c == "الوحدة": df[c] = "متر"
                elif c == "صورة اللون": df[c] = ""
                else: df[c] = ""
        for c in ["أول المدة","وارد","صرف","أتواب","آخر المدة","الكمية المرسلة","الكمية المستلمة","الإجمالي"]:
            if c in df.columns: df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0).astype(float)
        return df
    except: return pd.DataFrame(columns=cols)

def save(df, file):
    df.to_csv(file, index=False, encoding="utf-8-sig")

def get_cats(df):
    if df.empty or "الصنف" not in df.columns: return []
    return sorted([str(x).strip() for x in df["الصنف"].dropna().unique().tolist() if str(x).strip() != ""])
def get_sups(df):
    if df.empty or "المورد" not in df.columns: return []
    return sorted([str(x).strip() for x in df["المورد"].dropna().unique().tolist() if str(x).strip() != ""])
def get_works(df):
    if df.empty or "اسم الورشة" not in df.columns: return []
    return sorted([str(x).strip() for x in df["اسم الورشة"].dropna().unique().tolist() if str(x).strip() != ""])
def get_types(df):
    if df.empty or "النوع" not in df.columns: return []
    return sorted([str(x).strip() for x in df["النوع"].dropna().unique().tolist() if str(x).strip() != ""])
def header_row(titles, widths):
    cols = st.columns(widths)
    for c, t in zip(cols, titles):
        c.markdown(f"<div class='head-cell'>{t}</div>", unsafe_allow_html=True)

def show_color_img(path):
    p = str(path or "").strip()
    if p and os.path.exists(p):
        return p
    return ""

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@700;900&display=swap');
    * { font-family: 'Cairo', sans-serif !important; }
    .stApp { background: linear-gradient(180deg, #FFF8F0 0%, #FFE8E0 30%, #E0F7F3 70%, #FFF8F0 100%) !important; }
    .head-cell { background: linear-gradient(90deg, #0F766E, #14B8A6) !important; color: white !important; font-weight: 900 !important; font-size: 13px !important; padding: 11px 2px !important; border-radius: 12px !important; text-align: center !important; white-space: nowrap !important; }
    .cell-box { font-size: 14px !important; font-weight: 800 !important; color: #111 !important; text-align: center !important; word-break: break-word !important; line-height: 1.4 !important; padding: 6px 1px !important; }
    h1, h2, h3 { color: #0F766E !important; font-weight: 900 !important; text-align: center !important; }
    p, label, span { color: #111 !important; font-size: 17px !important; font-weight: 700 !important; text-align: center !important; }
    div.stButton > button { background: linear-gradient(90deg, #E5989B, #F4A261, #E5989B) !important; color: white !important; font-weight: 900 !important; border-radius: 16px !important; border: none !important; font-size: 17px !important; padding: 10px 0 !important; }
    div[data-testid="stVerticalBlockBorderWrapper"] { background: white !important; border-radius: 20px !important; border: 2px solid #FFE0D6 !important; }
    input, textarea { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; text-align: center !important; border: 2px solid #0F766E !important; border-radius: 12px !important; }
    button[data-baseweb="tab"] { font-size: 19px !important; font-weight: 900 !important; color: #0F766E !important; background: white !important; }
    button[data-baseweb="tab"][aria-selected="true"] { background: linear-gradient(90deg, #0F766E, #14B8A6) !important; color: white !important; }
    .hero { background: linear-gradient(120deg, #0F766E, #14B8A6, #F4A261, #E5989B, #0F766E); border-radius: 24px !important; padding: 0 !important; text-align: center !important; margin-bottom: 14px !important; overflow: hidden !important; }
    .hero-title { color: white !important; font-size: 44px !important; font-weight: 900 !important; letter-spacing: 6px !important; line-height: 1.1 !important; }
    .hero-sub { color: #FFF7CC !important; font-size: 19px !important; font-weight: 900 !important; }
    .glass-row { display: flex !important; gap: 12px !important; margin: 6px 0 18px 0 !important; }
    .glass-card { flex: 1 !important; background: white !important; border-radius: 24px !important; padding: 18px 10px !important; text-align: center !important; box-shadow: 0 12px 30px rgba(0,0,0,0.1) !important; }
    .glass-card .g-value { color: #0F766E !important; font-size: 28px !important; font-weight: 900 !important; }
</style>
""", unsafe_allow_html=True)

fab0 = load(FAB_FILE, fab_cols); yarn0 = load(YARN_FILE, yarn_cols); work0 = load(WORK_FILE, work_cols)

@st.dialog("تعديل قماش")
def edit_fab_dialog():
    fab = load(FAB_FILE, fab_cols); ei = st.session_state.edit_fab
    if ei >= len(fab): st.warning("مش موجود"); return
    r = fab.iloc[ei]
    e_sup = st.text_input("المورد", value=str(r["المورد"])); e_code = st.text_input("الكود", value=str(r["الكود"])); e_item = st.text_input("الصنف", value=str(r["الصنف"]))
    types = ["شتوي","صيفي","دبل"]
    cur_type = str(r["النوع"]) if str(r["النوع"]) in types else "شتوي"
    e_type = st.selectbox("النوع ( شتوي - صيفي - دبل )", types, index=types.index(cur_type))
    e_color = st.text_input("اللون", value=str(r["اللون"]))
    units = ["متر","كيلو"]
    cur_unit = str(r["الوحدة"]) if str(r["الوحدة"]) in units else "متر"
    e_unit = st.selectbox("الوحدة ( متر / كيلو )", units, index=units.index(cur_unit))
    old_img = show_color_img(r["صورة اللون"])
    if old_img: st.image(old_img, width=120, caption="الصورة الحالية")
    e_img_file = st.file_uploader("📸 صورة اللون - اختار صورة جديدة من موبايلك ( لو مش هتغيرها سيبها فاضية )", type=["jpg","jpeg","png","webp"], key="edit_img")
    e_open = st.number_input("أول المدة", value=float(r["أول المدة"] or 0), step=0.01, format="%.2f"); e_inc = st.number_input("وارد", value=float(r["وارد"] or 0), step=0.01, format="%.2f"); e_out = st.number_input("صرف", value=float(r["صرف"] or 0), step=0.01, format="%.2f"); e_rolls = st.number_input("عدد اتواب", value=float(r["أتواب"] or 0), step=0.01, format="%.2f")
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        new_img = save_uploaded_image(e_img_file) if e_img_file is not None else str(r["صورة اللون"] or "")
        fab.loc[ei, ["المورد","الكود","الصنف","النوع","اللون","أول المدة","الوحدة","وارد","صرف","أتواب","آخر المدة","صورة اللون"]] = [e_sup,e_code,e_item,e_type,e_color,float(e_open),e_unit,float(e_inc),float(e_out),float(e_rolls),float(e_open+e_inc-e_out),new_img]
        save(fab, FAB_FILE); st.session_state.edit_fab = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_fab = None; st.rerun()

@st.dialog("تعديل غزل")
def edit_yarn_dialog():
    yarn = load(YARN_FILE, yarn_cols); ei = st.session_state.edit_yarn
    if ei >= len(yarn): st.warning("مش موجود"); return
    r = yarn.iloc[ei]
    e_sup = st.text_input("المورد", value=str(r["المورد"])); e_code = st.text_input("الكود", value=str(r["الكود"])); e_item = st.text_input("الصنف", value=str(r["الصنف"])); e_color = st.text_input("اللون", value=str(r["اللون"]))
    e_open = st.number_input("أول المدة", value=float(r["أول المدة"] or 0), step=0.01, format="%.2f"); e_inc = st.number_input("وارد", value=float(r["وارد"] or 0), step=0.01, format="%.2f"); e_out = st.number_input("صرف", value=float(r["صرف"] or 0), step=0.01, format="%.2f")
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        yarn.loc[ei, ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة"]] = [e_sup,e_code,e_item,e_color,float(e_open),float(e_inc),float(e_out),float(e_open+e_inc-e_out)]
        save(yarn, YARN_FILE); st.session_state.edit_yarn = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_yarn = None; st.rerun()

@st.dialog("تعديل ورشة")
def edit_work_dialog():
    work = load(WORK_FILE, work_cols); ei = st.session_state.edit_work
    if ei >= len(work): st.warning("مش موجود"); return
    r = work.iloc[ei]
    e_w = st.text_input("اسم الورشة", value=str(r["اسم الورشة"])); e_item = st.text_input("الصنف", value=str(r["الصنف"])); e_color = st.text_input("اللون", value=str(r["اللون"]))
    e_sent = st.number_input("الكمية المرسلة", value=float(r["الكمية المرسلة"] or 0), step=0.01, format="%.2f"); e_rec = st.number_input("الكمية المستلمة", value=float(r["الكمية المستلمة"] or 0), step=0.01, format="%.2f"); e_notes = st.text_input("ملاحظات", value=str(r["ملاحظات"] or ""))
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        work.loc[ei, ["اسم الورشة","الصنف","اللون","الكمية المرسلة","الكمية المستلمة","الإجمالي","ملاحظات"]] = [e_w,e_item,e_color,float(e_sent),float(e_rec),float(e_sent-e_rec),e_notes]
        save(work, WORK_FILE); st.session_state.edit_work = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_work = None; st.rerun()

if "edit_fab" in st.session_state and st.session_state.edit_fab is not None: edit_fab_dialog()
if "edit_yarn" in st.session_state and st.session_state.edit_yarn is not None: edit_yarn_dialog()
if "edit_work" in st.session_state and st.session_state.edit_work is not None: edit_work_dialog()

fab_total = fmt(fab0['آخر المدة'].sum() if not fab0.empty else 0)
rolls_total = fmt(fab0['أتواب'].sum() if not fab0.empty else 0)
yarn_total = fmt(yarn0['آخر المدة'].sum() if not yarn0.empty else 0)
work_total = fmt(work0['الإجمالي'].sum() if not work0.empty else 0)

st.markdown(f"""
<div class="hero" style="display:flex; align-items:center; justify-content:space-between;">
  <div style="flex:1; padding:16px 20px; text-align:right;">
    <div class="hero-title">JUNIOR</div>
    <div class="hero-sub">👶 ولادنا لابسين من JUNIOR 👶</div>
    <div style="color:white !important; font-weight:800; margin-top:6px; font-size:14px !important;">🧵 {fab_total} متر قماش • 🧶 {rolls_total} توب • 🧶 {yarn_total} كيلو غزل • 🏭 {work_total} عند الورش</div>
  </div>
  <div style="width:210px; height:150px; flex-shrink:0; overflow:hidden; border-radius:18px; margin:12px;">
    <img src="https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?q=80&w=600&auto=format&fit=crop" style="width:100%; height:100%; object-fit:cover;" />
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="glass-row">
  <div class="glass-card"><div>🧵</div><div>إجمالي القماش</div><div class="g-value">{fab_total}</div></div>
  <div class="glass-card"><div>🧶</div><div>إجمالي الأتواب</div><div class="g-value">{rolls_total}</div></div>
  <div class="glass-card"><div>🧵</div><div>إجمالي الغزل</div><div class="g-value">{yarn_total}</div></div>
  <div class="glass-card"><div>🏭</div><div>لسه عند الورش</div><div class="g-value">{work_total}</div></div>
</div>
""", unsafe_allow_html=True)

if st.button("🔄 تحديث البيانات", use_container_width=True): st.rerun()

tab1, tab2, tab3, tab4 = st.tabs(["🧵 قماش", "🧶 غزل", "🏭 ورش", "📊 تقارير"])
with tab1:
    st.subheader("✨ إضافة قماش")
    fab = load(FAB_FILE, fab_cols)
    with st.container(border=True):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد", key="f_sup"); code = c2.text_input("الكود", key="f_code"); item = c3.text_input("الصنف", key="f_item"); f_type = c4.selectbox("النوع", ["شتوي","صيفي","دبل"], key="f_type")
        c5,c6,c7,c8 = st.columns(4)
        color = c5.text_input("اللون", key="f_color"); opening = c6.number_input("أول المدة", value=0.0, key="f_open", step=0.01, format="%.2f"); f_unit = c7.selectbox("الوحدة", ["متر","كيلو"], key="f_unit"); img_file = c8.file_uploader("📸 صورة اللون", type=["jpg","jpeg","png","webp"], key="f_img")
        c9,c10,c11 = st.columns(3)
        inc = c9.number_input("وارد", value=0.0, key="f_inc", step=0.01, format="%.2f"); out = c10.number_input("صرف", value=0.0, key="f_out", step=0.01, format="%.2f"); rolls = c11.number_input("عدد اتواب", value=0.0, step=0.01, format="%.2f", key="f_rolls")
        if img_file is not None: st.image(img_file, width=120, caption="معاينة صورة اللون")
        st.markdown(f"<div style='text-align:center;'>آخر المدة = {fmt(opening+inc-out)} {f_unit}</div>", unsafe_allow_html=True)
        if st.button("✨ إضافة قماش", use_container_width=True, key="f_add"):
            if sup and code and item:
                img_path = save_uploaded_image(img_file) if img_file is not None else ""
                new = pd.DataFrame([{"المورد":sup,"الكود":code,"الصنف":item,"النوع":f_type,"اللون":color,"أول المدة":float(opening),"الوحدة":f_unit,"وارد":float(inc),"صرف":float(out),"أتواب":float(rolls),"آخر المدة":float(opening+inc-out),"صورة اللون":img_path}])
                save(pd.concat([fab, new], ignore_index=True), FAB_FILE); st.success("تمت الإضافة"); st.rerun()
            else: st.warning("اكمل المورد والكود والصنف")
    s1,s2,s3 = st.columns(3)
    cats = get_cats(fab); sups = get_sups(fab); types_list = get_types(fab)
    sel_cat = s1.selectbox("اختار الصنف", ["الكل"] + cats, key="f_cat"); sel_sup = s2.selectbox("اختار المورد", ["الكل"] + sups, key="f_sup_f"); sel_type = s3.selectbox("اختار النوع", ["الكل"] + types_list, key="f_type_f")
    fab_show = fab.copy()
    if sel_cat != "الكل": fab_show = fab_show[fab_show["الصنف"] == sel_cat]
    if sel_sup != "الكل": fab_show = fab_show[fab_show["المورد"] == sel_sup]
    if sel_type != "الكل": fab_show = fab_show[fab_show["النوع"] == sel_type]
    st.divider()
    FAB_W = [0.9,0.8,0.9,0.7,0.8,0.8,0.6,0.7,0.7,0.7,0.8,0.9,0.6,0.6]
    header_row(["المورد","الكود","الصنف","النوع","اللون","أول المدة","الوحدة","وارد","صرف","عدد اتواب","آخر المدة","صورة اللون","تعديل","حذف"], FAB_W)
    for idx, r in fab_show.iterrows():
        with st.container(border=True):
            cols = st.columns(FAB_W)
            vals = [str(r["المورد"]), str(r["الكود"]), str(r["الصنف"]), str(r["النوع"]), str(r["اللون"]), fmt(r['أول المدة']), str(r["الوحدة"]), fmt(r['وارد']), fmt(r['صرف']), fmt(r['أتواب']), fmt(r['آخر المدة'])]
            for i, v in enumerate(vals): cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            img_p = show_color_img(r["صورة اللون"])
            if img_p: cols[11].image(img_p, width=70)
            else: cols[11].markdown("<div class='cell-box'>—</div>", unsafe_allow_html=True)
            if cols[12].button("تعديل", key=f"ef_{idx}", use_container_width=True): st.session_state.edit_fab = int(idx); st.rerun()
            if cols[13].button("حذف", key=f"df_{idx}", use_container_width=True):
                fab2 = load(FAB_FILE, fab_cols).drop(index=idx).reset_index(drop=True); save(fab2, FAB_FILE); st.success("تم الحذف"); st.rerun()
with tab2:
    st.subheader("✨ إضافة غزل")
    yarn = load(YARN_FILE, yarn_cols)
    with st.container(border=True):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup"); code = c2.text_input("الكود ", key="y_code"); item = c3.text_input("الصنف", key="y_item"); color = c4.text_input("اللون ", key="y_color")
        c5,c6,c7 = st.columns(3)
        opening = c5.number_input("أول المدة ", value=0.0, key="y_open", step=0.01, format="%.2f"); inc = c6.number_input("وارد ", value=0.0, key="y_inc", step=0.01, format="%.2f"); out = c7.number_input("صرف ", value=0.0, key="y_out", step=0.01, format="%.2f")
        if st.button("✨ إضافة غزل", use_container_width=True, key="y_add"):
            if sup and code and item:
                new = pd.DataFrame([{"المورد":sup,"الكود":code,"الصنف":item,"اللون":color,"أول المدة":float(opening),"وارد":float(inc),"صرف":float(out),"آخر المدة":float(opening+inc-out)}])
                save(pd.concat([yarn, new], ignore_index=True), YARN_FILE); st.success("تمت الإضافة"); st.rerun()
            else: st.warning("اكمل المورد والكود والصنف")
    s1,s2 = st.columns(2)
    cats_y = get_cats(yarn); sups_y = get_sups(yarn)
    sel_cat_y = s1.selectbox("اختار الصنف", ["الكل"] + cats_y, key="y_cat"); sel_sup_y = s2.selectbox("اختار المورد", ["الكل"] + sups_y, key="y_sup_f")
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
            for i, v in enumerate(vals): cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            if cols[8].button("تعديل", key=f"ey_{idx}", use_container_width=True): st.session_state.edit_yarn = int(idx); st.rerun()
            if cols[9].button("حذف", key=f"dy_{idx}", use_container_width=True):
                y2 = load(YARN_FILE, yarn_cols).drop(index=idx).reset_index(drop=True); save(y2, YARN_FILE); st.success("تم الحذف"); st.rerun()
with tab3:
    st.subheader("✨ إضافة ورشة")
    work = load(WORK_FILE, work_cols)
    with st.container(border=True):
        c1,c2,c3 = st.columns(3)
        w_name = c1.text_input("اسم الورشة", key="w_name"); w_item = c2.text_input("الصنف", key="w_item"); w_color = c3.text_input("اللون", key="w_color")
        c4,c5,c6 = st.columns(3)
        w_sent = c4.number_input("الكمية المرسلة", value=0.0, key="w_sent", step=0.01, format="%.2f"); w_rec = c5.number_input("الكمية المستلمة", value=0.0, key="w_rec", step=0.01, format="%.2f"); w_notes = c6.text_input("ملاحظات", key="w_notes")
        st.info(f"الإجمالي = {fmt(w_sent - w_rec)}")
        if st.button("✨ إضافة للورشة", use_container_width=True, key="w_add"):
            if w_name and w_item:
                new = pd.DataFrame([{"اسم الورشة":w_name,"الصنف":w_item,"اللون":w_color,"الكمية المرسلة":float(w_sent),"الكمية المستلمة":float(w_rec),"الإجمالي":float(w_sent-w_rec),"ملاحظات":w_notes}])
                save(pd.concat([work, new], ignore_index=True), WORK_FILE); st.success("تمت الإضافة"); st.rerun()
            else: st.warning("اكمل اسم الورشة والصنف")
    s1,s2 = st.columns(2)
    works_list = get_works(work); cats_w = get_cats(work)
    sel_work = s1.selectbox("اختار الورشة", ["الكل"] + works_list, key="w_filt"); sel_cat_w = s2.selectbox("اختار الصنف", ["الكل"] + cats_w, key="w_cat")
    work_show = work.copy()
    if sel_work != "الكل": work_show = work_show[work_show["اسم الورشة"] == sel_work]
    if sel_cat_w != "الكل": work_show = work_show[work_show["الصنف"] == sel_cat_w]
    k1,k2,k3 = st.columns(3)
    k1.metric("مرسل", fmt(work_show['الكمية المرسلة'].sum() if not work_show.empty else 0)); k2.metric("مستلم", fmt(work_show['الكمية المستلمة'].sum() if not work_show.empty else 0)); k3.metric("لسه عند الورش", fmt(work_show['الإجمالي'].sum() if not work_show.empty else 0))
    st.divider()
    WORK_W = [1.2,1.0,1.3,1.0,1.0,1.0,1.3,0.8,0.8]
    header_row(["اسم الورشة","الصنف","اللون","مرسلة","مستلمة","الإجمالي","ملاحظات","تعديل","حذف"], WORK_W)
    for idx, r in work_show.iterrows():
        with st.container(border=True):
            cols = st.columns(WORK_W)
            vals = [str(r["اسم الورشة"]), str(r["الصنف"]), str(r["اللون"]), fmt(r['الكمية المرسلة']), fmt(r['الكمية المستلمة']), fmt(r['الإجمالي']), str(r["ملاحظات"] or "")]
            for i, v in enumerate(vals): cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            if cols[7].button("تعديل", key=f"ew_{idx}", use_container_width=True): st.session_state.edit_work = int(idx); st.rerun()
            if cols[8].button("حذف", key=f"dw_{idx}", use_container_width=True):
                w2 = load(WORK_FILE, work_cols).drop(index=idx).reset_index(drop=True); save(w2, WORK_FILE); st.success("تم الحذف"); st.rerun()
with tab4:
    st.subheader("📊 تقارير المصنع")
    fab = load(FAB_FILE, fab_cols); yarn = load(YARN_FILE, yarn_cols); work = load(WORK_FILE, work_cols)
    r1,r2,r3 = st.columns(3)
    all_cats = sorted(list(set(get_cats(fab)+get_cats(yarn)+get_cats(work)))); all_sups = sorted(list(set(get_sups(fab)+get_sups(yarn)+get_works(work)))); all_types = get_types(fab)
    rcat = r1.selectbox("اختار الصنف", ["الكل"]+all_cats, key="rep_cat"); rsup = r2.selectbox("اختار المورد / الورشة", ["الكل"]+all_sups, key="rep_sup"); rtype = r3.selectbox("اختار النوع", ["الكل"]+all_types, key="rep_type")
    f = fab.copy(); y = yarn.copy(); w = work.copy()
    if rcat != "الكل":
        f = f[f["الصنف"]==rcat] if not f.empty else f; y = y[y["الصنف"]==rcat] if not y.empty else y; w = w[w["الصنف"]==rcat] if not w.empty else w
    if rsup != "الكل":
        f = f[f["المورد"]==rsup] if not f.empty else f; y = y[y["المورد"]==rsup] if not y.empty else y; w = w[w["اسم الورشة"]==rsup] if not w.empty else w
    if rtype != "الكل":
        f = f[f["النوع"]==rtype] if not f.empty else f
    k1,k2,k3,k4 = st.columns(4)
    k1.metric("قماش", f"{fmt(f['آخر المدة'].sum() if not f.empty else 0)}"); k2.metric("أتواب", fmt(f['أتواب'].sum() if not f.empty else 0)); k3.metric("غزل", f"{fmt(y['آخر المدة'].sum() if not y.empty else 0)} كيلو"); k4.metric("عند الورش", fmt(w['الإجمالي'].sum() if not w.empty else 0))
    st.write("تقرير القماش"); st.dataframe(f, use_container_width=True)
    st.write("تقرير الغزل"); st.dataframe(y, use_container_width=True)
    st.write("تقرير الورش"); st.dataframe(w, use_container_width=True)

st.markdown("""
<div style="text-align:center; margin-top:26px; padding:22px; background: linear-gradient(90deg, #0F766E, #14B8A6, #F4A261); border-radius:22px;">
  <div style="color:white !important; font-size:26px; font-weight:900;">👶 JUNIOR — ولادنا لابسين من JUNIOR ✨</div>
</div>
""", unsafe_allow_html=True)
