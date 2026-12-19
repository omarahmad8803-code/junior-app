import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="JUNIOR", layout="wide", page_icon="👶")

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
    return sorted([str(x).strip() for x in df["الصنف"].dropna().unique().tolist() if str(x).strip() != ""])

def get_sups(df):
    if df.empty or "المورد" not in df.columns:
        return []
    return sorted([str(x).strip() for x in df["المورد"].dropna().unique().tolist() if str(x).strip() != ""])

fab0 = load(FAB_FILE, fab_cols)
yarn0 = load(YARN_FILE, yarn_cols)

# ===== هيدر أوروبي من فوق — مفيش سايد بار =====
h1, h2, h3 = st.columns([1, 3, 1])
with h1:
    st.image("https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?q=80&w=300&auto=format&fit=crop", width=90)
with h2:
    st.markdown("<h1 style='text-align:center; margin:0; font-size:42px;'>JUNIOR</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; margin:0; color:#64748B;'>مصنع ملابس أطفالي — نظام مخازن</p>", unsafe_allow_html=True)
with h3:
    st.image("https://images.unsplash.com/photo-1516627145497-ae6968895b74?q=80&w=300&auto=format&fit=crop", width=90)
st.divider()

# 3 كروت صغيرة مظبوطة
k1,k2,k3 = st.columns(3)
k1.metric("🧵 قماش (متر)", f"{fab0['آخر المدة'].sum() if not fab0.empty else 0:,.0f}")
k2.metric("📦 أتواب", f"{fab0['أتواب'].sum() if not fab0.empty else 0:,.0f}")
k3.metric("🧶 غزل (كيلو)", f"{yarn0['آخر المدة'].sum() if not yarn0.empty else 0:,.0f}")
st.divider()

tab1, tab2, tab3 = st.tabs(["🧵 قماش", "🧶 غزل", "📊 تقارير"])

with tab1:
    st.subheader("أرصدة قماش")
    fab = load(FAB_FILE, fab_cols)
    with st.form("fab_form"):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد")
        code = c2.text_input("الكود")
        item = c3.text_input("الصنف — اكتبه بايدك")
        color = c4.text_input("اللون")
        c5,c6,c7,c8 = st.columns(4)
        opening = c5.number_input("أول المدة", value=0.0)
        inc = c6.number_input("وارد", value=0.0)
        out = c7.number_input("صرف", value=0.0)
        rolls = c8.number_input("أتواب", value=0, step=1)
        ok = st.form_submit_button("➕ إضافة", use_container_width=True)
        if ok:
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,float(rolls),float(ending)]], columns=fab_cols)
                fab = pd.concat([fab, new], ignore_index=True)
                save(fab, FAB_FILE); st.success(f"تمت الإضافة — {item}"); st.rerun()
            else:
                st.warning("اكمل المورد والكود والصنف")
    st.write("🔍 اختار الصنف")
    cats = get_cats(fab)
    show_cat = st.selectbox("الصنف", ["الكل"] + cats, key="f_fab", label_visibility="collapsed")
    fab_show = fab if show_cat == "الكل" else fab[fab["الصنف"] == show_cat]
    st.dataframe(fab_show, use_container_width=True)
    st.write("تعديل / حذف — اختار السطر من الكود:")
    if not fab_show.empty:
        sel = st.selectbox("اختار الكود", fab_show["الكود"].astype(str).tolist(), key="sel_fab")
        row_idx = fab_show[fab_show["الكود"].astype(str) == sel].index[0]
        r = fab.loc[row_idx]
        d1,d2,d3 = st.columns(3)
        if d1.button("✏️ تعديل السطر ده", use_container_width=True):
            st.session_state.edit_fab = int(row_idx); st.rerun()
        if d2.button("🗑️ حذف السطر ده", use_container_width=True):
            fab = fab.drop(row_idx).reset_index(drop=True); save(fab, FAB_FILE); st.success("تم الحذف"); st.rerun()
        if d3.button("🔄 تحديث", use_container_width=True):
            st.rerun()
    if "edit_fab" in st.session_state and st.session_state.edit_fab is not None and st.session_state.edit_fab in fab.index:
        ei = st.session_state.edit_fab; r = fab.loc[ei]
        st.info(f"بتعدل: {r['الكود']} — {r['الصنف']}")
        with st.form("edit_fab"):
            ec1,ec2,ec3,ec4 = st.columns(4)
            e_sup = ec1.text_input("المورد", value=str(r["المورد"]))
            e_code = ec2.text_input("الكود", value=str(r["الكود"]))
            e_item = ec3.text_input("الصنف", value=str(r["الصنف"]))
            e_color = ec4.text_input("اللون", value=str(r["اللون"]))
            ec5,ec6,ec7,ec8 = st.columns(4)
            e_open = ec5.number_input("أول المدة", value=float(r["أول المدة"] or 0))
            e_inc = ec6.number_input("وارد", value=float(r["وارد"] or 0))
            e_out = ec7.number_input("صرف", value=float(r["صرف"] or 0))
            e_rolls = ec8.number_input("أتواب", value=float(r["أتواب"] or 0), step=1.0)
            s1,s2 = st.columns(2)
            if s1.form_submit_button("💾 حفظ", use_container_width=True):
                fab.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_rolls), float(e_open+e_inc-e_out)]
                save(fab, FAB_FILE); st.session_state.edit_fab = None; st.success("تم التعديل"); st.rerun()
            if s2.form_submit_button("إلغاء", use_container_width=True):
                st.session_state.edit_fab = None; st.rerun()

with tab2:
    st.subheader("أرصدة غزل")
    yarn = load(YARN_FILE, yarn_cols)
    with st.form("yarn_form"):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup")
        code = c2.text_input("الكود ", key="y_code")
        item = c3.text_input("الصنف", key="y_item")
        color = c4.text_input("اللون ", key="y_color")
        c5,c6,c7 = st.columns(3)
        opening = c5.number_input("أول المدة ", value=0.0, key="y_open")
        inc = c6.number_input("وارد ", value=0.0, key="y_inc")
        out = c7.number_input("صرف ", value=0.0, key="y_out")
        ok = st.form_submit_button("➕ إضافة", use_container_width=True)
        if ok:
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,ending]], columns=yarn_cols)
                yarn = pd.concat([yarn, new], ignore_index=True)
                save(yarn, YARN_FILE); st.success(f"تمت الإضافة — {item}"); st.rerun()
            else:
                st.warning("اكمل المورد والكود والصنف")
    cats_y = get_cats(yarn)
    show_y = st.selectbox("الصنف", ["الكل"] + cats_y, key="f_yarn", label_visibility="collapsed")
    yarn_show = yarn if show_y == "الكل" else yarn[yarn["الصنف"] == show_y]
    st.dataframe(yarn_show, use_container_width=True)
    if not yarn_show.empty:
        sel = st.selectbox("اختار الكود", yarn_show["الكود"].astype(str).tolist(), key="sel_yarn")
        row_idx = yarn_show[yarn_show["الكود"].astype(str) == sel].index[0]
        d1,d2 = st.columns(2)
        if d1.button("✏️ تعديل", use_container_width=True, key="btn_ey"):
            st.session_state.edit_yarn = int(row_idx); st.rerun()
        if d2.button("🗑️ حذف", use_container_width=True, key="btn_dy"):
            yarn = yarn.drop(row_idx).reset_index(drop=True); save(yarn, YARN_FILE); st.success("تم الحذف"); st.rerun()
    if "edit_yarn" in st.session_state and st.session_state.edit_yarn is not None and st.session_state.edit_yarn in yarn.index:
        ei = st.session_state.edit_yarn; r = yarn.loc[ei]
        st.info(f"بتعدل: {r['الكود']} — {r['الصنف']}")
        with st.form("edit_yarn"):
            ec1,ec2,ec3,ec4 = st.columns(4)
            e_sup = ec1.text_input("المورد", value=str(r["المورد"]))
            e_code = ec2.text_input("الكود", value=str(r["الكود"]))
            e_item = ec3.text_input("الصنف", value=str(r["الصنف"]))
            e_color = ec4.text_input("اللون", value=str(r["اللون"]))
            ec5,ec6,ec7 = st.columns(3)
            e_open = ec5.number_input("أول المدة", value=float(r["أول المدة"] or 0))
            e_inc = ec6.number_input("وارد", value=float(r["وارد"] or 0))
            e_out = ec7.number_input("صرف", value=float(r["صرف"] or 0))
            s1,s2 = st.columns(2)
            if s1.form_submit_button("💾 حفظ", use_container_width=True):
                yarn.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_open+e_inc-e_out)]
                save(yarn, YARN_FILE); st.session_state.edit_yarn = None; st.success("تم التعديل"); st.rerun()
            if s2.form_submit_button("إلغاء", use_container_width=True):
                st.session_state.edit_yarn = None; st.rerun()

with tab3:
    st.subheader("تقارير المصنع")
    fab = load(FAB_FILE, fab_cols); yarn = load(YARN_FILE, yarn_cols)
    r1,r2,r3 = st.columns(3)
    rtype = r1.selectbox("نوع التقرير", ["الكل","قماش فقط","غزل فقط"], key="rep_type")
    if rtype == "قماش فقط":
        ac = get_cats(fab); asup = get_sups(fab)
    elif rtype == "غزل فقط":
        ac = get_cats(yarn); asup = get_sups(yarn)
    else:
        ac = sorted(list(set(get_cats(fab)+get_cats(yarn))))
        asup = sorted(list(set(get_sups(fab)+get_sups(yarn))))
    rcat = r2.selectbox("الصنف", ["الكل"]+ac, key="rep_cat")
    rsup = r3.selectbox("المورد", ["الكل"]+asup, key="rep_sup")
    f = fab.copy() if rtype in ["الكل","قماش فقط"] else pd.DataFrame(columns=fab_cols)
    y = yarn.copy() if rtype in ["الكل","غزل فقط"] else pd.DataFrame(columns=yarn_cols)
    if rcat != "الكل":
        f = f[f["الصنف"]==rcat] if not f.empty else f
        y = y[y["الصنف"]==rcat] if not y.empty else y
    if rsup != "الكل":
        f = f[f["المورد"]==rsup] if not f.empty else f
        y = y[y["المورد"]==rsup] if not y.empty else y
    k1,k2,k3 = st.columns(3)
    k1.metric("قماش (متر)", f"{f['آخر المدة'].sum() if not f.empty else 0:,.0f}")
    k2.metric("أتواب", f"{f['أتواب'].sum() if not f.empty else 0:,.0f}")
    k3.metric("غزل (كيلو)", f"{y['آخر المدة'].sum() if not y.empty else 0:,.0f}")
    if rtype in ["الكل","قماش فقط"]:
        st.write(f"### تقرير القماش — {rcat}")
        st.dataframe(f, use_container_width=True)
    if rtype in ["الكل","غزل فقط"]:
        st.write(f"### تقرير الغزل — {rcat}")
        st.dataframe(y, use_container_width=True)
