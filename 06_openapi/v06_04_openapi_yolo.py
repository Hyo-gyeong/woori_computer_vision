from ultralytics import YOLO
import cv2
from v06_03_openapi_def import get_cctv_url     # 앞서 만든 함수 가져오기

# 1. 비디오 경로 설정
# 함수 한 줄로 URL 획득 → (왜?) STEP 02·03 코드 17줄이 이제 1줄로 압축
test_url = get_cctv_url(100)              # 100번 CCTV 선택, 다른 번호로 자유 변경
cap = cv2.VideoCapture(test_url)   # URL → 프레임 캡처 객체

# 2. 모델 로드
model = YOLO("yolo11n.pt")           # 학습된 가중치 로드

# 3. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break

    # 3-1. 모델 추론
    results = model(frame)             # 탐지 실행
    annotated = results[0].plot()        # 박스·라벨 그리기

    # 3-2. 윈도우 창 생성
    cv2.namedWindow("ITS_YOLO", cv2.WINDOW_NORMAL)    # 창 크기 조절 가능
    cv2.imshow("ITS_YOLO", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):              # q → 종료
        print("q키를 눌러서 종료")
        break

# 4. 자원 해제
cap.release()                # 스트림 해제 (필수)
cv2.destroyAllWindows()        # 창 모두 닫기