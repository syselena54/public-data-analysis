# 02. 주민등록 인구통계 · 우리 동네 인구 구조

행정안전부 주민등록 인구통계에서 전국 읍면동의 **0세~100세 이상 연령별 인구**를 내려받아,
특정 동네의 인구 구조를 분석하고 여러 가지 그래프로 표현합니다.

- 원문: [데이터 분석 실전예제 - 주민등록 인구통계](https://syoungstory.tistory.com/6) · [다양하게 시각화하기](https://syoungstory.tistory.com/7)

## 데이터 준비

1. [행정안전부](https://www.mois.go.kr) → **정책자료 > 통계 > 주민등록 인구통계 > 연령별 인구현황**
2. 조회 기간을 원하는 시점(예: 2026년 1월)으로 설정
3. **남·여 구분 체크를 해제**하고, 연령 구분 단위 `1세`, 연령 조회 범위 `0` ~ `100이상`으로 검색
4. 표가 나오면 **전체읍면동현황**에 체크 → **CSV 다운로드**
5. 파일 이름을 `age.csv`로 저장

성별 데이터가 필요할 때는 같은 화면에서 **남·여 구분에 체크**한 뒤 내려받아 `gender.csv`로 저장합니다.

> 💡 **데이터 없이 코드부터 확인하고 싶다면** 저장소 루트에서 `python sample_data/make_sample_data.py` 를
> 실행하세요. 같은 형식의 **가상 데이터**(`신도림동`·`도선동`·`제주특별자치도` 등 포함)가 이 폴더에 만들어집니다.
> `제주특별자치도` 로 검색하면 여러 행이 걸리는 상황도 그대로 재현되므로 `break` 예제를 실습할 수 있습니다.

### 컬럼 구성

`age.csv`

| 인덱스 | 내용 |
| --- | --- |
| `row[0]` | 행정구역 이름 + 10자리 행정구역 코드 (예: `서울특별시 구로구 신도림동(11530510000)`) |
| `row[1]`, `row[2]` | 총인구수, 연령구간인구수 |
| `row[3]` ~ `row[103]` | 0세 ~ 100세 이상 인구수 (101개) |

`gender.csv`

| 인덱스 | 내용 |
| --- | --- |
| `row[3:104]` | 남성 0세 ~ 100세 이상 (101개) |
| `row[106:207]` | 여성 0세 ~ 100세 이상 (101개) |

> 남성 데이터는 인덱스 `3`에서, 여성 데이터는 뒤에서부터(`-101` ~ `-1`) 채워집니다.
> 중간의 `104`, `105`는 여성 총인구 열입니다.

## 스크립트

| 파일 | 내용 |
| --- | --- |
| `01_read_age_csv.py` | CSV 읽기, 한 줄씩 출력, `in` 연산자로 특정 동네 행 찾기 |
| `02_population_structure.py` | 입력받은 동네의 연령별 인구를 꺾은선 그래프로 |
| `03_population_bar.py` | `plt.bar()` / `plt.barh()`로 막대·가로 막대 그래프 |
| `04_gender_pyramid.py` | 남녀 인구 피라미드(항아리 모양) 그래프 + `break`로 중복 매칭 해결 |
| `05_gender_pie.py` | 남녀 인구 비율을 파이 차트로 |
| `06_gender_scatter_bubble.py` | 연령별 남녀 인구 산점도 → 버블 차트 → 추세선 |

## 핵심 코드

### 1) `in` 연산자로 동네 찾기

행정구역 이름을 정확히 입력하는 대신, 포함 여부로 찾으면 훨씬 편합니다.

```python
print('신도림' in '서울특별시 구로구 신도림동(1153051000)')   # True
print('1153'   in '서울특별시 구로구 신도림동(1153051000)')   # True
print('()'     in '서울특별시 구로구 신도림동(1153051000)')   # False
```

```python
import csv

f = open('age.csv', encoding='cp949')
data = csv.reader(f)
result = []

for row in data:
    if '신도림' in row[0]:
        for i in row[3:]:          # 0세부터 100세 이상까지
            result.append(int(i))  # 문자열 → 정수

print(result[:10])                 # [326, 334, 406, 413, 389, 408, 417, 434, 411, 387]
```

### 2) 인구 구조 꺾은선 그래프

```python
import csv
import matplotlib.pyplot as plt

name = input('인구 구조가 알고 싶은 지역의 이름(읍면동 단위)을 입력해주세요 : ')

result = []
with open('age.csv', encoding='cp949') as f:
    data = csv.reader(f)
    for row in data:
        if name in row[0]:
            for i in row[3:]:
                result.append(int(i))

plt.style.use('ggplot')
plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False
plt.title(name + ' 지역의 인구 구조')
plt.plot(result)
plt.show()
```

### 3) 인구 피라미드(항아리 모양) 그래프

남성 인구를 음수로 바꿔 `barh()`로 그리면 좌우 대칭인 인구 피라미드가 됩니다.

```python
import csv
import matplotlib.pyplot as plt

m, f = [], []

name = input('찾고 싶은 지역의 이름을 알려주세요 : ')
with open('gender.csv', encoding='cp949') as fp:
    data = csv.reader(fp)
    for row in data:
        if name in row[0]:
            for i in row[3:104]:       # 남성 0~100세
                m.append(-int(i))      # 음수로 바꿔 왼쪽에 그리기
            for i in row[106:207]:     # 여성 0~100세
                f.append(int(i))
            break                      # ★ 첫 번째로 일치한 행에서 멈춘다

plt.style.use('ggplot')
plt.figure(figsize=(10, 5), dpi=300)
plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False
plt.title(name + ' 지역의 남녀 성별 인구 분포')
plt.barh(range(101), m, label='남성')
plt.barh(range(101), f, label='여성')
plt.legend()
plt.show()
```

#### `break`가 필요한 이유

`'제주특별자치도'`로 검색하면 **제주특별자치도 본청 + 46개 읍면동**이 모두 걸려
`len(m)`이 101이 아니라 4646이 되고, `plt.barh(range(101), m)`에서
`ValueError: shape mismatch` 가 납니다.
일치하는 첫 행(본청)만 쓰고 반복을 멈추면 해결됩니다.

```python
print(len(m), len(f))   # break 없으면 4646 4646 → break 있으면 101 101
```

### 4) 파이 차트로 성별 비율 보기

```python
import csv
import matplotlib.pyplot as plt

size = []
name = input('찾고 싶은 지역의 이름을 알려주세요 : ')

with open('gender.csv', encoding='cp949') as fp:
    data = csv.reader(fp)
    for row in data:
        if name in row[0]:
            male = sum(int(row[i]) for i in range(3, 104))
            female = sum(int(row[i]) for i in range(106, 207))
            size.extend([male, female])
            break

plt.rc('font', family='Malgun Gothic')
plt.axis('equal')
plt.pie(size, labels=['남', '여'], autopct='%.1f%%',
        colors=['crimson', 'darkcyan'], startangle=90)
plt.title(name + ' 지역의 남녀 성별 비율')
plt.show()
```

### 5) 산점도 → 버블 차트

```python
plt.scatter(m, f, s=size, c=range(101), alpha=0.5, cmap='jet')
plt.colorbar()
plt.plot(range(max(m)), range(max(m)), 'g')   # 남녀 인구가 같은 기준선
plt.xlabel('남성 인구 수')
plt.ylabel('여성 인구 수')
```

- `s` : 점의 크기 (연령대 남녀 인구 합의 제곱근 `math.sqrt()`로 조정)
- `c` + `cmap` + `plt.colorbar()` : 색으로 연령대 표현
- `alpha` : 투명도 (작은 점이 큰 점에 가려지는 문제 해결)

## 그래프별 정리

| 함수 | 그래프 | 볼 수 있는 것 |
| --- | --- | --- |
| `plt.plot()` | 꺾은선 | 연령별 인구 증감 추이 |
| `plt.bar()` | 세로 막대 | 특정 연령대의 크기 비교 |
| `plt.barh()` | 가로 막대 | 인구 피라미드, 순위 비교 |
| `plt.pie()` | 원 | 남녀 비율 |
| `plt.scatter()` | 산점도 | 남녀 인구의 상관관계 |

## 원문 이미지 갤러리

티스토리 원문 1·2편에 올라 있는 실행 화면과 결과 그래프 **36장**을 그대로 옮겨 `images/` 폴더에 두었습니다.
각 이미지 아래의 **화면 설명**은 그 화면이 무엇을 보여 주는지 정리한 것입니다.

### 1편 · 데이터 준비 (주민등록 인구통계 CSV)

![행정안전부 연령별 인구현황 조회 화면](images/post06-01-mois-age-query.png)

**화면 설명** — 행정안전부 주민등록 인구통계의 연령별 인구현황 화면. 조회 기간 2026년 1월, 남·여 구분 해제, 연령 구분 단위 1세, 0~100세 이상으로 검색한다.

![엑셀로 연 age.csv](images/post06-02-age-csv-excel.png)

**화면 설명** — CSV로 내려받은 `age.csv`를 엑셀로 연 모습. 전국 읍면동별 연령 인구가 한 줄씩 들어 있다.

![age.csv 다른 이름으로 저장 창](images/post06-03-save-as-age-csv.png)

**화면 설명** — 다른 이름으로 저장 창에서 파일 이름을 `age.csv`, 형식을 `CSV(쉼표로 분리)`로 저장한다.

![엑셀 찾기(Ctrl+F)로 지역 행 찾기](images/post06-04-excel-find.png)

**화면 설명** — 엑셀에서 Ctrl+F로 '신도림'을 검색해 해당 지역 행을 바로 찾은 화면.

### 1편 · 인구 구조 꺾은선 그래프와 막대그래프

![ggplot 스타일 인구 구조 꺾은선 그래프](images/post06-05-population-line-basic.png)

**화면 설명** — `plt.style.use('ggplot')`과 `plt.plot(result)`로 그린 인구 구조 꺾은선 그래프. 제목 없이 그린 상태다.

![아름동 지역의 인구 구조 꺾은선 그래프](images/post06-06-areum-line-titled.png)

**화면 설명** — input()으로 지역 이름을 입력받아 제목을 붙인 `아름동 지역의 인구 구조` 그래프.

![plt.bar() 기본 막대그래프](images/post06-07-bar-basic.png)

**화면 설명** — `plt.bar([0,1,2,4,6,10], [1,2,3,5,6,7])` — 첫 리스트가 막대 위치, 두 번째가 높이다.

![range()로 위치를 지정한 막대그래프](images/post06-08-bar-range.png)

**화면 설명** — `plt.bar(range(6), [1,2,3,5,6,7])`으로 막대 위치를 0~5로 고르게 놓은 그래프.

![신도림동 인구 구조 막대그래프](images/post06-09-sindorim-bar.png)

**화면 설명** — 신도림동의 0~100세 이상 연령별 인구를 세로 막대로 그린 그래프.

![신도림동 인구 구조 가로 막대그래프](images/post06-10-sindorim-barh.png)

**화면 설명** — `plt.barh()`로 같은 데이터를 가로 막대로 그린 그래프.

### 1편 · 남녀 인구 피라미드

![남·여 구분을 체크한 연령별 인구현황 화면](images/post06-11-mois-gender-query.png)

**화면 설명** — 남·여 구분에 체크하고 CSV로 내려받는 화면. 이 파일을 `gender.csv`로 저장한다.

![엑셀로 연 gender.csv](images/post06-12-gender-csv-excel.png)

**화면 설명** — 엑셀로 연 `gender.csv`. 지역명 뒤에 남성 0~100세 인구, 여성 0~100세 인구가 차례로 이어진다.

![남녀 인구 피라미드 기본 그래프](images/post06-13-pyramid-basic.png)

**화면 설명** — 남성 인구를 음수로 바꿔 `barh()`로 그린 남녀 인구 피라미드 기본 그래프.

![제목·범례를 붙인 신도림 남녀 인구 피라미드(마이너스 기호 깨짐)](images/post06-14-pyramid-title-legend-broken.png)

**화면 설명** — 제목 `신도림 지역의 남녀 성별 인구 분포`와 범례를 붙인 그래프. 한글 글꼴을 지정하지 않아 마이너스 기호가 □로 깨진다.

![마이너스 기호를 고친 신도림 남녀 인구 피라미드](images/post06-15-pyramid-fixed-minus.png)

**화면 설명** — `plt.rcParams['axes.unicode_minus'] = False`로 마이너스 기호를 살린 그래프. x축이 -400~400으로 정상 표시된다.

![도선동 지역의 남녀 성별 인구 분포](images/post06-16-dosun-pyramid.png)

**화면 설명** — input()으로 '도선동'을 입력받아 그린 인구 피라미드. `figsize=(10,5), dpi=300`으로 크고 선명하게 저장한 결과다.

### 2편 · break 오류 수정과 파이 차트

![제주특별자치도 지역의 남녀 성별 인구 분포](images/post07-01-jeju-pyramid-break.png)

**화면 설명** — `break`를 추가해 첫 번째 일치 행(제주특별자치도 본청)만 사용한 인구 피라미드. -6000~6000 범위의 분포가 그려진다.

![plt.pie([10,20]) 기본 원그래프](images/post07-02-pie-basic.png)

**화면 설명** — `plt.pie([10, 20])` 기본 원그래프. 두 값이 1:2 비율로 나뉜다.

![axis('equal')로 원형을 만든 파이차트](images/post07-03-pie-equal.png)

**화면 설명** — `plt.axis('equal')`을 붙여 찌그러지지 않는 원으로 그린 파이차트(4개 항목).

![혈액형 비율 파이차트](images/post07-04-pie-bloodtype.png)

**화면 설명** — 혈액형 비율을 `labels`·`autopct='%.1f%%'`·색상으로 표시한 파이차트. A 34.8%, B 32.9%, O 17.6%, AB 14.7%다.

![색과 돌출 효과를 준 혈액형 파이차트](images/post07-05-pie-explode.png)

**화면 설명** — `color`와 `explode`로 A형 조각을 돌출시키고 색을 바꾼 파이차트.

![matplotlib 색상 이름 목록](images/post07-06-named-colors.png)

**화면 설명** — matplotlib 문서의 색상 이름(named colors) 목록. `color=`에 쓸 수 있는 이름을 한눈에 확인할 수 있다.

![제주특별자치도 지역의 남녀 성별 비율](images/post07-07-jeju-gender-pie.png)

**화면 설명** — 제주특별자치도의 남녀 인구 비율을 파이차트로 나타낸 것. 남 50.3%, 여 49.7%로 거의 반반이다.

### 2편 · 성별 비교 시각화 (꺾은선 · 막대 · 산점도 · 버블)

![제주특별자치도 남녀 연령별 인구 꺾은선 그래프](images/post07-08-jeju-gender-line.png)

**화면 설명** — 제주특별자치도의 남성(Male)과 여성(Female) 연령별 인구를 꺾은선으로 비교한 그래프. 40~50대에서 인구가 가장 많다.

![남성 인구에서 여성 인구를 뺀 값 막대그래프](images/post07-09-jeju-gender-diff-bar.png)

**화면 설명** — 연령별로 남성 인구에서 여성 인구를 뺀 값을 막대로 그린 그래프. 50대까지는 남성이, 60대 이상은 여성이 더 많다.

![plt.scatter() 기본 산점도](images/post07-10-scatter-basic.png)

**화면 설명** — `plt.scatter([1,2,3,4], [10,30,20,40])` 기본 산점도. 점 4개가 흩어져 그려진다.

![s 속성으로 점 크기를 바꾼 버블 차트](images/post07-11-bubble-size.png)

**화면 설명** — `s=[100,200,250,300]`으로 점마다 크기를 다르게 준 그래프.

![c 속성으로 점 색을 지정한 그래프](images/post07-12-bubble-color.png)

**화면 설명** — `c=[...]`로 점마다 다른 색을 지정한 그래프.

![colorbar를 추가한 산점도](images/post07-13-bubble-colorbar.png)

**화면 설명** — `c=range(4)`와 `plt.colorbar()`로 점의 색에 값을 매기고 옆에 컬러바를 붙인 그래프.

![cmap='jet'을 적용한 산점도](images/post07-14-bubble-cmap-jet.png)

**화면 설명** — `cmap='jet'`으로 컬러바와 점의 색을 무지개 계열로 바꾼 그래프.

![난수로 만든 점 100개 산점도](images/post07-15-scatter-100-random.png)

**화면 설명** — `random.randint()`로 위치와 크기를 무작위로 만든 점 100개를 산점도로 그린 것.

![크기와 색을 모두 반영한 버블 차트](images/post07-16-bubble-size-color.png)

**화면 설명** — `s=size, c=size, cmap='jet'`으로 점의 크기와 색을 모두 값에 따라 바꾼 버블 차트.

![alpha=0.7로 투명도를 준 버블 차트](images/post07-17-bubble-alpha.png)

**화면 설명** — `alpha=0.7`을 추가해 작은 점이 큰 점에 가려지지 않도록 투명도를 준 그래프.

![제주특별자치도 연령별 남녀 인구 산점도](images/post07-18-jeju-scatter.png)

**화면 설명** — 제주특별자치도의 연령별 남성·여성 인구를 `c=range(101), alpha=0.5, cmap='jet'`으로 그린 산점도. 점 색이 나이를 뜻한다.

![점 크기까지 더한 제주특별자치도 버블 차트](images/post07-19-jeju-bubble-size.png)

**화면 설명** — 남녀 인구 합의 제곱근(`math.sqrt`)을 점 크기 `s`에 넣은 버블 차트. 점이 클수록 해당 연령대 인구가 많다.

![제주특별자치도 지역의 성별 인구 그래프(완성)](images/post07-20-jeju-bubble-final.png)

**화면 설명** — 제목·축 이름·초록 기준선까지 더한 완성 그래프. x축은 남성 인구 수, y축은 여성 인구 수다.

원문: [데이터 분석 실전예제 - 주민등록 인구통계](https://syoungstory.tistory.com/6) · [다양하게 시각화하기](https://syoungstory.tistory.com/7)

---

## 실행 검증

이 폴더의 6개 스크립트는 샘플 데이터로 **실제 실행해 오류가 없음을 확인**했습니다
(Python 3.12 · matplotlib 3.11). 지역 이름을 입력받는 스크립트는 `신도림` 을 넣어 확인했습니다.

| 파일 | 확인한 것 |
| --- | --- |
| `01_read_age_csv.py` | 컬럼 구조, `in` 연산자, 신도림동 연령별 인구 101개 |
| `02_population_structure.py` | 입력한 지역의 연령별 인구 꺾은선 그래프 |
| `03_population_bar.py` | 세로·가로 막대 그래프 |
| `04_gender_pyramid.py` | 남녀 데이터 101개씩, `break` 동작, 인구 피라미드 |
| `05_gender_pie.py` | 남녀 합계(15,602 / 15,795명)와 파이 차트 |
| `06_gender_scatter_bubble.py` | 산점도·버블 차트 4개, 지역별 성별 산점도 |

## 실행

```bash
python 01_read_age_csv.py
python 02_population_structure.py
python 03_population_bar.py
python 04_gender_pyramid.py
python 05_gender_pie.py
python 06_gender_scatter_bubble.py
```

`02`, `04`, `05`, `06`은 실행하면 동네 이름을 입력받습니다. 예: `신도림`, `도선동`, `제주특별자치도`
