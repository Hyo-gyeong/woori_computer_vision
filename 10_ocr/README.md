# 10. OCR — Tesseract · pytesseract 로 이미지 속 글자 읽기

> 참고: https://261207-260126-bucheon.vercel.app/ocr.html
> 1차 정리본입니다. 공부하면서 몰랐던 내용과 실수한 내용은 맨 아래 "학습 노트"에 계속 추가합니다.

## 학습 흐름

OCR 개요 · 설치 → 이미지 텍스트 인식 → `lang` 옵션으로 한국어 · 복합 언어 읽기

---

## 01. OCR 개요 & 설치

OCR(Optical Character Recognition) 은 사진 속 글자를 읽어 텍스트로 바꾸는 기술입니다. 간판, 문서, 손글씨 등에 쓰입니다. 이 수업은 구글이 공개한 OCR 엔진 **Tesseract** 를 파이썬에서 부르는 **pytesseract** 를 사용합니다.

**설치 순서**

1. Tesseract 실행 파일 설치 (Windows: UB-Mannheim 의 Tesseract 설치 파일)
2. 파이썬 라이브러리 설치
3. 코드에서 실행 파일 경로 지정

```
pip install pytesseract pillow
```

| 구성 | 역할 |
|---|---|
| Tesseract | 글자를 읽는 OCR 엔진(실행 파일). 기본 설치 경로 `C:/Program Files/Tesseract-OCR/tesseract.exe` |
| pytesseract | 파이썬에서 Tesseract 를 호출하는 래퍼 |
| PIL (pillow) | 이미지 파일을 열고 닫는 파이썬 이미지 도구 |

> pytesseract 는 엔진을 대신 설치해 주지 않습니다. **Tesseract 실행 파일을 먼저 설치**해야 합니다.

---

## 02. 이미지 텍스트 인식

OCR 은 4단계로 실행합니다: 경로 지정 → 이미지 불러오기 → OCR 수행 → 결과 출력

```python
import pytesseract
from PIL import Image

# 1. Tesseract 실행 파일 경로 지정
pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

# 2. 이미지 불러오기
image = Image.open("10_ocr/ocr.png")

# 3. OCR 수행
results = pytesseract.image_to_string(image, lang='eng')

# 4. 결과 출력
print(results)
```

| 코드 | 역할 |
|---|---|
| `pytesseract.pytesseract.tesseract_cmd` | Tesseract 실행 파일 위치 지정 |
| `Image.open(경로)` | PIL 로 이미지 파일 열기 |
| `image_to_string(image, lang)` | 이미지에서 글자를 뽑아 문자열로 반환 |
| `lang='eng'` | 읽을 언어 지정 (해당 언어팩이 설치돼 있어야 함) |

> 이미지 경로는 **실행한 폴더 기준 상대 경로**입니다. 스크립트를 어느 폴더에서 실행하는지 확인해야 합니다.

---

## 03. lang 옵션 & 결과 해석

`lang` 은 OCR 에게 읽을 언어를 알려 줍니다. `+` 로 여러 언어를 동시에 지정할 수 있습니다.

| lang 값 | 설명 | 비고 |
|---|---|---|
| `eng` | 영어 | 기본값 |
| `kor` | 한국어 | 한국어 언어팩 설치 필요 |
| `eng+kor` | 영어 + 한국어 동시 인식 | |
| `chi_sim` | 중국어 간체 | |
| `jpn` | 일본어 | |

```python
results = pytesseract.image_to_string(image, lang='eng+kor')   # 영어 + 한국어 동시 인식
```

**결과를 다룰 때**

- 결과 문자열에는 줄바꿈(`\n`)이 들어 있으므로 `.strip()` 으로 앞뒤 공백을 제거합니다.
- 해상도가 낮거나 글꼴이 특수하면 인식률이 떨어집니다. **전처리**(흑백 변환, 크기 조정) 로 개선할 수 있습니다.
- 더 정확한 대안으로 딥러닝 기반의 **EasyOCR**, **PaddleOCR** 이 있습니다.

---

## 정리: 꼭 기억할 것

- Tesseract 실행 파일(엔진) 과 pytesseract(파이썬 래퍼) 는 **따로 설치**합니다.
- `tesseract_cmd` 로 실행 파일 경로를 직접 알려 줍니다.
- 읽을 언어는 `lang` 으로 지정하고, 여러 언어는 `+` 로 묶습니다. 한국어는 언어팩이 필요합니다.
- 이미지 경로는 실행 위치 기준입니다.

---

## 내 실습 코드 정리

| 파일 | 이미지 | lang | 내용 |
|---|---|---|---|
| `v10_02_ocr_img.py` | `ocr.png` | `eng` | 영어 문단 이미지를 읽어 출력 |
| `v10_03_ocr_kor.py` | `ocr_kor.png` | `kor` | 한글 문구 이미지를 읽어 출력 |
| `v10_03_ocr_kor_en.py` | `ocr_kor_eng.png` | `eng+kor` | 영어와 한글이 섞인 이미지를 읽어 출력 |
| `v10_04_ocr_easyocr.py` | 위 이미지 3장 | `ko`, `en` | Tesseract 와 **EasyOCR** 결과를 나란히 비교 |
| `v10_05_ocr_paddle.py` | 위 이미지 3장 | `korean` | **PaddleOCR** 로 읽고 평균 신뢰도를 함께 출력 |
| `v10_06_ocr_compare.py` | 위 이미지 3장 | - | Tesseract · EasyOCR · PaddleOCR 을 한 번에 실행해 결과와 걸린 시간을 비교 |

## 내가 추가로 학습한 내용

**실행 로그 분석 (`v10_02_ocr_img.py`)**

주석에 남긴 영어 OCR 결과입니다.

```
This is a lot of 12 point text to test the
ocr code and see if it works on all types
of file format.

The quick brown dog jumped over the
lazy fox. The quick brown dog jumped
over the lazy fox. ...
```

- **이미지의 줄바꿈과 문단 구분이 그대로 `\n` 으로 들어옵니다.** 로그에도 문단 사이 빈 줄이 보입니다. 한 줄로 이어 쓰려면 `.replace("\n", " ")` 나 `.split()` 으로 다시 다듬어야 합니다.
- 수업 자료의 예시 출력은 "Optical Character Recognition (OCR)" 인데, 내 코드 맨 아래 주석 두 줄(`# Optical Character` / `# Recognition (OCR)`)은 그 예시를 그대로 복사한 것이라 내 이미지의 결과와 다릅니다. 결과 주석은 실제 실행 결과로 바꿔야 합니다.

**한국어 · 복합 언어 실습을 위한 준비 (코드와 이미지를 확인한 내용)**

- **한국어 언어팩이 설치돼 있습니다.** `C:/Program Files/Tesseract-OCR/tessdata/` 에 `eng.traineddata`, `kor.traineddata`, `osd.traineddata` 가 있어서 `lang='kor'`, `'eng+kor'` 를 쓸 수 있습니다. 언어팩이 없으면 `lang='kor'` 에서 오류가 납니다.
- **실습 이미지 구성 (이미지를 열어 확인):**
  - `ocr_kor.png`: 같은 문장("굴림체는 생각보다 예쁘다.")을 **얇은 글씨와 굵은 글씨로 두 번** 쓴 이미지입니다. 글씨 굵기에 따라 인식률이 달라지는지 볼 수 있는 구성입니다.
  - `ocr_kor_eng.png`: **파란 배경에 흰 글씨**로 영어("Please leave the door open.") 와 한글("그 문을 열어둔 채로 둬") 이 섞여 있습니다. 배경색과 복합 언어 인식을 함께 시험하는 이미지입니다.
- **한국어 두 파일(`v10_03_ocr_kor.py`, `v10_03_ocr_kor_en.py`) 의 결과 주석은 아직 수업 예시 문구 그대로입니다.** 실제 인식 결과는 아래 "한국어 OCR 엔진 비교" 에 정리했고, 파일의 주석은 실행 결과로 바꿔야 합니다.
- **이미지 경로**: 내 코드는 `Image.open("10_ocr/ocr.png")` 처럼 `10_ocr/` 를 붙인 경로를 씁니다 (수업 자료는 `11_ocr/image.png`). 저장소 최상위 폴더(`woori`) 에서 실행해야 이미지를 찾습니다. `10_ocr` 폴더 안에서 실행하면 같은 경로가 어긋나 파일을 찾지 못합니다.

### 한국어 OCR 엔진 비교 (Tesseract · EasyOCR · PaddleOCR)

Tesseract 로 한글을 읽었더니 인식률이 너무 낮아서, 딥러닝 기반 OCR 두 가지를 더 써서 같은 이미지 3장으로 비교했습니다 (`v10_06_ocr_compare.py`).

| 이미지 | Tesseract | EasyOCR | PaddleOCR |
|---|---|---|---|
| `ocr_kor.png` (한글 2줄) | 거의 못 읽음 (깨진 글자) | "물림체는 생각보다 예쁘 / 국림체는 생각보다 예쁘다" | 굴림체는 생각보다 예쁘다. (두 번, 정확) |
| `ocr_kor_eng.png` (한영 혼합) | 영어만 읽고 한글은 실패 | "열어문 채로 뒤" | Please leave the door open. 그 문을 열어둔 채로 둬 (정확) |
| `ocr.png` (영어 문단) | 줄바꿈까지 정확 | 띄어쓰기 일부 빠짐 ("alot", "seeif") | 마침표까지 정확 |

| | Tesseract | EasyOCR | PaddleOCR |
|---|---|---|---|
| 방식 | 전통 엔진 (글자 모양 분석) | 딥러닝 | 딥러닝 |
| 이 PC(CPU) 에서 걸린 시간 | 약 0.2~0.3초 | 약 1~4초 | 약 3~13초 (첫 이미지는 모델 준비 시간 포함) |
| 한글 | 약함 | 보통 (비슷한 글자를 틀림: 굴→물/국, 둔→문, 둬→뒤) | 3장 모두 정확 |
| 영어 | 정확 | 띄어쓰기 오류 | 정확 |

- **정확도와 속도가 반대로 갑니다.** 가장 정확한 PaddleOCR 이 가장 느렸고, 가장 빠른 Tesseract 가 한글에는 가장 약했습니다. 깨끗한 영어 문서는 Tesseract 로 충분하고, 한글이나 한영 혼합은 PaddleOCR 이 낫다고 볼 수 있습니다. 이미지 3장으로만 본 결과라서 글꼴 · 해상도 · 배경이 다르면 달라질 수 있습니다.
- **EasyOCR 은 `paragraph=True` 를 주면 줄바꿈이 사라집니다.** 가까운 글자 영역을 문단으로 합치기 때문입니다. `detail=0` 은 좌표와 신뢰도를 버리고 글자만 돌려줍니다.
- **PaddleOCR 은 단어(영역) 단위 리스트로 돌려줍니다.** 영어는 단어마다 따로 영역이 잡히는 경우가 있어서 `" ".join(...)` 으로 이어 붙여 읽습니다. `rec_scores` 로 영역별 신뢰도도 볼 수 있습니다.
- **PaddleOCR 의 Windows CPU 오류**: 처음에는 `NotImplementedError: ConvertPirAttribute2RuntimeAttribute not support ...` 가 났습니다. 가속 기능(oneDNN) 과 충돌하는 문제라서, `PaddleOCR(..., enable_mkldnn=False)` 로 끄니 해결됐습니다.
- **모델은 첫 실행에 자동 다운로드됩니다.** EasyOCR 은 `~/.EasyOCR`, PaddleOCR 은 `~/.paddlex` 폴더에 저장됩니다. 둘 다 첫 실행이 오래 걸리고 이후에는 저장된 모델을 씁니다.
- **설치**: `pip install pytesseract easyocr paddlepaddle paddleocr` (Tesseract 프로그램은 따로 설치)

**실행 환경 오류 로그: `ModuleNotFoundError: No module named 'easyocr'`**

`v10_06_ocr_compare.py` 를 실행하자 `easyocr` 가 없다는 오류가 났습니다. 파이썬 파일은 **VS Code 에서 선택한 인터프리터(conda 환경)** 로 실행되는데, `pytesseract` 만 있던 `py311` 환경으로 실행했기 때문입니다. `easyocr`, `paddleocr` 는 `llm` 환경에 설치돼 있었습니다.

- 같은 PC 에서도 conda 환경마다 설치된 패키지가 따로입니다. 오류가 나면 먼저 어느 환경으로 실행했는지 확인합니다.
- VS Code 에서 `Ctrl+Shift+P` → **Python: Select Interpreter** 로 `llm` 을 고르면 해결됩니다 (또는 쓰는 환경에서 `pip install` 을 다시 실행).
- `python -c "import pytesseract, easyocr, paddleocr"` 로 환경별로 패키지가 있는지 확인할 수 있습니다.

## 학습 노트 (직접 추가)

### 몰랐던 내용

-

### 실수한 내용

-
