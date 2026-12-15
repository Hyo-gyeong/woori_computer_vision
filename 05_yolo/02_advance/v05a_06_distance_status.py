from ultralytics import solutions
import cv2
# 실습 : 거리에 따른 상태 조건을 출력

# 1. 비디오 경로 설정
cap = cv2.VideoCapture("05_yolo/02_advance/people_distance.mp4")

# 2. 거리 계산 객체 생성
distance = solutions.DistanceCalculation(
    model="yolo11n.pt",
    show=False # 거리 계산 결과가 그려진 영상(프레임)을 실시간 화면 창으로 띄울지 여부
)

# 2-1. 윈도우 창 설정 및 클릭 콜백 등록
cv2.namedWindow("DISTANCE", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("DISTANCE", distance.mouse_event_for_distance)
# DISTANCE 창 클릭 → 거리 계산 함수 자동 호출 (좌클릭 대상 선택 · 우클릭 초기화)
# show=False 로 창을 직접 띄우므로 직접 연결 필요 — 없으면 클릭해도 거리 안 나옴

# 3. 비디오 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break

    # 3-1. 거리 계산 수행
    results = distance.process(frame)

    # 3-2. pixels_distance 추출
    pixel_distance = results.pixels_distance
    # print(pixel_distance)

    # 결과 화면 표시 (waitKey 보다 먼저 — 창이 있어야 클릭·키 입력을 받음)
    annotated_frame = results.plot_im
    cv2.imshow("DISTANCE", annotated_frame)

    # q 키 확인은 continue보다 먼저 — 뒤에 두면 객체 미선택 상태에서 q로 종료 불가
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Q 키를 눌러서 종료합니다.")
        break

    # 아직 거리 측정 안 됐을 때 (좌클릭 2회로 대상 2개를 고르기 전)
    if pixel_distance is None or pixel_distance == 0:
        print("[거리] ----px [상태] 입력 안됨")
        continue

    # 3-3. 거리 조건에 따른 상태 정의
    if pixel_distance >= 150:
        status = "Safe"
    elif pixel_distance >= 100:
        status = "Warning"
    else:
        status = "Danger"

    # 3-4. 상태 출력
    print(f"[거리] {pixel_distance}px [상태] {status}")

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()