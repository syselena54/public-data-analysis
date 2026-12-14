"""02. 기상 관측 이래 서울의 최고 기온이 가장 높았던 날은?

'탐색'과 '비교'의 과정:
  1) 기준값(max_temp)을 아주 작은 값으로 둔다
  2) 새 값을 기준값과 비교한다
  3) 더 큰 값이 나오면 기준값과 날짜를 갱신한다

출처: https://syoungstory.tistory.com/4
"""

import csv

FILE = "seoul.csv"
ENCODING = "cp949"


def find_max_temperature():
    max_temp = -999.0   # 지금까지의 최고 기온
    max_date = ""       # 그 날짜 (문자열이므로 빈 문자열로 초기화)

    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)                       # 헤더 건너뛰기

        for row in data:
            if row[-1] == "":            # 결측값(빈 문자열)은 건너뛴다
                continue
            temp = float(row[-1])        # 최고 기온은 마지막 열

            if max_temp < temp:
                max_date = row[0]
                max_temp = temp

    print(
        "기상 관측 이래 서울의 최고 기온이 가장 높았던 날은",
        max_date + "로,",
        max_temp,
        "도 였습니다.",
    )


def find_max_temperature_all_columns():
    """연습: 평균/최저/최고 기온을 각각 훑어 최댓값을 구해 본다."""
    targets = {2: "평균기온", 3: "최저기온", 4: "최고기온"}
    best = {idx: (-999.0, "") for idx in targets}

    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            for idx in targets:
                if row[idx] == "":
                    continue
                value = float(row[idx])
                if best[idx][0] < value:
                    best[idx] = (value, row[0])

    for idx, name in targets.items():
        value, date = best[idx]
        print(f"{name} 최댓값: {value}℃ ({date})")


if __name__ == "__main__":
    find_max_temperature()
