# 07. Groq API — 내 서비스에 AI 연결하기

> 참고: https://261207-260126-bucheon.vercel.app/claude-api.html (파일 이름은 claude-api지만 내용은 **Groq API** 수업입니다)
> 1차 정리본입니다. 공부하면서 몰랐던 내용과 실수한 내용은 맨 아래 "학습 노트"에 계속 추가합니다.

## 학습 흐름

키 발급 → 기본 호출 → 대화형 챗봇 → 챗봇 레포 과제

---

## 01. 키 발급 (무료로 시작)

Groq는 코드에서 AI를 호출하는 통로입니다. 카드 등록 없이 시작할 수 있고, 키는 AI를 쓰기 위한 개인 비밀번호입니다.

**키 받는 순서**

1. console.groq.com 접속
2. 회원가입 (예: 구글 계정)
3. 왼쪽 메뉴 API Keys → Create API Key
4. 키 복사 (`gsk_`로 시작). **생성 직후 한 번만 보이므로** 바로 복사합니다.

**`.env`로 키 관리**

```
# practice/.env
GROQ_API_KEY=gsk_여기에-본인-키
```

```
# .gitignore
.env
```

| 항목 | 설명 |
|---|---|
| `practice/.env` | 실습 폴더의 파일 하나. 02, 03의 코드가 상위 폴더로 올라가며 찾아서 읽음 |
| 키 = 출입증 | 남이 보면 내 사용량을 쓸 수 있고, git에 올리면 누구나 쓸 수 있음 |
| 무료 | 카드 없이 사용. 분당 요청 횟수 제한만 있음 |

> 키는 `.env`에만 둡니다. 코드나 git에 쓰지 말고 변수 이름으로만 불러옵니다.

**FAQ**

- **파일 이름이 왜 점(.)으로 시작하나요?** 관례상 숨김 파일이라 탐색기에서 기본으로 안 보일 수 있습니다.
- **키를 GitHub에 올렸다면?** 유출된 것으로 봅니다. 콘솔에서 폐기(revoke)하고 새 키를 발급받아 교체합니다.
- **`gsk_`는 무엇인가요?** Groq 키임을 나타내는 접두어입니다. 코드에서 잘못된 키를 걸러내는 데 쓸 수 있습니다.

---

## 02. 기본 호출 — 클라이언트 · 모델 · 메시지

`create()` 한 번에 세 가지를 채워 호출합니다. 공식 Groq Python SDK(`groq`)가 URL과 헤더를 대신 채워 줍니다.

| 구성 | 의미 | 예시 |
|---|---|---|
| 클라이언트 | 누구인지(키) | `Groq(api_key=...)` |
| model | 어떤 AI를 쓸지 | `"openai/gpt-oss-20b"` |
| messages | 무슨 말을 할지(대화) | `[{"role": "user", ...}]` |

**순서**

1. 클라이언트 생성: `Groq(api_key=...)`
2. `client.chat.completions.create(model, messages)` 호출
3. `res.choices[0].message.content`에서 답변 텍스트 꺼내기

**설치 (터미널, 한 번만)**: `pip install groq python-dotenv`

**코드 흐름 (`07_groq/v07_02_basic_call.py` 기준)**

```python
from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()                                        # .env 값을 환경변수로 올림
client = Groq(api_key=os.getenv("GROQ_API_KEY"))     # "사용 권한 있음"

res = client.chat.completions.create(
    model="openai/gpt-oss-20b",                      # 무료, 빠름
    messages=[{"role": "user", "content": "한국어로 한 문장 자기소개 해줘"}],
)
print(res.choices[0].message.content)
```

실행은 해당 폴더에서 `python v07_02_basic_call.py`.

**`res.choices[0].message.content` 풀이**

| 부분 | 의미 |
|---|---|
| `res.choices` | 답변 후보 리스트 |
| `[0]` | 첫 번째 답변 |
| `.message.content` | 그 답변의 텍스트 |

**FAQ**

- **`load_dotenv()`를 왜 부르나요?** `.env` 값을 환경변수에 올려야 `os.getenv`로 읽을 수 있습니다.
- **키를 코드에 바로 써도 되나요?** 안 됩니다. 코드를 올리면 키도 공개됩니다.
- **`ModuleNotFoundError: No module named 'groq'`가 나면?** 실습 환경 밖에서 실행한 것입니다. `conda activate llm` 후 pip 설치를 다시 합니다.

---

## 03. 대화형 챗봇 — 터미널에서 계속 묻기

`while` 반복으로 입력을 계속 받고, `messages`에 대화를 쌓아서 AI가 앞 내용을 기억하게 합니다.

**반복 흐름**

1. `input("나: ")`로 입력 받기
2. `exit`이면 `break`로 종료
3. 아니면 `messages`에 role `user`로 추가
4. `chat.completions.create` 호출
5. `AI:`와 답변 출력
6. 답변을 role `assistant`로 `messages`에 추가
7. 반복

핵심: **`messages`가 계속 커지는 것이 AI가 대화를 기억하는 방식**입니다.

```python
messages = []                                # 처음엔 빈 리스트
while True:
    user_input = input("나: ")
    if user_input == "exit":
        break
    messages.append({"role": "user", "content": user_input})
    res = client.chat.completions.create(model="openai/gpt-oss-20b", messages=messages)
    answer = res.choices[0].message.content
    print("AI:", answer)
    messages.append({"role": "assistant", "content": answer})
```

(클라이언트 설정은 02와 동일. 내 실습 파일은 `v07_03_chatbot_1.py`, 종료는 `exit` 입력)

**페르소나 + 온도 설정**

- `messages`의 첫 항목에 `system` 메시지를 넣으면 AI의 성격과 규칙을 정할 수 있습니다 (예: 친절하고 짧게, 한국어로 답하는 도우미).
- 호출에 `temperature=0.7`을 추가합니다. 0이면 매번 비슷한 답, 높을수록 다양한 답이며 범위는 0~2입니다.

| role | 의미 | 추가 시점 |
|---|---|---|
| `user` | 사용자의 말 | `input()` 직후 |
| `assistant` | AI의 답 | 답을 받은 직후 |
| `system` | AI의 성격·규칙 | 맨 처음 |

**FAQ**

- **AI의 답을 왜 다시 추가하나요?** AI는 지난 대화를 스스로 기억하지 못합니다. 호출할 때마다 대화 전체를 보내야 합니다.
- **`while True`는 끝나나요?** `exit`을 입력하면 `break`로 끝납니다.

---

## 04. 챗봇 레포 과제

Groq 키로 챗봇을 만들고 본인 GitHub 레포에 올립니다. 점심 전까지 완료하고 오후에 확인합니다.

**진행 순서**

1. github.com/new에서 레포 생성
2. `GROQ_API_KEY`로 Groq 챗봇 만들기
3. Claude Code(로컬)로 Claude 기능 확장
4. `.env` 확인, `.gitignore`에 들어 있는지 점검
5. `requirements.txt`와 README 작성
6. 구글 드라이브에 링크 제출

- Groq 키 한도가 끝나면 Gemini 키(`GEMINI_API_KEY`)로 바꿔서 진행합니다.

**이름 규칙**

| 항목 | 규칙 |
|---|---|
| 레포 이름 | `YYMMDD_bucheon_chatbot_이니셜` (예: `261214_bucheon_chatbot_kdj`) |
| 작업 폴더 | `wori/YYMMDD_7_groq_api/YYMMDD_bucheon_chatbot_이니셜/` |

**제출 체크리스트**

| 항목 | 기준 |
|---|---|
| `.env` | 레포에 없어야 하고 `.gitignore`에 포함 |
| `requirements.txt` | 필수. 코드가 import하는 라이브러리만 (`groq`, `python-dotenv`) |
| `README.md` | 필수. 설치와 사용법 포함 |
| 드라이브 문서 | 수업 자료 문서에 GitHub 링크 추가 |

- 설치 확인은 `pip install -r requirements.txt`이고, README에도 이 명령을 적습니다.
- **필수 점검: 키가 git에 올라가면 안 됩니다.**

---

## 정리: 꼭 기억할 것

- 키는 `.env`에만 두고 `.gitignore`에 `.env`를 넣습니다. 이 저장소의 `.gitignore`에는 이미 추가했습니다.
- 생성 직후 한 번만 보이는 키는 바로 복사합니다. 유출되면 폐기 후 재발급합니다.
- AI는 기억이 없으므로 매 호출마다 `messages` 전체를 보냅니다.
- `temperature`: 0은 일정한 답, 높을수록 다양한 답 (0~2).
- 실행 전에 `conda activate llm`을 확인하고, 스크립트 폴더에서 실행합니다.
- 무료 사용은 분당 요청 제한이 있습니다.

---

## 내 실습 코드 정리

| 파일 | 내용 |
|---|---|
| `v07_02_basic_call.py` | `.env` 의 키로 `Groq` 클라이언트를 만들어 `create()` 한 번 호출, 답변을 `termcolor` 로 빨갛게 출력 |
| `v07_03_chatbot_1.py` | `while` 루프 + `messages` 누적으로 대화를 기억하는 터미널 챗봇 (`exit` 종료) |
| `v07_03_chatbot_2.py` | 1 에 `system` 메시지(페르소나), `temperature=0.7`, `pyfiglet` 환영 문구를 더한 버전 |

**코드 주석에 적어 둔 필기**

- **API 는 기억이 없다(stateless).** `create()` 는 호출마다 완전히 독립이라서, 이전 대화를 `messages` 에 통째로 다시 보내야 모델이 맥락을 안다.
- **`load_dotenv()`** 는 `.env` 의 `KEY=VALUE` 를 현재 파이썬 프로세스의 환경변수(`os.environ`)에 등록한다. 그래야 `os.getenv("GROQ_API_KEY")` 로 읽을 수 있다.
- **모델 이름의 `20b`** 는 파라미터 규모를 뜻한다. 클수록 성능이 좋지만 속도는 느리다.
- **`temperature`** 는 창의성 조절 값이다. 높을수록 답이 다양하다.

## 과제: 사주 도사 챗봇 (별도 GitHub 레포)

챗봇 레포 과제는 이 저장소에 올리지 않고 **독립 레포 `261215_bucheon_chatbot_shk`** 로 제출한다. 작업 폴더는 `261215_7_groq_api/261215_bucheon_chatbot_shk/` 이고, 이 저장소의 `.gitignore` 가 `261215_7_groq_api/` 를 제외한다 (중첩 저장소 충돌 방지).

- **서비스**: 생년월일시로 사주(오행)를 계산하고, 부족한 기운을 채우는 음식을 부천역 근처 실제 가게에서 골라 말투(도사 · 할머니 · MZ 무당)에 맞게 추천한다. 오행은 요일(목요일=木 …)로 표현한다.
- **구성**: 사주 계산과 가게 검색은 코드(`lunar_python`, 카카오 로컬)가 하고, AI 는 후보 안에서 말투와 해석만 맡는다.
- **API**: Groq(`openai/gpt-oss-120b`) 우선 → 한도 소진 · 오류 시 Gemini(`gemini-3.5-flash`)로 자동 전환, 카카오 로컬 API.
- **오류 처리**: 일시 오류는 3초 간격 최대 2번 재시도, 한도 소진은 재요청 없이 다음 AI 로 전환하고 모두 소진되면 말투에 맞는 안내 후 종료.
- **키 이름**: `GROQ_API_KEY`, `GEMINI_API_KEY`, `KAKAO_REST_API_KEY` (`.env` 에 보관).

### 겪은 점
- 카카오 로컬 API 가 `403 disabled OPEN_MAP_AND_LOCAL service` 를 돌려줬다. 키 문제가 아니라 **앱 설정에서 카카오맵(로컬) 서비스를 켜야** 했다.
- `gemini-2.5-flash` 는 신규 사용자에게 막혀(404) `gemini-3.5-flash` 로 바꿨다. 모델 이름은 `models` 목록 API 로 확인한다.
- 윈도우 콘솔(cp949)에서 이모지를 출력하면 `UnicodeEncodeError` 로 죽는다. 이모지를 빼고 `stdout.reconfigure(errors="replace")` 로 방어했다.
- 입력 검증 없이 `TONES.get(입력, 기본값)` 으로 처리하면 엔터만 쳐도 조용히 기본 말투로 넘어간다. 올바른 값이 올 때까지 다시 묻도록 고쳤다.
- 수정 중 `old` 구간을 잘못 잡아 함수 사이 코드가 통째로 지워진 적이 있다. 큰 수정은 구간을 `index` 로 찾기보다 전체 파일을 다시 쓰고 테스트로 확인한다.
- Groq SDK 는 기본적으로 자동 재시도를 한다. 횟수와 간격을 직접 제어하려면 `Groq(max_retries=0)` 로 끈다.

## 학습 노트 (직접 추가)

### 몰랐던 내용

-

### 실수한 내용

-
