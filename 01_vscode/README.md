# VS Code — 학습 허브 정리

> 출처: https://261207-260126-bucheon.vercel.app/vscode.html

## 내용 요약

개발용 에디터인 VS Code의 환경 설정과 사용법을 소개하는 학습 페이지입니다. 크게 두 부분으로 나뉩니다.

1. **Blobby (VS Code 공식 펫)**
   - 채팅 입력창 위에 앉아서 AI 에이전트와 일하는 동안 반응하는 실험 기능입니다. 점프 미니게임도 들어 있습니다.
   - VS Code 1.141 이상이 필요하고, 점프 게임은 1.145 이상에서 쓸 수 있습니다. 버전은 `도움말 → 정보`에서 확인합니다.
   - 사용 방법
     1. `Ctrl+Alt+I`(Mac: `Ctrl+Cmd+I`)로 채팅 창을 엽니다.
     2. 입력칸에 `/vscode-pet`을 입력하고 Enter를 누릅니다.
     3. Blobby를 마우스로 잡아 던지거나 `←` `→` 키로 움직일 수 있습니다.
     4. 점프 게임은 Agents 창 새 세션 화면에서 Blobby를 우클릭한 뒤 `Play Jump Game`을 고릅니다.
   - 반응: 마우스를 따라 눈동자가 움직이고, 응답이 끝나면 축하합니다. 20초 동안 가만히 두면 잠듭니다.
   - 우클릭 메뉴: 크기 조절(Grow/Shrink/Reset Size), 색 바꾸기(Change Color 또는 `/blobby`), 업적(Achievements)
   - 공식 문서: https://code.visualstudio.com/docs/agents/reference/chat-pet

2. **VS Code 로드맵 (단계별 Python 환경 학습)**
   - **01 VS Code란?** Microsoft가 만든 무료 오픈소스 에디터입니다. 자동 완성, 오류 표시, 디버그 기능이 있고 Windows, macOS, Linux를 지원합니다.
     - 디버그 흐름: 중단점 설정 → `F5` 실행 → 그 줄에서 정지 → 변수 값 확인
   - **02 추천 확장 프로그램:** Python(Microsoft)을 설치하면 Pylance와 Debugger가 함께 들어옵니다. Error Lens는 선택 사항입니다.
   - **03 주요 단축키:** 8개를 소개합니다(아래 핵심 내용 참고).
   - **04 패러다임의 전환:** 소프트웨어 개발은 수동 코딩 → IDE 자동완성 → AI 코드 생성 → AI 네이티브의 4세대로 발전해 왔습니다.

## 핵심 내용

- **Blobby 실행:** `Ctrl+Alt+I`로 채팅을 열고 `/vscode-pet`을 입력합니다. VS Code 1.141 이상이 필요합니다.
- **필수 확장:** Python(Microsoft)을 설치하면 Pylance와 Debugger가 자동으로 포함됩니다.
- **필수 단축키 8개**

  | 단축키 | 기능 |
  |---|---|
  | `Ctrl + P` | 파일 빠른 열기 |
  | `Ctrl + Shift + P` | 명령 팔레트 |
  | ``Ctrl + ` `` | 터미널 열기 |
  | `F5` | 디버그 실행 |
  | `Ctrl + /` | 주석 토글 |
  | `Alt + ↑↓` | 줄 이동 |
  | `Ctrl + D` | 다중 선택 |
  | `Shift + F12` | 참조 찾기 |

- **디버그 흐름:** 중단점 설정 → `F5` 실행 → 정지 → 변수 값 확인
- **개발 패러다임:** 지금은 설계부터 검증까지 AI와 함께하는 **AI 네이티브** 시대입니다.
