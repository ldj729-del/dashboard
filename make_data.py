# 6장 교재처럼 연습용 가짜 판매 데이터를 만든다 (6장 파일이 없을 때만 사용)
import random
from datetime import date, timedelta

import pandas as pd

random.seed(42)  # 매번 같은 데이터가 나오도록 고정

regions = ["서울", "부산", "대구", "인천", "광주"]
products = {
    "무선 이어폰": 89000, "블루투스 스피커": 59000, "스마트워치": 199000,
    "보조배터리": 29000, "USB 충전기": 15000, "노트북 거치대": 35000,
    "무선 마우스": 25000, "기계식 키보드": 79000, "웹캠": 49000,
    "USB 허브": 22000, "휴대폰 케이스": 12000, "액정 보호 필름": 9000,
    "태블릿 펜": 69000, "외장 SSD": 129000, "HDMI 케이블": 8000,
    "마우스 패드": 7000, "모니터 받침대": 39000, "충전 케이블": 6000,
    "스마트 태그": 33000, "게이밍 헤드셋": 99000,
}

rows = []
start = date(2026, 1, 1)
for _ in range(1000):
    day = start + timedelta(days=random.randint(0, 180))  # 1월 1일 ~ 6월 30일
    name = random.choice(list(products))
    quantity = random.randint(1, 10)
    price = products[name]
    rows.append({"날짜": day, "지역": random.choice(regions), "상품": name,
                 "수량": quantity, "단가": price, "매출": quantity * price})

df = pd.DataFrame(rows).sort_values("날짜")
df["날짜"] = pd.to_datetime(df["날짜"])
df.to_excel("data/sales_2026.xlsx", index=False)
print(f"{len(df)}건의 판매 데이터를 data/sales_2026.xlsx에 저장했습니다.")
