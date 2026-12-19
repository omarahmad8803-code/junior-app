import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="JUNIOR - مصنع ملابس أطفالي", layout="wide", page_icon="👶")

KIDS_IMG = "https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?q=80&w=1600&auto=format&fit=crop"

st.markdown(f"""
<style>
    .hero {{
        background-image: linear-gradient(rgba(0,0,0,0.55), rgba(0,0,0,0.55)), url('{KIDS_IMG}');
        background-size: cover; background-position: center 30%;
        padding: 36px 20px; border-radius: 20px; text-align: center; margin-bottom: 16px;
    }}
    .hero h1 {{ color: white !important; font-size: 54px !important; margin: 0 !important; }}
    .hero p {{ color: white !important; font-size: 20px !important; font-weight: 700 !important; }}
    label {{ font-size: 18px !important; font-weight: 800 !important; }}
    div.stButton > button {{ height: 52px !important; font-size: 18px !important; font-weight: 800 !important; border-radius: 12px !important; }}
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

st.markdown("<div class='hero'><h1>👶 JUNIOR</h1><p>مصنع ملابس أطفالي • نظام المخازن الذكي</p></div>", unsafe_allow_html=True)
k1,k2,k3 = st.columns(3)
k1.metric("🧵 إجمالي القماش (متر)", s_fab)
k2.metric("📦 إجمالي الأتواب", s_rolls)
k3.metric("🧶 إجمالي الغزل (كيلو)", s_yarn)

tab1, tab2, tab3 = st.tabs(["🧵 أرصدة قماش", "🧶 أرصدة غزل", "📊 تقارير المصنع"])
with tab1:
    st.subheader("🧵 أرصدة قماش")
    fab = load(FAB_FILE, fab_cols)
    cats = get_cats(fab)
    cat_options = cats + ["+ صنف جديد ..."]
    with st.form("fab_form"):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد")
        code = c2.text_input("الكود")
        cat_choice = c3.selectbox("الصنف - اختار من اللي سجلتهم", cat_options)
        color = c4.text_input("اللون")
        new_cat = ""
        if cat_choice == "+ صنف جديد ...":
            new_cat = st.text_input("اكتب الصنف الجديد بايدك")
        c5,c6,c7,c8 = st.columns(4)
        opening = c5.number_input("أول المدة", value=0.0)
        inc = c6.number_input("وارد", value=0.0)
        out = c7.number_input("صرف", value=0.0)
        rolls = c8.number_input("أتواب", value=0, step=1)
        ok = st.form_submit_button("إضافة قماش وحساب الرصيد")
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
        st.subheader("تعديل / حذف - قماش")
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
            st.info(f"بتعدل دلوقتي: {r['الكود']} - {r['الصنف']} - {r['اللون']}")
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
                save_e = s1.form_submit_button("حفظ التعديل")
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
    st.subheader("🧶 أرصدة غزل")
    yarn = load(YARN_FILE, yarn_cols)
    cats_y = get_cats(yarn)
    cat_options_y = cats_y + ["+ صنف جديد ..."]
    with st.form("yarn_form"):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup")
        code = c2.text_input("الكود ", key="y_code")
        cat_choice = c3.selectbox("الصنف - اختار من اللي سجلتهم", cat_options_y, key="y_cat")
        color = c4.text_input("اللون ", key="y_color")
        new_cat_y = ""
        if cat_choice == "+ صنف جديد ...":
            new_cat_y = st.text_input("اكتب الصنف الجديد بايدك", key="y_newcat")
        c5,c6,c7 = st.columns(3)
        opening = c5.number_input("أول المدة ", value=0.0, key="y_open")
        inc = c6.number_input("وارد ", value=0.0, key="y_inc")
        out = c7.number_input("صرف ", value=0.0, key="y_out")
        ok = st.form_submit_button("إضافة غزل وحساب الرصيد")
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
        st.subheader("تعديل / حذف - غزل")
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
            st.info(f"بتعدل دلوقتي: {r['الكود']} - {r['الصنف']} - {r['اللون']}")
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
                save_e = s1.form_submit_button("حفظ التعديل")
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
