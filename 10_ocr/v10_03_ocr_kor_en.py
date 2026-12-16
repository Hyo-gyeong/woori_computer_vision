# 한글 텍스트 이미지 인식
# 이미지 텍스트 인식
import pytesseract
from PIL import Image
import os

# 1. Tesseract 실행 파일 경로 지정
pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

# 2. 이미지 불러오기
image = Image.open("10_ocr/ocr_kor_eng.png")

# 3. OCR 수행
results = pytesseract.image_to_string(
    image,
    lang='eng+kor'
)

# 4. 결과 출력
print(results)
# Optical Character
# Recognition (OCR)