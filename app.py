import pandas as pd
import streamlit as st

st.set_page_config(page_title="판매 대시보드", page_icon="📊", layout="wide")

# 꼭 있어야 하는 열 이름 (6장 판매 데이터 형식)
REQUIRED_COLUMNS = ["날짜", "지역", "상품", "수량", "단가", "매출"]


def korean_won(amount):
    """큰 금액을 '3억 2,843만 원'처럼 읽기 쉽게 바꾼다."""
    amount = int(round(amount))
    eok = amount // 100_000_000              # 억 단위
    man = (amount % 100_000_000) // 10_000   # 만 단위
    if eok and man:
        return f"{eok}억 {man:,}만 원"
    if eok:
        return f"{eok}억 원"
    if man:
        return f"{man:,}만 원"
    return f"{amount:,}원"


st.title("📊 판매 대시보드")
st.caption("엑셀 판매 데이터를 올리고, 왼쪽에서 지역과 기간을 골라 보세요.")

# 1. 엑셀 파일 올리기
uploaded = st.file_uploader("판매 데이터 엑셀 파일을 올려 주세요", type=["xlsx"])
if uploaded is None:
    st.info("엑셀 파일을 올리면 대시보드가 나타납니다.")
    st.stop()  # 파일이 없으면 여기서 멈춘다

df = pd.read_excel(uploaded)

# 엉뚱한 파일을 올렸을 때: 필요한 열이 없으면 안내하고 멈춘다
missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
if missing:
    st.error(f"이 파일에는 {', '.join(missing)} 열이 없습니다. 6장의 판매 데이터 형식의 파일을 올려 주세요.")
    st.stop()

df["날짜"] = pd.to_datetime(df["날짜"])
df["월"] = df["날짜"].dt.month

# 2. 사이드바 필터
st.sidebar.header("필터")
all_regions = sorted(df["지역"].unique())
regions = st.sidebar.multiselect("지역", options=all_regions, default=all_regions)
months = st.sidebar.slider("기간(월)", min_value=1, max_value=12, value=(1, 6))

# 지역을 하나도 고르지 않았을 때 안내하고 멈춘다
if not regions:
    st.warning("지역을 하나 이상 선택하세요.")
    st.stop()

# 고른 지역과 기간에 맞는 행만 남긴다
filtered = df[df["지역"].isin(regions) & df["월"].between(months[0], months[1])]

if filtered.empty:
    st.warning("고른 조건에 맞는 판매 데이터가 없습니다. 기간을 바꿔 보세요.")
    st.stop()

# 3. 핵심 지표 (마우스를 올리면 정확한 원 단위 금액이 보인다)
col1, col2, col3 = st.columns(3)
col1.metric("총 매출", korean_won(filtered["매출"].sum()), border=True,
            help=f"{filtered['매출'].sum():,}원")
col2.metric("판매 건수", f"{len(filtered):,}건", border=True)
col3.metric("건당 평균 매출", f"{filtered['매출'].mean():,.0f}원", border=True)

# 4. 차트
left, right = st.columns(2)
with left:
    st.subheader("월별 매출")
    monthly = filtered.groupby("월", as_index=False)["매출"].sum()
    if len(monthly) == 1:
        # 한 달만 고르면 선을 그릴 수 없으니 막대로 보여 준다
        monthly["월"] = monthly["월"].astype(str) + "월"   # 1 → "1월"
        st.bar_chart(monthly, x="월", y="매출", x_label="월", y_label="매출(원)")
    else:
        st.line_chart(monthly, x="월", y="매출", x_label="월", y_label="매출(원)")
with right:
    st.subheader("지역별 매출")
    by_region = filtered.groupby("지역", as_index=False)["매출"].sum()
    # sort="-매출": 매출이 큰 지역부터 보여 준다
    st.bar_chart(by_region, x="지역", y="매출", sort="-매출", x_label="지역", y_label="매출(원)")

st.subheader("매출 상위 10개 상품")
top10 = (filtered.groupby("상품", as_index=False)["매출"].sum()
         .sort_values("매출", ascending=False).head(10))
st.bar_chart(top10, x="상품", y="매출", horizontal=True, sort="-매출",
             x_label="", y_label="매출(원)")

# 5. 원본 표 (접어 두기)
with st.expander("데이터 보기"):
    st.dataframe(filtered.drop(columns="월"), width="stretch", hide_index=True)
