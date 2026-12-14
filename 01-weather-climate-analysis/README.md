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

## 실행

```bash
python 01_read_csv.py
python 02_find_max_temperature.py
python 03_plot_basics.py
python 04_birthday_temperature.py
python 05_histogram.py
python 06_boxplot.py
```
