import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="JUNIOR - مصنع ملابس أطفالي", layout="wide", page_icon="💎")

st.markdown("""
<style>
    /* خلفية 3D خفيفة */
    .stApp { background: linear-gradient(180deg, #EEF2FF 0%, #FDF2F8 100%) !important; }
    /* البانر 3D */
    .hero3d {
        background: linear-gradient(135deg, #1E1B4B, #7C3AED 45%, #DB2777);
        padding: 36px 20px; border-radius: 26px; text-align: center;
        border: 3px solid #FBBF24;
        box-shadow: 0 20px 40px rgba(0,0,0,0.35), 0 8px 0 #B45309, inset 0 2px 0 rgba(255,255,255,0.4);
        transform: perspective(1000px) rotateX(2deg);
        margin-bottom: 22px;
    }
    .hero3d h1 {
        color: #FDE68A !important; font-size: 60px !important; margin: 0 !important;
        text-shadow: 0 4px 0 #7C2D12, 0 8px 16px rgba(0,0,0,0.5);
    }
    .hero3d p { color: white !important; font-size: 21px !important; font-weight: 800 !important; text-shadow: 0 2px 6px rgba(0,0,0,0.5); }
    /* كارت 3D */
    .card3d {
        background: white; border-radius: 20px; padding: 20px; text-align: center;
        box-shadow: 0 14px 24px rgba(0,0,0,0.15), 0 5px 0 #D1D5DB, inset 0 1px 0 white;
        border: 1px solid #E5E7EB; transform: perspective(800px) rotateX(1deg);
    }
    .card3d .num { font-size: 32px; font-weight: 900; color: #4C1D95 !important; text-shadow: 0 2px 0 #E9D5FF; }
    .card3d .lbl { font-size: 16px; font-weight: 800; color: #4B5563 !important; }
    /* الفورم 3D */
    div[data-testid="stForm"] {
        background: white !important; border-radius: 22px !important; padding: 26px !important;
        box-shadow: 0 16px 30px rgba(0,0,0,0.14), 0 6px 0 #C7D2FE !important;
        border: 1px solid #E5E7EB !important;
    }
    label { font-size: 18px !important; font-weight: 800 !important; }
    /* زرار 3D مجسم */
    div.stButton > button {
        border-radius: 14px !important; font-weight: 900 !important; font-size: 17px !important;
        height: 54px !important; border: none !important;
        background: linear-gradient(180deg, #A78BFA, #7C3AED) !important; color: white !important;
        box-shadow: 0 6px 0 #4C1D95, 0 12px 20px rgba(124,58,237,0.35) !important;
        transform: translateY(0); transition: all 0.1s;
    }
    div.stButton > button:active {
        transform: translateY(5px) !important;
        box-shadow: 0 1px 0 #4C1D95 !important;
    }
    .row3d {
        background: white; border-radius: 14px; padding: 10px;
        box-shadow: 0 6px 14px rgba(0,0,0,0.08), 0 3px 0 #E5E7EB;
        margin-bottom: 8px;
    }
</style>
""", unsafe_allow_html=True)

FAB_FILE = "fabric.csv"
YARN_FILE = "yarn.csv"
fab_cols = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","أتواب","آخر المدة"]
yarn_cols = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة"]

def load(path, cols):
    if os.path.exists(path):
        try:
            df = pd.read_csv(path)
            for c in cols:
                if c not in df.columns:
                    df[c] = ""
            for c in ["أول المدة","وارد","صرف","أتواب","آخر المدة"]:
                if c in df.columns:
                    df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0).astype(float)
            return df
        except:
            return pd.DataFrame(columns=cols)
    return pd.DataFrame(columns=cols)

def save(df, path):
    df.to_csv(path, index=False)

def get_cats(df):
    if df.empty or "الصنف" not in df.columns:
        return []
    cats = [str(x).strip() for x in df["الصنف"].dropna().unique().tolist()]
    return sorted([c for c in cats if c != ""])

fab0 = load(FAB_FILE, fab_cols)
yarn0 = load(YARN_FILE, yarn_cols)
s_fab = f"{fab0['آخر المدة'].sum() if not fab0.empty else 0:,.0f}"
s_rolls = f"{fab0['أتواب'].sum() if not fab0.empty else 0:,.0f}"
s_yarn = f"{yarn0['آخر المدة'].sum() if not yarn0.empty else 0:,.0f}"

st.markdown(f"<div class='hero3d'><h1>💎 JUNIOR 💎</h1><p>مصنع ملابس أطفالي • فخامة 3D • جودة تستاهل ولادنا</p></div>", unsafe_allow_html=True)
st.markdown(f"<div style='display:flex;gap:14px;margin-bottom:20px;'><div class='card3d' style='flex:1'><div class='num'>🧵 {s_fab} متر</div><div class='lbl'>إجمالي القماش</div></div><div class='card3d' style='flex:1'><div class='num'>📦 {s_rolls} توب</div><div class='lbl'>إجمالي الأتواب</div></div><div class='card3d' style='flex:1'><div class='num'>🧶 {s_yarn} كيلو</div><div class='lbl'>إجمالي الغزل</div></div></div>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["🧵 أرصدة قماش", "🧶 أرصدة غزل", "📊 تقارير المصنع"])

with tab1:
    st.subheader("🧵 أرصدة قماش")
    fab = load(FAB_FILE, fab_cols)
    with st.form("fab_form"):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد")
        code = c2.text_input("الكود")
        item = c3.text_input("الصنف - اكتبه بايدك")
        color = c4.text_input("اللون")
        c5,c6,c7,c8 = st.columns(4)
        opening = c5.number_input("أول المدة", value=0.0)
        inc = c6.number_input("وارد", value=0.0)
        out = c7.number_input("صرف", value=0.0)
        rolls = c8.number_input("أتواب", value=0, step=1)
        ok = st.form_submit_button("✨ إضافة قماش وحساب الرصيد")
        if ok:
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,float(rolls),float(ending)]], columns=fab_cols)
                fab = pd.concat([fab, new], ignore_index=True)
                save(fab, FAB_FILE)
                st.success(f"تمت الإضافة - الصنف: {item}")
                st.rerun()
            else:
                st.warning("اكمل المورد والكود والصنف")
    st.subheader("🔍 اختار الصنف اللي عايز تشوفه بس")
    cats = get_cats(fab)
    show_cat = st.selectbox("اختار من الأصناف اللي سجلتها", ["الكل - كل الأصناف"] + cats, key="filter_fab")
    if show_cat == "الكل - كل الأصناف":
        fab_show = fab
    else:
        fab_show = fab[fab["الصنف"] == show_cat]
        st.success(f"بيعرض صنف: {show_cat} - عدد الصفوف: {len(fab_show)}")
    st.subheader("الجدول - كل صف جنبه تعديل وحذف")
    h = st.columns([1.2,1,1,1,1,1,1,1,1.1,0.7,0.7])
    headers = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","أتواب","آخر المدة","تعديل","حذف"]
    for col, hh in zip(h, headers):
        col.markdown(f"**{hh}**")
    st.divider()
    for idx, r in fab_show.iterrows():
        cols = st.columns([1.2,1,1,1,1,1,1,1,1.1,0.7,0.7])
        cols[0].write(str(r["المورد"]))
        cols[1].write(str(r["الكود"]))
        cols[2].write(str(r["الصنف"]))
        cols[3].write(str(r["اللون"]))
        cols[4].write(f"{float(r['أول المدة']):,.0f}")
        cols[5].write(f"{float(r['وارد']):,.0f}")
        cols[6].write(f"{float(r['صرف']):,.0f}")
        cols[7].write(f"{float(r['أتواب']):,.0f}")
        cols[8].write(f"**{float(r['آخر المدة']):,.0f}**")
        if cols[9].button("✏️", key=f"edit_fab_{idx}"):
            st.session_state.edit_fab = int(idx)
            st.rerun()
        if cols[10].button("🗑️", key=f"del_fab_{idx}"):
            fab = fab.drop(idx).reset_index(drop=True)
            save(fab, FAB_FILE)
            st.success("تم الحذف")
            st.rerun()
    if "edit_fab" in st.session_state and st.session_state.edit_fab is not None and st.session_state.edit_fab in fab.index:
        ei = st.session_state.edit_fab
        r = fab.loc[ei]
        st.info(f"بتعدل دلوقتي: {r['الكود']} - {r['الصنف']} - {r['اللون']}")
        with st.form("edit_fab_form"):
            ec1,ec2,ec3,ec4 = st.columns(4)
            e_sup = ec1.text_input("المورد", value=str(r["المورد"]))
            e_code = ec2.text_input("الكود", value=str(r["الكود"]))
            e_item = ec3.text_input("الصنف - اكتبه بايدك", value=str(r["الصنف"]))
            e_color = ec4.text_input("اللون", value=str(r["اللون"]))
            ec5,ec6,ec7,ec8 = st.columns(4)
            e_open = ec5.number_input("أول المدة", value=float(r["أول المدة"] or 0))
            e_inc = ec6.number_input("وارد", value=float(r["وارد"] or 0))
            e_out = ec7.number_input("صرف", value=float(r["صرف"] or 0))
            e_rolls = ec8.number_input("أتواب", value=float(r["أتواب"] or 0), step=1.0)
            s1,s2 = st.columns(2)
            save_e = s1.form_submit_button("حفظ التعديل")
            cancel_e = s2.form_submit_button("الغاء")
            if save_e:
                fab.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_rolls), float(e_open+e_inc-e_out)]
                save(fab, FAB_FILE)
                st.session_state.edit_fab = None
                st.success("تم التعديل")
                st.rerun()
            if cancel_e:
                st.session_state.edit_fab = None
                st.rerun()

with tab2:
    st.subheader("🧶 أرصدة غزل")
    yarn = load(YARN_FILE, yarn_cols)
    with st.form("yarn_form"):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup")
        code = c2.text_input("الكود ", key="y_code")
        item = c3.text_input("الصنف - اكتبه بايدك", key="y_item")
        color = c4.text_input("اللون ", key="y_color")
        c5,c6,c7 = st.columns(3)
        opening = c5.number_input("أول المدة ", value=0.0, key="y_open")
        inc = c6.number_input("وارد ", value=0.0, key="y_inc")
        out = c7.number_input("صرف ", value=0.0, key="y_out")
        ok = st.form_submit_button("إضافة غزل وحساب الرصيد")
        if ok:
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,ending]], columns=yarn_cols)
                yarn = pd.concat([yarn, new], ignore_index=True)
                save(yarn, YARN_FILE)
                st.success(f"تمت الإضافة - الصنف: {item}")
                st.rerun()
            else:
                st.warning("اكمل المورد والكود والصنف")
    st.subheader("🔍 اختار الصنف اللي عايز تشوفه بس - غزل")
    cats_y = get_cats(yarn)
    show_cat_y = st.selectbox("اختار من الأصناف اللي سجلتها - غزل", ["الكل - كل الأصناف"] + cats_y, key="filter_yarn")
    if show_cat_y == "الكل - كل الأصناف":
        yarn_show = yarn
    else:
        yarn_show = yarn[yarn["الصنف"] == show_cat_y]
        st.success(f"بيعرض صنف: {show_cat_y} - عدد الصفوف: {len(yarn_show)}")
    st.subheader("الجدول - كل صف جنبه تعديل وحذف")
    h = st.columns([1.2,1,1,1,1,1,1,1.1,0.7,0.7])
    headers = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة","تعديل","حذف"]
    for col, hh in zip(h, headers):
        col.markdown(f"**{hh}**")
    st.divider()
    for idx, r in yarn_show.iterrows():
        cols = st.columns([1.2,1,1,1,1,1,1,1.1,0.7,0.7])
        cols[0].write(str(r["المورد"]))
        cols[1].write(str(r["الكود"]))
        cols[2].write(str(r["الصنف"]))
        cols[3].write(str(r["اللون"]))
        cols[4].write(f"{float(r['أول المدة']):,.0f}")
        cols[5].write(f"{float(r['وارد']):,.0f}")
        cols[6].write(f"{float(r['صرف']):,.0f}")
        cols[7].write(f"**{float(r['آخر المدة']):,.0f}**")
        if cols[8].button("✏️", key=f"edit_yarn_{idx}"):
            st.session_state.edit_yarn = int(idx)
            st.rerun()
        if cols[9].button("🗑️", key=f"del_yarn_{idx}"):
            yarn = yarn.drop(idx).reset_index(drop=True)
            save(yarn, YARN_FILE)
            st.success("تم الحذف")
            st.rerun()
    if "edit_yarn" in st.session_state and st.session_state.edit_yarn is not None and st.session_state.edit_yarn in yarn.index:
        ei = st.session_state.edit_yarn
        r = yarn.loc[ei]
        st.info(f"بتعدل دلوقتي: {r['الكود']} - {r['الصنف']} - {r['اللون']}")
        with st.form("edit_yarn_form"):
            ec1,ec2,ec3,ec4 = st.columns(4)
            e_sup = ec1.text_input("المورد", value=str(r["المورد"]))
            e_code = ec2.text_input("الكود", value=str(r["الكود"]))
            e_item = ec3.text_input("الصنف - اكتبه بايدك", value=str(r["الصنف"]))
            e_color = ec4.text_input("اللون", value=str(r["اللون"]))
            ec5,ec6,ec7 = st.columns(3)
            e_open = ec5.number_input("أول المدة", value=float(r["أول المدة"] or 0))
            e_inc = ec6.number_input("وارد", value=float(r["وارد"] or 0))
            e_out = ec7.number_input("صرف", value=float(r["صرف"] or 0))
            s1,s2 = st.columns(2)
            save_e = s1.form_submit_button("حفظ التعديل")
            cancel_e = s2.form_submit_button("الغاء")
            if save_e:
                yarn.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_open+e_inc-e_out)]
                save(yarn, YARN_FILE)
                st.session_state.edit_yarn = None
                st.success("تم التعديل")
                st.rerun()
            if cancel_e:
                st.session_state.edit_yarn = None
                st.rerun()

with tab3:
    st.subheader("📊 تقارير المصنع")
    fab = load(FAB_FILE, fab_cols)
    yarn = load(YARN_FILE, yarn_cols)
    total_fab = fab["آخر المدة"].sum() if not fab.empty else 0
    total_rolls = fab["أتواب"].sum() if not fab.empty else 0
    total_yarn = yarn["آخر المدة"].sum() if not yarn.empty else 0
    k1,k2,k3 = st.columns(3)
    k1.metric("🧵 إجمالي القماش (متر)", f"{total_fab:,.0f}")
    k2.metric("📦 إجمالي الأتواب", f"{total_rolls:,.0f}")
    k3.metric("🧶 إجمالي الغزل (كيلو)", f"{total_yarn:,.0f}")
