# 09. Transformers pipeline — 문장 유사도 · 감정 · 생성 · 요약 · 번역 (영어 → 한국어)

> 참고: https://261207-260126-bucheon.vercel.app/transformers.html
> 1차 정리본입니다. 공부하면서 몰랐던 내용과 실수한 내용은 맨 아래 "학습 노트"에 계속 추가합니다.

## 학습 흐름

문장 유사도 → 감정 분석 → 텍스트 생성 → 요약 → 요약 + 번역 → 한국어 모델로 바꾸기(과제)

**설치 (터미널, 한 번만)**

```
pip install "transformers<5" "sentence-transformers<6"
pip install deep-translator          # 05 번역에서 사용 (API 키 불필요)
```

모델은 처음 호출할 때 자동으로 내려받아 PC 의 캐시(`~/.cache/huggingface/` 등)에 저장하고, 이후에는 바로 불러옵니다.

| 용어 | 설명 |
|---|---|
| `pipeline("태스크명")` | 모델 · 토크나이저 · 후처리를 한 줄로 묶어 주는 진입점. 태스크명을 바꾸면 작업과 기본 모델이 바뀜 |
| 모델 ID | `작성자/모델명` 형식 (예: `skt/kogpt2-base-v2`) |
| 토크나이즈 | 문장을 모델이 읽는 조각(토큰)으로 쪼개는 일 |
| 임베딩 | 문장을 숫자 좌표(벡터)로 바꾼 것. 의미가 비슷하면 좌표도 가까움 |
| 소프트맥스 | 점수들을 합이 1 인 확률로 바꾸는 함수 |

---

## 01. 문장 유사도 비교 (임베딩 + 코사인 유사도)

문장을 벡터로 바꿔서 의미가 얼마나 비슷한지 숫자로 비교합니다. 단어가 달라도 의미가 같으면 1 에 가깝습니다.

| 단계 | 코드 | 설명 |
|---|---|---|
| 모델 로드 | `SentenceTransformer("all-MiniLM-L6-v2")` | 6레이어 경량 트랜스포머, 384차원 벡터, 영어 전용, CPU 에서도 동작 |
| 인코딩 | `model.encode(문장, convert_to_tensor=True)` | 문장 → 숫자 384개 (PyTorch 텐서) |
| 유사도 | `util.pytorch_cos_sim(emb1, emb2)` | 두 화살표 사이 각도만 비교. 길이는 무시 |
| 출력 | `.item()` | 0차원 텐서를 파이썬 float 으로 변환 |

**코사인 유사도 해석**: 1 = 같은 의미, 0 = 무관, -1 = 반대 의미

---

## 02. 감정 분석 (sentiment-analysis)

문장을 긍정 / 부정과 확신도(0~1)로 분류합니다. 리뷰나 SNS 평판 분석에 쓰입니다.

- `pipeline("sentiment-analysis")` 만 쓰면 기본 모델(`distilbert-sst2`) 이 자동으로 받아집니다. 영어 전용입니다.
- 내부 흐름: 문자열 → 토크나이즈 → 모델 추론 → softmax → 라벨 · 점수
- 반환: `[{'label': 'POSITIVE', 'score': 0.99...}]` 리스트. `score` 는 1 에 가까울수록 확신이 높습니다.

---

## 03. 텍스트 생성 (GPT-2)

입력한 문장을 시드로 받아 다음 토큰을 한 개씩 예측해 이어 씁니다. GPT-2 는 디코더 전용 언어 모델입니다.

| 파라미터 | 의미 |
|---|---|
| `max_new_tokens=50` | 새로 만들 토큰 수. 없으면 너무 길게 생성될 수 있고, 길수록 느려짐 |
| `num_return_sequences=1` | 결과 문장 개수. 2 이상이면 후보 비교 가능 |
| `truncation=True` | 입력이 모델 최대 길이(1024 토큰)를 넘으면 자름 |

- 반환은 `[{'generated_text': str}]` 이고, **입력 문장 + 이어 쓴 문장** 이 한 덩어리로 나옵니다.
- 한계: 한국어에 약하고 사실성을 보장하지 않습니다.

---

## 04. 영문 요약 (T5-small)

긴 영어 단락을 짧은 영어로 요약합니다. 인코더가 원문을 의미 벡터로 압축하고, 디코더가 그 벡터를 다시 글자로 풀어 씁니다.

| 파라미터 | 의미 |
|---|---|
| `min_length=50` / `max_length=70` | 요약의 최소 · 최대 토큰 수 (모델마다 기본값이 달라 명시 권장) |
| `do_sample=False` | 매번 같은 결과가 나오는 결정적 생성 |

- T5 는 모든 NLP 작업을 "텍스트 → 텍스트" 로 통일한 모델이라, 입력 앞에 작업 이름(task prefix) 을 붙여 학습합니다 (예: `summarize: `). 영어 `t5-small` 은 `pipeline` 이 이 접두사를 자동으로 붙여 줍니다.
- 반환: `[{'summary_text': str}]`. 영어 전용입니다.

---

## 05. 요약 + 번역 (T5 요약 → MyMemoryTranslator)

T5 는 영어만 잘하므로 영어 요약을 만든 뒤 외부 번역기로 한국어로 옮깁니다.

흐름: 영어 원문 → T5 요약(영어) → MyMemory 번역 → 한국어 요약

| 번역기 | 언어 코드 | 무료 한도 | 비고 |
|---|---|---|---|
| GoogleTranslator | `'en'` → `'ko'` | 초당 5회(IP 기준) | 강의장 IP 가 차단되어 사용하지 않음 |
| MyMemoryTranslator | `'en-US'` → `'ko-KR'` | IP 당 하루 5,000자 (`email=` 지정 시 50,000자) | 정상 동작 |

- 언어 코드는 `'en-US'`, `'ko-KR'` 형식이어야 합니다. `'en'`, `'ko'` 를 쓰면 `LanguageNotSupportedException` 이 납니다.
- 같은 공용 IP 를 쓰면 `TooManyRequests`(HTTP 429) 가 자주 납니다.
- 번역 코드는 `trans_en_to_ko(sentence)` 함수로 감싸 한 줄로 호출합니다.

---

## 06. 과제 — 한국어 실습

01~04 번 실습 파일을 복사해 파일명의 `_en_` 을 `_kr_` 로 바꾸고, 입력 문장과 모델을 한국어로 바꿉니다. 코드에서 바꿀 곳은 `model="한국어 모델"` 또는 `pipeline("태스크명")` 입니다.

| 번호 | 영어 모델 | 한국어 모델 | 수업 자료의 메모 |
|---|---|---|---|
| 01 유사도 | `all-MiniLM-L6-v2` | `jhgan/ko-sroberta-multitask` | 모델명만 교체 |
| 02 감정 | 기본 모델 | `tabularisai/multilingual-sentiment-analysis` | 라벨 5단계 (Very Negative ~ Very Positive) |
| 03 생성 | `gpt2` | `skt/kogpt2-base-v2` | `repetition_penalty=1.5` 로 반복 억제 |
| 04 요약 | `t5-small` | `eenzeenee/t5-base-korean-summarization` | 원문도 한국어로 |

---

## 정리: 꼭 기억할 것

- `pipeline` 은 태스크명만으로 모델 · 토크나이저 · 후처리를 묶어 줍니다. 모델 ID 를 바꾸면 같은 코드로 다른 언어 · 다른 모델을 쓸 수 있습니다.
- 영어 전용 모델(`all-MiniLM-L6-v2`, 기본 감정 분석, `gpt2`, `t5-small`) 에 한국어를 넣으면 결과가 엉망입니다. 한국어 모델로 바꿔야 합니다.
- 번역 무료 API 는 한도가 있습니다 (MyMemory 는 IP 당 하루 5,000자).
- 모델은 첫 실행에 다운로드 시간과 디스크 용량이 필요합니다.

---

## 내 실습 코드 정리

| 폴더 | 파일 | 모델 | 내용 |
|---|---|---|---|
| `eng/` | `v09_01_sen_en_similar.py` | `all-MiniLM-L6-v2` | 영어 두 문장의 코사인 유사도 |
| `eng/` | `v09_02_sen_en_senti.py` | 기본(distilbert-sst2) | 영어 문장의 긍정 / 부정 |
| `eng/` | `v09_03_sen_en_generation.py` | `gpt2` | 영어 문장 이어 쓰기 |
| `eng/` | `v09_04_sen_en_summary.py` | `t5-small` | 영어 단락 요약 |
| `eng/` | `v09_05_sen_en_summary_trans.py` | `t5-small` + MyMemory | 영어 요약 후 한국어 번역 |
| `kor/` | `v09_01_sen_kor_similar.py` | `jhgan/ko-sroberta-multitask` | 한국어 두 문장의 코사인 유사도 (벡터 768차원) |
| `kor/` | `v09_02_sen_kor_senti.py` | `tabularisai/multilingual-sentiment-analysis` | 한국어 문장의 5단계 감정 |
| `kor/` | `v09_03_sen_kor_generation.py` | `skt/kogpt2-base-v2` | 한국어 문장 이어 쓰기 (`repetition_penalty=1.5`) |
| `kor/` | `v09_04_sen_kor_summary.py` | `eenzeenee/t5-base-korean-summarization` | 한국어 단락 요약 |
| `kor/` | `v09_05_sen_kor_summary_trans.py` | 위 요약 모델 + MyMemory | 한국어 요약 후 영어 번역 (방향 반대) |

## 내가 추가로 학습한 내용

### 1. 실행 로그로 비교한 영어 모델 vs 한국어 모델

내가 파일 주석에 남긴 실행 결과입니다.

| 실습 | 영어 (`eng/`) | 한국어 (`kor/`) |
|---|---|---|
| 01 의미가 다른 두 문장 | 0.0208 | -0.0390 |
| 01 의미가 같은 두 문장 | 0.9723 | 0.9562 |
| 02 긍정문 | POSITIVE 0.9999 | Positive 0.7780 |
| 02 부정문 | NEGATIVE 0.9997 | Negative 0.8555 |

- **코사인 유사도는 음수도 나옵니다.** 의미가 다른 문장이 0 이 아니라 -0.0390 으로 나왔습니다. 값 범위는 -1~1 이고, 0 근처는 "무관" 으로 읽으면 됩니다.
- **두 모델 모두 같은 의미 ≈ 0.95~0.97, 다른 의미 ≈ 0 근처로 잘 갈렸습니다.** 하지만 숫자 자체는 모델마다 다르므로 모델끼리 점수를 직접 비교하면 안 됩니다. 수업 자료의 예시값(약 0.9421)과 내 실행값(0.9723)도 달랐는데, 라이브러리나 모델 버전 차이로 보입니다 (확인하지는 못한 추정).
- **감정 점수가 낮아진 이유**: 영어 모델은 2분류(POSITIVE / NEGATIVE) 라 확률이 한쪽에 몰려 0.999 가 나오지만, 한국어 모델은 5분류(Very Negative ~ Very Positive) 라 확률이 나뉘어 0.78 로 나왔습니다. 확신이 약해진 게 아니라 **분류 단계가 세분화된 것**입니다. "정말 좋아요" 가 `Very Positive` 가 아니라 `Positive` 로 나온 것도 같은 맥락입니다.
- **요약 결과의 모양 차이**: 영어 `t5-small` 은 `people from all walks of life trickled ... . bicycles whizzed past ...` 처럼 **소문자로 시작하고 마침표 앞에 공백이 있으며 원문 구절을 거의 그대로 옮긴** 문장 두 개를 냈습니다. 한국어 모델은 원문 가운데 한 문장을 골라 완성된 문장으로 냈습니다.

### 2. 한국어 모델로 바꾸면서 알게 된 점

- **모델 카드가 사용 설명서입니다.** 모델마다 입력 방식이 다릅니다. 한국어 요약 모델은 모델 카드 예제가 입력 앞에 `"summarize: "` 를 붙입니다. 영어 `t5-small` 은 `pipeline` 이 접두사를 자동으로 붙여 주지만, 이 모델은 설정에 작업별 접두사가 없어서 직접 붙여야 합니다. 직접 비교해 보니 접두사가 없어도 결과는 같았지만, 공식 방식을 따랐습니다.
- **`num_beams=4` (빔 서치)**: 다음 단어를 한 가지로만 고르지 않고 후보 4개를 끝까지 따라가 가장 점수가 높은 문장을 고르는 방식입니다. 한국어 요약을 빔 없이(`max_length=70`) 돌렸을 때는 문장이 "…진하고 포근한" 에서 중간에 끊겼는데, `num_beams=4` 와 `no_repeat_ngram_size=3` 을 주고 길이를 늘리자 한 문장이 끝까지 완성됐습니다.
- **`max_length` 가 짧으면 문장이 중간에 잘릴 수 있습니다.** 한국어 요약은 70 에서 잘려 100 으로 늘렸습니다 (영어 요약은 70 으로 충분했습니다).
- **`truncation=True` 의 쓸모는 모델마다 다릅니다.** `kogpt2` 는 최대 길이 정보가 없어 `truncation=True` 를 주면 "no maximum length" 경고만 나와서 뺐습니다. 반대로 한국어 요약 모델은 입력이 모델 최대 길이(512 토큰)를 넘으면 뒷부분을 자르는 안전장치로 두었습니다 (모델 카드 예제도 같은 옵션을 씀).
- **`repetition_penalty=1.5`**: 이미 나온 토큰의 확률을 깎아 같은 말의 반복을 막는 값입니다 (1.0 은 벌점 없음). 너무 크게(2.0 이상) 잡으면 조사나 어미까지 피해서 문장이 어색해집니다.
- **KoGPT2 는 소형 모델이라 품질에 한계가 있습니다.** 실행해 보니 입력 뒤에 구어체 잡담 같은 글이 이어졌습니다. 샘플링으로 다음 토큰을 고르므로 실행할 때마다 결과도 달랐습니다.
- **번역 방향과 길이 제한**: 요약 후 번역을 한국어 → 영어로 뒤집으면 언어 코드도 `ko-KR` → `en-US` 로 바뀝니다. MyMemory 는 한 번에 500바이트까지만 받는데 한글은 글자당 3바이트라 약 160자만 넘어도 오류가 납니다. 그래서 `re.split(r'(?<=[.!?])\s+', ...)` 로 문장 단위로 나눠 번역한 뒤 이어 붙이는 함수로 만들었습니다.
- **번역기 비교**: 오프라인 모델 NLLB-200(600M) 과 MyMemory 에 같은 한국어 문장을 넣어 봤더니, NLLB 는 《연금술사》를 "Pension Treatment", 코엘료를 "Paolo Coellieri" 로 옮겼고 MyMemory 는 둘 다 정확했습니다. 같은 문장 몇 개만 비교한 결과이고, 책 제목 같은 알려진 문장은 번역 메모리에 있어서 유리했을 가능성이 있습니다.
- **모델 크기**: 한국어 요약 모델은 약 2.2GB 로 영어 `t5-small`(약 240MB) 의 9배 정도입니다. 모델을 바꿀 때는 다운로드 크기와 디스크 용량도 확인해야 합니다.

### 3. 환경과 오류 로그

- **Windows 심볼릭 링크 경고**: `gpt2` 를 처음 받을 때 "your machine does not support symlinks" 경고가 떴습니다. Hugging Face 는 캐시에서 중복 파일을 심볼릭 링크로 줄이는데, Windows 는 개발자 모드를 켜거나 관리자 권한이 있어야 링크를 만들 수 있기 때문입니다. 링크 대신 파일을 복사해 저장하므로 동작에는 문제가 없고 디스크만 조금 더 씁니다. 해결 방법은 세 가지입니다.
  - 코드 맨 위에서 `os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"` (`transformers` 를 import 하기 **전에** 설정해야 적용됨)
  - 터미널에서 `setx HF_HUB_DISABLE_SYMLINKS_WARNING 1` (새 터미널부터 모든 스크립트에 적용)
  - Windows 설정에서 개발자 모드를 켜서 경고 자체를 없앰
- **파일 이름 규칙**: 수업 자료 6번은 `_kr_` 로 바꾸라고 하지만, 내 파일은 `_kor_` 로 지었고 폴더도 `eng/` · `kor/` 로 나눴습니다. 수업 자료도 진행 순서 그림에는 `v09_` 로, 파일 표에는 `v10_` 로 적혀 있어 서로 달랐습니다.
- **받아 둔 모델 캐시**: `gpt2`, `distilbert-sst2`, `all-MiniLM-L6-v2`, `t5-small` 에 더해 한국어 실습에서 `jhgan/ko-sroberta-multitask`, `tabularisai/multilingual-sentiment-analysis`, `skt/kogpt2-base-v2`, `eenzeenee/t5-base-korean-summarization` 이 `~/.cache/huggingface/hub` 에 쌓입니다.

## 학습 노트 (직접 추가)

### 몰랐던 내용

-

### 실수한 내용

-
