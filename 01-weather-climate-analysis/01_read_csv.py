"""01. CSV 파일 읽기 - 헤더 분리와 한 줄씩 출력

기상자료개방포털에서 내려받은 seoul.csv 를 표준 csv 모듈로 읽는다.
출처: https://syoungstory.tistory.com/4
"""

import csv

FILE = "seoul.csv"
ENCODING = "cp949"   # Windows 한글 인코딩. utf-8 로 저장했다면 "utf-8" 로 바꾼다.


def read_rows():
    """헤더를 분리하고 나머지 데이터 행을 한 줄씩 출력한다."""
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f, delimiter=",")   # 콤마 기준으로 분리
        header = next(data)                   # 첫 행은 헤더. next()가 탐색 위치를 다음 행으로 옮긴다.
        print("헤더:", header)

        for count, row in enumerate(data):
            print(row)
            if count >= 4:                    # 예시이므로 5줄만 보여준다
                break

        print("\n헤더를 next()로 빼갔기 때문에 첫 데이터 행부터 출력된다.")


def read_all_without_header():
    """헤더를 따로 빼지 않고 전체를 한 번에 확인한다."""
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        for row in data:
            print(row)


if __name__ == "__main__":
    read_rows()
