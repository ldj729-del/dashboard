import pandas as pd
import streamlit as st

st.title("📊 판매 대시보드")

# 사용자가 화면에서 엑셀 파일을 올린다
uploaded = st.file_uploader("판매 데이터 엑셀 파일을 올려 주세요", type=["xlsx"])
if uploaded is None:
    st.info("엑셀 파일을 올리면 대시보드가 나타납니다.")
    st.stop()  # 파일이 없으면 여기서 멈춘다

df = pd.read_excel(uploaded)
df["월"] = df["날짜"].dt.month

st.subheader("월별 매출")
st.line_chart(df.groupby("월")["매출"].sum())

st.subheader("데이터")
st.dataframe(df)
