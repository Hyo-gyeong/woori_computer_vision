from ultralytics import solutions
import cv2

# 1. 비디오 경로 설정 (CCTV 스트림)
cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/152.stream/chunklist_w950961138.m3u8")

# 2. 구역 좌표 설정 (dict 형식 — 키로 영역 구분)
region_points = {
    "region-01": [(175, 78), (174, 197), (279, 188), (273, 69)], # 사각형 형태
    "region-02": [(385, 238), (401, 350), (552, 353), (531, 254), (421, 170)] # 다각형 형태 - 반시계 방향으로 좌표 입력
}

# 3. 모델 로드 및 구역 객체 생성
yolo_region = solutions.RegionCounter(
    model="yolo11n.pt",
    region=region_points,
    line_width=1
    # conf=0.1            # 낮은 임계값 — CCTV 저화질 대응
)

# 4. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break

    # 4-1. 프레임 크기 조정 (좌표계 통일)
    re_frame = cv2.resize(frame, (640, 480)) # 같은 좌표라도 다른 영역을 가르킬 수 있어서 프레임 크기를 통일시킴

    # 4-2. 구역 내 객체 수 계산 → SolutionResults 반환
    results = yolo_region(re_frame)

    # 4-3. 처리된 프레임 표시 (show=False → 우리가 직접 창을 띄움)
    cv2.imshow("REGION", results.plot_im)

    # 4-4. q키를 눌러서 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Q 키를 눌러서 종료")
        break

# 5. 자원 해제
cap.release()
cv2.destroyAllWindows()