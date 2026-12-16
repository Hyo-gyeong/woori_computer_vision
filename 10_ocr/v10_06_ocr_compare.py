# Tesseract · EasyOCR · PaddleOCR 세 가지를 같은 이미지로 비교
# (왜) 세 OCR 의 한글 인식 결과와 속도를 한 화면에서 나란히 보기 위함
# 실행 위치: 저장소 최상위 폴더(woori) → python 10_ocr/v10_06_ocr_compare.py
# 설치: pip install pytesseract easyocr paddlepaddle paddleocr
# (참고) 첫 실행은 EasyOCR·PaddleOCR 모델을 내려받느라 오래 걸림. 이후에는 몇십 초 이내
import os
import time

# PaddleOCR 모델 저장소 접속 확인을 건너뜀 (paddleocr 를 import 하기 전에 설정해야 적용됨)
os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"

import pytesseract
import easyocr
from paddleocr import PaddleOCR
from PIL import Image

# 1. 세 가지 OCR 준비 (모델 로딩은 한 번만)
# Tesseract : 실행 파일 경로만 알려주면 됨 (모델 로딩 없음)
pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

# EasyOCR : 한국어 + 영어, GPU 없이 CPU 로 실행
easy_reader = easyocr.Reader(["ko", "en"], gpu=False)

# PaddleOCR : 한국어 모델 (영어 포함). 문서 회전·왜곡 보정은 끄고, Windows CPU 오류를 피하려고 mkldnn 도 끔
paddle_ocr = PaddleOCR(
    lang="korean",
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,
    enable_mkldnn=False,
)


# 2. 엔진별 인식 함수 (모두 "경로 → 한 문자열" 로 맞춰 비교하기 쉽게 만듦)
def run_tesseract(path, lang):
    # lang 은 Tesseract 만 필요 (이미지마다 eng / kor / eng+kor 로 직접 지정)
    return pytesseract.image_to_string(Image.open(path), lang=lang).strip()


def run_easyocr(path):
    # detail=0 → 글자만 반환, paragraph=True → 가까운 글자 영역을 문단으로 합침
    return "\n".join(easy_reader.readtext(path, detail=0, paragraph=True))


def run_paddle(path):
    # predict() 결과의 rec_texts = 인식한 글자 리스트 → 공백으로 이어 한 줄로
    texts = []
    for res in paddle_ocr.predict(path):
        texts.extend(res["rec_texts"])
    return " ".join(texts)


# 3. 비교할 이미지 (이미지, Tesseract lang)
targets = [
    ("10_ocr/ocr.png", "eng"),              # 영어 문단
    ("10_ocr/ocr_kor.png", "kor"),          # 한글 (얇은 글씨 + 굵은 글씨)
    ("10_ocr/ocr_kor_eng.png", "eng+kor"),  # 파란 배경 + 영어/한글 혼합
]

# 4. 이미지마다 세 엔진을 실행하고 걸린 시간도 함께 출력
# time.perf_counter() → 코드 앞뒤에서 재서 뺀 값이 실행 시간(초)
for path, lang in targets:
    print("=" * 60)
    print(f"[이미지] {path}")

    for name, func in [
        ("Tesseract", lambda: run_tesseract(path, lang)),
        ("EasyOCR", lambda: run_easyocr(path)),
        ("PaddleOCR", lambda: run_paddle(path)),
    ]:
        start = time.perf_counter()
        text = func()
        elapsed = time.perf_counter() - start
        print(f"--- {name} ({elapsed:.2f}초) ---")
        print(text)
