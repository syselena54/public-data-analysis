"""03. 막대 그래프와 가로 막대 그래프로 인구 구조 보기

plt.bar()   : (막대를 표시할 위치, 막대의 높이) 두 값을 받는다. 두 값의 개수가 같아야 한다.
plt.barh()  : 같은 데이터를 수평 방향으로.
출처: https://syoungstory.tistory.com/6
"""

import csv

import matplotlib.pyplot as plt

FILE = "age.csv"
ENCODING = "cp949"

plt.rc("font", family="Malgun Gothic")
plt.rcParams["axes.unicode_minus"] = False


def to_int(value):
    return int(str(value).replace(",", "").strip())


def load_ages(name="신도림"):
    ages = []
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if name in row[0]:
                for value in row[3:]:
                    ages.append(to_int(value))
                break
    return ages


def main():
    # 기본 사용법: 위치는 range() 로, 높이는 리스트로
    plt.bar(range(6), [1, 2, 3, 5, 6, 7])
    plt.title("bar() 기본")
    plt.show()

    ages = load_ages("신도림")
    if not ages:
        print("'신도림' 지역을 찾지 못했습니다.")
        return

    # 세로 막대
    plt.style.use("ggplot")
    plt.figure(figsize=(10, 4), dpi=300)
    plt.bar(range(len(ages)), ages)
    plt.title("신도림 지역의 연령별 인구")
    plt.xlabel("나이 (0세 ~ 100세 이상)")
    plt.ylabel("인구수")
    plt.show()

    # 가로 막대 - 항목이 많을 때 가독성이 좋다
    plt.style.use("ggplot")
    plt.figure(figsize=(6, 12), dpi=300)
    plt.barh(range(len(ages)), ages)
    plt.title("신도림 지역의 연령별 인구 (가로)")
    plt.xlabel("인구수")
    plt.ylabel("나이 (0세 ~ 100세 이상)")
    plt.show()


if __name__ == "__main__":
    main()
