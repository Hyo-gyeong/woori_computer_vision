from ultralytics import solutions
import cv2

# 1. 비디오 경로 설정
cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/152.stream/chunklist_w950961138.m3u8") # 프레임 단위로 읽어오는 클래스

# 2. 모델 로드 및 Heatmap 객체 생성 - 불법주차 단속에 활용 가능, 어떠한 물체가 한 공간에 지속적으로 머무르는 것을 감지하는데 활용
heatmap = solutions.Heatmap(
    model="yolo11n.pt",
    colormap=cv2.COLORMAP_MAGMA  # 색상 지도 (MAGMA = 보라~노랑)
)

# 3. 비디오 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("비디오 읽기 실패")
        break

    results = heatmap(frame)
    
    # 반환값은 SolutionResults 객체 — results[0].plot() 아니라 results.plot_im 사용
    annotated_frame = results.plot_im

    # 윈도우 창 생성
    cv2.imshow("HEATMAP", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()