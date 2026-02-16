import streamlit as st
import json


st.title('Dashboard')


uploaded_file = st.file_uploader("یک فایل متنی آپلود کن")

if uploaded_file is not None:
    content = uploaded_file.read().decode("utf-8")
    with st.expander("نمایش محتویات فایل"):
        try:
            data = json.loads(content)
            st.json(data)
        except json.JSONDecodeError:
            st.error("فایل آپلود شده یک فایل JSON معتبر نیست.")