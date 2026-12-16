# Tesseract vs EasyOCR 한글 인식 비교
# (왜) Tesseract 는 한글 인식률이 낮음(굵기·배경색·글꼴에 약함) → 딥러닝 기반 EasyOCR 로 같은 이미지를 읽어 결과 비교
# 실행 위치: 저장소 최상위 폴더(woori) → 이미지 경로가 "10_ocr/..." 로 시작하므로
# 설치: pip install easyocr pytesseract   (EasyOCR 은 PyTorch 위에서 동작, 첫 실행 때 모델 파일을 자동 다운로드)
import pytesseract
import easyocr
from PIL import Image

# 1. Tesseract 실행 파일 경로 지정 (pytesseract 는 엔진을 직접 찾지 못해 경로를 알려줘야 함)
pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

# 2. EasyOCR 리더 생성 (한 번만 만들어 재사용)
# (왜) 모델을 메모리에 올리는 데 시간이 걸림 → 이미지마다 새로 만들지 않고 한 번만 로드
# ['ko', 'en'] → 한국어 + 영어를 함께 읽는 모델 조합 (Tesseract 의 'kor+eng' 에 해당)
# gpu=False → GPU 없이 CPU 로 실행 (GPU 가 없거나 VRAM 이 작을 때 안전)
reader = easyocr.Reader(['ko', 'en'], gpu=False)

# 3. 비교할 이미지와 Tesseract 용 언어 지정
# (이미지, Tesseract lang) 쌍 → EasyOCR 은 리더를 만들 때 이미 언어를 정했으므로 lang 이 따로 필요 없음
targets = [
    ("10_ocr/ocr.png", "eng"),              # 영어 문단
    ("10_ocr/ocr_kor.png", "kor"),          # 한글 (얇은 글씨 + 굵은 글씨)
    ("10_ocr/ocr_kor_eng.png", "eng+kor"),  # 파란 배경 + 영어/한글 혼합
]

for path, lang in targets:
    print("=" * 60)
    print(f"[이미지] {path}")

    # 4. Tesseract 로 읽기 (기존 방식)
    tess_text = pytesseract.image_to_string(Image.open(path), lang=lang)
    print("--- Tesseract ---")
    print(tess_text.strip())  # strip() → 앞뒤 공백·줄바꿈 제거

    # 5. EasyOCR 로 읽기
    # readtext(경로) → 글자 영역(박스)마다 [좌표, 글자, 신뢰도] 를 리스트로 반환
    # detail=0       → 좌표·신뢰도는 버리고 글자 문자열만 반환
    # paragraph=True → 가까운 글자 영역을 문단으로 합쳐 줄 단위로 읽기 쉽게 반환
    easy_lines = reader.readtext(path, detail=0, paragraph=True)
    print("--- EasyOCR ---")
    print("\n".join(easy_lines))
