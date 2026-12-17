# 11. Streamlit — 파이썬 코드만으로 웹앱 만들기

> 참고: https://261207-260126-bucheon.vercel.app/streamlit.html
> 1차 정리본입니다. 공부하면서 몰랐던 내용과 실수한 내용은 맨 아래 "학습 노트"에 계속 추가합니다.

## 학습 흐름

Streamlit 기본 → 실시간 CCTV 영상에 YOLO 적용 → 탐지 개수 막대 그래프 추가

---

## 01. Streamlit 이란

Streamlit 은 HTML · JS 없이 **파이썬 코드만으로 웹 화면**을 만드는 도구입니다. 코드를 위에서 아래로 한 번 실행하면서 `st.title`, `st.image` 같은 함수를 만날 때마다 화면에 요소를 쌓습니다.

실행은 `python` 이 아니라 `streamlit run` 으로 합니다.

```
pip install streamlit ultralytics opencv-python pandas
streamlit run 11_streamlit/v11_02_streamlit_basic.py
```

| 함수 | 역할 |
|---|---|
| `st.set_page_config(layout="wide")` | 화면을 가로로 넓게 사용. 다른 `st` 함수보다 **먼저** 호출해야 함 |
| `st.title(...)` | 페이지 제목 |
| `st.empty()` | 내용을 계속 갈아끼울 빈 자리(placeholder) |
| `placeholder.image(img, channels="BGR")` | 빈 자리에 이미지 표시. OpenCV 는 BGR 순서라 `channels="BGR"` 필요 |
| `st.warning(...)` | 노란 경고 상자 |
| `placeholder.bar_chart(series)` | 빈 자리에 막대 그래프 표시 |
| `@st.cache_resource` | 무거운 객체(모델)를 한 번만 만들어 재사용 |

---

## 02. YOLO 실시간 CCTV 탐지 (`v11_02_streamlit_basic.py`)

공개 CCTV 스트림(`.m3u8`)을 OpenCV 로 연결하고, 프레임마다 YOLO 로 사물을 찾아 박스를 그려 보여 줍니다.

흐름: 페이지 설정 → 빈 자리 준비 → CCTV 연결 → 모델 로드 → **프레임 반복(읽기 → 탐지 → 박스 그리기 → 자리 갱신)** → 연결 해제

```python
frame_placeholder = st.empty()
cap = cv2.VideoCapture("https://.../chunklist_....m3u8")
model = YOLO("yolo11n.pt")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        st.warning("프레임 읽기 실패(Streamlit)")
        break
    results = model(frame)
    frame_placeholder.image(results[0].plot(), channels="BGR")

cap.release()
```

---

## 03. 탐지 개수 그래프 추가 (`v11_03_streamlit_graph.py`)

영상 아래에 **탐지된 사물별 개수 막대 그래프**를 함께 갱신합니다.

- 화면은 코드에 적은 순서대로 위에서 아래로 쌓입니다. 영상 자리(`frame_box`)를 먼저, 그래프 자리(`chart_box`)를 나중에 만들어 위/아래 배치를 정합니다.
- 모델 로드를 `@st.cache_resource` 함수로 감싸 화면이 다시 실행돼도 **모델을 한 번만** 불러옵니다.
- 개수 세기: 클래스 번호 → 이름(`model.names`) → `pd.Series` → `value_counts()` → `bar_chart()`

```python
labels = [model.names[int(c)] for c in result.boxes.cls]   # ["car", "person", "car"]
counts = pd.Series(labels, dtype=str).value_counts()        # car 2, person 1
chart_box.bar_chart(counts)
```

> `dtype=str` 을 주면 탐지된 사물이 0개(빈 리스트)여도 오류 없이 빈 그래프가 나옵니다.

---

## 정리: 꼭 기억할 것

- Streamlit 앱은 `streamlit run 파일.py` 로 실행합니다.
- 계속 바뀌는 영상 · 그래프는 `st.empty()` 자리를 만들어 두고 반복문 안에서 갈아끼웁니다.
- OpenCV 이미지는 BGR → `channels="BGR"`.
- 모델처럼 무거운 객체는 `@st.cache_resource` 로 한 번만 로드합니다.
- 반복이 끝나면 `cap.release()` 로 영상 연결을 닫습니다.

---

## 내 실습 코드 정리

| 파일 | 내용 |
|---|---|
| `v11_02_streamlit_basic.py` | CCTV 영상에 YOLO 탐지 박스를 실시간으로 표시 |
| `v11_03_streamlit_graph.py` | 위 기능 + 탐지된 사물별 개수 막대 그래프, 모델 캐시 적용 |
| `yolo11n.pt` | YOLO 모델 가중치. `.gitignore` 의 `*.pt` 규칙으로 git 에는 올라가지 않습니다 |

## 학습 노트 (직접 추가)

### 몰랐던 내용

-

### 실수한 내용

-
