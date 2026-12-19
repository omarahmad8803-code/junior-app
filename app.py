import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="JUNIOR - مصنع ملابس أطفالي", layout="wide", page_icon="👶")

# صورة اطفال لابسين لبس ملون - من Unsplash
KIDS_IMG = "https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?q=80&w=1600&auto=format&fit=crop"
KIDS_IMG2 = "https://images.unsplash.com/photo-1518831959646-742c3a14ebf7?q=80&w=1600&auto=format&fit=crop"

st.markdown(f"""
<style>
    .stApp {{ background-color: #FFF7FB !important; }}
    /* البانر بصورة اطفال */
    .hero {{
        background-image: linear-gradient(rgba(76,29,149,0.75), rgba(219,39,119,0.75)), url('{KIDS_IMG}');
        background-size: cover; background-position: center 30%;
        padding: 42px 24px 36px 24px; border-radius: 26px;
        box-shadow: 0 14px 34px rgba(124,58,237,0.35);
        margin-bottom: 18px; text-align: center; min-height: 220px;
    }}
    .hero h1 {{ color: #FFFFFF !important; font-size: 62px !important; font-weight: 900 !important; margin: 0px !important; text-shadow: 0 3px 12px rgba(0,0,0,0.4); }}
    .hero p {{ color: #FFFFFF !important; font-size: 22px !important; font-weight: 700 !important; margin: 10px 0 0 0 !important; text-shadow: 0 2px 8px rgba(0,0,0,0.4); }}
    .hero .badge {{
        display: inline-block; background: #FFFFFF; color: #7C3AED !important;
        padding: 8px 20px; border-radius: 999px; font-size: 16px; font-weight: 900; margin-top: 14px;
    }}
    .kpi-row {{ display: flex; gap: 14px; margin-bottom: 18px; }}
    .kpi {{
        flex: 1; background: #fff; border-radius: 18px; padding: 18px 20px;
        box-shadow: 0 6px 22px rgba(0,0,0,0.08); border-top: 6px solid #EC4899; text-align: center;
    }}
    .kpi .num {{ font-size: 32px; font-weight: 900; color: #111827 !important; }}
    .kpi .lbl {{ font-size: 16px; font-weight: 800; color: #4B5563 !important; }}
    div[data-testid="stForm"] {{
        background: #FFFFFF !important; padding: 26px; border-radius: 20px;
        box-shadow: 0 8px 28px rgba(0,0,0,0.09); border: 1px solid #FBCFE8;
    }}
    h2, h3 {{ color: #111827 !important; font-weight: 900 !important; }}
    label {{ font-size: 18px !important; font-weight: 800 !important; color: #111827 !important; }}
    input, textarea {{
        background: #FFFFFF !important; color: #111827 !important;
        font-size: 18px !important; font-weight: 600 !important;
        border: 2px solid #D1D5DB !important; border-radius: 10px !important;
    }}
    div[data-testid="stSelectbox"] div {{ color: #111827 !important; font-weight: 600 !important; }}
    div.stButton > button {{
        border-radius: 14px !important; font-weight: 900 !important; font-size: 18px !important;
        height: 54px !important; border: none !important;
        background: linear-gradient(90deg, #7C3AED, #DB2777) !important; color: #fff !important;
        box-shadow: 0 6px 18px rgba(219,39,119,0.35) !important;
    }}
    div.stButton > button:hover {{ transform: scale(1.02); }}
    div[data-testid="stTabs"] button {{ font-size: 19px !important; font-weight: 900 !important; color: #111827 !important; }}
    div[data-testid="stTabs"] button[aria-selected="true"] {{ color: #DB2777 !important; }}
    div[data-testid="stMetric"] {{ background: #fff !important; border-radius: 16px; border: 2px solid #E5E7EB; }}
    div[data-testid="stMetric"] label, div[data-testid="stMetric"] div {{ color: #111827 !important; }}
    .info-box {{
        background: #FEF3C7 !important; border-right: 6px solid #F59E0B;
        padding: 14px 16px; border-radius: 12px; font-weight: 800 !important;
        color: #111827 !important; font-size: 18px;
    }}
    .section-title {{ font-size: 24px; font-weight: 900; color: #111827 !important; margin: 10px 0; }}
    .kids-strip {{
        background-image: linear-gradient(rgba(255,255,255,0.85), rgba(255,255,255,0.85)), url('{KIDS_IMG2}');
        background-size: cover; background-position: center;
        padding: 16px; border-radius: 16px; text-align: center;
        font-weight: 900; color: #7C3AED !important; font-size: 20px; margin-bottom: 16px;
        border: 2px dashed #F9A8D4;
    }}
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
total_fab0 = fab0["آخر المدة"].sum() if not fab0.empty else 0
total_rolls0 = fab0["أتواب"].sum() if not fab0.empty else 0
total_yarn0 = yarn0["آخر المدة"].sum() if not yarn0.empty else 0
s_fab = f"{total_fab0:,.0f}"
s_rolls = f"{total_rolls0:,.0f}"
s_yarn = f"{total_yarn0:,.0f}"

st.markdown("<div class='hero'><h1>👶 JUNIOR</h1><p>مصنع ملابس أطفالي • نظام المخازن الذكي</p><div class='badge'>👧🧒 لبس أطفال يفرح • جودة تستاهل ولادنا</div></div>", unsafe_allow_html=True)
st.markdown("<div class='kids-strip'>🌈 أولاد وبنات • لبس العيد • لبس المدارس • لبس كل يوم 💖</div>", unsafe_allow_html=True)
st.markdown("<div class='kpi-row'><div class='kpi'><div class='num'>🧵 " + s_fab + " متر</div><div class='lbl'>إجمالي القماش</div></div><div class='kpi'><div class='num'>📦 " + s_rolls + " توب</div><div class='lbl'>إجمالي الأتواب</div></div><div class='kpi'><div class='num'>🧶 " + s_yarn + " كيلو</div><div class='lbl'>إجمالي الغزل</div></div></div>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["🧵 أرصدة قماش", "🧶 أرصدة غزل", "📊 تقارير المصنع"])

with tab1:
    st.markdown('<div class="section-title">🧵 أرصدة قماش</div>', unsafe_allow_html=True)
    fab = load(FAB_FILE, fab_cols)
    cats = get_cats(fab)
    cat_options = cats + ["+ صنف جديد ..."]
    with st.form("fab_form"):
        st.markdown("**➕ تسجيل صنف جديد**")
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد")
        code = c2.text_input("الكود")
        cat_choice = c3.selectbox("الصنف - اختار من اللي سجلتهم", cat_options)
        color = c4.text_input("اللون")
        new_cat = ""
        if cat_choice == "+ صنف جديد ...":
            new_cat = st.text_input("✨ اكتب الصنف الجديد بايدك")
        c5,c6,c7,c8 = st.columns(4)
        opening = c5.number_input("أول المدة", value=0.0)
        inc = c6.number_input("وارد", value=0.0)
        out = c7.number_input("صرف", value=0.0)
        rolls = c8.number_input("أتواب", value=0, step=1)
        ok = st.form_submit_button("✨ إضافة قماش وحساب الرصيد")
        if ok:
            item = new_cat.strip() if cat_choice == "+ صنف جديد ..." else cat_choice
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,float(rolls),float(ending)]], columns=fab_cols)
                fab = pd.concat([fab, new], ignore_index=True)
                save(fab, FAB_FILE)
                st.success(f"تمت الإضافة - الصنف: {item}")
                st.rerun()
            else:
                st.warning("اكمل المورد والكود والصنف")
    st.dataframe(fab, use_container_width=True)
    if not fab.empty:
        st.markdown('<div class="section-title">✏️ تعديل / 🗑️ حذف - قماش</div>', unsafe_allow_html=True)
        idx = st.selectbox("اختار الصنف اللي هتعدله او تحذفه", fab.index.tolist(), format_func=lambda i: f"{fab.loc[i,'الكود']} - {fab.loc[i,'الصنف']} - {fab.loc[i,'اللون']}", key="sel_fab")
        e1, e2 = st.columns(2)
        with e1:
            if st.button("✏️ تعديل", use_container_width=True, key="edit_fab_btn"):
                st.session_state.edit_fab = int(idx)
                st.rerun()
        with e2:
            if st.button("🗑️ حذف", use_container_width=True, key="del_fab_btn"):
                fab = fab.drop(idx).reset_index(drop=True)
                save(fab, FAB_FILE)
                st.success("تم الحذف")
                st.rerun()
        if "edit_fab" in st.session_state and st.session_state.edit_fab is not None and st.session_state.edit_fab in fab.index:
            ei = st.session_state.edit_fab
            r = fab.loc[ei]
            st.markdown(f'<div class="info-box">بتعدل دلوقتي: {r["الكود"]} - {r["الصنف"]} - {r["اللون"]}</div>', unsafe_allow_html=True)
            with st.form("edit_fab_form"):
                ec1,ec2,ec3,ec4 = st.columns(4)
                e_sup = ec1.text_input("المورد", value=str(r["المورد"]))
                e_code = ec2.text_input("الكود", value=str(r["الكود"]))
                e_cats = get_cats(fab)
                e_opts = e_cats + ["+ صنف جديد ..."]
                e_idx = e_cats.index(str(r["الصنف"])) if str(r["الصنف"]) in e_cats else 0
                e_choice = ec3.selectbox("الصنف", e_opts, index=e_idx)
                e_color = ec4.text_input("اللون", value=str(r["اللون"]))
                e_new = ""
                if e_choice == "+ صنف جديد ...":
                    e_new = st.text_input("اكتب الصنف الجديد بايدك", value=str(r["الصنف"]))
                ec5,ec6,ec7,ec8 = st.columns(4)
                e_open = ec5.number_input("أول المدة", value=float(r["أول المدة"] or 0))
                e_inc = ec6.number_input("وارد", value=float(r["وارد"] or 0))
                e_out = ec7.number_input("صرف", value=float(r["صرف"] or 0))
                e_rolls = ec8.number_input("أتواب", value=float(r["أتواب"] or 0), step=1.0)
                s1,s2 = st.columns(2)
                save_e = s1.form_submit_button("💾 حفظ التعديل")
                cancel_e = s2.form_submit_button("الغاء")
                if save_e:
                    e_item = e_new.strip() if e_choice == "+ صنف جديد ..." else e_choice
                    fab.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_rolls), float(e_open+e_inc-e_out)]
                    save(fab, FAB_FILE)
                    st.session_state.edit_fab = None
                    st.success("تم التعديل")
                    st.rerun()
                if cancel_e:
                    st.session_state.edit_fab = None
                    st.rerun()

with tab2:
    st.markdown('<div class="section-title">🧶 أرصدة غزل</div>', unsafe_allow_html=True)
    yarn = load(YARN_FILE, yarn_cols)
    cats_y = get_cats(yarn)
    cat_options_y = cats_y + ["+ صنف جديد ..."]
    with st.form("yarn_form"):
        st.markdown("**➕ تسجيل صنف جديد**")
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup")
        code = c2.text_input("الكود ", key="y_code")
        cat_choice = c3.selectbox("الصنف - اختار من اللي سجلتهم", cat_options_y, key="y_cat")
        color = c4.text_input("اللون ", key="y_color")
        new_cat_y = ""
        if cat_choice == "+ صنف جديد ...":
            new_cat_y = st.text_input("✨ اكتب الصنف الجديد بايدك", key="y_newcat")
        c5,c6,c7 = st.columns(3)
        opening = c5.number_input("أول المدة ", value=0.0, key="y_open")
        inc = c6.number_input("وارد ", value=0.0, key="y_inc")
        out = c7.number_input("صرف ", value=0.0, key="y_out")
        ok = st.form_submit_button("✨ إضافة غزل وحساب الرصيد")
        if ok:
            item = new_cat_y.strip() if cat_choice == "+ صنف جديد ..." else cat_choice
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,ending]], columns=yarn_cols)
                yarn = pd.concat([yarn, new], ignore_index=True)
                save(yarn, YARN_FILE)
                st.success(f"تمت الإضافة - الصنف: {item}")
                st.rerun()
            else:
                st.warning("اكمل المورد والكود والصنف")
    st.dataframe(yarn, use_container_width=True)
    if not yarn.empty:
        st.markdown('<div class="section-title">✏️ تعديل / 🗑️ حذف - غزل</div>', unsafe_allow_html=True)
        idx = st.selectbox("اختار الصف للتعديل او الحذف - غزل", yarn.index.tolist(), format_func=lambda i: f"{yarn.loc[i,'الكود']} - {yarn.loc[i,'الصنف']} - {yarn.loc[i,'اللون']}", key="del_yarn")
        e1, e2 = st.columns(2)
        with e1:
            if st.button("✏️ تعديل", use_container_width=True, key="edit_yarn_btn"):
                st.session_state.edit_yarn = int(idx)
                st.rerun()
        with e2:
            if st.button("🗑️ حذف", use_container_width=True, key="del_yarn_btn"):
                yarn = yarn.drop(idx).reset_index(drop=True)
                save(yarn, YARN_FILE)
                st.success("تم الحذف")
                st.rerun()
        if "edit_yarn" in st.session_state and st.session_state.edit_yarn is not None and st.session_state.edit_yarn in yarn.index:
            ei = st.session_state.edit_yarn
            r = yarn.loc[ei]
            st.markdown(f'<div class="info-box">بتعدل دلوقتي: {r["الكود"]} - {r["الصنف"]} - {r["اللون"]}</div>', unsafe_allow_html=True)
            with st.form("edit_yarn_form"):
                ec1,ec2,ec3,ec4 = st.columns(4)
                e_sup = ec1.text_input("المورد", value=str(r["المورد"]))
                e_code = ec2.text_input("الكود", value=str(r["الكود"]))
                e_cats = get_cats(yarn)
                e_opts = e_cats + ["+ صنف جديد ..."]
                e_idx = e_cats.index(str(r["الصنف"])) if str(r["الصنف"]) in e_cats else 0
                e_choice = ec3.selectbox("الصنف", e_opts, index=e_idx)
                e_color = ec4.text_input("اللون", value=str(r["اللون"]))
                e_new = ""
                if e_choice == "+ صنف جديد ...":
                    e_new = st.text_input("اكتب الصنف الجديد بايدك", value=str(r["الصنف"]))
                ec5,ec6,ec7 = st.columns(3)
                e_open = ec5.number_input("أول المدة", value=float(r["أول المدة"] or 0))
                e_inc = ec6.number_input("وارد", value=float(r["وارد"] or 0))
                e_out = ec7.number_input("صرف", value=float(r["صرف"] or 0))
                s1,s2 = st.columns(2)
                save_e = s1.form_submit_button("💾 حفظ التعديل")
                cancel_e = s2.form_submit_button("الغاء")
                if save_e:
                    e_item = e_new.strip() if e_choice == "+ صنف جديد ..." else e_choice
                    yarn.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_open+e_inc-e_out)]
                    save(yarn, YARN_FILE)
                    st.session_state.edit_yarn = None
                    st.success("تم التعديل")
                    st.rerun()
                if cancel_e:
                    st.session_state.edit_yarn = None
                    st.rerun()

with tab3:
    st.markdown('<div class="section-title">📊 تقارير المصنع</div>', unsafe_allow_html=True)
    fab = load(FAB_FILE, fab_cols)
    yarn = load(YARN_FILE, yarn_cols)
    total_fab = fab["آخر المدة"].sum() if not fab.empty else 0
    total_rolls = fab["أتواب"].sum() if not fab.empty else 0
    total_yarn = yarn["آخر المدة"].sum() if not yarn.empty else 0
    k1,k2,k3 = st.columns(3)
    k1.metric("🧵 إجمالي القماش (متر)", f"{total_fab:,.0f}")
    k2.metric("📦 إجمالي الأتواب", f"{total_rolls:,.0f}")
    k3.metric("🧶 إجمالي الغزل (كيلو)", f"{total_yarn:,.0f}")
