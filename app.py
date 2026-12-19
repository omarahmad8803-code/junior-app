import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="JUNIOR - مصنع ملابس أطفالي", layout="wide")
st.title("JUNIOR - مصنع ملابس أطفالي")
st.write("البرنامج بيشتغل عند الكل في نفس الوقت - أي تعديل بيبان للكل")

FAB_FILE = "fabric.csv"
YARN_FILE = "yarn.csv"

fab_cols = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","أتواب","آخر المدة"]
yarn_cols = ["المورد","الكود","الصنف","اللون","أول المدة","وارد","صرف","آخر المدة"]

def load(path, cols):
    if os.path.exists(path):
        try:
            return pd.read_csv(path)
        except:
            return pd.DataFrame(columns=cols)
    return pd.DataFrame(columns=cols)

def save(df, path):
    df.to_csv(path, index=False)

tab1, tab2, tab3 = st.tabs(["أرصدة قماش", "أرصدة غزل", "تقارير"])

with tab1:
    st.subheader("أرصدة قماش")
    fab = load(FAB_FILE, fab_cols)
    with st.form("fab_form"):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد")
        code = c2.text_input("الكود")
        item = c3.text_input("الصنف")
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
                new = pd.DataFrame([[sup,code,item,color,opening,inc,out,rolls,ending]], columns=fab_cols)
                fab = pd.concat([fab, new], ignore_index=True)
                save(fab, FAB_FILE)
                st.success("تمت الإضافة")
            else:
                st.warning("اكمل المورد والكود والصنف")
    st.dataframe(fab, use_container_width=True)
    if not fab.empty:
        idx = st.selectbox("اختار الصف للحذف - قماش", fab.index.tolist(), format_func=lambda i: f"{fab.loc[i,'الكود']} - {fab.loc[i,'الصنف']} - {fab.loc[i,'اللون']}")
        if st.button("حذف الصنف المحدد من القماش"):
            fab = fab.drop(idx).reset_index(drop=True)
            save(fab, FAB_FILE)
            st.rerun()

with tab2:
    st.subheader("أرصدة غزل")
    yarn = load(YARN_FILE, yarn_cols)
    with st.form("yarn_form"):
        c1,c2,c3,c4 = st.columns(4)
        sup = c1.text_input("المورد ", key="y_sup")
        code = c2.text_input("الكود ", key="y_code")
        item = c3.text_input("الصنف ", key="y_item")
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
                st.success("تمت الإضافة")
            else:
                st.warning("اكمل المورد والكود والصنف")
    st.dataframe(yarn, use_container_width=True)
    if not yarn.empty:
        idx = st.selectbox("اختار الصف للحذف - غزل", yarn.index.tolist(), format_func=lambda i: f"{yarn.loc[i,'الكود']} - {yarn.loc[i,'الصنف']} - {yarn.loc[i,'اللون']}", key="del_yarn")
        if st.button("حذف الصنف المحدد من الغزل"):
            yarn = yarn.drop(idx).reset_index(drop=True)
            save(yarn, YARN_FILE)
            st.rerun()

with tab3:
    st.subheader("تقارير المصنع")
    fab = load(FAB_FILE, fab_cols)
    yarn = load(YARN_FILE, yarn_cols)
    total_fab = fab["آخر المدة"].sum() if not fab.empty else 0
    total_rolls = fab["أتواب"].sum() if not fab.empty else 0
    total_yarn = yarn["آخر المدة"].sum() if not yarn.empty else 0
    st.metric("إجمالي القماش (متر)", total_fab)
    st.metric("إجمالي الأتواب", total_rolls)
    st.metric("إجمالي الغزل (كيلو)", total_yarn)
