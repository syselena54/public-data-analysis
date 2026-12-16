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

## 결과 미리보기

티스토리 원문 1·2편의 실행 화면과 결과 그래프를 각 프로젝트 폴더의 `images/` 에 옮겨 두었고,
각 프로젝트 `README.md` 의 **원문 이미지 갤러리** 절에서 화면 설명과 함께 볼 수 있습니다.

| 기상청 기후분석 | 주민등록 인구통계 |
| --- | --- |
| ![서울 월별 최고기온 상자그림](01-weather-climate-analysis/images/post05-13-boxplot-monthly.png) | ![도선동 지역의 남녀 성별 인구 분포](02-population-demographics/images/post06-16-dosun-pyramid.png) |
| 월별 최고기온 상자그림 — 1월이 가장 춥고 8월이 가장 덥다 | 도선동 남녀 인구 피라미드 — 남성(왼쪽)과 여성(오른쪽)을 연령별로 비교 |
| ![내 생일의 기온 변화 그래프](01-weather-climate-analysis/images/post04-18-birthday-graph.png) | ![제주특별자치도 지역의 성별 인구 그래프](02-population-demographics/images/post07-20-jeju-bubble-final.png) |
| 1983년 이후 2월 14일 최고·최저기온 | 제주특별자치도 연령별 남녀 인구 — 점 크기=인구, 색=나이 |

## 폴더 구조

```
public-data-analysis/
├── README.md
├── requirements.txt
├── sample_data/
│   └── make_sample_data.py       # 예제 실행용 가상 데이터 생성기 (형식은 실제 다운로드 파일과 동일)
├── 01-weather-climate-analysis/
│   ├── README.md
│   ├── images/                    # 원문 1·2편 실행 화면·그래프 33장
│   ├── 01_read_csv.py            # CSV 읽기 / 헤더 분리
│   ├── 02_find_max_temperature.py # 최고 기온이었던 날 찾기
│   ├── 03_plot_basics.py          # 선 그래프 기본 + 8월 데이터
│   ├── 04_birthday_temperature.py # 매년 2월 14일 최고·최저 기온
│   ├── 05_histogram.py            # 히스토그램으로 분포 보기
│   └── 06_boxplot.py              # 월별·일별 상자 그림
└── 02-population-demographics/
    ├── README.md
    ├── images/                    # 원문 1·2편 실행 화면·그래프 36장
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

### 방법 1 — 실제 공공데이터로 실행 (권장)

각 프로젝트 폴더의 `README.md`에 있는 안내대로 CSV 파일을 같은 폴더에 내려받은 뒤 스크립트를 실행합니다.

```bash
cd 01-weather-climate-analysis
python 02_find_max_temperature.py
```

> 한글 그래프 제목을 쓰는 스크립트는 Windows 기준 `Malgun Gothic` 폰트를 지정합니다.
> macOS에서는 `AppleGothic`, Linux에서는 `NanumGothic` 등 설치된 한글 폰트 이름으로 바꿔 주세요.

### 방법 2 — 샘플 데이터로 바로 실행 (데이터를 받지 않아도 됨)

```bash
python sample_data/make_sample_data.py       # 두 프로젝트 폴더에 CSV 생성
cd 02-population-demographics
python 04_gender_pyramid.py                  # 지역 이름 입력: 신도림
```

샘플 데이터는 **컬럼 구조·인코딩(cp949)·콤마 표기가 실제 다운로드 파일과 같도록** 만들었습니다.
(`'신도림'`, `제주특별자치도` 처럼 검색이 여러 행에 걸리는 경우까지 재현합니다.)
값 자체는 난수로 만든 가상 데이터이므로, **분석 결과를 인용할 때는 반드시 실제 데이터로 다시 실행**하세요.
생성된 CSV 는 `.gitignore` 로 저장소에서 제외됩니다.

## 데이터 출처

- 기상자료개방포털 <https://data.kma.go.kr> — 기후통계분석 > 통계분석 > 조건별통계
- 행정안전부 주민등록 인구통계 <https://www.mois.go.kr> — 정책자료 > 통계 > 주민등록 인구통계 > 연령별 인구현황
- 공공데이터포털 <https://www.data.go.kr>

## 실행 검증

모든 스크립트(12개)를 샘플 데이터로 **실제 실행해 오류가 없음을 확인**했습니다
(Python 3.12 · matplotlib 3.11 · NumPy 2.5).

| 프로젝트 | 검증한 내용 |
| --- | --- |
| 01 기상청 기후분석 | CSV 읽기 → 최고 기온 탐색(2018-08-01, 39.6℃) → 선·히스토그램·상자 그림 6개 스크립트 |
| 02 주민등록 인구통계 | 연령별 인구 101개 추출 → 꺾은선·막대·피라미드·파이·산점도 6개 스크립트 |

**실행 중 고친 것**

- `06_boxplot.py`: `plt.boxplot(..., labels=[...])` 는 matplotlib 3.9 에서 제거되어 `TypeError` 가 납니다.
  버전과 무관하게 동작하도록 `plt.xticks([1, 2], ["1월", "8월"])` 로 바꿨습니다.
- 샘플 데이터의 CSV 는 숫자에 콤마가 들어 있어(`13,010`) 그대로 쓰면 컬럼이 밀립니다.
  실제 파일처럼 **콤마 포함 값만 따옴표로 감싸** `csv.reader` 가 한 값으로 읽도록 만들었습니다.
  (그래서 예제 코드의 `to_int()` 처럼 콤마를 지우는 처리가 필요합니다.)

## 메모

- 예제 코드는 블로그에 정리한 실습 흐름을 그대로 따르되, 오탈자와 인덱스 오류를 바로잡아 실행되도록 다듬었습니다.
- 데이터 파일(`seoul.csv`, `age.csv`, `gender.csv`)은 용량과 배포 조건 때문에 저장소에 포함하지 않았습니다.
  위 출처에서 직접 내려받거나, `python sample_data/make_sample_data.py` 로 같은 형식의 가상 데이터를 만드세요.

---

원문 블로그: <https://syoungstory.tistory.com>
