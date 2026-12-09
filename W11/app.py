import streamlit as st

import streamlit as st
import pandas as pd
 
scores = pd.DataFrame({
"name": ["小安", "小華", "小美", "小傑"],
"Math": [85, 58, 92, 65]
})
total = len(scores)
average = scores["Math"].mean()
highest = scores["Math"].max()
st.title("簡易成績 Dashboard")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("學生人數", total)
with col2:
    st.metric("平均分數", round(average, 1))
with col3:
    st.metric("最高分", highest)
with col4:
    st.metric("最低分", scores["Math"].min())
