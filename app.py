import streamlit as st
import pandas as pd
from supabase import create_client

st.set_page_config(page_title="JUNIOR - عالم الأطفال", layout="wide", page_icon="👶")

@st.cache_resource
def get_supabase():
    return create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])
supabase = get_supabase()

fab_cols = ["المورد","الكود","الصنف","النوع","اللون","أول المدة","الوحدة","وارد","صرف","أتواب","آخر المدة","صورة اللون"]
yarn_cols = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة"]
work_cols = ["اسم الورشة","الصنف","اللون","الكمية المرسلة","الكمية المستلمة","الإجمالي","ملاحظات"]
cut_cols = ["التاريخ","رقم الامر","رقم الموديل","طول الفرشه","عدد الراقات","اسم القماش","الكميه المطلوبه","الكميه المرتجعه","بدايه الفرشه","نهايه الفرشه","ملاحظات"]

def fmt(x):
    try: return f"{float(x):,.2f}"
    except: return str(x)
def load(table, cols):
    try:
        res = supabase.table(table).select("*").order("id").execute()
        df = pd.DataFrame(res.data)
        if df.empty: return pd.DataFrame(columns=["id"]+cols)
        for c in cols:
            if c not in df.columns: df[c] = ""
        for c in ["أول المدة","وارد","صرف","أتواب","آخر المدة","الكمية المرسلة","الكمية المستلمة","الإجمالي","طول الفرشه","عدد الراقات","الكميه المطلوبه","الكميه المرتجعه"]:
            if c in df.columns: df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0).astype(float)
        if "النوع" in df.columns: df["النوع"] = df["النوع"].fillna("صيفي").replace("", "صيفي")
        if "الوحدة" in df.columns: df["الوحدة"] = df["الوحدة"].fillna("متر").replace("", "متر")
        if "صورة اللون" in df.columns: df["صورة اللون"] = df["صورة اللون"].fillna("")
        return df
    except Exception as e:
        st.error(f"مشكلة في الاتصال: {e}")
        return pd.DataFrame(columns=["id"]+cols)
def add_row(table, data): supabase.table(table).insert(data).execute()
def update_row(table, row_id, data): supabase.table(table).update(data).eq("id", int(row_id)).execute()
def delete_row(table, row_id): supabase.table(table).delete().eq("id", int(row_id)).execute()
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
def img_html(val):
    v = str(val or "").strip()
    if v.startswith("http"):
        return f"<img src='{v}' style='width:70px;height:70px;object-fit:cover;border-radius:14px;border:3px solid #0F766E;' />"
    return "<div style='font-size:28px;'>🎨</div>"

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@700;900&display=swap');
    * { font-family: 'Cairo', sans-serif !important; }
    .stApp { background: linear-gradient(180deg, #FFF8F0 0%, #FFE8E0 30%, #E0F7F3 70%, #FFF8F0 100%) !important; }
    .head-cell { background: linear-gradient(90deg, #0F766E, #14B8A6) !important; color: white !important; font-weight: 900 !important; font-size: 15px !important; padding: 11px 2px !important; border-radius: 12px !important; text-align: center !important; white-space: nowrap !important; }
    .cell-box { font-size: 15px !important; font-weight: 800 !important; color: #111 !important; text-align: center !important; word-break: break-word !important; line-height: 1.4 !important; padding: 6px 1px !important; }
    h1, h2, h3 { color: #0F766E !important; font-weight: 900 !important; text-align: center !important; }
    p, label, span { color: #111 !important; font-size: 17px !important; font-weight: 700 !important; text-align: center !important; }
    div.stButton > button { background: linear-gradient(90deg, #E5989B, #F4A261, #E5989B) !important; color: white !important; font-weight: 900 !important; border-radius: 16px !important; border: none !important; font-size: 17px !important; padding: 10px 0 !important; }
    div[data-testid="stVerticalBlockBorderWrapper"] { background: white !important; border-radius: 20px !important; border: 2px solid #FFE0D6 !important; }
    input, textarea { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; text-align: center !important; border: 2px solid #0F766E !important; border-radius: 12px !important; }
    [data-testid="stSelectbox"] * { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; }
    [data-baseweb="select"] { background: white !important; border: 2px solid #0F766E !important; border-radius: 12px !important; }
    button[data-baseweb="tab"] { font-size: 19px !important; font-weight: 900 !important; color: #0F766E !important; background: white !important; }
    button[data-baseweb="tab"][aria-selected="true"] { background: linear-gradient(90deg, #0F766E, #14B8A6) !important; color: white !important; }
    .hero { background: linear-gradient(120deg, #0F766E, #14B8A6, #F4A261, #E5989B, #0F766E); border-radius: 32px !important; padding: 30px !important; text-align: center !important; margin-bottom: 16px !important; }
    .hero-title { color: white !important; font-size: 72px !important; font-weight: 900 !important; letter-spacing: 8px !important; }
    .hero-sub { color: #FFF7CC !important; font-size: 26px !important; font-weight: 900 !important; }
    .glass-row { display: flex !important; gap: 12px !important; margin: 6px 0 18px 0 !important; }
    .glass-card { flex: 1 !important; background: white !important; border-radius: 24px !important; padding: 18px 10px !important; text-align: center !important; box-shadow: 0 12px 30px rgba(0,0,0,0.1) !important; }
    .glass-card .g-value { color: #0F766E !important; font-size: 28px !important; font-weight: 900 !important; }
</style>
""", unsafe_allow_html=True)

fab0 = load("fabric", fab_cols); yarn0 = load("yarn", yarn_cols); work0 = load("workshops", work_cols); cut0 = load("cutting", cut_cols)

@st.dialog("تعديل قص")
def edit_cut_dialog():
    cut = load("cutting", cut_cols); ei = st.session_state.edit_cut
    row = cut[cut["id"]==ei]
    if row.empty: st.warning("السطر ده مش موجود"); return
    r = row.iloc[0]
    e_date = st.text_input("التاريخ", value=str(r["التاريخ"]))
    e_order = st.text_input("رقم الامر", value=str(r["رقم الامر"]))
    e_model = st.text_input("رقم الموديل", value=str(r["رقم الموديل"]))
    e_len = st.number_input("طول الفرشه", value=float(r["طول الفرشه"] or 0), step=0.01, format="%.2f")
    e_layers = st.number_input("عدد الراقات", value=float(r["عدد الراقات"] or 0), step=0.01, format="%.2f")
    e_fab = st.text_input("اسم القماش", value=str(r["اسم القماش"]))
    e_req = st.number_input("الكميه المطلوبه", value=float(r["الكميه المطلوبه"] or 0), step=0.01, format="%.2f")
    e_ret = st.number_input("الكميه المرتجعه", value=float(r["الكميه المرتجعه"] or 0), step=0.01, format="%.2f")
    e_start = st.text_input("بدايه الفرشه", value=str(r["بدايه الفرشه"]))
    e_end = st.text_input("نهايه الفرشه", value=str(r["نهايه الفرشه"]))
    e_notes = st.text_input("ملاحظات", value=str(r["ملاحظات"] or ""))
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        update_row("cutting", ei, {"التاريخ":e_date,"رقم الامر":e_order,"رقم الموديل":e_model,"طول الفرشه":float(e_len),"عدد الراقات":float(e_layers),"اسم القماش":e_fab,"الكميه المطلوبه":float(e_req),"الكميه المرتجعه":float(e_ret),"بدايه الفرشه":e_start,"نهايه الفرشه":e_end,"ملاحظات":e_notes})
        st.session_state.edit_cut = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_cut = None; st.rerun()

@st.dialog("تعديل قماش")
def edit_fab_dialog():
    fab = load("fabric", fab_cols); ei = st.session_state.edit_fab
    row = fab[fab["id"]==ei]
    if row.empty: st.warning("السطر ده مش موجود"); return
    r = row.iloc[0]; st.write(f"بتعدل: {r['الكود']} — {r['الصنف']}")
    old_img = str(r.get("صورة اللون","") or "")
    if old_img.startswith("http"): st.image(old_img, width=150)
    e_sup = st.text_input("المورد", value=str(r["المورد"]))
    e_code = st.text_input("الكود", value=str(r["الكود"]))
    e_item = st.text_input("الصنف", value=str(r["الصنف"]))
    cur_type = str(r.get("النوع","صيفي")) if str(r.get("النوع","")) in ["شتوي","صيفي","دبل"] else "صيفي"
    e_type = st.selectbox("النوع", ["شتوي","صيفي","دبل"], index=["شتوي","صيفي","دبل"].index(cur_type))
    e_color = st.text_input("اللون", value=str(r["اللون"]))
    e_open = st.number_input("أول المدة", value=float(r["أول المدة"] or 0), step=0.01, format="%.2f")
    cur_unit = str(r.get("الوحدة","متر")) if str(r.get("الوحدة","")) in ["متر","كيلو"] else "متر"
    e_unit = st.selectbox("الوحدة", ["متر","كيلو"], index=["متر","كيلو"].index(cur_unit))
    e_inc = st.number_input("وارد", value=float(r["وارد"] or 0), step=0.01, format="%.2f")
    e_out = st.number_input("صرف", value=float(r["صرف"] or 0), step=0.01, format="%.2f")
    e_rolls = st.number_input("عدد أتواب", value=float(r["أتواب"] or 0), step=0.01, format="%.2f")
    e_img = st.text_input("رابط صورة اللون", value=old_img, placeholder="https://...")
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        update_row("fabric", ei, {"المورد":e_sup,"الكود":e_code,"الصنف":e_item,"النوع":e_type,"اللون":e_color,"أول المدة":float(e_open),"الوحدة":e_unit,"وارد":float(e_inc),"صرف":float(e_out),"أتواب":float(e_rolls),"آخر المدة":float(e_open+e_inc-e_out),"صورة اللون":e_img})
        st.session_state.edit_fab = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_fab = None; st.rerun()

@st.dialog("تعديل غزل")
def edit_yarn_dialog():
    yarn = load("yarn", yarn_cols); ei = st.session_state.edit_yarn
    row = yarn[yarn["id"]==ei]
    if row.empty: st.warning("السطر ده مش موجود"); return
    r = row.iloc[0]
    e_sup = st.text_input("المورد", value=str(r["المورد"])); e_code = st.text_input("الكود", value=str(r["الكود"])); e_item = st.text_input("الصنف", value=str(r["الصنف"])); e_color = st.text_input("اللون", value=str(r["اللون"]))
    e_open = st.number_input("أول المدة", value=float(r["أول المدة"] or 0), step=0.01, format="%.2f"); e_inc = st.number_input("وارد", value=float(r["وارد"] or 0), step=0.01, format="%.2f"); e_out = st.number_input("صرف", value=float(r["صرف"] or 0), step=0.01, format="%.2f")
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        update_row("yarn", ei, {"المورد":e_sup,"الكود":e_code,"الصنف":e_item,"اللون":e_color,"أول المدة":float(e_open),"وارد":float(e_inc),"صرف":float(e_out),"آخر المدة":float(e_open+e_inc-e_out)})
        st.session_state.edit_yarn = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_yarn = None; st.rerun()

@st.dialog("تعديل ورشة")
def edit_work_dialog():
    work = load("workshops", work_cols); ei = st.session_state.edit_work
    row = work[work["id"]==ei]
    if row.empty: st.warning("السطر ده مش موجود"); return
    r = row.iloc[0]
    e_w = st.text_input("اسم الورشة", value=str(r["اسم الورشة"])); e_item = st.text_input("الصنف", value=str(r["الصنف"])); e_color = st.text_input("اللون", value=str(r["اللون"]))
    e_sent = st.number_input("الكمية المرسلة", value=float(r["الكمية المرسلة"] or 0), step=0.01, format="%.2f"); e_rec = st.number_input("الكمية المستلمة", value=float(r["الكمية المستلمة"] or 0), step=0.01, format="%.2f"); e_notes = st.text_input("ملاحظات", value=str(r["ملاحظات"] or ""))
    c1,c2 = st.columns(2)
    if c1.button("حفظ", use_container_width=True):
        update_row("workshops", ei, {"اسم الورشة":e_w,"الصنف":e_item,"اللون":e_color,"الكمية المرسلة":float(e_sent),"الكمية المستلمة":float(e_rec),"الإجمالي":float(e_sent-e_rec),"ملاحظات":e_notes})
        st.session_state.edit_work = None; st.success("تم التعديل"); st.rerun()
    if c2.button("إلغاء", use_container_width=True): st.session_state.edit_work = None; st.rerun()

if "edit_fab" in st.session_state and st.session_state.edit_fab is not None: edit_fab_dialog()
if "edit_yarn" in st.session_state and st.session_state.edit_yarn is not None: edit_yarn_dialog()
if "edit_work" in st.session_state and st.session_state.edit_work is not None: edit_work_dialog()
if "edit_cut" in st.session_state and st.session_state.edit_cut is not None: edit_cut_dialog()

fab_total = fmt(fab0['آخر المدة'].sum() if not fab0.empty else 0)
rolls_total = fmt(fab0['أتواب'].sum() if not fab0.empty else 0)
yarn_total = fmt(yarn0['آخر المدة'].sum() if not yarn0.empty else 0)
work_total = fmt(work0['الإجمالي'].sum() if not work0.empty else 0)
cut_total = fmt(cut0['الكميه المطلوبه'].sum() if not cut0.empty else 0)

st.markdown(f"""
<div class="hero">
  <div class="hero-title">JUNIOR</div>
  <div class="hero-sub">👶 ولادنا لابسين من JUNIOR 👶</div>
  <div style="color:white !important; font-weight:800;">🧵 {fab_total} متر / كيلو قماش • 🧶 {rolls_total} توب • 🧶 {yarn_total} كيلو غزل • 🏭 {work_total} عند الورش • ✂️ {cut_total} قص</div>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="glass-row">
  <div class="glass-card"><div>🧵</div><div>إجمالي القماش</div><div class="g-value">{fab_total}</div></div>
  <div class="glass-card"><div>🧶</div><div>إجمالي الأتواب</div><div class="g-value">{rolls_total}</div></div>
  <div class="glass-card"><div>🧵</div><div>إجمالي الغزل</div><div class="g-value">{yarn_total}</div></div>
  <div class="glass-card"><div>🏭</div><div>لسه عند الورش</div><div class="g-value">{work_total}</div></div>
  <div class="glass-card"><div>✂️</div><div>إجمالي القص</div><div class="g-value">{cut_total}</div></div>
</div>
""", unsafe_allow_html=True)

if st.button("🔄 تحديث البيانات", use_container_width=True): st.rerun()

tab1, tab2, tab3, tab4, tab5 = st.tabs(["🧵 قماش", "🧶 غزل", "🏭 ورش", "✂️ القص", "📊 تقارير"])
with tab1:
    st.subheader("✨ إضافة قماش")
    fab = load("fabric", fab_cols)
    with st.container(border=True):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد", key="f_sup"); code = c2.text_input("الكود", key="f_code"); item = c3.text_input("الصنف", key="f_item"); f_type = c4.selectbox("النوع", ["شتوي","صيفي","دبل"], key="f_type")
        c5,c6,c7,c8 = st.columns(4)
        color = c5.text_input("اللون", key="f_color"); opening = c6.number_input("أول المدة", value=0.0, key="f_open", step=0.01, format="%.2f"); f_unit = c7.selectbox("الوحدة", ["متر","كيلو"], key="f_unit"); inc = c8.number_input("وارد", value=0.0, key="f_inc", step=0.01, format="%.2f")
        c9,c10 = st.columns(2)
        out = c9.number_input("صرف", value=0.0, key="f_out", step=0.01, format="%.2f"); rolls = c10.number_input("عدد أتواب", value=0.0, step=0.01, format="%.2f", key="f_rolls")
        f_img = st.text_input("📸 رابط صورة اللون", key="f_img", placeholder="الصق لينك الصورة هنا")
        if f_img.startswith("http"): st.image(f_img, width=120)
        if st.button("✨ إضافة قماش", use_container_width=True, key="f_add"):
            if sup and code and item:
                ending = opening + inc - out
                add_row("fabric", {"المورد":sup,"الكود":code,"الصنف":item,"النوع":f_type,"اللون":color,"أول المدة":float(opening),"الوحدة":f_unit,"وارد":float(inc),"صرف":float(out),"أتواب":float(rolls),"آخر المدة":float(ending),"صورة اللون":f_img})
                st.success("تمت الإضافة"); st.rerun()
            else: st.warning("اكمل المورد والكود والصنف")
    s1,s2,s3 = st.columns(3)
    cats = get_cats(fab); sups = get_sups(fab)
    sel_cat = s1.selectbox("اختار الصنف", ["الكل"] + cats, key="f_cat"); sel_sup = s2.selectbox("اختار المورد", ["الكل"] + sups, key="f_sup_f"); sel_type = s3.selectbox("اختار النوع", ["الكل","شتوي","صيفي","دبل"], key="f_type_f")
    fab_show = fab.copy()
    if sel_cat != "الكل": fab_show = fab_show[fab_show["الصنف"] == sel_cat]
    if sel_sup != "الكل": fab_show = fab_show[fab_show["المورد"] == sel_sup]
    if sel_type != "الكل": fab_show = fab_show[fab_show["النوع"] == sel_type]
    st.divider()
    FAB_W = [0.9,0.8,0.9,0.6,0.8,0.8,0.6,0.7,0.7,0.7,0.9,0.9,0.6,0.6]
    header_row(["المورد","الكود","الصنف","النوع","اللون","أول المدة","الوحدة","وارد","صرف","أتواب","آخر المدة","صورة اللون","تعديل","حذف"], FAB_W)
    for _, r in fab_show.iterrows():
        with st.container(border=True):
            cols = st.columns(FAB_W)
            vals = [str(r["المورد"]), str(r["الكود"]), str(r["الصنف"]), str(r.get("النوع","")), str(r["اللون"]), fmt(r['أول المدة']), str(r.get("الوحدة","متر")), fmt(r['وارد']), fmt(r['صرف']), fmt(r['أتواب']), fmt(r['آخر المدة'])]
            for i, v in enumerate(vals):
                cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            cols[11].markdown(f"<div class='cell-box'>{img_html(r.get('صورة اللون',''))}</div>", unsafe_allow_html=True)
            if cols[12].button("تعديل", key=f"ef_{r['id']}", use_container_width=True): st.session_state.edit_fab = int(r['id']); st.rerun()
            if cols[13].button("حذف", key=f"df_{r['id']}", use_container_width=True): delete_row("fabric", int(r['id'])); st.success("تم الحذف"); st.rerun()
with tab2:
    st.subheader("✨ إضافة غزل")
    yarn = load("yarn", yarn_cols)
    with st.container(border=True):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup"); code = c2.text_input("الكود ", key="y_code"); item = c3.text_input("الصنف", key="y_item"); color = c4.text_input("اللون ", key="y_color")
        c5,c6,c7 = st.columns(3)
        opening = c5.number_input("أول المدة ", value=0.0, key="y_open", step=0.01, format="%.2f"); inc = c6.number_input("وارد ", value=0.0, key="y_inc", step=0.01, format="%.2f"); out = c7.number_input("صرف ", value=0.0, key="y_out", step=0.01, format="%.2f")
        if st.button("✨ إضافة غزل", use_container_width=True, key="y_add"):
            if sup and code and item:
                add_row("yarn", {"المورد":sup,"الكود":code,"الصنف":item,"اللون":color,"أول المدة":float(opening),"وارد":float(inc),"صرف":float(out),"آخر المدة":float(opening+inc-out)})
                st.success("تمت الإضافة"); st.rerun()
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
    for _, r in yarn_show.iterrows():
        with st.container(border=True):
            cols = st.columns(YARN_W)
            vals = [str(r["المورد"]), str(r["الكود"]), str(r["الصنف"]), str(r["اللون"]), fmt(r['أول المدة']), fmt(r['وارد']), fmt(r['صرف']), fmt(r['آخر المدة'])]
            for i, v in enumerate(vals): cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            if cols[8].button("تعديل", key=f"ey_{r['id']}", use_container_width=True): st.session_state.edit_yarn = int(r['id']); st.rerun()
            if cols[9].button("حذف", key=f"dy_{r['id']}", use_container_width=True): delete_row("yarn", int(r['id'])); st.success("تم الحذف"); st.rerun()
with tab3:
    st.subheader("✨ إضافة ورشة")
    work = load("workshops", work_cols)
    with st.container(border=True):
        c1,c2,c3 = st.columns(3)
        w_name = c1.text_input("اسم الورشة", key="w_name"); w_item = c2.text_input("الصنف", key="w_item"); w_color = c3.text_input("اللون", key="w_color")
        c4,c5,c6 = st.columns(3)
        w_sent = c4.number_input("الكمية المرسلة", value=0.0, key="w_sent", step=0.01, format="%.2f"); w_rec = c5.number_input("الكمية المستلمة", value=0.0, key="w_rec", step=0.01, format="%.2f"); w_notes = c6.text_input("ملاحظات", key="w_notes")
        st.info(f"الإجمالي = {fmt(w_sent - w_rec)}")
        if st.button("✨ إضافة للورشة", use_container_width=True, key="w_add"):
            if w_name and w_item:
                add_row("workshops", {"اسم الورشة":w_name,"الصنف":w_item,"اللون":w_color,"الكمية المرسلة":float(w_sent),"الكمية المستلمة":float(w_rec),"الإجمالي":float(w_sent-w_rec),"ملاحظات":w_notes})
                st.success("تمت الإضافة"); st.rerun()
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
    for _, r in work_show.iterrows():
        with st.container(border=True):
            cols = st.columns(WORK_W)
            vals = [str(r["اسم الورشة"]), str(r["الصنف"]), str(r["اللون"]), fmt(r['الكمية المرسلة']), fmt(r['الكمية المستلمة']), fmt(r['الإجمالي']), str(r["ملاحظات"] or "")]
            for i, v in enumerate(vals): cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            if cols[7].button("تعديل", key=f"ew_{r['id']}", use_container_width=True): st.session_state.edit_work = int(r['id']); st.rerun()
            if cols[8].button("حذف", key=f"dw_{r['id']}", use_container_width=True): delete_row("workshops", int(r['id'])); st.success("تم الحذف"); st.rerun()
with tab4:
    st.subheader("✂️ إضافة قص جديد")
    cut = load("cutting", cut_cols)
    fab_names = sorted([str(x) for x in fab0["الصنف"].dropna().unique().tolist()]) if not fab0.empty else []
    with st.container(border=True):
        c1,c2,c3 = st.columns(3)
        cut_date = c1.text_input("التاريخ", key="cut_date", placeholder="2026-12-22")
        cut_order = c2.text_input("رقم الامر", key="cut_order")
        cut_model = c3.text_input("رقم الموديل", key="cut_model")
        c4,c5,c6 = st.columns(3)
        cut_len = c4.number_input("طول الفرشه", value=0.0, key="cut_len", step=0.01, format="%.2f")
        cut_layers = c5.number_input("عدد الراقات", value=0.0, key="cut_layers", step=0.01, format="%.2f")
        cut_fab = c6.selectbox("اسم القماش", [""] + fab_names, key="cut_fab_sel") if fab_names else c6.text_input("اسم القماش", key="cut_fab")
        # لو اختار من القايمة خدها، لو كتب يدوي
        if fab_names:
            cut_fab_text = st.text_input("أو اكتب اسم قماش جديد", key="cut_fab_new")
            final_fab = cut_fab_text.strip() if cut_fab_text.strip() else cut_fab
        else:
            final_fab = cut_fab
        c7,c8 = st.columns(2)
        cut_req = c7.number_input("الكميه المطلوبه", value=0.0, key="cut_req", step=0.01, format="%.2f")
        cut_ret = c8.number_input("الكميه المرتجعه", value=0.0, key="cut_ret", step=0.01, format="%.2f")
        c9,c10,c11 = st.columns(3)
        cut_start = c9.text_input("بدايه الفرشه", key="cut_start")
        cut_end = c10.text_input("نهايه الفرشه", key="cut_end")
        cut_notes = c11.text_input("ملاحظات", key="cut_notes")
        if st.button("✂️ إضافة قص", use_container_width=True, key="cut_add"):
            if cut_order and cut_model:
                add_row("cutting", {"التاريخ":cut_date,"رقم الامر":cut_order,"رقم الموديل":cut_model,"طول الفرشه":float(cut_len),"عدد الراقات":float(cut_layers),"اسم القماش":final_fab,"الكميه المطلوبه":float(cut_req),"الكميه المرتجعه":float(cut_ret),"بدايه الفرشه":cut_start,"نهايه الفرشه":cut_end,"ملاحظات":cut_notes})
                st.success("تمت الإضافة"); st.rerun()
            else: st.warning("اكمل رقم الامر ورقم الموديل")
    # فلاتر
    f1,f2 = st.columns(2)
    all_orders = sorted([str(x) for x in cut["رقم الامر"].dropna().unique().tolist()]) if not cut.empty else []
    all_models = sorted([str(x) for x in cut["رقم الموديل"].dropna().unique().tolist()]) if not cut.empty else []
    sel_order = f1.selectbox("فلتر برقم الامر", ["الكل"] + all_orders, key="cut_f_order")
    sel_model = f2.selectbox("فلتر برقم الموديل", ["الكل"] + all_models, key="cut_f_model")
    cut_show = cut.copy()
    if sel_order != "الكل": cut_show = cut_show[cut_show["رقم الامر"] == sel_order]
    if sel_model != "الكل": cut_show = cut_show[cut_show["رقم الموديل"] == sel_model]
    k1,k2,k3 = st.columns(3)
    k1.metric("إجمالي المطلوب", fmt(cut_show['الكميه المطلوبه'].sum() if not cut_show.empty else 0))
    k2.metric("إجمالي المرتجع", fmt(cut_show['الكميه المرتجعه'].sum() if not cut_show.empty else 0))
    k3.metric("الصافي", fmt((cut_show['الكميه المطلوبه'].sum() - cut_show['الكميه المرتجعه'].sum()) if not cut_show.empty else 0))
    st.divider()
    CUT_W = [0.9,0.8,0.9,0.8,0.8,1.0,0.9,0.9,0.8,0.8,0.9,0.6,0.6]
    header_row(["التاريخ","رقم الامر","رقم الموديل","طول الفرشه","عدد الراقات","اسم القماش","الكميه المطلوبه","الكميه المرتجعه","بدايه الفرشه","نهايه الفرشه","ملاحظات","تعديل","حذف"], CUT_W)
    for _, r in cut_show.iterrows():
        with st.container(border=True):
            cols = st.columns(CUT_W)
            vals = [str(r["التاريخ"]), str(r["رقم الامر"]), str(r["رقم الموديل"]), fmt(r['طول الفرشه']), fmt(r['عدد الراقات']), str(r["اسم القماش"]), fmt(r['الكميه المطلوبه']), fmt(r['الكميه المرتجعه']), str(r["بدايه الفرشه"]), str(r["نهايه الفرشه"]), str(r["ملاحظات"] or "")]
            for i, v in enumerate(vals): cols[i].markdown(f"<div class='cell-box'>{v}</div>", unsafe_allow_html=True)
            if cols[11].button("تعديل", key=f"ecut_{r['id']}", use_container_width=True): st.session_state.edit_cut = int(r['id']); st.rerun()
            if cols[12].button("حذف", key=f"dcut_{r['id']}", use_container_width=True): delete_row("cutting", int(r['id'])); st.success("تم الحذف"); st.rerun()
with tab5:
    st.subheader("📊 تقارير المصنع")
    fab = load("fabric", fab_cols); yarn = load("yarn", yarn_cols); work = load("workshops", work_cols); cut = load("cutting", cut_cols)
    r1,r2,r3 = st.columns(3)
    all_cats = sorted(list(set(get_cats(fab)+get_cats(yarn)+get_cats(work)))); all_sups = sorted(list(set(get_sups(fab)+get_sups(yarn)+get_works(work))))
    rcat = r1.selectbox("اختار الصنف", ["الكل"]+all_cats, key="rep_cat"); rsup = r2.selectbox("اختار المورد / الورشة", ["الكل"]+all_sups, key="rep_sup"); rtype = r3.selectbox("اختار النوع", ["الكل","شتوي","صيفي","دبل"], key="rep_type")
    f = fab.copy(); y = yarn.copy(); w = work.copy()
    if rcat != "الكل":
        f = f[f["الصنف"]==rcat] if not f.empty else f; y = y[y["الصنف"]==rcat] if not y.empty else y; w = w[w["الصنف"]==rcat] if not w.empty else w
    if rsup != "الكل":
        f = f[f["المورد"]==rsup] if not f.empty else f; y = y[y["المورد"]==rsup] if not y.empty else y; w = w[w["اسم الورشة"]==rsup] if not w.empty else w
    if rtype != "الكل": f = f[f["النوع"]==rtype] if not f.empty and "النوع" in f.columns else f
    k1,k2,k3,k4,k5 = st.columns(5)
    k1.metric("قماش", f"{fmt(f['آخر المدة'].sum() if not f.empty else 0)} متر / كيلو"); k2.metric("أتواب", fmt(f['أتواب'].sum() if not f.empty else 0)); k3.metric("غزل", f"{fmt(y['آخر المدة'].sum() if not y.empty else 0)} كيلو"); k4.metric("عند الورش", fmt(w['الإجمالي'].sum() if not w.empty else 0)); k5.metric("قص مطلوب", fmt(cut['الكميه المطلوبه'].sum() if not cut.empty else 0))
    st.write("تقرير القماش"); st.dataframe(f, use_container_width=True)
    st.write("تقرير الغزل"); st.dataframe(y, use_container_width=True)
    st.write("تقرير الورش"); st.dataframe(w, use_container_width=True)
    st.write("تقرير القص"); st.dataframe(cut, use_container_width=True)

st.markdown("""
<div style="text-align:center; margin-top:26px; padding:22px; background: linear-gradient(90deg, #0F766E, #14B8A6, #F4A261); border-radius:22px;">
  <div style="color:white !important; font-size:26px; font-weight:900;">👶 JUNIOR — ولادنا لابسين من JUNIOR ✨</div>
</div>
""", unsafe_allow_html=True)
