"""04. 남녀 인구 피라미드(항아리 모양) 그래프

남성 인구를 음수로 바꿔 barh() 로 그리면 좌우 대칭인 인구 피라미드가 된다.
'제주특별자치도' 처럼 여러 행이 걸리는 이름은 break 로 첫 행에서 멈춰야 한다.
출처: https://syoungstory.tistory.com/6 · https://syoungstory.tistory.com/7
"""

import csv

import matplotlib.pyplot as plt

FILE = "gender.csv"
ENCODING = "cp949"

plt.rc("font", family="Malgun Gothic")
plt.rcParams["axes.unicode_minus"] = False


def to_int(value):
    return int(str(value).replace(",", "").strip())


def load_gender(name):
    """남성은 음수, 여성은 양수로 0세~100세 이상 인구수를 반환한다."""
    male, female = [], []
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if name in row[0]:
                for value in row[3:104]:      # 남성 0세 ~ 100세 이상
                    male.append(-to_int(value))
                for value in row[106:207]:    # 여성 0세 ~ 100세 이상
                    female.append(to_int(value))
                break                          # 첫 번째로 일치한 행에서 반복 종료
    return male, female


def main():
    name = input("찾고 싶은 지역의 이름을 알려주세요 : ").strip()
    male, female = load_gender(name)

    if not male:
        print(f"'{name}' 이(가) 포함된 지역을 찾지 못했습니다.")
        return

    print("남성 데이터:", len(male), "개 / 여성 데이터:", len(female), "개")

    if len(male) != len(female):
        print("남녀 데이터 개수가 다릅니다. 이름을 더 구체적으로 입력해 보세요.")
        return

    plt.style.use("ggplot")
    plt.figure(figsize=(10, 5), dpi=300)
    plt.title(name + " 지역의 남녀 성별 인구 분포")
    plt.barh(range(len(male)), male, label="남성")
    plt.barh(range(len(female)), female, label="여성")
    plt.xlabel("인구수")
    plt.ylabel("나이 (0세 ~ 100세 이상)")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
