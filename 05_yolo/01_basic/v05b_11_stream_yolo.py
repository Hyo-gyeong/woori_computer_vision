import cv2
from ultralytics import YOLO

# 모델 로드
model = YOLO("yolo11n.pt")
# n(nano) => s(small) => m(middle) => l(large) => x(xlarge) : 모델 사이즈, 사이즈와 모델 성능은 비례함, 하지만 속도가 굉장히 느려짐

# CCTV 스트림 주소
stream_url = "https://strm2.spatic.go.kr/live/152.stream/chunklist_w950961138.m3u8"
cap = cv2.VideoCapture(stream_url) # 프레임 단위로 읽어오는 클래스

# 실시간 프레임 처리
while cap.isOpened():                        # 스트림이 정상 열려 있는 동안 반복
    success, frame = cap.read()              # 프레임 한 장 읽기
    if not success:
        print("CCTV URL 확인해주세요.")
        break                                # 읽기 실패 → 루프 종료

    # 잘 읽어왔을 때
    # 프레임 YOLO 추론
    results = model(frame, conf=0.3, verbose=False)    #추론할 때 로그 추적을 안보도록 False 설정
    
    # 탐지 결과 프레임
    annotated_frame = results[0].plot()
    
    cv2.imshow("CCTV YOLO", annotated_frame)                # 받은 프레임 그대로 띄우기, 이미지 배열을 화면의 새 창(윈도우)에 띄워 보여주는 함수

    # 'q' 키 누르면 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):    # 1밀리초 동안 키 입력을 기다렸다가, q 키가 눌렸는지 확인하는 조건식
        print("q키를 눌러서 종료")
        break

# 자원 해제
cap.release()              # 스트림 자원 해제
cv2.destroyAllWindows()    # 모든 OpenCV 창 닫기