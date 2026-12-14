from ultralytics import solutions
import cv2

# 1. 비디오 경로 설정
cap = cv2.VideoCapture("05_yolo/02_advance/people_distance.mp4")

# 2. 모델 로드 및 거리 계산 객체 생성
distance = solutions.DistanceCalculation(
    model="yolo11n.pt",
    show=False
)

# 2-1. 윈도우 창 설정 및 클릭 콜백 등록
cv2.namedWindow("DISTANCE", cv2.WINDOW_NORMAL) # 창 크기 조절
cv2.setMouseCallback("DISTANCE", distance.mouse_event_for_distance) # 좌클릭 선택 · 우클릭 초기화

# 3. 프레임 처리 루프
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break

    # 3-1. 탐지 + 클릭 대상 중심점 거리 계산 (내부 처리)
    results = distance(frame)
    
    # 3-2. 결과 시각화 정보
    annotated_frame = results.plot_im
    
    # 3-3. 윈도우 창 생성
    cv2.imshow("DISTANCE", annotated_frame)

    # 3-4. q 키로 종료
    if cv2.waitKey(1) & 0xFF == ord("q"):
        print("q키를 눌러서 종료!!")
        break

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()