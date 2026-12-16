# PaddleOCR 로 한글 이미지 인식
# (왜) Tesseract 는 한글 인식률이 낮고 EasyOCR 은 비슷한 글자를 자주 틀림 → 바이두의 PaddleOCR 로 같은 이미지를 읽어 비교
# 실행 위치: 저장소 최상위 폴더(woori) → 이미지 경로가 "10_ocr/..." 로 시작하므로
# 설치: pip install paddlepaddle paddleocr   (paddlepaddle = 딥러닝 프레임워크, paddleocr = OCR 도구)
#       첫 실행 때 인식 모델(글자 위치 찾기용 + 한국어 글자 읽기용)을 자동으로 내려받아 C:/Users/<이름>/.paddlex 에 저장
import os

# 모델 저장소 접속 확인을 건너뜀 → 실행 시작이 빨라지고 "연결 확인 중" 지연이 없어짐 (모델은 이미 받아 둔 것을 사용)
# (주의) paddleocr 를 import 하기 전에 설정해야 적용됨
os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"

from paddleocr import PaddleOCR

# 1. PaddleOCR 리더 생성 (한 번만 만들어 재사용)
# (왜) 모델을 메모리에 올리는 데 시간이 걸림 → 이미지마다 새로 만들지 않고 한 번만 로드
ocr = PaddleOCR(
    lang="korean",                       # 한국어 글자 읽기 모델 사용 (영어 알파벳·숫자도 함께 읽음 → 한영 혼합 가능)
    use_doc_orientation_classify=False,  # 문서 방향(90도 회전 등) 판별 끄기 → 사진을 똑바로 찍은 이미지라 불필요, 속도 ↑
    use_doc_unwarping=False,             # 구겨진 문서 펴기 끄기 → 마찬가지로 불필요
    use_textline_orientation=False,      # 글줄 방향 판별 끄기 → 가로쓰기만 읽을 때는 불필요
    enable_mkldnn=False,                 # ⚠ Windows CPU 에서 가속 기능(oneDNN) 사용 시 "ConvertPirAttribute2RuntimeAttribute" 오류가 나서 끔
)

# 2. 읽을 이미지 목록
targets = [
    "10_ocr/ocr.png",           # 영어 문단
    "10_ocr/ocr_kor.png",       # 한글 (얇은 글씨 + 굵은 글씨)
    "10_ocr/ocr_kor_eng.png",   # 파란 배경 + 영어/한글 혼합
]

for path in targets:
    print("=" * 60)
    print(f"[이미지] {path}")

    # 3. 인식 실행
    # predict(경로) → 이미지 한 장당 결과 객체 하나가 담긴 리스트를 반환
    results = ocr.predict(path)

    for res in results:
        # 4. 결과 꺼내기 (결과 객체는 딕셔너리처럼 키로 접근)
        texts = res["rec_texts"]    # 인식한 글자 리스트 (글자 영역 하나당 문자열 하나, 위에서 아래 순서)
        scores = res["rec_scores"]  # 영역별 신뢰도 리스트 (0~1, 1에 가까울수록 확신이 높음)

        # " ".join → 영역별 글자를 공백으로 이어 한 줄로 출력
        # (영어는 단어마다 따로 영역이 잡히는 경우가 있어 줄바꿈 없이 이어 붙이면 읽기 쉬움)
        print(" ".join(texts))

        # 평균 신뢰도 → 모델이 전체적으로 얼마나 확신하는지 한눈에 보기
        if scores:
            print(f"(인식 영역 {len(texts)}개, 평균 신뢰도 {sum(scores) / len(scores):.3f})")
