# 12. Gradio — 함수 하나로 AI 웹 데모 만들기

> 참고: https://261207-260126-bucheon.vercel.app/gradio.html
> 1차 정리본입니다. 공부하면서 몰랐던 내용과 실수한 내용은 맨 아래 "학습 노트"에 계속 추가합니다.

## 학습 흐름

Gradio 기본(인사) → 번역 웹 → YOLO 이미지 탐지 웹 → 탭으로 한 화면에 묶기(Blocks)

---

## 01. Gradio 란

Gradio 는 **파이썬 함수에 입력창과 출력창을 붙여** 웹 화면으로 만들어 주는 라이브러리입니다. AI 모델을 빠르게 시험해 보는 데모에 많이 씁니다.

```
pip install gradio deep-translator ultralytics
python 12_gradio/v12_02_gradio.py
```

| 구성 | 역할 |
|---|---|
| `gr.Interface(fn, inputs, outputs)` | 함수 1개 ↔ 입력 · 출력을 연결하는 가장 간단한 방식 |
| `gr.Blocks()` | 여러 요소를 직접 배치하는 방식. 탭 · 버튼 · 이벤트를 자유롭게 구성 |
| `.launch()` | 웹앱 실행 (로컬 주소 출력) |
| `.launch(share=True)` | 임시 **공개 URL** 도 함께 만들어 다른 사람이 접속 가능 |

> Streamlit 은 코드 전체를 다시 실행하며 화면을 그리고, Gradio 는 **함수 하나를 입력 → 출력으로 연결**하는 데 집중합니다.

---

## 02. 인사 웹 (`v12_02_gradio.py`)

이름을 입력하면 `"Hello, 이름"` 을 돌려주는 가장 기본 예제입니다.

```python
def say_hello(name):
    return "Hello, " + name

gr.Interface(fn=say_hello, inputs="text", outputs="text").launch(share=True)
```

- `inputs="text"` / `outputs="text"` 처럼 문자열로 쓰면 텍스트 상자가 만들어집니다.

---

## 03. 번역 웹 (`v12_03_gradio_trans.py`)

`deep_translator` 의 `MyMemoryTranslator` 로 영어 문장을 한국어로 번역합니다.

- 언어 코드는 `source="en-US"`, `target="ko-KR"` 형식입니다.
- `title`, `description` 을 주면 화면 위에 제목과 설명이 표시됩니다.

---

## 04. YOLO 이미지 탐지 웹 (`v12_04_gradio_yolo.py`)

이미지를 올리면 YOLO 가 사물을 찾아 박스를 그려 돌려줍니다.

```python
def det_image(image):
    results = model(image)
    return results[0].plot()

gr.Interface(fn=det_image, inputs=gr.Image(type="numpy"), outputs=gr.Image(), ...)
```

- `gr.Image(type="numpy")` 는 올린 사진을 **numpy 배열**로 함수에 넘깁니다.
- 모델은 함수 밖에서 **한 번만** 로드합니다. 함수 안에서 로드하면 요청마다 다시 불러와 느려집니다.

---

## 05. Blocks 로 탭 묶기 (`v12_05_gradio_block.py`)

앞에서 만든 함수 3개를 **그대로** 가져와 탭 3개(인사 · 번역 · YOLO 탐지)로 한 화면에 모읍니다.

```python
with gr.Blocks() as gr_web:
    gr.Markdown("# 내가 만든 AI 웹 모음")
    with gr.Tab("인사"):
        name_box = gr.Textbox(label="이름")
        hello_out = gr.Textbox(label="인사말")
        gr.Button("인사하기").click(fn=say_hello, inputs=name_box, outputs=hello_out)
```

| Interface | Blocks |
|---|---|
| 함수 1개 = 화면 1개 | 화면 배치를 직접 설계 |
| 입력 · 출력 · 버튼이 자동 생성 | `Textbox`, `Button`, `Tab` 을 직접 만들고 `.click()` 으로 연결 |

`.click(실행할 함수, 읽어올 칸, 결과 쓸 칸)` — 입력 칸이 여러 개면 리스트로 전달합니다.

---

## 정리: 꼭 기억할 것

- Gradio 의 핵심은 **함수 + 입력 + 출력** 입니다. 함수만 만들면 웹은 자동으로 붙습니다.
- `share=True` 는 외부에 공개되는 임시 주소를 만듭니다. 개인 정보나 API 키가 걸린 함수에는 주의합니다.
- 여러 기능을 한 화면에 모을 때는 `Blocks` + `Tab` + `.click()` 을 씁니다.

---

## 내 실습 코드 정리

| 파일 | 방식 | 내용 |
|---|---|---|
| `v12_02_gradio.py` | `Interface` | 이름 → 인사말 (`share=True`) |
| `v12_03_gradio_trans.py` | `Interface` | 영어 → 한국어 번역 |
| `v12_04_gradio_yolo.py` | `Interface` | 이미지 업로드 → YOLO 탐지 결과 |
| `v12_05_gradio_block.py` | `Blocks` | 위 3개 기능을 탭으로 묶은 "AI 웹 모음" (`share=True`) |

## 학습 노트 (직접 추가)

### 몰랐던 내용

-

### 실수한 내용

-
