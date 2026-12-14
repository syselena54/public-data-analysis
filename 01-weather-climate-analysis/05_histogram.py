"""05. 히스토그램으로 기온 분포 보기

히스토그램은 자료의 분포를 막대로 나타낸다. 막대의 높이는 그 구간의 빈도다.
- 전체 기온 / 8월 / 1월 / 1월과 8월 비교
출처: https://syoungstory.tistory.com/5
"""

import csv
import random

import matplotlib.pyplot as plt

FILE = "seoul.csv"
ENCODING = "cp949"

plt.rc("font", family="Malgun Gothic")
plt.rcParams["axes.unicode_minus"] = False


def load_temperatures(months=None):
    """최고 기온을 모은다. months 를 주면 그 달들만."""
    result = []
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if row[-1] == "":
                continue
            month = row[0].split("-")[1]
            if months is not None and month not in months:
                continue
            result.append(float(row[-1]))
    return result


def dice_simulation(times=100):
    """주사위를 times 번 던진 결과. 횟수가 늘수록 균등해진다."""
    return [random.randint(1, 6) for _ in range(times)]


def main():
    # 1) 히스토그램 기본 - 주사위
    plt.hist([1, 1, 2, 3, 4, 5, 6, 6, 7, 8, 10])
    plt.title("히스토그램 기본")
    plt.show()

    plt.hist(dice_simulation(1000), bins=6)
    plt.title("주사위 1000번 (bins=6)")
    plt.show()

    # 2) 전체 기온 분포 - 겨울과 여름 두 봉우리가 보인다
    all_temps = load_temperatures()
    plt.figure(figsize=(10, 4), dpi=300)
    plt.hist(all_temps, bins=100, color="r")
    plt.title("서울 최고 기온 분포 (전체)")
    plt.xlabel("최고 기온(℃)")
    plt.ylabel("빈도")
    plt.show()

    # 3) 8월만
    august = load_temperatures(months={"08"})
    plt.figure(figsize=(10, 4), dpi=300)
    plt.hist(august, bins=100, color="r")
    plt.title("서울 8월 최고 기온 분포")
    plt.xlabel("최고 기온(℃)")
    plt.show()

    # 4) 1월과 8월을 한 화면에 - 분포가 확실히 갈린다
    january = load_temperatures(months={"01"})
    plt.figure(figsize=(10, 4), dpi=300)
    plt.hist(august, bins=100, color="r", label="Aug")
    plt.hist(january, bins=100, color="b", label="Jan")
    plt.title("1월과 8월의 최고 기온 분포")
    plt.xlabel("최고 기온(℃)")
    plt.ylabel("빈도")
    plt.legend()
    plt.show()

    print("8월 데이터:", len(august), "개 / 1월 데이터:", len(january), "개")


if __name__ == "__main__":
    main()
