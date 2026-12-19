import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="JUNIOR", layout="wide", page_icon="👶")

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
        c.markdown(f"<div style='background:#0F766E; color:white !important; font-weight:900; font-size:15px; padding:8px 2px; border-radius:10px; text-align:center; white-space:nowrap;'>{t}</div>", unsafe_allow_html=True)
    return cols
def cell(text):
    return f"<div style='white-space:nowrap; overflow:visible; font-size:16px; font-weight:800; text-align:center;'>{text}</div>"

st.markdown("""
<style>
    .stApp { background: #FFF8F0 !important; }
    [data-testid="InputInstructions"] { display: none !important; }
    div[data-testid="stVerticalBlockBorderWrapper"] * { white-space: nowrap !important; }
    .junior-card { background: linear-gradient(180deg, #0F766E 0%, #14B8A6 45%, #FFF1E6 100%); border-radius: 24px; padding: 18px 14px 14px 14px; box-shadow: 0 12px 30px rgba(15,118,110,0.25); text-align: center; overflow: hidden; }
    .junior-card h1 { color: white !important; font-size: 38px !important; letter-spacing: 4px !important; margin: 0 !important; }
    .junior-card .sub { color: white !important; font-size: 16px !important; font-weight: 800 !important; background: rgba(255,255,255,0.22); border-radius: 999px; padding: 6px 10px; display: inline-block; margin: 10px 0 14px 0; }
    .junior-card img { width: 100% !important; height: 240px !important; object-fit: cover !important; border-radius: 18px !important; border: 4px solid white !important; }
    .junior-card .slogan { color: #0F766E !important; font-size: 16px !important; font-weight: 900 !important; background: white; border-radius: 12px; padding: 8px; margin: 14px 0 10px 0; }
    .stat { background: white; border-radius: 14px; padding: 10px 6px; margin-top: 8px; display: flex; justify-content: space-between; align-items: center; }
    .stat span { color: #0F766E !important; font-size: 15px !important; font-weight: 900 !important; }
    .stat b { color: #111111 !important; font-size: 18px !important; font-weight: 900 !important; white-space: nowrap !important; }
    h1, h2, h3 { color: #0F766E !important; font-weight: 900 !important; text-align: center !important; }
    p, label, span, div { color: #111111 !important; font-size: 17px !important; font-weight: 700 !important; text-align: center !important; }
    div.stButton > button { background: #E5989B !important; color: white !important; font-weight: 900 !important; border-radius: 14px !important; border: none !important; font-size: 17px !important; }
    div[data-testid="stVerticalBlockBorderWrapper"] { background: white !important; border-radius: 16px !important; border: 2px solid #FFD6C2 !important; }
    input, textarea { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; text-align: center !important; border: 2px solid #0F766E !important; border-radius: 10px !important; }
    [data-testid="stSelectbox"] { background: white !important; }
    [data-testid="stSelectbox"] * { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; }
    [data-baseweb="select"] { background: white !important; border: 2px solid #0F766E !important; border-radius: 10px !important; }
    [data-baseweb="select"] * { color: black !important; background: white !important; font-size: 18px !important; font-weight: 800 !important; }
    [data-baseweb="popover"], [data-baseweb="menu"] { background: white !important; }
    [data-baseweb="popover"] * { color: black !important; background: white !important; }
    [data-baseweb="menu"] * { color: black !important; background: white !important; }
    div[data-testid="stDialog"] { background: white !important; }
    div[data-testid="stDialog"] * { color: black !important; }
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

left, main = st.columns([1, 3])
with left:
    fab_total = fmt(fab0['آخر المدة'].sum() if not fab0.empty else 0)
    rolls_total = fmt(fab0['أتواب'].sum() if not fab0.empty else 0)
    yarn_total = fmt(yarn0['آخر المدة'].sum() if not yarn0.empty else 0)
    work_total = fmt(work0['الإجمالي'].sum() if not work0.empty else 0)
    st.markdown(f"""
    <div class="junior-card">
        <h1>JUNIOR</h1>
        <div class="sub">✦ مصنع ملابس أطفالي ✦</div>
        <img src="https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?q=80&w=600&auto=format&fit=crop" />
        <div class="slogan">👶 ولادنا لابسين من JUNIOR</div>
        <div class="stat"><span>🧵 قماش</span><b>{fab_total} متر</b></div>
        <div class="stat"><span>🧶 أتواب</span><b>{rolls_total}</b></div>
        <div class="stat"><span>🧶 غزل</span><b>{yarn_total} كيلو</b></div>
        <div class="stat"><span>🏭 عند الورش</span><b>{work_total}</b></div>
    </div>
    """, unsafe_allow_html=True)

with main:
    tab1, tab2, tab3, tab4 = st.tabs(["قماش", "غزل", "ورش", "تقارير"])
    with tab1:
        st.subheader("إضافة قماش")
        fab = load(FAB_FILE, fab_cols)
        with st.container(border=True):
            c1,c2,c3,c4 = st.columns(4)
            sup = c1.text_input("المورد", key="f_sup", placeholder=""); code = c2.text_input("الكود", key="f_code", placeholder=""); item = c3.text_input("الصنف", key="f_item", placeholder=""); color = c4.text_input("اللون", key="f_color", placeholder="")
            c5,c6,c7,c8 = st.columns(4)
            opening = c5.number_input("أول المدة", value=0.0, key="f_open", step=0.01, format="%.2f"); inc = c6.number_input("وارد", value=0.0, key="f_inc", step=0.01, format="%.2f"); out = c7.number_input("صرف", value=0.0, key="f_out", step=0.01, format="%.2f"); rolls = c8.number_input("أتواب", value=0.0, step=0.01, format="%.2f", key="f_rolls")
            if st.button("إضافة", use_container_width=True, key="f_add"):
                if sup and code and item:
                    ending = opening + inc - out
                    new = pd.DataFrame([[sup,code,item,color,opening,inc,out,float(rolls),float(ending)]], columns=fab_cols)
                    fab = pd.concat([fab, new], ignore_index=True); save(fab, FAB_FILE); st.success("تمت الإضافة"); st.rerun()
                else: st.warning("اكمل المورد والكود والصنف")
        cats = get_cats(fab); show = st.selectbox("اختار الصنف — ابحث هنا", ["الكل"] + cats, key="f1")
        fab_show = fab if show == "الكل" else fab[fab["الصنف"] == show]
        st.divider()
        header_row(["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","أتواب","آخر المدة","تعديل","حذف"], [1.3,1.6,1,1,0.9,0.9,0.9,0.9,1,0.9,0.9])
        for idx, r in fab_show.iterrows():
            with st.container(border=True):
                cols = st.columns([1.3,1.6,1,1,0.9,0.9,0.9,0.9,1,0.9,0.9])
                cols[0].markdown(cell(str(r["المورد"])), unsafe_allow_html=True)
                cols[1].markdown(cell(str(r["الكود"])), unsafe_allow_html=True)
                cols[2].markdown(cell(str(r["الصنف"])), unsafe_allow_html=True)
                cols[3].markdown(cell(str(r["اللون"])), unsafe_allow_html=True)
                cols[4].markdown(cell(fmt(r['أول المدة'])), unsafe_allow_html=True)
                cols[5].markdown(cell(fmt(r['وارد'])), unsafe_allow_html=True)
                cols[6].markdown(cell(fmt(r['صرف'])), unsafe_allow_html=True)
                cols[7].markdown(cell(fmt(r['أتواب'])), unsafe_allow_html=True)
                cols[8].markdown(cell(fmt(r['آخر المدة'])), unsafe_allow_html=True)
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
            if st.button("إضافة", use_container_width=True, key="y_add"):
                if sup and code and item:
                    ending = opening + inc - out
                    new = pd.DataFrame([[sup,code,item,color,opening,inc,out,ending]], columns=yarn_cols)
                    yarn = pd.concat([yarn, new], ignore_index=True); save(yarn, YARN_FILE); st.success("تمت الإضافة"); st.rerun()
                else: st.warning("اكمل المورد والكود والصنف")
        cats_y = get_cats(yarn); show_y = st.selectbox("اختار الصنف — ابحث هنا", ["الكل"] + cats_y, key="f2")
        yarn_show = yarn if show_y == "الكل" else yarn[yarn["الصنف"] == show_y]
        st.divider()
        header_row(["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة","تعديل","حذف"], [1.3,1.6,1,1,0.9,0.9,0.9,1,0.9,0.9])
        for idx, r in yarn_show.iterrows():
            with st.container(border=True):
                cols = st.columns([1.3,1.6,1,1,0.9,0.9,0.9,1,0.9,0.9])
                cols[0].markdown(cell(str(r["المورد"])), unsafe_allow_html=True)
                cols[1].markdown(cell(str(r["الكود"])), unsafe_allow_html=True)
                cols[2].markdown(cell(str(r["الصنف"])), unsafe_allow_html=True)
                cols[3].markdown(cell(str(r["اللون"])), unsafe_allow_html=True)
                cols[4].markdown(cell(fmt(r['أول المدة'])), unsafe_allow_html=True)
                cols[5].markdown(cell(fmt(r['وارد'])), unsafe_allow_html=True)
                cols[6].markdown(cell(fmt(r['صرف'])), unsafe_allow_html=True)
                cols[7].markdown(cell(fmt(r['آخر المدة'])), unsafe_allow_html=True)
                if cols[8].button("تعديل", key=f"ey_{idx}", use_container_width=True): st.session_state.edit_yarn = int(idx); st.rerun()
                if cols[9].button("حذف", key=f"dy_{idx}", use_container_width=True): yarn = yarn.drop(idx).reset_index(drop=True); save(yarn, YARN_FILE); st.success("تم الحذف"); st.rerun()
    with tab3:
        st.subheader("إضافة ورشة")
        work = load(WORK_FILE, work_cols)
        works_list = get_works(work)
        if works_list: w_tabs = st.tabs(["كل الورش"] + works_list)
        else:
            w_tabs = [st.container()]; w_tabs[0].write("لسه مفيش ورش — ضيف أول ورشة تحت")
        with w_tabs[0]:
            with st.container(border=True):
                c1,c2,c3 = st.columns(3)
                w_name = c1.text_input("اسم الورشة", key="w_name", placeholder=""); w_item = c2.text_input("الصنف", key="w_item", placeholder=""); w_color = c3.text_input("اللون", key="w_color", placeholder="")
                c4,c5,c6 = st.columns(3)
                w_sent = c4.number_input("الكمية المرسلة", value=0.0, key="w_sent", step=0.01, format="%.2f"); w_rec = c5.number_input("الكمية المستلمة", value=0.0, key="w_rec", step=0.01, format="%.2f"); w_notes = c6.text_input("ملاحظات", key="w_notes", placeholder="")
                st.info(f"الإجمالي اللي لسه عند الورشة = {fmt(w_sent - w_rec)}")
                if st.button("إضافة للورشة", use_container_width=True, key="w_add"):
                    if w_name and w_item:
                        total = w_sent - w_rec
                        new = pd.DataFrame([[w_name,w_item,w_color,w_sent,w_rec,total,w_notes]], columns=work_cols)
                        work = pd.concat([work, new], ignore_index=True); save(work, WORK_FILE); st.success("تمت الإضافة للورشة"); st.rerun()
                    else: st.warning("اكمل اسم الورشة والصنف")
            fw = st.selectbox("اختار الورشة — ابحث هنا", ["الكل"] + works_list, key="w_filter")
            work_show = work if fw == "الكل" else work[work["اسم الورشة"] == fw]
            k1,k2,k3 = st.columns(3)
            k1.metric("إجمالي مرسل", fmt(work_show['الكمية المرسلة'].sum() if not work_show.empty else 0))
            k2.metric("إجمالي مستلم", fmt(work_show['الكمية المستلمة'].sum() if not work_show.empty else 0))
            k3.metric("لسه عند الورش", fmt(work_show['الإجمالي'].sum() if not work_show.empty else 0))
            st.divider()
            header_row(["اسم الورشة","الصنف","اللون","مرسلة","مستلمة","الإجمالي","ملاحظات","تعديل","حذف"], [1.3,1,1,0.9,0.9,0.9,1.4,0.9,0.9])
            for idx, r in work_show.iterrows():
                with st.container(border=True):
                    cols = st.columns([1.3,1,1,0.9,0.9,0.9,1.4,0.9,0.9])
                    cols[0].markdown(cell(str(r["اسم الورشة"])), unsafe_allow_html=True)
                    cols[1].markdown(cell(str(r["الصنف"])), unsafe_allow_html=True)
                    cols[2].markdown(cell(str(r["اللون"])), unsafe_allow_html=True)
                    cols[3].markdown(cell(fmt(r['الكمية المرسلة'])), unsafe_allow_html=True)
                    cols[4].markdown(cell(fmt(r['الكمية المستلمة'])), unsafe_allow_html=True)
                    cols[5].markdown(cell(fmt(r['الإجمالي'])), unsafe_allow_html=True)
                    cols[6].markdown(cell(str(r["ملاحظات"] or "")), unsafe_allow_html=True)
                    if cols[7].button("تعديل", key=f"ew_{idx}", use_container_width=True): st.session_state.edit_work = int(idx); st.rerun()
                    if cols[8].button("حذف", key=f"dw_{idx}", use_container_width=True): work = work.drop(idx).reset_index(drop=True); save(work, WORK_FILE); st.success("تم الحذف"); st.rerun()
        for wi, wname in enumerate(works_list):
            with w_tabs[wi+1]:
                st.write(f"ورشة: {wname}"); w_df = work[work["اسم الورشة"] == wname]
                k1,k2,k3 = st.columns(3)
                k1.metric("مرسل", fmt(w_df['الكمية المرسلة'].sum())); k2.metric("مستلم", fmt(w_df['الكمية المستلمة'].sum())); k3.metric("لسه عنده", fmt(w_df['الإجمالي'].sum()))
                st.dataframe(w_df, use_container_width=True)
    with tab4:
        st.subheader("تقارير المصنع")
        fab = load(FAB_FILE, fab_cols); yarn = load(YARN_FILE, yarn_cols); work = load(WORK_FILE, work_cols)
        r1,r2,r3 = st.columns(3)
        rtype = r1.selectbox("نوع التقرير", ["الكل","قماش فقط","غزل فقط","ورش فقط"], key="rep_type")
        if rtype == "قماش فقط": ac = get_cats(fab); asup = get_sups(fab)
        elif rtype == "غزل فقط": ac = get_cats(yarn); asup = get_sups(yarn)
        elif rtype == "ورش فقط": ac = get_cats(work); asup = get_works(work)
        else: ac = sorted(list(set(get_cats(fab)+get_cats(yarn)+get_cats(work)))); asup = sorted(list(set(get_sups(fab)+get_sups(yarn)+get_works(work))))
        rcat = r2.selectbox("الصنف — ابحث هنا", ["الكل"]+ac, key="rep_cat")
        rsup = r3.selectbox("المورد / الورشة — ابحث هنا", ["الكل"]+asup, key="rep_sup")
        f = fab.copy() if rtype in ["الكل","قماش فقط"] else pd.DataFrame(columns=fab_cols)
        y = yarn.copy() if rtype in ["الكل","غزل فقط"] else pd.DataFrame(columns=yarn_cols)
        w = work.copy() if rtype in ["الكل","ورش فقط"] else pd.DataFrame(columns=work_cols)
        if rcat != "الكل":
            f = f[f["الصنف"]==rcat] if not f.empty else f; y = y[y["الصنف"]==rcat] if not y.empty else y; w = w[w["الصنف"]==rcat] if not w.empty else w
        if rsup != "الكل":
            f = f[f["المورد"]==rsup] if not f.empty else f; y = y[y["المورد"]==rsup] if not y.empty else y; w = w[w["اسم الورشة"]==rsup] if not w.empty else w
        k1,k2,k3,k4 = st.columns(4)
        k1.metric("قماش", f"{fmt(f['آخر المدة'].sum() if not f.empty else 0)} متر")
        k2.metric("أتواب", fmt(f['أتواب'].sum() if not f.empty else 0))
        k3.metric("غزل", f"{fmt(y['آخر المدة'].sum() if not y.empty else 0)} كيلو")
        k4.metric("عند الورش", fmt(w['الإجمالي'].sum() if not w.empty else 0))
        if rtype in ["الكل","قماش فقط"]:
            st.write(f"تقرير القماش — {rcat}"); st.dataframe(f, use_container_width=True)
        if rtype in ["الكل","غزل فقط"]:
            st.write(f"تقرير الغزل — {rcat}"); st.dataframe(y, use_container_width=True)
        if rtype in ["الكل","ورش فقط"]:
            st.write(f"تقرير الورش — {rcat}"); st.dataframe(w, use_container_width=True)
