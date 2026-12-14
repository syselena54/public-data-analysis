"""03. 기온 데이터를 선 그래프로 나타내기

plt.plot() 의 기본 사용법과, figsize / dpi 로 그래프 크기를 조절하는 방법.
마지막에는 8월 데이터만 골라 다시 그려 본다.
출처: https://syoungstory.tistory.com/4
"""

import csv

import matplotlib.pyplot as plt

FILE = "seoul.csv"
ENCODING = "cp949"

plt.rc("font", family="Malgun Gothic")       # 한글 폰트 (macOS: AppleGothic)
plt.rcParams["axes.unicode_minus"] = False   # 마이너스 기호 깨짐 방지


def load_high_temperatures(month=None):
    """최고 기온을 리스트로 모은다. month 를 주면 그 달만 모은다."""
    result = []
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if row[-1] == "":
                continue
            if month is not None and row[0].split("-")[1] != month:
                continue
            result.append(float(row[-1]))
    return result


def plot_basics():
    """plot() 에 리스트 하나만 주면 y 값이 되고, x 는 0부터 자동으로 채워진다."""
    plt.plot([10, 20, 30, 40])
    plt.title("y 값만 준 그래프")
    plt.show()

    plt.plot([1, 2, 3, 4], [12, 43, 25, 15])
    plt.title("x, y 값을 준 그래프")
    plt.show()


def main():
    result = load_high_temperatures()
    print("최고 기온 데이터 개수:", len(result))

    # 전체 기간: 너무 뭉쳐 보이므로 가로로 길게, dpi 를 높여 선명하게
    plt.figure(figsize=(10, 2), dpi=300)
    plt.plot(result, "r")
    plt.title("서울 최고 기온 전체")
    plt.show()

    # 8월만 추출 - 날짜 문자열을 '-' 로 나눠 두 번째 값이 월
    august = load_high_temperatures(month="08")
    print("8월 최고 기온 데이터 개수:", len(august))

    plt.figure(figsize=(10, 3), dpi=300)
    plt.plot(august, "hotpink")
    plt.title("서울 8월 최고 기온")
    plt.xlabel("8월 데이터 순서")
    plt.ylabel("최고 기온(℃)")
    plt.show()


if __name__ == "__main__":
    main()
