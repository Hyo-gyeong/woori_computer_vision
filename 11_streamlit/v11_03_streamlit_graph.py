import streamlit as st             # 웹앱 도구 (코드 → 웹화면)
from ultralytics import YOLO       # 사물 찾는 AI
import cv2                          # 영상 처리 도구 (OpenCV)
import pandas as pd                 # 개수 세는 도구

# 1. 화면 구성 — 위: 영상 / 아래: 그래프 (적은 순서대로 위에서 아래로 쌓임)
frame_box = st.empty()              # 위 : 영상을 계속 갈아끼울 빈 액자
chart_box = st.empty()              # 아래 : 그래프를 계속 갈아끼울 빈 액자 (화면 너비 꽉 채움)

# 2. 모델 로드 — AI 두뇌 불러오기 (캐시로 1번만 로드)
@st.cache_resource                  # 무거운 자원 캐싱 → 화면이 다시 실행돼도 1번만 로드, 무겁고 재사용 가능한 리소스 객체를 한 번만 생성해 캐싱하는 데코레이터
def load_model():
    return YOLO("yolo11n.pt")       # yolo11n.pt = 이미 학습된 가장 작은 YOLO 모델

model = load_model()                # 두 번째 호출부터는 캐시에서 즉시 반환

# 3. CCTV 연결 — 인터넷 CCTV 카메라 접속
cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/152.stream/chunklist_w950961138.m3u8")  # m3u8 = 실시간 방송 주소

# 4. 프레임 처리 — 한 장씩 탐지 → 영상 + 그래프 동시 갱신
while cap.isOpened():               # CCTV 연결되어 있는 동안 계속 반복
    ok, frame = cap.read()          # 영상에서 사진 한 장 가져오기 (ok = 성공 여부)
    if not ok:                      # 사진 못 가져오면
        print("프레임 읽기 실패")
        st.warning("프레임 읽기 실패")  # 화면에 노란 경고 표시
        break                       # 반복 멈추기

    # 4-1. 객체 탐지 — AI에게 사진 보여주고 분석 요청
    result = model(frame)[0]        # [0] = 사진 1장이라 첫 번째 결과만 꺼내기

    # 4-2. 클래스 이름 추출 — 찾은 사물 이름 모으기
    labels = [model.names[int(c)] for c in result.boxes.cls]   # 번호 → 이름 변환, 예: ["car", "person", "car"]
    # print(labels)

    # 4-3. 위 영상 갱신 — 박스 그린 사진으로 덮어쓰기
    frame_box.image(result.plot(), channels="BGR")             # plot() = 네모 박스 그린 사진, BGR = OpenCV 색 순서

    # 4-4. 아래 그래프 갱신 — 이름 리스트 → Series → 개수 → 막대 그래프
    labels_series = pd.Series(labels, dtype=str)   # ① 리스트 → 이름표(index) 붙은 한 줄 표
                                                   #    dtype=str = 탐지 0개(빈 리스트)여도 에러 없음
    # print(labels_series)
    
    counts = labels_series.value_counts()          # ② 같은 이름끼리 개수 세기 → car 2, person 1
                                                   #    index = 사물 이름, 값 = 개수
    chart_box.bar_chart(counts)                    # ③ index → 가로축, 값 → 세로축 막대 그래프로 덮어쓰기

# 5. 자원 해제 — 끝나면 CCTV 연결 끊기 (메모리 정리)
cap.release()