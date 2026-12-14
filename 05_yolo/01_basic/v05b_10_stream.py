# from ultralytics import YOLO

# # 1. 모델 로드
# model = YOLO("yolo11n.pt")

# # 2. 모델 추론
# model(
#     "05_yolo/01_basic/video.mp4",
#     # classes=[0, 2],
#     # iou=0.01,
#     save=True,
# )

# 실제로 스트리밍되고 있는 영상을 소스로 사용

import cv2

# 1. CCTV 스트림 주소
stream_url = "https://strm2.spatic.go.kr/live/152.stream/chunklist_w950961138.m3u8"
cap = cv2.VideoCapture(stream_url) # 프레임 단위로 읽어오는 클래스

# 2. 실시간 프레임 처리
while cap.isOpened():                        # 스트림이 정상 열려 있는 동안 반복
    success, frame = cap.read()              # 프레임 한 장 읽기
    if not success:
        print("CCTV URL 확인해주세요.")
        break                                # 읽기 실패 → 루프 종료

    cv2.imshow("CCTV", frame)                # 받은 프레임 그대로 띄우기, 이미지 배열을 화면의 새 창(윈도우)에 띄워 보여주는 함수

    # 2-1. 'q' 키 누르면 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):    # 1밀리초 동안 키 입력을 기다렸다가, q 키가 눌렸는지 확인하는 조건식
        print("q키를 눌러서 종료")
        break

# 3. 자원 해제
cap.release()              # 스트림 자원 해제
cv2.destroyAllWindows()    # 모든 OpenCV 창 닫기