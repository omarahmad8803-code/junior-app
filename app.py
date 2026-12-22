import streamlit as st

st.set_page_config(page_title="JUNIOR", layout="wide")
st.title("JUNIOR")
st.write("البرنامج رجع واشتغل ✅")

menu = st.sidebar.selectbox("القايمة", ["الرئيسية", "إضافة", "عرض"])

if menu == "الرئيسية":
    st.success("أهلا بيك في برنامج JUNIOR")
    st.info("البرنامج شغال دلوقتي من غير أي لف")
elif menu == "إضافة":
    name = st.text_input("اسم الصنف")
    price = st.number_input("السعر", min_value=0)
    if st.button("حفظ"):
        if name:
            st.success(f"تم حفظ {name} بسعر {price}")
        else:
            st.error("اكتب الاسم الأول")
else:
    st.write("هنا هتظهر الأصناف بتاعتك")
