# 공공데이터 분석 실전 예제 · Public Data Analysis

Python으로 실제 공공데이터를 내려받아 분석하고 시각화한 실습 기록입니다.
기상청 기온 데이터와 행정안전부 주민등록 인구통계를 직접 가공하면서,
"데이터에 질문을 던지고 → 코드로 답을 찾고 → 그래프로 확인한다"는 흐름을 처음부터 끝까지 따라갑니다.

- 블로그 원문: <https://syoungstory.tistory.com>
- 모든 예제는 표준 `csv` 모듈로 파일을 읽고 `matplotlib`으로 시각화합니다.

## 사용 기술

| 구분 | 내용 |
| --- | --- |
| Language | Python 3 |
| Data | `csv` (표준 라이브러리), pandas |
| Visualization | matplotlib, NumPy |
| 환경 | Jupyter Notebook (Anaconda) |

> 실습 코드는 라이브러리 동작을 눈으로 확인하기 위해 표준 `csv` 모듈을 사용합니다.
> 같은 데이터를 pandas로 다루는 방법은 [`python-data-study-notes`](https://github.com/syselena54/python-data-study-notes) 저장소에 정리해 두었습니다.

## 프로젝트 목차

| # | 프로젝트 | 사용 데이터 | 다루는 내용 | 원문 |
| --- | --- | --- | --- | --- |
| 01 | [기상청 기후분석](01-weather-climate-analysis/) | 기상자료개방포털 · 서울 일별 기온 (1907~) | CSV 읽기, 결측치 처리, 최고기온 탐색, 선·히스토그램·상자그림 | [1편](https://syoungstory.tistory.com/4) · [2편](https://syoungstory.tistory.com/5) |
| 02 | [주민등록 인구통계](02-population-demographics/) | 행정안전부 · 읍면동별 연령별 인구현황 | 인구 구조 분석, 인구 피라미드, 파이·막대·산점도·버블차트 | [1편](https://syoungstory.tistory.com/6) · [2편](https://syoungstory.tistory.com/7) |

### 01. 기상청 기후분석

서울의 100년이 넘는 일별 기온 기록을 읽어, "가장 더웠던 날은 언제인가", "8월의 기온은 어떻게 분포하는가" 같은
질문에 데이터로 답합니다. 결측값(빈 문자열) 처리와 리스트 인덱싱, 날짜 문자열 분리가 핵심입니다.

### 02. 주민등록 인구통계

전국 읍면동의 0세~100세 이상 연령별 인구를 읽어, 특정 동네의 인구 구조를 꺾은선·막대·인구 피라미드로 그립니다.
`'신도림' in row[0]` 같은 `in` 연산자 활용과, 같은 이름이 여러 행에 걸쳐 잡힐 때의 `break` 처리까지 다룹니다.

## 폴더 구조

```
public-data-analysis/
├── README.md
├── requirements.txt
├── 01-weather-climate-analysis/
│   ├── README.md
│   ├── 01_read_csv.py            # CSV 읽기 / 헤더 분리
│   ├── 02_find_max_temperature.py # 최고 기온이었던 날 찾기
│   ├── 03_plot_basics.py          # 선 그래프 기본 + 8월 데이터
│   ├── 04_birthday_temperature.py # 매년 2월 14일 최고·최저 기온
│   ├── 05_histogram.py            # 히스토그램으로 분포 보기
│   └── 06_boxplot.py              # 월별·일별 상자 그림
└── 02-population-demographics/
    ├── README.md
    ├── 01_read_age_csv.py         # 연령별 인구 CSV 읽기
    ├── 02_population_structure.py # 읍면동 인구 구조 꺾은선 그래프
    ├── 03_population_bar.py       # 막대·가로 막대 그래프
    ├── 04_gender_pyramid.py       # 남녀 인구 피라미드(항아리 그래프)
    ├── 05_gender_pie.py           # 성별 비율 파이 차트
    └── 06_gender_scatter_bubble.py # 산점도 · 버블 차트
```

## 실행 방법

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

각 프로젝트 폴더의 `README.md`에 있는 안내대로 CSV 파일을 같은 폴더에 내려받은 뒤 스크립트를 실행합니다.

```bash
cd 01-weather-climate-analysis
python 02_find_max_temperature.py
```

> 한글 그래프 제목을 쓰는 스크립트는 Windows 기준 `Malgun Gothic` 폰트를 지정합니다.
> macOS에서는 `AppleGothic`, Linux에서는 `NanumGothic` 등 설치된 한글 폰트 이름으로 바꿔 주세요.

## 데이터 출처

- 기상자료개방포털 <https://data.kma.go.kr> — 기후통계분석 > 통계분석 > 조건별통계
- 행정안전부 주민등록 인구통계 <https://www.mois.go.kr> — 정책자료 > 통계 > 주민등록 인구통계 > 연령별 인구현황
- 공공데이터포털 <https://www.data.go.kr>

## 메모

- 예제 코드는 블로그에 정리한 실습 흐름을 그대로 따르되, 오탈자와 인덱스 오류를 바로잡아 실행되도록 다듬었습니다.
- 데이터 파일(`seoul.csv`, `age.csv`, `gender.csv`)은 용량과 배포 조건 때문에 저장소에 포함하지 않았습니다. 위 출처에서 직접 내려받아 주세요.

---

원문 블로그: <https://syoungstory.tistory.com>
