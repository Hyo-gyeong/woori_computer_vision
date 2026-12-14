from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("05_yolo/01_basic/cls_submit_template/cls_submit_v2/hyo_gyeong/B_expression_model/best.pt") # YOLO("yolo11n.pt")

# 2. 모델 추론
model(
    "05_yolo/01_basic/B_expression/raw/sad/sad.jpg", #"05_yolo/01_basic/det_input.jpg",
    save=True,
    conf=0.1, # 탐지한 객체 점수를 0.1 단위부터 표현 - 더 세밀하게 표시됨, 엄격하려면 값을 높여야 함
    max_det=3, # 최대 감지 개수 설정
    save_txt=True, # labels 폴더 안에 클래스 인덱스/X/Y/W/H 값이 들어있는 텍스트 파일 생김.
                    # 라벨링 좌표를 가지고 모델이 1차적으로 라벨링을 수행할 수 있는데 사용 가능.
    visualize=True, # 모델이 어디를 중점적으로 보고 있는지 히트맵이 나옴
)