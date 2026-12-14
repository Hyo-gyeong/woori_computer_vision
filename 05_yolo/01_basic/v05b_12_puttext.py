from ultralytics import YOLO  # YOLO 모델 라이브러리
import cv2                     # OpenCV — 영상 처리·그리기 라이브러리

# 1. 모델 로드
model = YOLO("yolo11n.pt")

# 2. 스트림 URL 설정
stream_url = "https://strm2.spatic.go.kr/live/152.stream/chunklist_w950961138.m3u8"
cap = cv2.VideoCapture(stream_url)            # URL을 열어 영상 캡처 객체 생성

# 3. 실시간 프레임 처리
while cap.isOpened():                          # 스트림이 열려 있는 동안 반복
    success, frame = cap.read()                # 프레임 한 장 읽기
    if not success:
        print("웹캠을 못 읽었습니다.")
        break                                  # 읽기 실패 → 루프 종료

    # 3-1. YOLO 추론 → 탐지 결과 얻기
    results = model(frame, conf=0.3, verbose=False)
    
    # 3-2. 탐지 결과
    annotated_frame = results[0].plot()        # 탐지 박스가 그려진 프레임

    # 3-3. 표시할 값 — 실제 탐지 결과에서 뽑아냄
    count = len(results[0].boxes)              # 탐지된 객체 수 = 박스 개수
    # status = "Safe"                            # 상태 문자열 (예: Safe / Warning)
    # color = (255, 0, 0)                       # 글자색 — BGR 순서이므로 파랑
    
    # 탐지되는 객체 수에 따라서 status, color 변경되도록
    if count >= 10:
        status = "Crowded"                     # 10개 이상: 혼잡
        color = (0, 0, 255)                    # 빨강 (BGR)
    elif count >= 5:
        status = "Normal"                      # 5~9개: 보통
        color = (0, 165, 255)                  # 주황 (BGR)
    else:
        status = "Quiet"                       # 4개 이하: 한산
        color = (255, 0, 0)                    # 파랑 (BGR)

    # 3-4. 탐지 객체 수 및 상태 화면에 표시
    cv2.putText(
        annotated_frame,                        # ① 글자를 그릴 영상(탐지 결과 프레임)
        f"Detected : {count}, {status}",        # ② 출력할 문자열 (f-string 포맷)
        (10, 30),                               # ③ 글자 좌측 하단 시작 좌표 (x=10, y=30)
        cv2.FONT_HERSHEY_SIMPLEX,                # ④ 폰트 스타일 (가장 보편적)
        1,                                      # ⑤ 폰트 크기 배율 (1.0 = 기본)
        color,                                  # ⑥ 글자색 (B, G, R)
        2,                                      # ⑦ 글자 두께 (픽셀)
        cv2.LINE_AA                             # (옵션) 안티앨리어싱 — 글자 매끈하게
    )

    # 3-5. OpenCV 윈도우 출력
    cv2.imshow("CCTV YOLO PUTTEXT", annotated_frame)  # 글자 그려진 프레임을 창에 띄움

    # 3-6. q 키를 누르면 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print('q 키를 눌러서 종료합니다.')
        break

# 4. 자원 해제
cap.release()              # 스트림 해제
cv2.destroyAllWindows()    # 모든 OpenCV 창 닫기