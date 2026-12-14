"""06. 산점도와 버블 차트로 남녀 인구 비교하기

x 축에 남성 인구, y 축에 여성 인구를 놓으면 연령대별 남녀 인구의 관계가 보인다.
점의 크기(s), 색(c), 투명도(alpha), 컬러맵(cmap)을 더하면 버블 차트가 된다.
출처: https://syoungstory.tistory.com/7
"""

import csv
import math
import random

import matplotlib.pyplot as plt

FILE = "gender.csv"
ENCODING = "cp949"

plt.rc("font", family="Malgun Gothic")
plt.rcParams["axes.unicode_minus"] = False


def to_int(value):
    return int(str(value).replace(",", "").strip())


def load_gender(name):
    male, female, size = [], [], []
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if name in row[0]:
                for i in range(3, 104):
                    m = to_int(row[i])
                    fm = to_int(row[i + 103])
                    male.append(m)
                    female.append(fm)
                    size.append(math.sqrt(m + fm))   # 점 크기는 인구 합의 제곱근으로 완만하게
                break
    return male, female, size


def scatter_basics():
    plt.style.use("ggplot")

    plt.scatter([1, 2, 3, 4], [10, 30, 20, 40])
    plt.title("scatter() 기본")
    plt.show()

    plt.scatter([1, 2, 3, 4], [10, 30, 20, 40], s=[30, 60, 90, 120],
                c=["red", "blue", "green", "gold"])
    plt.title("크기와 색 지정")
    plt.show()

    plt.scatter([1, 2, 3, 4], [10, 30, 20, 40], s=[30, 60, 90, 120],
                c=range(4), cmap="jet")
    plt.colorbar()
    plt.title("컬러맵 + 컬러바")
    plt.show()

    # 무작위 점 100개 - 겹치는 점은 alpha 로 해결
    x = [random.randint(50, 100) for _ in range(100)]
    y = [random.randint(50, 100) for _ in range(100)]
    s = [random.randint(10, 100) for _ in range(100)]

    plt.scatter(x, y, s=s, c=s, cmap="jet", alpha=0.7)
    plt.colorbar()
    plt.title("랜덤 버블 차트")
    plt.show()


def main():
    scatter_basics()

    name = input("궁금한 동네를 입력해주세요 : ").strip()
    male, female, size = load_gender(name)

    if not male:
        print(f"'{name}' 이(가) 포함된 지역을 찾지 못했습니다.")
        return

    plt.style.use("ggplot")
    plt.figure(figsize=(10, 6), dpi=300)
    plt.title(name + " 지역의 성별 인구 그래프")
    plt.scatter(male, female, s=[v * 4 for v in size], c=range(len(male)),
                alpha=0.5, cmap="jet", edgecolors="gray")
    plt.colorbar(label="나이 (어릴수록 진한 색)")
    plt.plot(range(max(male)), range(max(male)), "g")   # 남녀 인구가 같은 기준선
    plt.xlabel("남성 인구 수")
    plt.ylabel("여성 인구 수")
    plt.show()


if __name__ == "__main__":
    main()
