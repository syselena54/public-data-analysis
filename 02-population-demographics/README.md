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
