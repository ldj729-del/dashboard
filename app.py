import pandas as pd
import streamlit as st

st.title("📊 판매 대시보드")

# 엑셀 파일을 읽는다
df = pd.read_excel("data/sales_2026.xlsx")
df["월"] = df["날짜"].dt.month  # 날짜에서 '월'만 뽑는다

# 월별 매출 합계를 선 차트로 보여 준다
st.subheader("월별 매출")
st.line_chart(df.groupby("월")["매출"].sum())
