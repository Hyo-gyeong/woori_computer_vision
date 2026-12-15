# 06. OpenAPI 활용 — 공공 CCTV + YOLO 실시간 분석

> 참고: https://261207-260126-bucheon.vercel.app/openapi.html (OpenAPI — 학습 허브)
> 이 문서는 위 페이지를 1차로 정리한 것입니다. 공부하면서 몰랐던 내용과 실수한 내용은 맨 아래 "학습 노트"에 계속 추가합니다.

## 학습 흐름

API 키 발급 → CCTV 스트림 가져오기 → YOLO 탐지 → 함수로 정리 → 알라딘 → 기상청 → 카카오 → 네이버 → Tmap

---

## 01. API 개요와 키 설정

- API 키는 공공데이터의 "자동문"을 여는 열쇠 같은 것입니다.
- 사용하는 API는 국토교통부 ITS(국가교통정보센터)의 도로 CCTV API입니다.

**요청 흐름**

1. 센터 사이트에서 인증키를 신청합니다.
2. 키가 승인됩니다 (이메일 또는 웹).
3. 키와 조건(지역, 도로 유형)을 넣어 데이터를 요청합니다.
4. CCTV 영상 주소가 담긴 JSON을 받습니다.

**요청 파라미터**

| 파라미터 | 설명 | 예시 |
|---|---|---|
| `apiKey` | 발급받은 인증키 | (본인 키) |
| `type` | 도로 유형: `its`(일반도로), `ex`(고속도로) | `its` |
| `minX` / `maxX` | 경도 범위 | `120.95` ~ `127.02` |
| `minY` / `maxY` | 위도 범위 | `30.55` ~ `37.69` |
| `getType` | 응답 형식 | `json` |

**URL 구조**

```python
url_cctv = (
    f"https://openapi.its.go.kr:9443/cctvInfo"
    f"?apiKey={key}&type={road_type}&cctvType=1"
    f"&minX={minX}&maxX={maxX}&minY={minY}&maxY={maxY}&getType={getType}"
)
```

---

## 02. CCTV 스트림 가져오기 (urllib + pandas)

**처리 순서**: 인증키 → 도로 유형·지역 → URL 생성 → 요청 → bytes를 str로 디코딩 → JSON 파싱 → DataFrame 변환 → CCTV URL 선택

```python
import urllib.request
import json
import pandas as pd

key = os.getenv("ITS_API_KEY")   # .env 에서 읽음 (코드에 직접 쓰지 않음)
road_type = "its"
minX, maxX = 120.95, 127.02   # 전국 범위
minY, maxY = 30.55, 37.69
getType = "json"

# url_cctv 는 01의 URL 구조로 생성
response = urllib.request.urlopen(url_cctv)
json_str = response.read().decode("utf-8")
json_object = json.loads(json_str)
cctv_play = pd.json_normalize(json_object["response"]["data"])

test_url = cctv_play["cctvurl"][77]
print(f"선택된 CCTV URL : {test_url}")
```

**각 단계가 하는 일**

| 코드 | 역할 |
|---|---|
| `urlopen` | 요청을 보내고 응답 객체(HTTPResponse)를 받음. 내용은 아직 보이지 않음 |
| `.read()` | 응답 본문을 bytes로 읽음. 한글이 이스케이프된 바이트로 보임 |
| `.decode("utf-8")` | bytes → str |
| `json.loads` | str → dict |
| `pd.json_normalize` | 중첩된 dict를 평평한 표(DataFrame)로 변환 |

**데이터 형태별 접근 방법 (결과는 모두 같은 CCTV 이름)**

| 형태 | 접근 방법 |
|---|---|
| dict | `json_object["response"]["data"][0]["cctvname"]` |
| list | `data[0]["cctvname"]` |
| DataFrame | `cctv_play["cctvname"][0]` |

> 응답 건수와 CCTV 이름은 실행하는 날마다 달라질 수 있습니다 (페이지 기준: 2026-12-13에 1011건).

---

## 03. 함수로 정리하기

| 장점 | 설명 |
|---|---|
| 재사용 | import해서 어디서든 사용 |
| 매개변수 | `cctv_index`로 카메라 선택 |
| 가독성 | API 세부 내용을 숨김 |
| 유지보수 | 키나 URL 변경을 한 곳에서 처리 |

- 파일 이름: `v07_04_cctv_its_def.py` (04에서 import).
- 함수 형태: `def its_cctv(cctv_index: int = 77) -> str:`
- 02와 같은 순서로 처리하고, 선택한 URL과 카메라 번호를 출력한 뒤 m3u8 주소 문자열 `test_url`을 반환합니다.

---

## 04. 함수 import + YOLO 연결

```python
from ultralytics import YOLO
import cv2
from v07_04_cctv_its_def import its_cctv

test_url = its_cctv(50)
cap = cv2.VideoCapture(test_url)
model = YOLO("yolo11n.pt")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    results = model(frame)
    annotated = results[0].plot()

    cv2.namedWindow("ITS_YOLO", cv2.WINDOW_AUTOSIZE)
    cv2.imshow("ITS_YOLO", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

- import하려면 두 파일이 같은 폴더에 있어야 합니다.
- `cv2.VideoCapture`는 웹캠 번호 대신 스트림 URL도 받습니다.
- `waitKey(1)`과 `q` 키로 종료합니다.
- `release()`와 `destroyAllWindows()`는 반드시 호출합니다.
- 원 페이지 표에는 `WINDOW_NORMAL`(크기 조절 가능)로 적혀 있는데 코드는 `WINDOW_AUTOSIZE`를 씁니다. 창 크기를 조절하려면 `WINDOW_NORMAL`을 쓰세요.

---

## 05. 알라딘 Open API

- 키 신청: https://blog.aladin.co.kr/openapi/popup/6695306 후 API 문서 확인
- 엔드포인트: `https://www.aladin.co.kr/ttb/api/ItemList.aspx`
- `requests.get` 파라미터

| 파라미터 | 값 |
|---|---|
| `ttbkey` | 발급받은 TTB 키 |
| `QueryType` | `Bestseller` / `NewAll` / `NewSpecial` |
| `MaxResults` | `10` |
| `SearchTarget` | `Book` |
| `output` | `js` |
| `Version` | `20131101` |

- 응답의 `data["item"]`을 반복하며 제목과 저자를 출력합니다.

---

## 06. 기상청 날씨 API (공공데이터포털)

- 키 신청: https://www.data.go.kr → "기상청 단기예보" 검색 → 활용 신청 → 서비스키 발급
- 엔드포인트: `https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getVilageFcst`
- 파라미터: `serviceKey`, `numOfRows`(10), `pageNo`(1), `dataType`(`JSON`), `base_date`(오늘, `datetime.now().strftime("%Y%m%d")`), `base_time`(`"0500"`), `nx`(60), `ny`(127) — 서울 격자 좌표
- 앞 5개 항목의 `category`와 `fcstValue`를 출력합니다.
- 최근 날짜만 조회할 수 있습니다.

---

## 07. 카카오 로컬 API

- 키 발급: https://developers.kakao.com → 앱 생성 → 앱 키 메뉴 → REST API 키 복사
- 엔드포인트: `https://dapi.kakao.com/v2/local/search/keyword.json`
- 헤더: `Authorization: KakaoAK {API_KEY}`
- 파라미터: `query`("강남역 카페"), `size`(5)
- `place_name`, `address_name`을 출력합니다.

---

## 08. 네이버 검색 API

- 키 발급: https://developers.naver.com → 애플리케이션 등록 → Client ID / Client Secret
- 엔드포인트: `https://openapi.naver.com/v1/search/news.json`
- 헤더: `X-Naver-Client-Id`, `X-Naver-Client-Secret`
- 파라미터: `query`("인공지능"), `display`(5), `sort`("date")
- `title`, `pubDate`를 출력합니다.

| 검색 종류 | 경로 |
|---|---|
| 뉴스 | `/v1/search/news.json` |
| 책 | `/v1/search/book.json` |
| 쇼핑 | `/v1/search/shop.json` |
| 블로그 | `/v1/search/blog.json` |

---

## 09. Tmap API (SK open API)

- 키 발급: https://openapi.sk.com 로그인 → 마이페이지 → 앱 → 앱 키 복사 (헤더 `appKey`에 사용)
- 엔드포인트: `https://apis.openapi.sk.com/tmap/pois`
- 파라미터: `version`(1), `searchKeyword`("부천역"), `count`(5)
- 응답 경로: `searchPoiInfo` → `pois` → `poi`, 여기서 `name`, `noorLat`, `noorLon`을 출력합니다.

| 기능 | 요청 |
|---|---|
| 장소 검색 | `GET /tmap/pois?version=1` |
| 자동차 경로 | `POST /tmap/routes?version=1` |

---

## 공통 주의사항

- **API 키를 코드에 직접 쓰지 않습니다.** `.env` 의 `ITS_API_KEY` 로 관리하고(`.gitignore` 로 제외), 코드는 `os.getenv` 로 읽습니다.
- **CCTV 목록은 매일 바뀝니다.** 인덱스(77, 50 등)로 고르면 날마다 다른 카메라가 선택될 수 있습니다. 이름이나 좌표로 필터링하는 편이 안전합니다.
- 응답 구조(`response` → `data` 등)는 API마다 다르므로 먼저 `print`로 구조를 확인합니다.

---

## 내 실습 코드 정리

| 파일 | 내용 |
|---|---|
| `v06_01_openapi.py` | URL 조립 부분만 주석으로 남긴 메모 |
| `v06_02_openapi.py` | 키 → 영역 → URL 조립 → 요청 → 디코딩 → JSON 파싱 → DataFrame → 77번 CCTV URL 출력 |
| `v06_03_openapi_def.py` | 위 과정을 `get_cctv_url(cctv_index=77)` 함수로 정리. 매개변수는 `cctv_index`, 반환값은 CCTV URL |
| `v06_04_openapi_yolo.py` | `get_cctv_url(100)`으로 URL을 받아 `cv2.VideoCapture` + `yolo11n.pt`로 프레임마다 탐지 |

**코드 주석에 적어 둔 필기**

- **bytes → str → dict, 왜 두 번 변환할까?**
  서버는 전송용 bytes(0과 1의 묶음)로 응답합니다. 한글을 읽으려면 `decode("utf-8")`로 str로 풀어야 합니다. str은 글자 덩어리일 뿐이라서, `["키"]`로 값을 꺼내려면 `json.loads`로 dict로 바꿔야 합니다.
- **왜 DataFrame으로 바꿀까?** dict가 중첩되어 깊이 들어가기 번거롭습니다. `pd.json_normalize`로 평평한 표로 펴면 한눈에 보고 행/열로 접근할 수 있습니다. `["response"]["data"]`는 응답 dict 안으로 두 번 들어가 CCTV 목록(list)만 꺼내는 부분입니다.
- **왜 함수로 만들까?** 02·03 단계의 코드 17줄이 `get_cctv_url(100)` 한 줄로 줄어듭니다. 번호만 바꿔서 다른 CCTV를 쉽게 고릅니다.
- **창 옵션**: `v06_04`는 `cv2.WINDOW_NORMAL`을 써서 창 크기를 조절할 수 있게 했습니다. 수업 페이지 코드는 `WINDOW_AUTOSIZE`입니다.
- 함수 이름은 수업 페이지의 `its_cctv`와 달리 `get_cctv_url`로 직접 지었고, import도 `v06_03_openapi_def`에서 합니다.

**코드를 보며 발견한 점 (보완 필요)**

- ~~ITS API 키가 코드에 직접 적혀 있음~~ → **해결**: 키를 `.env` 의 `ITS_API_KEY` 로 옮기고 `load_dotenv()` + `os.getenv("ITS_API_KEY")` 로 읽도록 `v06_01~03` 을 고쳤다. 새 환경에서는 `.env` 에 `ITS_API_KEY=발급받은키` 를 직접 추가해야 한다 (`pip install python-dotenv` 필요).
- ~~`v06_03` 의 테스트 출력이 import 할 때마다 API 를 호출함~~ → **해결**: 테스트 출력을 `if __name__ == "__main__":` 안으로 옮겼다. 이제 `v06_04` 에서 import 해도 호출되지 않고, 직접 실행할 때만 출력된다. 주석의 함수 이름도 `get_cctv_url` 로 고쳤다.

---

## 학습 노트 (직접 추가)

### 몰랐던 내용

-

### 실수한 내용

-
