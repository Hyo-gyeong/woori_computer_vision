from ultralytics import YOLO
import cv2

# 1. 영상 경로 설정
cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/152.stream/chunklist_w950961138.m3u8") # 프레임 단위로 읽어오는 클래스

# 2. 모델 로드
model = YOLO("yolo11n.pt")

# 2-1. 윈도우 창 크기 조절
cv2.namedWindow("YOLO_TRACKING", cv2.WINDOW_NORMAL)

# 3. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break

    # 객체 추적 수행
    results = model.track(frame, persist=True) # persist=True => 이전 프레임 정보 유지

    # 추적 결과 시각화
    annotated_frame = results[0].plot()

    cv2.imshow("YOLO_TRACKING", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()