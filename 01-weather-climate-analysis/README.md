# 01. 기상청 기후분석 · 서울의 기온 기록

기상자료개방포털에서 내려받은 서울의 일별 기온 데이터(1907년 10월 ~)를 **표준 `csv` 모듈**로 읽어,
결측값을 걸러내고, 궁금한 질문에 데이터로 답한 뒤 **matplotlib**으로 시각화합니다.

- 원문: [데이터 분석 실습예제1 - 기상청 기후분석](https://syoungstory.tistory.com/4) · [다양하게 시각화하기](https://syoungstory.tistory.com/5)

## 데이터 준비

1. [기상자료개방포털](https://data.kma.go.kr) → **기후통계분석 > 통계분석 > 조건별통계**
2. 기간을 `1904-01-01` ~ 오늘로, 지역을 `서울`로 설정하고 검색
3. 그래프가 나오면 **CSV 다운로드**
4. 엑셀로 열어 분석에 불필요한 상단 1~7행을 삭제
5. `seoul.csv` 이름으로 **CSV(쉼표로 분리)** 형식 저장

파일은 이 폴더(`01-weather-climate-analysis/`)에 두고 실행합니다.

> 💡 **데이터 없이 코드부터 확인하고 싶다면** 저장소 루트에서 `python sample_data/make_sample_data.py` 를
> 실행하세요. 같은 형식의 **가상 데이터**(1907~2025 일별 기온, 결측·극값 포함)가 이 폴더에 만들어집니다.
> 실제 분석 결과와 수치는 다르지만, 코드가 어떻게 동작하는지 그대로 따라갈 수 있습니다.

### 컬럼 구성

| 인덱스 | 컬럼 | 예시 |
| --- | --- | --- |
| `row[0]` | 날짜 | `1907-10-01` |
| `row[1]` | 지점 | `108` |
| `row[2]` | 평균기온(℃) | `13.5` |
| `row[3]` | 최저기온(℃) | `7.9` |
| `row[4]` (= `row[-1]`) | 최고기온(℃) | `20.7` |

> 파일은 Windows 한글 인코딩인 `cp949`로 저장되는 경우가 많습니다. `open('seoul.csv', encoding='cp949')`로 엽니다.
> 6·25 전쟁 시기 등 일부 날짜는 기온이 빈 문자열(`''`)로 비어 있습니다. **데이터는 완전무결하지 않다**는 점을 먼저 기억해 둡니다.

## 스크립트

| 파일 | 내용 |
| --- | --- |
| `01_read_csv.py` | `csv.reader()`로 파일 열기, `next()`로 헤더 분리, 한 줄씩 출력 |
| `02_find_max_temperature.py` | 관측 이래 최고 기온이 가장 높았던 날 찾기 (`탐색`과 `비교`) |
| `03_plot_basics.py` | `plt.plot()` 기본, `figsize`·`dpi`로 크기 조정, 8월 데이터만 추출 |
| `04_birthday_temperature.py` | 매년 2월 14일의 최고·최저 기온을 함께 그리기 (1983년 이후) |
| `05_histogram.py` | `plt.hist()`로 전체·8월·1월 데이터의 분포 확인 |
| `06_boxplot.py` | `plt.boxplot()`으로 월별, 8월 일별 상자 그림 |

## 핵심 코드

### 1) CSV 읽고 헤더 분리하기

```python
import csv

f = open('seoul.csv', encoding='cp949')
data = csv.reader(f, delimiter=',')
header = next(data)          # 첫 행을 헤더로 저장하고, 탐색 위치를 다음 행으로 이동
print(header)                # ['날짜', '지점', '평균기온(℃)', '최저기온(℃)', '최고기온(℃)']

for row in data:             # 두 번째 행부터 출력
    print(row)
f.close()
```

### 2) 최고 기온이 가장 높았던 날 찾기

문자열로 들어 있는 기온을 `float()`으로 바꾸고, 기준값보다 큰 값이 나올 때마다 기준값을 갱신합니다.

```python
import csv

max_temp = -999
max_date = ''

with open('seoul.csv', encoding='cp949') as f:
    data = csv.reader(f)
    next(data)
    for row in data:
        if row[-1] == '':        # 결측값은 건너뛴다
            continue
        temp = float(row[-1])
        if max_temp < temp:
            max_date = row[0]
            max_temp = temp

print('기상 관측 이래 서울의 최고 기온이 가장 높았던 날은', max_date, '로', max_temp, '도였습니다.')
# 기상 관측 이래 서울의 최고 기온이 가장 높았던 날은 2018-08-01 로 39.6 도였습니다.
```

### 3) 날짜 문자열 분해하기

`'2018-08-01'.split('-')` → `['2018', '08', '01']` 이므로, `[1]`이 월, `[2]`가 일입니다.

```python
if row[0].split('-')[1] == '08':      # 8월 데이터만
    result.append(float(row[-1]))
```

### 4) 그래프 꾸미기 옵션

| 옵션 | 역할 | 예시 |
| --- | --- | --- |
| `plt.title()` | 제목 | `plt.title('내 생일의 기온 변화 그래프')` |
| `label` + `plt.legend()` | 범례 | `plt.plot(high, label='high')` |
| `color` | 색상 | `'hotpink'`, `'skyblue'`, `'r'` |
| `linestyle` / `ls` | 선 모양 | `'--'`(파선), `':'`(점선) |
| `marker` | 점 모양 | `'o'`, `'^'` |
| `figsize`, `dpi` | 크기·해상도 | `plt.figure(figsize=(10, 2), dpi=300)` |
| `bins` | 히스토그램 구간 수 | `plt.hist(data, bins=100)` |
| `showfliers` | 상자 그림 이상치 표시 | `plt.boxplot(day, showfliers=False)` |

```python
plt.rc('font', family='Malgun Gothic')      # 한글 제목용 (macOS: AppleGothic)
plt.rcParams['axes.unicode_minus'] = False  # 마이너스 기호 깨짐 방지
```

## 결과 요약

- 관측 이래 서울 최고 기온 1위: **2018-08-01, 39.6℃**
- 전체 최고 기온 분포는 겨울(-15℃ 부근)과 여름(30℃ 부근)의 두 봉우리로 나타남
- 8월은 30℃ 근처에 가장 많이 몰려 있고, 40℃에 가까운 날은 거의 없음
- 월별 상자 그림에서 1월이 가장 춥고 8월이 가장 더움. 8월 일별 상자 그림으로 "8월 초가 가장 덥다"는 것까지 확인

## 원문 이미지 갤러리

티스토리 원문 1·2편에 올라 있는 실행 화면과 결과 그래프 **33장**을 그대로 옮겨 `images/` 폴더에 두었습니다.
각 이미지 아래의 **화면 설명**은 그 화면이 무엇을 보여 주는지 정리한 것입니다.

### 1편 · 데이터 준비 (CSV · Jupyter Notebook)

![메모장으로 연 seoul.csv](images/post04-01-csv-notepad.png)

**화면 설명** — 메모장으로 연 `seoul.csv` 원본. 날짜·지점·평균기온·최저기온·최고기온 5개 열의 헤더와 1907년 10월 데이터가 보인다.

![기상자료개방포털 조건별통계 조회 화면](images/post04-02-kma-query.png)

**화면 설명** — 기상자료개방포털의 조건별통계 화면. 기간을 1904-01-01~2026-02-18, 지역을 '서울'로 설정해 검색한 결과다.

![조건별통계 결과 표와 CSV 다운로드 버튼](images/post04-03-kma-result-csv-button.png)

**화면 설명** — 조회 결과 표가 나오면 오른쪽 위의 **CSV 다운로드** 버튼을 누른다.

![seoul.csv 다른 이름으로 저장 화면](images/post04-04-save-as-csv.png)

**화면 설명** — 엑셀에서 불필요한 1~7행을 지우고 파일 이름 `seoul`, 형식 `CSV(쉼표로 분리)`로 저장한다.

![Jupyter Notebook 실행 로그와 접속 URL](images/post04-05-jupyter-server-log.png)

**화면 설명** — 작업 표시줄에서 Jupyter Notebook을 실행하면 검은 콘솔 창에 접속 URL(`http://localhost:8888/tree?token=...`)이 표시된다.

![Jupyter 노트북 이름 변경 창](images/post04-06-jupyter-rename.png)

**화면 설명** — 새 Python 3 노트북 이름을 `seoul_temp.ipynb`로 바꾼다. 노트북은 `seoul.csv`와 같은 폴더에 저장해야 한다.

### 1편 · plt.plot() 기본 그래프

![plt.plot 기본 선 그래프](images/post04-07-plot-basic.png)

**화면 설명** — `plt.plot([10, 20, 30, 40])` 기본 선 그래프. y값만 주면 x축은 0, 1, 2, 3이 자동으로 붙는다.

![x·y 값을 함께 준 선 그래프](images/post04-08-plot-xy.png)

**화면 설명** — `plt.plot([1,2,3,4], [12,43,25,15])` — 첫 리스트가 x축, 두 번째가 y축이 된다.

![title()과 label·legend()를 적용한 그래프](images/post04-09-plot-title-legend.png)

**화면 설명** — `title()`로 제목을, `label`과 `legend()`로 범례(asc·desc)를 추가한 그래프.

![color 속성으로 색을 지정한 그래프](images/post04-10-plot-color.png)

**화면 설명** — `color='skyblue'`, `color='pink'`로 선 색을 바꾼 그래프.

![linestyle 속성으로 선 모양을 바꾼 그래프](images/post04-11-plot-linestyle.png)

**화면 설명** — `linestyle='--'`(파선)와 `linestyle=':'`(점선)로 선 모양을 바꾼 그래프.

![marker 속성으로 점 모양을 바꾼 그래프](images/post04-12-plot-marker.png)

**화면 설명** — `marker='o'`(원)와 `marker='^'`(삼각형)로 선 대신 점을 찍는 그래프.

### 1편 · 서울 기온 데이터 시각화

![서울 전체 기간 최고기온 선 그래프](images/post04-13-seoul-temp-all.png)

**화면 설명** — `seoul.csv` 전체 기간 최고기온을 그대로 그린 그래프. 약 4만 개 값이 겹쳐 검은 띠처럼 뭉쳐 보인다.

![figsize로 크기를 조절한 서울 최고기온 그래프](images/post04-14-seoul-temp-wide.png)

**화면 설명** — `plt.figure(figsize=(10, 2), dpi=300)`으로 크기를 바꿔 1907년부터의 최고기온 흐름을 가로로 길게 그린 그래프.

![8월 최고기온만 추출한 선 그래프](images/post04-15-seoul-august.png)

**화면 설명** — `row[0].split('-')[1] == '08'`로 8월 데이터만 모아 그린 최고기온 그래프(3,500여 일). 12~38℃ 사이에 분포한다.

![매년 2월 14일 최고기온 선 그래프](images/post04-16-feb14-single-line.png)

**화면 설명** — 1907년 이후 매년 2월 14일의 최고기온만 모아 hotpink로 그린 그래프. 12~28℃ 사이에서 오르내린다.

![매년 2월 14일 최고·최저기온 함께 그린 그래프](images/post04-17-feb14-high-low.png)

**화면 설명** — 같은 2월 14일의 최고기온(hotpink)과 최저기온(skyblue)을 함께 그린 그래프.

![1983년 이후 2월 14일 최고·최저기온 그래프(제목·범례)](images/post04-18-birthday-graph.png)

**화면 설명** — 1983년 이후로 범위를 좁혀 최고·최저기온을 그리고 한글 제목·범례를 붙인 `내 생일의 기온 변화 그래프`.

### 2편 · 히스토그램

![plt.hist() 기본 히스토그램](images/post05-01-hist-basic.png)

**화면 설명** — `plt.hist([1,1,2,3,4,5,6,6,7,8,10])` 기본 히스토그램 — 값이 많이 나올수록 막대가 높다.

![주사위 5번 시뮬레이션 히스토그램](images/post05-02-dice-5.png)

**화면 설명** — 주사위를 5번 던진 결과. 1~5까지만 나와 네모 반듯하지 않다.

![주사위 100번 시뮬레이션 히스토그램](images/post05-03-dice-100.png)

**화면 설명** — 주사위를 100번 던진 결과. 1~6이 대략 10~25번씩 나온다.

![주사위 100만 번 시뮬레이션 히스토그램](images/post05-04-dice-1000000.png)

**화면 설명** — 주사위를 100만 번 던진 결과. 1~6이 모두 16만 번 안팎으로 거의 균등해진다.

![서울 전체 기간 최고기온 히스토그램](images/post05-05-seoul-hist-all-temp.png)

**화면 설명** — 서울 전체 기간 최고기온을 빨간색 100구간 히스토그램으로 나타낸 것. 겨울(-10℃ 부근)과 여름(30℃ 부근)의 두 봉우리가 보인다.

![8월 최고기온 히스토그램](images/post05-06-seoul-hist-august.png)

**화면 설명** — 8월 최고기온만 모은 히스토그램. 30℃ 근처에 가장 많이 몰려 있다.

![1월과 8월 최고기온 비교 히스토그램](images/post05-07-hist-jan-vs-aug.png)

**화면 설명** — 1월(파랑)과 8월(빨강) 최고기온을 겹쳐 그린 히스토그램. 두 계절의 분포가 완전히 갈라진다.

### 2편 · 상자 그림

![상자그림의 구성 설명 그림](images/post05-08-boxplot-diagram.png)

**화면 설명** — 상자그림 읽는 법 — 최댓값·3/4·2/4(중앙)·1/4·최솟값이 상자의 어디에 표시되는지 보여 준다.

![randint로 만든 난수 상자그림](images/post05-09-boxplot-random.png)

**화면 설명** — `random.randint()`로 만든 데이터를 `plt.boxplot()`으로 그린 상자그림. 가운데 주황선이 중앙값이다.

![서울 전체 기간 최고기온 상자그림](images/post05-10-seoul-boxplot-all.png)

**화면 설명** — 서울 전체 기간 최고기온 상자그림. 중앙값은 약 19℃, 위쪽에 40℃ 근처 이상치 동그라미가 보인다.

![1월·8월 상자그림을 겹쳐 그린 그래프](images/post05-11-boxplot-jan-aug-combined.png)

**화면 설명** — `plt.boxplot(aug)`와 `plt.boxplot(jan)`을 차례로 호출하면 8월(위)과 1월(아래) 상자가 같은 x=1 위치에 겹쳐 그려진다.

![1월·8월 상자그림을 분리해 그린 그래프](images/post05-12-boxplot-jan-aug-separated.png)

**화면 설명** — `plt.boxplot([aug, jan])`으로 두 리스트를 한 번에 넘기면 8월(1)과 1월(2) 상자가 나란히 분리되어 그려진다.

![월별 최고기온 상자그림](images/post05-13-boxplot-monthly.png)

**화면 설명** — 1~12월을 월별로 묶어 그린 상자그림. 1월이 가장 춥고 8월이 가장 덥다.

![8월 1~31일 일별 최고기온 상자그림](images/post05-14-boxplot-august-daily.png)

**화면 설명** — 8월을 날짜별(1~31일)로 나눠 그린 상자그림. 8월 초에 더위가 몰려 있다.

![스타일과 상자 크기를 바꾼 일별 상자그림](images/post05-15-boxplot-august-styled.png)

**화면 설명** — `ggplot` 스타일을 적용하고 상자 크기·글꼴을 키운 8월 일별 상자그림.

원문: [데이터 분석 실습예제1 - 기상청 기후분석](https://syoungstory.tistory.com/4) · [다양하게 시각화하기](https://syoungstory.tistory.com/5)

---

## 실행 검증

이 폴더의 6개 스크립트는 샘플 데이터로 **실제 실행해 오류가 없음을 확인**했습니다
(Python 3.12 · pandas 3.1 · NumPy 2.5 · matplotlib 3.11).

| 파일 | 확인한 것 |
| --- | --- |
| `01_read_csv.py` | 헤더 분리, 첫 5행 출력 |
| `02_find_max_temperature.py` | 관측 이래 최고 기온 탐색 결과 출력 |
| `03_plot_basics.py` | 전체·8월 데이터 개수 집계, 선 그래프 3개 생성 |
| `04_birthday_temperature.py` | 1983년 이후 2월 14일 데이터 추출(42년치)과 2개 선 그래프 |
| `05_histogram.py` | 전체·8월·1월 분포, 1월 vs 8월 비교 히스토그램 |
| `06_boxplot.py` | 월별·8월 일별 상자 그림, 1월·8월 비교 |

> `06_boxplot.py` 의 마지막 비교 그래프는 원래 `plt.boxplot(..., labels=[...])` 였는데,
> matplotlib 3.9 부터 `labels` 인자가 없어져 `TypeError` 가 납니다.
> 버전과 상관없이 동작하도록 `plt.xticks([1, 2], ["1월", "8월"])` 로 바꿨습니다.

## 실행

```bash
python 01_read_csv.py
python 02_find_max_temperature.py
python 03_plot_basics.py
python 04_birthday_temperature.py
python 05_histogram.py
python 06_boxplot.py
```
