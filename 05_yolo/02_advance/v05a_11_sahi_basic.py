from sahi.predict import get_prediction
from sahi import AutoDetectionModel

# 1. 모델 경로
model_path = "yolo11n.pt"

# 2. 모델 로드
detection_model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path=model_path,
    confidence_threshold=0.4        # 40% 이상 확신할 때만 탐지
)

# 3. 기본 추론 (사진 통째로 한 번에 — 슬라이싱 없음)
results = get_prediction(
    "demo_data/small-vehicles1.jpeg",   # STEP 10 에서 내려받은 파일
    detection_model
)

# 4. 결과 시각화 및 저장
# export_dir 은 '폴더' 경로, file_name 은 확장자 없이 — 저장: sahi/result_org.png
results.export_visuals(export_dir="sahi/", file_name="result_org")

# 5. 탐지 개수 출력 — STEP 12(슬라이싱) 결과와 비교할 기준 숫자
print(f"탐지 수: {len(results.object_prediction_list)}")
print("기본 추론 완료!!") 