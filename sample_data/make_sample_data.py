"""예제 실행용 샘플 데이터 생성기 (실제 공공데이터 대체)

이 저장소의 예제는 기상자료개방포털·행정안전부에서 직접 내려받은 CSV(`seoul.csv`, `age.csv`,
`gender.csv`)를 필요로 합니다. 데이터는 배포 조건·용량 때문에 저장소에 넣지 않았으므로,
**코드가 제대로 도는지 확인하고 싶은 사람**을 위해 같은 형식의 가상 데이터를 만들어 줍니다.

    python sample_data/make_sample_data.py

만들어지는 파일(각 예제 폴더 안, .gitignore 로 제외됨)
    01-weather-climate-analysis/seoul.csv    서울 일별 기온 1907-10-01 ~ 2025-12-31
    02-population-demographics/age.csv       읍면동별 연령별 인구 (남녀 구분 없음)
    02-population-demographics/gender.csv    읍면동별 연령별 인구 (남녀 구분)

⚠️ 값은 난수로 만든 **가상 데이터**입니다. 분석 결과를 인용하거나 보고에 쓰면 안 됩니다.
   실제 데이터는 각 예제 README 의 '데이터 준비' 절차로 내려받으세요.
"""

from __future__ import annotations

import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEATHER_DIR = ROOT / "01-weather-climate-analysis"
POPULATION_DIR = ROOT / "02-population-demographics"

SEOUL_START = (1907, 10, 1)
SEOUL_END = (2025, 12, 31)

# 실제 내려받은 파일처럼 '이름(행정구역코드)' 형태로 만든다
DONGS = [
    ("서울특별시 종로구 청운효자동", "1111051500", 12500),
    ("서울특별시 성북구 도선동", "1129062000", 10300),
    ("서울특별시 구로구 신도림동", "1153051000", 31500),
    ("서울특별시 강남구 역삼1동", "1168064000", 22700),
    ("부산광역시 부산진구 부전1동", "2623051000", 8600),
    ("대구광역시 중구 성내1동", "2711051000", 5400),
]


def _days(start, end):
    import datetime

    day = datetime.date(*start)
    last = datetime.date(*end)
    while day <= last:
        yield day
        day += datetime.timedelta(days=1)


def make_seoul_csv() -> Path:
    """기온은 위도·계절 곡선 + 난수로 만든다. 결측(빈 문자열)과 극값도 일부 넣는다."""
    random.seed(42)
    path = WEATHER_DIR / "seoul.csv"
    rows = []
    for day in _days(SEOUL_START, SEOUL_END):
        doy = day.timetuple().tm_yday
        # 연평균 12.5℃, 연교차 28℃ 정도의 계절 곡선 (1월 중순 최저)
        import math

        seasonal = 12.5 - 14.0 * math.cos(2 * math.pi * (doy - 15) / 365.25)
        # 장기 온난화 추세를 아주 약하게 반영
        warming = (day.year - 1907) * 0.012
        avg = seasonal + warming + random.gauss(0, 2.2)
        low = avg - abs(random.gauss(4.5, 1.2))
        high = avg + abs(random.gauss(4.8, 1.3))
        # 실제 관측 범위를 넘는 난수가 나오지 않게 자른다 (아래에서 심는 극값이 최고/최저가 되도록)
        low = max(low, -18.6)
        high = min(high, 38.8)
        avg = min(max(avg, low), high)

        # 6·25 전쟁기와 일부 날짜는 기온이 비어 있다(실제 데이터의 결측)
        missing = (1950 <= day.year <= 1953) or random.random() < 0.004
        rows.append([
            day.isoformat(),
            "108",
            "" if missing else f"{avg:.1f}",
            "" if missing else f"{low:.1f}",
            "" if missing else f"{high:.1f}",
        ])

    # 실제 기록과 비슷한 극값 몇 개를 심어 둔다 (예제 결과 확인용)
    for date_str, avg, low, high in [
        ("2018-08-01", "31.8", "26.7", "39.6"),
        ("1994-07-24", "30.2", "25.4", "38.4"),
        ("1927-01-31", "-14.8", "-19.2", "-10.2"),
        ("1981-01-05", "-13.0", "-17.8", "-8.6"),
    ]:
        for row in rows:
            if row[0] == date_str:
                row[2], row[3], row[4] = avg, low, high
                break

    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="cp949", newline="") as f:
        f.write("날짜,지점,평균기온(℃),최저기온(℃),최고기온(℃)\n")
        for row in rows:
            f.write(",".join(row) + "\n")
    return path


def _age_curve(base_population: int, rng: random.Random) -> list[int]:
    """0세~100세 이상 인구수 101개. 한국의 실제 인구 구조처럼 40~50대가 두꺼운 모양."""
    weights = []
    for age in range(101):
        if age < 10:
            w = 0.75
        elif age < 20:
            w = 0.85
        elif age < 30:
            w = 1.05
        elif age < 40:
            w = 1.15
        elif age < 50:
            w = 1.45
        elif age < 60:
            w = 1.55
        elif age < 70:
            w = 1.25
        elif age < 80:
            w = 0.85
        elif age < 90:
            w = 0.40
        else:
            w = 0.12
        weights.append(w * rng.uniform(0.9, 1.1))
    total_weight = sum(weights)
    return [max(0, int(base_population * w / total_weight)) for w in weights]


def _fmt(value: int) -> str:
    """실제 CSV 처럼 천 단위 콤마를 붙인다 ('13,010').

    콤마가 들어간 값은 csv.writer 가 자동으로 따옴표로 감싸 주므로,
    읽는 쪽(csv.reader)에서는 '13,010' 하나의 값으로 들어온다.
    """
    return f"{value:,}"


def make_age_csv() -> Path:
    rng = random.Random(7)
    path = POPULATION_DIR / "age.csv"
    header = ["행정구역", "총인구수", "연령구간인구수"] + [f"{age}세" for age in range(100)] + ["100세 이상"]
    rows = [header]
    for name, code, base in DONGS:
        ages = _age_curve(base, rng)
        total = sum(ages)
        rows.append([f"{name}({code})", _fmt(total), _fmt(total)] + [_fmt(v) for v in ages])

    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="cp949", newline="") as f:
        csv.writer(f).writerows(rows)
    return path


def make_gender_csv() -> Path:
    """남성 101개(row[3:104]) · 여성 총인구(row[104:106]) · 여성 101개(row[106:207]) 구조."""
    rng = random.Random(11)
    path = POPULATION_DIR / "gender.csv"
    header = ["행정구역", "총인구수", "연령구간인구수"]
    header += [f"남성_{age}세" for age in range(100)] + ["남성_100세 이상"]
    header += ["여성_총인구수", "여성_연령구간인구수"]
    header += [f"여성_{age}세" for age in range(100)] + ["여성_100세 이상"]

    rows = [header]

    # '제주특별자치도' 처럼 이름이 여러 행에 걸쳐 검색되는 경우를 재현한다 (break 예제용)
    jeju_towns = [("제주특별자치도 제주시 노형동", "3901052000", 17800),
                  ("제주특별자치도 제주시 이도2동", "3901053000", 15400),
                  ("제주특별자치도 서귀포시 중문동", "3902054000", 6100)]

    regions = [("제주특별자치도", "3900000000", 670000)] + jeju_towns + DONGS

    for name, code, base in regions:
        male = _age_curve(int(base * 0.497), rng)
        female = _age_curve(int(base * 0.503), rng)
        total = sum(male) + sum(female)
        values = [_fmt(total), _fmt(total)]
        values += [_fmt(v) for v in male]
        values += [_fmt(sum(female)), _fmt(sum(female))]
        values += [_fmt(v) for v in female]
        rows.append([f"{name}({code})"] + values)

    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="cp949", newline="") as f:
        csv.writer(f).writerows(rows)
    return path


def main() -> None:
    for maker in (make_seoul_csv, make_age_csv, make_gender_csv):
        path = maker()
        print(f"생성: {path.relative_to(ROOT)}")
    print("\n이제 각 예제 폴더에서 스크립트를 실행해 보세요.")
    print("  cd 01-weather-climate-analysis && python 06_boxplot.py")
    print("  cd 02-population-demographics && python 04_gender_pyramid.py   # 지역 이름 입력: 신도림")


if __name__ == "__main__":
    main()
