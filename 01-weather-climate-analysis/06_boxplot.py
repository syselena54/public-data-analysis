"""06. 상자 그림(box plot)으로 기온 분포 비교하기

상자 그림은 최솟값, 1/4, 2/4(중앙값), 3/4, 최댓값을 한 번에 보여준다.
- 월별 최고 기온 비교
- 8월의 일별 최고 기온 비교
출처: https://syoungstory.tistory.com/5
"""

import csv

import matplotlib.pyplot as plt

FILE = "seoul.csv"
ENCODING = "cp949"

plt.rc("font", family="Malgun Gothic")
plt.rcParams["axes.unicode_minus"] = False


def load_by_month():
    """월별(1~12월) 최고 기온을 12개의 리스트로 나눠 담는다."""
    buckets = [[] for _ in range(12)]
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if row[-1] == "":
                continue
            month = int(row[0].split("-")[1])
            buckets[month - 1].append(float(row[-1]))
    return buckets


def load_by_day(month="08"):
    """특정 달의 일별(1~31일) 최고 기온을 31개의 리스트로 나눠 담는다."""
    buckets = [[] for _ in range(31)]
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if row[-1] == "":
                continue
            date = row[0].split("-")
            if date[1] != month:
                continue
            buckets[int(date[2]) - 1].append(float(row[-1]))
    return buckets


def main():
    # 1) 월별 상자 그림 - 1월이 가장 춥고 8월이 가장 덥다
    monthly = load_by_month()

    plt.style.use("ggplot")
    plt.figure(figsize=(10, 5), dpi=300)
    plt.boxplot(monthly)
    plt.title("서울 월별 최고 기온")
    plt.xlabel("월")
    plt.ylabel("최고 기온(℃)")
    plt.show()

    # 2) 8월의 일별 상자 그림 - 8월 초가 가장 덥다
    #    showfliers=False 로 이상치 점은 생략
    daily = load_by_day("08")

    plt.style.use("ggplot")
    plt.figure(figsize=(10, 5), dpi=300)
    plt.boxplot(daily, showfliers=False)
    plt.title("서울 8월 일별 최고 기온")
    plt.xlabel("일")
    plt.ylabel("최고 기온(℃)")
    plt.show()

    # 3) 두 값을 한 리스트에 담으면 상자가 나란히, 각각 그리면 하나로 합쳐진다
    january, august = monthly[0], monthly[7]
    plt.boxplot([january, august])
    plt.xticks([1, 2], ["1월", "8월"])   # matplotlib 3.9+ 에서 labels= 가 없어져 xticks 로 통일
    plt.title("1월과 8월 최고 기온 비교")
    plt.show()


if __name__ == "__main__":
    main()
