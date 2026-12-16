import streamlit as st
import pandas as pd
df = pd.DataFrame({
"name": ["小安", "小華", "小美"],
"Math": [85, 72, 91],
"English": [78, 55, 93]
})
st.title("學生資料查詢")
with st.form("search_form"):
    name = st.selectbox("選擇學生", df["name"].tolist())
    submitted = st.form_submit_button("查詢")

if submitted:
    result = df[df["name"] == name]
    st.success("查詢完成！")
    st.dataframe(result)
    average = result[["Math", "English"]].mean(axis=1).iloc[0]
    st.metric("平均分數", round(average, 1))
    st.balloons()
