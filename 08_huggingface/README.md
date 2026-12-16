# 08. Hugging Face — InferenceClient 로 LLM · 이미지 생성 호출하기

> 참고: https://261207-260126-bucheon.vercel.app/huggingface.html
> 1차 정리본입니다. 공부하면서 몰랐던 내용과 실수한 내용은 맨 아래 "학습 노트"에 계속 추가합니다.

## 학습 흐름

토큰 발급 → LLM 채팅 → 이미지 생성 → 허깅페이스 레포 과제

---

## 01. Hugging Face 개요 & InferenceClient 설치

Hugging Face 는 모델 · 데이터셋 · 데모를 공유하는 플랫폼입니다. 모델을 내 PC 에 내려받지 않고도 `InferenceClient` 로 API 처럼 한 줄씩 호출할 수 있습니다.

| 구성 | 설명 |
|---|---|
| Models | LLM, 이미지 생성, 번역, 분류 등 수십만 개의 공개 모델 |
| Datasets | 학습용 데이터 모음 |
| Spaces | Gradio · Streamlit 앱을 올려 두는 호스팅 |
| InferenceClient | 공식 SDK(`huggingface_hub`) 에서 모델 API 를 한 줄로 호출하는 클래스 |

**토큰 받는 순서**

1. huggingface.co/settings/tokens 접속 (가입 · 로그인)
2. **Create new token** → 종류는 **Read** 선택
3. `hf_` 로 시작하는 토큰 복사
4. `.env` 에 한 줄 추가

```
HF_TOKEN=hf_여기에-본인-토큰
```

**설치 (터미널, 한 번만)**: `pip install huggingface_hub python-dotenv`

| 항목 | 설명 |
|---|---|
| `provider="auto"` | 모델마다 호스팅 서버(제공자)가 다르므로 가장 빠른 서버를 자동으로 고르는 옵션 |
| 토큰 = 출입증 | 남이 보면 내 사용량(크레딧)을 쓸 수 있으므로 `.env` 에만 두고 git 에는 올리지 않음 |

---

## 02. LLM 채팅

`chat.completions.create()` 로 질문을 보내고 답을 받습니다. OpenAI API 와 같은 형태라서 Groq 실습(07)과 구조가 거의 같습니다.

**순서**

1. 클라이언트를 한 번 만든다: `InferenceClient(api_key=HF_TOKEN)`
2. `input()` 으로 질문을 받는다
3. `client.chat.completions.create(model, messages)` 호출
4. `completion.choices[0].message.content` 로 답변 텍스트를 꺼낸다

```python
client = InferenceClient(api_key=os.environ["HF_TOKEN"])
completion = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V3.2",
    messages=[{"role": "user", "content": q}],
)
print(completion.choices[0].message.content)
```

- 모델은 `deepseek-ai/DeepSeek-V3.2` 입니다. 모델 이름 뒤에 `:novita` 처럼 제공자를 붙여 서버를 직접 지정할 수도 있습니다.
- `messages` 는 `role`(`user` / `assistant` / `system`) 과 `content` 로 이루어진 리스트입니다.
- 이 코드는 대화 기록 없이 질문 한 개만 보냅니다. 이어서 대화하려면 07 의 챗봇처럼 `messages` 에 쌓아야 합니다.

---

## 03. 이미지 생성 (Text-to-Image)

글로 설명하면 이미지를 만들어 주는 모델을 호출합니다.

| 항목 | 값 |
|---|---|
| 모델 | `black-forest-labs/FLUX.1-dev` (Black Forest Labs) |
| 제공자 | `provider="fal-ai"` |
| 최대 해상도 | 1024×1024 |
| 걸리는 시간 | 1회 실행에 1~3분 (무료 서버 기준) |

```python
client = InferenceClient(provider="fal-ai", api_key=os.environ["HF_TOKEN"])
image = client.text_to_image(q, model="black-forest-labs/FLUX.1-dev")   # PIL.Image 객체 반환
image.save("./tti_result.jpg")                                          # 확장자로 저장 포맷이 정해짐
```

**프롬프트 팁**: 영어로 쓰면 품질이 좋아집니다.

| 종류 | 키워드 예시 |
|---|---|
| 스타일 | digital art, photorealistic, watercolor, anime style |
| 품질 | high quality, 4K, detailed, sharp |

예) `cute cat sitting on a rooftop, sunset, anime style, high quality`

---

## 04. 허깅페이스 레포 과제

원하는 모델로 간단한 서비스를 만들어 본인 GitHub 레포에 올립니다.

**진행 순서**

1. 모델 선정 (huggingface.co/models)
2. 서비스 개발
3. 레포 생성 (github.com/new)
4. `.env` 점검: `HF_TOKEN` 이 git 에 올라가지 않도록 `.gitignore` 에 등록
5. `requirements.txt`, `README.md` 정리
6. 구글 드라이브 수업 문서에 GitHub 링크 추가

| 항목 | 기준 |
|---|---|
| 레포 이름 | `YYMMDD_bucheon_huggingface_이니셜` |
| `.env` | 레포에 없어야 하고 `.gitignore` 에 포함 |
| `requirements.txt` | 필수. 코드가 import 하는 라이브러리만 |
| `README.md` | 필수. 설치와 실행 방법 (`pip install -r requirements.txt` 포함) |
| 드라이브 문서 | 수업 자료 문서에 GitHub 링크 추가 |

> 필수 점검: 토큰이 git 에 올라가면 안 됩니다.

---

## 정리: 꼭 기억할 것

- 토큰은 `.env` 에만 두고 `.gitignore` 에 `.env` 를 넣습니다.
- `InferenceClient` 는 `provider` 를 생략하면 자동(`auto`) 으로 서버를 고르고, 이미지 생성처럼 특정 서버를 쓰려면 `provider="fal-ai"` 처럼 지정합니다.
- 이미지 생성은 무료 서버에서 몇 분 걸릴 수 있습니다.
- 결과 파일은 코드를 **실행한 폴더** 기준으로 저장됩니다.

---

## 내 실습 코드 정리

| 파일 | 내용 |
|---|---|
| `v08_02_llm.py` | `InferenceClient` 로 DeepSeek-V3.2 에 질문 한 개를 보내고 답을 출력 |
| `v08_03_tti.py` | `provider="fal-ai"` 로 FLUX.1-dev 에 설명을 보내 `tti_result.jpg` 로 저장 |

## 내가 추가로 학습한 내용

**내 코드와 수업 예시의 차이 (코드를 읽고 정리)**

- **토큰을 읽는 방식**: 내 코드는 `os.environ["HF_TOKEN"]` 을 바로 읽고 `load_dotenv()` 는 부르지 않습니다. 그래서 `HF_TOKEN` 이 운영체제 환경변수에 미리 등록돼 있어야 하고, 없으면 `KeyError` 가 납니다. `.env` 를 쓰려면 `load_dotenv()` 가 먼저 필요합니다.
- **`provider` 생략**: 02 는 `provider` 를 적지 않았습니다. `huggingface_hub` 문서(2.7.0)에 기본값이 `"auto"` (가장 빠른 제공자 자동 선택) 라고 적혀 있어서, 생략해도 수업 예시의 `provider="auto"` 와 같게 동작합니다.
- **`print(completion.choices[0].message)`**: 내 코드는 `.content` 없이 `message` 객체를 통째로 출력합니다. 답변 글자만 보려면 `.message.content` 를 써야 합니다.
- **결과 파일 위치**: `image.save("./tti_result.jpg")` 는 실행한 폴더 기준이라, 저장소 루트에서 실행하면 `woori/tti_result.jpg` 가 생깁니다. 생성 결과는 용량도 크고 실행할 때마다 바뀌므로 `.gitignore` 에 `tti_result.jpg` 를 추가해 git 에 올라가지 않게 했습니다.
- **파일 이름**: 수업 자료는 `v09_02_llm.py`, `v09_03_tti.py` 로 적혀 있지만 내 파일은 폴더 번호에 맞춰 `v08_` 로 지었습니다.

**과제 결과물: 네컷일기 (별도 레포)**

과제는 이 저장소가 아니라 독립 레포로 제출했습니다. `261216_bucheon_huggingface_shk` (https://github.com/Hyo-gyeong/261216_bucheon_huggingface_shk) 이고, 내 사진으로 만든 캐릭터가 일기를 4컷 웹툰과 기분 스티커로 바꿔 주는 서비스입니다.

- **LLM 로 구조화된 JSON 받기**: 일기를 4컷 시나리오(장면 · 표정 · 설명글 · 대사)로 바꾸는 일을 LLM 에게 맡기고, 응답을 JSON 으로 파싱했습니다. 형식이 깨지거나 표정이 겹치면 이전 답과 지적을 함께 보내 다시 요청합니다.
- **이미지 편집(image-to-image)**: 07 의 `text_to_image` 와 달리 내 얼굴 사진을 참고 이미지로 넣어 같은 얼굴의 캐릭터와 컷을 만듭니다 (`image_to_image`, 제공자 `fal-ai`).
- **오류를 종류별로 나누기**: 401·403(토큰), 402(크레딧)는 바로 중단하고, 429 는 `Retry-After` 가 짧으면 기다렸다 재시도, 길거나 없으면 대체 모델로 전환, 5xx 와 네트워크 오류는 재시도했습니다.
- **`KeyError: 'images'` 로그 분석**: 기분 스티커를 만들 때 fal-ai 가 `images` 항목이 없는 응답을 줘서 `huggingface_hub` 가 `_as_dict(output)["images"][0]["url"]` 에서 죽었습니다. 제공자가 이미지 대신 오류나 거절 메시지를 줬을 때의 모양으로 보이지만, 실제 원인은 확인하지 못했습니다. 스티커 하나가 실패해도 만화 전체가 멈추지 않도록, 이런 응답 형식 오류도 재시도 대상으로 묶고 스티커는 실패해도 건너뛰게 고쳤습니다.
- **생성 이미지 속 글자**: 이미지 모델은 한글을 거의 못 그리므로, 말풍선 글씨는 Pillow 로 직접 얹었습니다.

## 학습 노트 (직접 추가)

### 몰랐던 내용

-

### 실수한 내용

-
