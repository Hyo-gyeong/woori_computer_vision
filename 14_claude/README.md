# 14_claude

Claude Code 확장 실습 (플러그인·스킬·에이전트·훅).

## 폴더 안내

| 경로 | 설명 |
|---|---|
| `stock-plugin/` | `market-summary` 스킬과 카카오 확인 훅(`check_kakao.py`)이 든 플러그인 |
| `.claude/` | `dev-cto` 에이전트, 세션 시작 훅(`tarot.py`), `find-skills` 스킬, `settings.json` |
| `.agents/` | `humanizer` 스킬 |
| `skills-lock.json` | 설치한 스킬의 출처·버전 기록 |
| `CLAUDE.md` | 이 폴더의 Claude Code 지침 |

## 이 저장소에 올리지 않은 폴더

자체 `.git` 이 있는 별도 저장소이거나 생성물이라 `.gitignore` 로 제외했습니다.

- `onboarding-briefer/`, `prepush-verify-mailer/`, `review-yojeong/`, `test/`, `test-runner-agent/`: 각각 별도 저장소
- `onboarding-out/`: 생성 결과물

## 질문·헷갈린 점

- 중첩 `.git` 폴더를 `git add` 하면 내용이 아니라 포인터만 올라가나요?
  → 네, 파일 내용은 올라가지 않아서 `.gitignore` 로 제외했습니다.

## 실수

- `16_` 폴더를 올리라고 지칭했지만 그런 폴더는 없었고, 실제 대상은 `06_openapi/` 의 YOLO 파일이었습니다.
