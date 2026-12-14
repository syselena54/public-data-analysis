"""02. 우리 동네 인구 구조를 꺾은선 그래프로

0세부터 100세 이상까지의 인구수를 순서대로 그리면 그 동네의 인구 구조가 보인다.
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


def load_ages(name):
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
    name = input("인구 구조가 알고 싶은 지역의 이름(읍면동 단위)을 입력해주세요 : ").strip()
    ages = load_ages(name)

    if not ages:
        print(f"'{name}' 이(가) 포함된 지역을 찾지 못했습니다.")
        return

    plt.style.use("ggplot")
    plt.figure(figsize=(10, 5), dpi=300)
    plt.title(name + " 지역의 인구 구조")
    plt.plot(ages)
    plt.xlabel("나이 (0세 ~ 100세 이상)")
    plt.ylabel("인구수")
    plt.show()


if __name__ == "__main__":
    main()
