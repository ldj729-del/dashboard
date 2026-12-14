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

# 핵심 지표 세 개를 나란히 보여 준다
col1, col2, col3 = st.columns(3)
col1.metric("총 매출", f"{df['매출'].sum():,}원")
col2.metric("판매 건수", f"{len(df):,}건")
col3.metric("건당 평균 매출", f"{df['매출'].mean():,.0f}원")

st.subheader("월별 매출")
st.line_chart(df.groupby("월")["매출"].sum())

st.subheader("데이터")
st.dataframe(df)
