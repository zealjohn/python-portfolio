import streamlit as st
import pandas as pd

################################################
#建立一個包含班級、國文、英文和數學成績的 DataFrame
################################################
df = pd.DataFrame({
    "class_name": ["101", "102", "102", "103"],
    "Chinese": [85, 78, 92, 66],
    "English": [90, 82, 88, 70],
    "Math": [76, 88, 95, 60]
})

################################################
#選擇班級和科目
################################################
class_choice = st.sidebar.selectbox(
    "選擇班級", ["全部", "101", "102", "103"    ]
)
subject_names = {
    "國文": "Chinese", "英文": "English", "數學": "Math"
}
subject_choice = st.sidebar.selectbox(
    "選擇分析科目", ["國文", "英文", "數學"]
)
score_column = subject_names[subject_choice]
if class_choice == "全部":
    filtered_df = df.copy()
else:
    filtered_df = df[df["class_name"] == class_choice].copy()

################################################
#互動介面顯示統計數據
################################################
total_students = len(filtered_df)
if total_students > 0:
    average_score = filtered_df[score_column].mean()
    highest_score = filtered_df[score_column].max()
    lowest_score = filtered_df[score_column].min()
else:
    average_score = 0
    highest_score = 0
    lowest_score = 0
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("學生人數", total_students)
with col2:
    st.metric(f"{subject_choice}平均分數", round(average_score, 1))
with col3:
    st.metric("最高分", highest_score)
with col4:
    st.metric("最低分", lowest_score)

################################################
#繪製各科目平均分數的長條圖
################################################
score_columns = ["Chinese", "English", "Math"]
subject_average = (
filtered_df[score_columns]
.mean()
.rename(
index={"Chinese": "國文", "English": "英文", "Math": "數學"}
)
.rename_axis("科目")
.reset_index(name="平均分數")
)
st.bar_chart(subject_average, x="科目", y="平均分數")


################################################
#繪製分數區間分布的長條圖
################################################
score_range = pd.cut(
filtered_df[score_column],
bins=[-1, 59, 69, 79, 89, 100],
labels=["未滿60", "60-69", "70-79", "80-89", "90-100"]
)
distribution = (
score_range
.value_counts(sort=False)
.rename_axis("分數區間")
.reset_index(name="人數")
)
st.bar_chart(
distribution,
x="分數區間",
y="人數"
)
