"""01. 연령별 인구 CSV 읽기

행정안전부 주민등록 인구통계(연령별 인구현황) CSV 를 읽어 구조를 확인하고,
'in' 연산자로 특정 동네의 행만 골라 본다.
출처: https://syoungstory.tistory.com/6
"""

import csv

FILE = "age.csv"
ENCODING = "cp949"


def to_int(value):
    """'13,010' 처럼 콤마가 섞여 있어도 정수로 바꿔 준다."""
    return int(str(value).replace(",", "").strip())


def show_headrows(limit=3):
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        header = next(data)
        print("총", len(header), "개 열")
        print("앞부분:", header[:5], "...", header[-1])
        for count, row in enumerate(data):
            print(row[:5], "...")
            if count >= limit - 1:
                break


def check_in_operator():
    """'A in B' 는 A 가 B 안에 있으면 True."""
    target = "서울특별시 구로구 신도림동(1153051000)"
    print("'신도림' in 지역명 :", "신도림" in target)     # True
    print("'1153'  in 지역명 :", "1153" in target)       # True
    print("'()'    in 지역명 :", "()" in target)         # False


def find_dong(name="신도림"):
    """이름이 포함된 행정구역 행을 찾아 출력한다."""
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if name in row[0]:
                print(row[0], "| 총인구:", row[1])
                print("  0세~10세:", [to_int(v) for v in row[3:14]])
                break


def load_ages(name="신도림"):
    """0세부터 100세 이상까지 인구수를 리스트로 반환한다."""
    result = []
    with open(FILE, "r", encoding=ENCODING) as f:
        data = csv.reader(f)
        next(data)
        for row in data:
            if name in row[0]:
                for value in row[3:]:
                    result.append(to_int(value))
                break
    return result


if __name__ == "__main__":
    show_headrows()
    print()
    check_in_operator()
    print()
    find_dong()

    ages = load_ages()
    print("\n연령별 인구수 (0세부터):", ages[:10], "...")
    print("데이터 개수:", len(ages), "(0세 ~ 100세 이상 = 101개)")
