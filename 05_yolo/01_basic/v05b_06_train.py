from ultralytics import YOLO

# 1. 모델 로드 (분류 전용 pretrained)
model = YOLO("yolo11n-cls.pt")

# 2. 모델 학습
model.train(
    data="dataset",   # ① 데이터셋 경로
    epochs=2,         # ② 학습 횟수 (전체 데이터를 몇 번 반복할지)
    batch=-1,         # ③ 배치 사이즈 (한 번에 처리할 이미지 수)
                        # -1 = GPU 메모리 약 60% 에 맞춰 자동 계산 (CPU·Mac 은 16)
                        # 0.7 = GPU 메모리 70% 에 맞춰 자동 계산 (0~1 비율 직접 지정)
    imgsz=256,        # ④ 이미지 크기 (모든 입력을 256x256으로 리사이즈)
    patience=100,     # ⑤ 검증 성능이 안 오르면 기다릴 epoch 수 (기본 100)
    freeze=0,         # ⑥ 앞쪽 N개 층 고정 (0 = 고정 안 함, 10 = 백본 전부)
    device=None,      # ⑦ 학습 장치
                        # None = 자동 선택
                        # 0 = NVIDIA GPU
                        # "mps" = Mac GPU
                        # "cpu" = CPU
    name="train",     # ⑧ 결과 폴더 이름 변경
    # resume=True,    # ⑨ 끊긴 학습 이어서 하기 — 필요할 때만 주석 해제
                        # 가장 최근 last.pt 를 찾아 처음 설정 그대로 이어감
)