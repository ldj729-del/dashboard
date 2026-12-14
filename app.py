import pandas as pd
import streamlit as st

st.set_page_config(page_title="판매 대시보드", layout="wide")
st.title("📊 판매 대시보드")

# 1. 엑셀 파일 올리기
uploaded = st.file_uploader("판매 데이터 엑셀 파일을 올려 주세요", type=["xlsx"])
if uploaded is None:
    st.info("엑셀 파일을 올리면 대시보드가 나타납니다.")
    st.stop()  # 파일이 없으면 여기서 멈춘다

df = pd.read_excel(uploaded)
df["월"] = df["날짜"].dt.month

# 2. 사이드바 필터
st.sidebar.header("필터")
regions = st.sidebar.multiselect(
    "지역", options=sorted(df["지역"].unique()), default=sorted(df["지역"].unique())
)
months = st.sidebar.slider("기간(월)", min_value=1, max_value=12, value=(1, 6))

# 고른 지역과 기간에 맞는 행만 남긴다
filtered = df[df["지역"].isin(regions) & df["월"].between(months[0], months[1])]

# 3. 핵심 지표
col1, col2, col3 = st.columns(3)
col1.metric("총 매출", f"{filtered['매출'].sum():,}원")
col2.metric("판매 건수", f"{len(filtered):,}건")
col3.metric("건당 평균 매출", f"{filtered['매출'].mean():,.0f}원" if len(filtered) else "-")

# 4. 차트
left, right = st.columns(2)
with left:
    st.subheader("월별 매출")
    st.line_chart(filtered.groupby("월")["매출"].sum())
with right:
    st.subheader("지역별 매출")
    st.bar_chart(filtered.groupby("지역")["매출"].sum())

st.subheader("매출 상위 10개 상품")
top10 = filtered.groupby("상품")["매출"].sum().sort_values(ascending=False).head(10)
st.bar_chart(top10, horizontal=True)

# 5. 원본 표 (접어 두기)
with st.expander("데이터 보기"):
    st.dataframe(filtered, width="stretch")
