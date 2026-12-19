import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="JUNIOR - مصنع ملابس أطفالي", layout="wide", page_icon="👶", initial_sidebar_state="expanded")

# صور اطفال كتير لابسين
KIDS_MAIN = "https://images.unsplash.com/photo-1516627145497-ae6968895b74?q=80&w=1800&auto=format&fit=crop"
KIDS_SIDE = "https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?q=80&w=800&auto=format&fit=crop"
KIDS_BG = "https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?q=80&w=1800&auto=format&fit=crop"

st.markdown(f"""
<style>
    .stApp {{
        background-image: linear-gradient(rgba(255,255,255,0.86), rgba(255,255,255,0.90)), url('{KIDS_BG}') !important;
        background-size: cover !important; background-attachment: fixed !important; background-position: center !important;
    }}
    /* السايد بار - خانة جونيور على جنب */
    section[data-testid="stSidebar"] {{
        background-image: linear-gradient(rgba(30,27,75,0.92), rgba(124,58,237,0.92)), url('{KIDS_SIDE}') !important;
        background-size: cover !important; background-position: center !important;
    }}
    section[data-testid="stSidebar"] * {{ color: white !important; }}
    .side-box {{
        background: rgba(255,255,255,0.15); border: 2px solid #FBBF24; border-radius: 18px;
        padding: 16px; text-align: center; margin-bottom: 12px;
    }}
    .side-box h1 {{ color: #FDE68A !important; font-size: 38px !important; margin: 0 !important; }}
    .side-box p {{ color: white !important; font-size: 15px !important; font-weight: 700 !important; }}
    .side-stat {{ background: white; border-radius: 12px; padding: 10px; margin: 8px 0; text-align: center; }}
    .side-stat b {{ color: #4C1D95 !important; font-size: 20px; }}
    .side-stat span {{ color: #4B5563 !important; font-size: 14px; font-weight: 700; }}
    .top-banner {{
        background-image: linear-gradient(rgba(0,0,0,0.45), rgba(76,29,149,0.45)), url('{KIDS_MAIN}');
        background-size: cover; background-position: center 30%;
        padding: 28px 20px; border-radius: 20px; text-align: center;
        border: 3px solid #FBBF24; margin-bottom: 14px;
    }}
    .top-banner h2 {{ color: white !important; font-size: 36px !important; margin: 0 !important; text-shadow: 0 3px 10px rgba(0,0,0,0.8); }}
    .top-banner p {{ color: #FEF3C7 !important; font-size: 18px !important; font-weight: 800 !important; text-shadow: 0 2px 6px rgba(0,0,0,0.8); }}
    label {{ font-size: 18px !important; font-weight: 800 !important; color: #111827 !important; }}
    div.stButton > button {{ height: 50px !important; font-size: 16px !important; font-weight: 800 !important; border-radius: 12px !important; }}
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        border: 2px solid #C7D2FE !important; border-radius: 14px !important;
        background: rgba(255,255,255,0.96) !important; padding: 8px 10px !important; margin-bottom: 8px !important;
    }}
    div[data-testid="stForm"] {{ background: rgba(255,255,255,0.96) !important; border-radius: 18px !important; }}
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

# ===== خانة جونيور على جنب =====
with st.sidebar:
    st.markdown("<div class='side-box'><h1>👶 JUNIOR</h1><p>مصنع ملابس أطفالي<br>لبس يفرح ولادنا 💖</p></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='side-stat'><b>🧵 {s_fab} متر</b><br><span>إجمالي القماش</span></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='side-stat'><b>📦 {s_rolls} توب</b><br><span>إجمالي الأتواب</span></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='side-stat'><b>🧶 {s_yarn} كيلو</b><br><span>إجمالي الغزل</span></div>", unsafe_allow_html=True)
    st.markdown("<div style='text-align:center;font-weight:800;margin-top:14px;'>👧👦 أطفال كتير لابسين<br>من مصنعنا 🌈</div>", unsafe_allow_html=True)
    st.markdown("---")
    st.write("📌 اختار من فوق: قماش - غزل - تقارير")

# ===== باقي الصفحة =====
st.markdown("<div class='top-banner'><h2>🌈 أطفالنا لابسين من JUNIOR 🌈</h2><p>أولاد وبنات • لبس العيد • لبس المدارس • لبس كل يوم</p></div>", unsafe_allow_html=True)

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
        ok = st.form_submit_button("إضافة قماش وحساب الرصيد")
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
    st.subheader("الجدول - كل سطر متحدد في برواز لوحده")
    h = st.columns([1.2,1,1,1,1,1,1,1,1.1,0.7,0.7])
    headers = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","أتواب","آخر المدة","تعديل","حذف"]
    for col, hh in zip(h, headers):
        col.markdown(f"**{hh}**")
    st.divider()
    for idx, r in fab_show.iterrows():
        with st.container(border=True):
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
    st.subheader("الجدول - كل سطر متحدد في برواز لوحده")
    h = st.columns([1.2,1,1,1,1,1,1,1.1,0.7,0.7])
    headers = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة","تعديل","حذف"]
    for col, hh in zip(h, headers):
        col.markdown(f"**{hh}**")
    st.divider()
    for idx, r in yarn_show.iterrows():
        with st.container(border=True):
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
