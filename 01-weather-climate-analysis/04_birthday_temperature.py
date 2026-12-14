"""04. 매년 돌아오는 2월 14일의 기온 변화

날짜 문자열을 연/월/일로 나눠 특정 날짜만 뽑고, 최고 기온과 최저 기온을 함께 그린다.
출처: https://syoungstory.tistory.com/4
"""

import csv

import matplotlib.pyplot as plt

FILE = "seoul.csv"
ENCODING = "cp949"
MONTH, DAY = "02", "14"
START_YEAR = 1983   # 이 해 이후 데이터만 사용 (관측 방식이 바뀐 시점)

plt.rc("font", family="Malgun Gothic")
plt.rcParams["axes.unicode_minus"] = False


def load_high_low(month=MONTH, day=DAY, start_year=START_YEAR):
    high, low, years = [], [], []

    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)

        for row in data:
            if row[-1] == "" or row[-2] == "":      # 최고·최저 기온이 모두 있어야 한다
                continue

            date = row[0].split("-")                # ['2018', '02', '14']
            if int(date[0]) < start_year:
                continue
            if date[1] == month and date[2] == day:
                years.append(date[0])
                high.append(float(row[-1]))         # 최고 기온
                low.append(float(row[-2]))          # 최저 기온

    return years, high, low


def main():
    years, high, low = load_high_low()
    print(f"{MONTH}월 {DAY}일 데이터 {len(years)}년치: {years[0]}~{years[-1]}")

    plt.figure(figsize=(10, 4), dpi=300)
    plt.title("내 생일의 기온 변화 그래프")
    plt.plot(high, "hotpink", label="high")
    plt.plot(low, "skyblue", label="low")
    plt.xlabel("연도 (1983년 이후)")
    plt.ylabel("기온(℃)")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
