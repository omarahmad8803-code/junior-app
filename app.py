import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="JUNIOR - مصنع ملابس أطفالي", layout="wide", page_icon="👶")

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

# ===== سايد بار - JUNIOR على جنب =====
with st.sidebar:
    st.title("👶 JUNIOR")
    st.caption("مصنع ملابس أطفالي • Cairo")
    st.image("https://images.unsplash.com/photo-1503454537195-1dcabb73ffb9?q=80&w=500&auto=format&fit=crop", width=210)
    st.divider()
    st.metric("🧵 قماش (متر)", f"{fab0['آخر المدة'].sum() if not fab0.empty else 0:,.0f}")
    st.metric("📦 أتواب", f"{fab0['أتواب'].sum() if not fab0.empty else 0:,.0f}")
    st.metric("🧶 غزل (كيلو)", f"{yarn0['آخر المدة'].sum() if not yarn0.empty else 0:,.0f}")
    st.divider()
    st.caption("🌈 لبس أطفال يفرح • جودة • ذوق راقي")

# ===== هيدر مظبوط =====
h1, h2 = st.columns([3, 1])
with h1:
    st.title("JUNIOR — مصنع ملابس أطفالي")
    st.write("نظام المخازن • يعمل للجميع في نفس الوقت • كل حاجة واضحة ومظبوطة")
with h2:
    st.image("https://images.unsplash.com/photo-1516627145497-ae6968895b74?q=80&w=500&auto=format&fit=crop", width=200)
st.divider()

tab1, tab2, tab3 = st.tabs(["🧵 أرصدة قماش", "🧶 أرصدة غزل", "📊 تقارير المصنع"])

# ===== قماش =====
with tab1:
    st.subheader("🧵 أرصدة قماش")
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
        ok = st.form_submit_button("➕ إضافة قماش وحساب الرصيد", use_container_width=True)
        if ok:
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,float(rolls),float(ending)]], columns=fab_cols)
                fab = pd.concat([fab, new], ignore_index=True)
                save(fab, FAB_FILE)
                st.success(f"تمت الإضافة — {item}")
                st.rerun()
            else:
                st.warning("اكمل المورد والكود والصنف")
    st.divider()
    st.write("🔍 **اختار الصنف اللي عايز تشوفه**")
    cats = get_cats(fab)
    show_cat = st.selectbox("الصنف", ["الكل — كل الأصناف"] + cats, key="filter_fab", label_visibility="collapsed")
    fab_show = fab if show_cat == "الكل — كل الأصناف" else fab[fab["الصنف"] == show_cat]
    if show_cat != "الكل — كل الأصناف":
        st.success(f"بيعرض: {show_cat} — {len(fab_show)} صف — إجمالي: {fab_show['آخر المدة'].sum():,.0f} متر")
    # جدول مظبوط
    hdr = st.columns([1.1,1,1,1,0.9,0.9,0.9,0.9,1.1,0.8,0.8])
    for col, t in zip(hdr, ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","أتواب","آخر المدة","تعديل","حذف"]):
        col.markdown(f"**{t}**")
    st.divider()
    for idx, r in fab_show.iterrows():
        with st.container(border=True):
            cols = st.columns([1.1,1,1,1,0.9,0.9,0.9,0.9,1.1,0.8,0.8])
            cols[0].write(str(r["المورد"]))
            cols[1].write(str(r["الكود"]))
            cols[2].write(str(r["الصنف"]))
            cols[3].write(str(r["اللون"]))
            cols[4].write(f"{float(r['أول المدة']):,.0f}")
            cols[5].write(f"{float(r['وارد']):,.0f}")
            cols[6].write(f"{float(r['صرف']):,.0f}")
            cols[7].write(f"{float(r['أتواب']):,.0f}")
            cols[8].write(f"**{float(r['آخر المدة']):,.0f}**")
            if cols[9].button("✏️ تعديل", key=f"ef_{idx}"):
                st.session_state.edit_fab = int(idx); st.rerun()
            if cols[10].button("🗑️ حذف", key=f"df_{idx}"):
                fab = fab.drop(idx).reset_index(drop=True); save(fab, FAB_FILE); st.success("تم الحذف"); st.rerun()
    if "edit_fab" in st.session_state and st.session_state.edit_fab is not None and st.session_state.edit_fab in fab.index:
        ei = st.session_state.edit_fab; r = fab.loc[ei]
        st.info(f"بتعدل: {r['الكود']} — {r['الصنف']} — {r['اللون']}")
        with st.form("edit_fab_form"):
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
            if s1.form_submit_button("💾 حفظ التعديل", use_container_width=True):
                fab.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_rolls), float(e_open+e_inc-e_out)]
                save(fab, FAB_FILE); st.session_state.edit_fab = None; st.success("تم التعديل"); st.rerun()
            if s2.form_submit_button("إلغاء", use_container_width=True):
                st.session_state.edit_fab = None; st.rerun()

# ===== غزل =====
with tab2:
    st.subheader("🧶 أرصدة غزل")
    yarn = load(YARN_FILE, yarn_cols)
    with st.form("yarn_form"):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup")
        code = c2.text_input("الكود ", key="y_code")
        item = c3.text_input("الصنف — اكتبه بايدك", key="y_item")
        color = c4.text_input("اللون ", key="y_color")
        c5,c6,c7 = st.columns(3)
        opening = c5.number_input("أول المدة ", value=0.0, key="y_open")
        inc = c6.number_input("وارد ", value=0.0, key="y_inc")
        out = c7.number_input("صرف ", value=0.0, key="y_out")
        ok = st.form_submit_button("➕ إضافة غزل وحساب الرصيد", use_container_width=True)
        if ok:
            if sup and code and item:
                ending = opening + inc - out
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,ending]], columns=yarn_cols)
                yarn = pd.concat([yarn, new], ignore_index=True)
                save(yarn, YARN_FILE)
                st.success(f"تمت الإضافة — {item}"); st.rerun()
            else:
                st.warning("اكمل المورد والكود والصنف")
    st.divider()
    st.write("🔍 **اختار الصنف اللي عايز تشوفه — غزل**")
    cats_y = get_cats(yarn)
    show_y = st.selectbox("الصنف", ["الكل — كل الأصناف"] + cats_y, key="filter_yarn", label_visibility="collapsed")
    yarn_show = yarn if show_y == "الكل — كل الأصناف" else yarn[yarn["الصنف"] == show_y]
    hdr = st.columns([1.1,1,1,1,0.9,0.9,0.9,1.1,0.8,0.8])
    for col, t in zip(hdr, ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة","تعديل","حذف"]):
        col.markdown(f"**{t}**")
    st.divider()
    for idx, r in yarn_show.iterrows():
        with st.container(border=True):
            cols = st.columns([1.1,1,1,1,0.9,0.9,0.9,1.1,0.8,0.8])
            cols[0].write(str(r["المورد"]))
            cols[1].write(str(r["الكود"]))
            cols[2].write(str(r["الصنف"]))
            cols[3].write(str(r["اللون"]))
            cols[4].write(f"{float(r['أول المدة']):,.0f}")
            cols[5].write(f"{float(r['وارد']):,.0f}")
            cols[6].write(f"{float(r['صرف']):,.0f}")
            cols[7].write(f"**{float(r['آخر المدة']):,.0f}**")
            if cols[8].button("✏️ تعديل", key=f"ey_{idx}"):
                st.session_state.edit_yarn = int(idx); st.rerun()
            if cols[9].button("🗑️ حذف", key=f"dy_{idx}"):
                yarn = yarn.drop(idx).reset_index(drop=True); save(yarn, YARN_FILE); st.success("تم الحذف"); st.rerun()
    if "edit_yarn" in st.session_state and st.session_state.edit_yarn is not None and st.session_state.edit_yarn in yarn.index:
        ei = st.session_state.edit_yarn; r = yarn.loc[ei]
        st.info(f"بتعدل: {r['الكود']} — {r['الصنف']} — {r['اللون']}")
        with st.form("edit_yarn_form"):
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
            if s1.form_submit_button("💾 حفظ التعديل", use_container_width=True):
                yarn.loc[ei] = [e_sup, e_code, e_item, e_color, float(e_open), float(e_inc), float(e_out), float(e_open+e_inc-e_out)]
                save(yarn, YARN_FILE); st.session_state.edit_yarn = None; st.success("تم التعديل"); st.rerun()
            if s2.form_submit_button("إلغاء", use_container_width=True):
                st.session_state.edit_yarn = None; st.rerun()

# ===== تقارير =====
with tab3:
    st.subheader("📊 تقارير المصنع — اختار التقرير اللي عايز تشوفه")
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
    rcat = r2.selectbox("الصنف", ["الكل — كل الأصناف"]+ac, key="rep_cat")
    rsup = r3.selectbox("المورد", ["الكل — كل الموردين"]+asup, key="rep_sup")
    f = fab.copy() if rtype in ["الكل","قماش فقط"] else pd.DataFrame(columns=fab_cols)
    y = yarn.copy() if rtype in ["الكل","غزل فقط"] else pd.DataFrame(columns=yarn_cols)
    if rcat != "الكل — كل الأصناف":
        f = f[f["الصنف"]==rcat] if not f.empty else f
        y = y[y["الصنف"]==rcat] if not y.empty else y
    if rsup != "الكل — كل الموردين":
        f = f[f["المورد"]==rsup] if not f.empty else f
        y = y[y["المورد"]==rsup] if not y.empty else y
    tf = f["آخر المدة"].sum() if not f.empty else 0
    tr = f["أتواب"].sum() if not f.empty else 0
    ty = y["آخر المدة"].sum() if not y.empty else 0
    st.caption(f"التقرير: {rtype} | الصنف: {rcat} | المورد: {rsup}")
    k1,k2,k3 = st.columns(3)
    k1.metric("🧵 قماش في التقرير (متر)", f"{tf:,.0f}")
    k2.metric("📦 أتواب في التقرير", f"{tr:,.0f}")
    k3.metric("🧶 غزل في التقرير (كيلو)", f"{ty:,.0f}")
    if rtype in ["الكل","قماش فقط"]:
        st.write(f"### تقرير القماش — {rcat}")
        st.dataframe(f, use_container_width=True)
    if rtype in ["الكل","غزل فقط"]:
        st.write(f"### تقرير الغزل — {rcat}")
        st.dataframe(y, use_container_width=True)
