"""05. 남녀 인구 비율을 파이 차트로

인구 피라미드에서는 "어느 성별이 더 많은지"가 한눈에 보이지 않는다.
비율을 볼 때는 pie() 가 낫다.
출처: https://syoungstory.tistory.com/7
"""

import csv

import matplotlib.pyplot as plt

FILE = "gender.csv"
ENCODING = "cp949"

plt.rc("font", family="Malgun Gothic")
plt.rcParams["axes.unicode_minus"] = False


def to_int(value):
    return int(str(value).replace(",", "").strip())


def load_totals(name):
    """0세~100세 이상 남녀 인구수를 각각 누적해 합계를 구한다."""
    male_total = female_total = 0
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if name in row[0]:
                for i in range(3, 104):          # 남성 101개
                    male_total += to_int(row[i])
                for i in range(106, 207):        # 여성 101개
                    female_total += to_int(row[i])
                break
    return male_total, female_total


def main():
    # pie() 기본 - axis('equal') 을 주지 않으면 원이 찌그러질 수 있다
    plt.axis("equal")
    plt.pie([10, 20])
    plt.show()

    # 혈액형 비율 예제 - labels, autopct, explode, colors
    size = [2441, 2312, 1031, 1233]
    label = ["A형", "B형", "AB형", "O형"]
    color = ["darkmagenta", "deeppink", "hotpink", "pink"]

    plt.axis("equal")
    plt.pie(size, labels=label, autopct="%.1f%%", explode=(0, 0, 0.1, 0), colors=color)
    plt.legend()
    plt.title("혈액형 비율")
    plt.show()

    # 실제 데이터에 적용
    name = input("찾고 싶은 지역의 이름을 알려주세요 : ").strip()
    male_total, female_total = load_totals(name)

    if male_total + female_total == 0:
        print(f"'{name}' 이(가) 포함된 지역을 찾지 못했습니다.")
        return

    print(f"{name} 남성 {male_total:,}명 / 여성 {female_total:,}명")

    plt.figure(figsize=(6, 6), dpi=300)
    plt.axis("equal")
    plt.pie(
        [male_total, female_total],
        labels=["남", "여"],
        autopct="%.1f%%",
        colors=["crimson", "darkcyan"],
        startangle=90,
    )
    plt.title(name + " 지역의 남녀 성별 비율")
    plt.show()


if __name__ == "__main__":
    main()
