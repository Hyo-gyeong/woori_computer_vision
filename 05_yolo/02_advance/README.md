# YOLO 심화 02 — 추적 · 히트맵 · 알람 · 블러 · 거리 계산

> `ultralytics.solutions` 와 `model.track()` 으로 CCTV 영상을 분석하는 실습 모음.
> 입력은 공개 CCTV 스트림(m3u8)이나 이 폴더의 mp4 파일이고, 모든 창은 `q` 키로 종료한다.

## 1. 파일 구성

| 파일 | 하는 일 | 핵심 API |
|---|---|---|
| `v05a_01_track.py` | CCTV 스트림의 객체에 ID 를 붙여 추적 | `model.track(frame, persist=True)` |
| `v05a_02_heatmap.py` | 객체가 오래 머문 곳을 열지도로 표시 | `solutions.Heatmap` |
| `v05a_03_alarm.py` | 차량이 N대 이상 잡히면 사진을 첨부해 이메일 발송 | `solutions.SecurityAlarm` 상속 |
| `v05a_04_blur.py` | 얼굴을 찾아 자동으로 블러 처리 | `solutions.ObjectBlurrer` |
| `v05a_05_distance.py` | 클릭한 두 객체 사이의 픽셀 거리 표시 | `solutions.DistanceCalculation` |
| `v05a_06_distance_status.py` | 거리에 따라 Safe / Warning / Danger 상태 출력 | `results.pixels_distance` |
| `people_blur.mp4` · `people_distance.mp4` | 블러 · 거리 실습용 영상 | |

### 올라가지 않는 파일 (`.gitignore`)
| 파일 | 이유 | 준비 방법 |
|---|---|---|
| `password.txt` | Gmail 앱 비밀번호 — 코드에 직접 쓰지 않으려고 분리 (`password.txt`, `*_password.txt` 제외) | 이 폴더에 만들고 첫 줄에 앱 비밀번호 16자리 |
| `yolov11n-face.pt` | `*.pt` 모델 파일은 제외 | 얼굴 전용 모델을 받아 이 폴더에 둠 (`v05a_04_blur.py` 에서 사용) |

## 2. 실행
레포 루트(`woori/`)에서 실행한다 (스크립트 안의 영상·모델 경로가 루트 기준).

```bash
conda activate yolo-cls
python 05_yolo/02_advance/v05a_01_track.py
```
- 스트림 예제(01 · 02 · 03)는 인터넷 연결이 필요하다. 스트림 읽기에 실패하면 "읽기 실패" 를 출력하고 종료한다.
- 추론마다 YOLO 가 돌아서 GTX 1060 3GB 에서는 느리거나 지연될 수 있다.

## 3. 파일별 정리

### 01. 객체 추적 — `v05a_01_track.py`
- `model.track(frame, persist=True)`: 객체마다 ID 를 붙여 프레임이 바뀌어도 같은 객체로 이어서 본다. `persist=True` 는 **이전 프레임 정보를 유지**하라는 뜻이라, 프레임을 한 장씩 따로 넣을 때 꼭 필요하다.
- `cv2.namedWindow("YOLO_TRACKING", cv2.WINDOW_NORMAL)` 로 창 크기를 마우스로 조절할 수 있게 한다.
- 결과 그리기: `results[0].plot()` (`model(...)` · `model.track(...)` 의 반환값은 리스트)

### 02. 히트맵 — `v05a_02_heatmap.py`
- `solutions.Heatmap(model=..., colormap=cv2.COLORMAP_MAGMA)`: 객체가 **한 공간에 지속적으로 머무르는 곳**이 진하게 표시된다. 불법주차 단속처럼 "오래 서 있는 물체" 를 찾는 데 쓸 수 있다.
- 반환값은 `SolutionResults` 객체다. 그래서 `results[0].plot()` 이 아니라 **`results.plot_im`** 으로 그려진 프레임을 얻는다. (01 과 02 의 가장 헷갈리기 쉬운 차이)

### 03. 이메일 알람 — `v05a_03_alarm.py`
- `records=2`: 한 프레임에 2개 이상 탐지되면 메일 1회 (기본 5), `classes=[2]`: 자동차만 탐지
- **비밀번호를 코드에 쓰지 않는다.** `password.txt` 에서 읽어오고, 파일이 없거나 안내 문구 그대로면 메일 인증 전에 메시지를 띄우고 종료한다. 앱 비밀번호는 `abcd efgh ...` 처럼 띄어쓰기가 있어도 공백을 지우고 쓴다. Gmail 은 일반 비밀번호가 아닌 **앱 비밀번호 16자리**가 필요하다.
- **메일 제목·본문은 라이브러리 안에 고정**되어 있어서(`Security Alert` / `Ultralytics alert: N object(s) detected.`) 인자로는 못 바꾼다. 그래서 `SecurityAlarm` 을 상속한 `MyAlarm` 에서 `send_email` 만 다시 정의했다.
  - 제목: `[CCTV 알림] 차량 다수 감지`, 본문: `CCTV에서 자동차 N대가 동시에 감지되었습니다.`, 감지 순간 사진 첨부
  - 한글이 깨지지 않도록 `Header(..., "utf-8")` · `MIMEText(..., "plain", "utf-8")` 를 쓴다.
- **메일은 실행 중 한 번만 간다.** 라이브러리가 첫 발송 뒤 `email_sent = True` 로 두고 다시 보내지 않는다. 여러 번 받으려면 `send_email` 끝에서 `self.email_sent = False` 로 되돌려야 하고, 그러면 조건이 충족될 때마다 메일이 몰릴 수 있어 발송 간격 제한이 필요하다.
- `authenticate(from_email, password, to_email)` 는 SMTP 인증을 **1회만** 하고 세션을 유지한다.

### 04. 얼굴 블러 — `v05a_04_blur.py`
- `solutions.ObjectBlurrer(model=..., blur_ratio=0.5)`: 탐지된 박스 영역을 자동으로 흐리게 한다. `blur_ratio` 는 0.0~1.0 이고 클수록 더 흐리다.
- 기본 `yolo11n.pt` 에 `classes=[0]`(사람)을 주면 **몸 전체**가 블러되지만, **얼굴 1개 클래스만 학습된 `yolov11n-face.pt`** 를 쓰면 얼굴만 가릴 수 있어 개인정보 보호에 더 적합하다 (원래 사람 블러 코드는 주석으로 남김).
- `show=False` 로 라이브러리 창을 끄고 `cv2.imshow("BLUR", results.plot_im)` 으로 직접 띄운다. `cv2.waitKey` 가 없으면 창이 갱신되지 않아 '응답 없음' 이 되고 `q` 로도 못 끈다.

### 05. 거리 계산 — `v05a_05_distance.py`
- `solutions.DistanceCalculation` 은 영상 속 객체 **두 개를 마우스로 클릭**해 중심점 사이의 **픽셀 거리**를 구한다. 좌클릭 = 대상 선택(최대 2개), 우클릭 = 초기화.
- **클릭 연결을 직접 해야 하는 이유**: `show=True` 일 때는 라이브러리가 자기 창(`"Ultralytics Solutions"`)에 마우스 콜백을 연결해 주지만, `show=False` 로 창을 직접 띄우면 연결도 직접 해야 한다.
  ```python
  cv2.namedWindow("DISTANCE", cv2.WINDOW_NORMAL)
  cv2.setMouseCallback("DISTANCE", distance.mouse_event_for_distance)
  ```
  연결을 빼면 클릭해도 거리가 나오지 않는다. 콜백에 쓴 창 이름은 `imshow` 의 창 이름과 같아야 한다.

### 06. 거리 상태 — `v05a_06_distance_status.py`
- `distance.process(frame)` 의 `results.pixels_distance` 로 거리를 받아 상태를 정한다.

  | 거리(px) | 상태 |
  |---|---|
  | 150 이상 | Safe |
  | 100 이상 150 미만 | Warning |
  | 100 미만 | Danger |

- 아직 대상 2개를 고르지 않아 `pixels_distance` 가 `None` 이거나 0 이면 `[거리] ----px [상태] 입력 안됨` 을 출력하고 다음 프레임으로 넘어간다.
- **`q` 키 확인을 `continue` 보다 먼저** 둔다. 뒤에 두면 객체를 고르지 않은 상태에서 `continue` 로 건너뛰어 `q` 로 종료할 수 없다. `imshow` 도 `waitKey` 보다 먼저여야 창이 있어 클릭·키 입력을 받는다.
- 픽셀 거리는 실제 미터가 아니다. 카메라 거리·각도에 따라 같은 간격도 값이 달라지므로 임계값(150, 100)은 영상에 맞게 조정한다.

## 4. 배운 점
- **`model(...)` · `model.track(...)` 과 `solutions` 의 반환값이 다르다.** 앞은 `results[0].plot()`, 뒤(`SolutionResults`)는 `results.plot_im`.
- **`show=False` + 직접 `imshow` 면** 창 이름을 맞추고, `waitKey` 를 반드시 호출하고, 마우스 이벤트가 필요하면 콜백을 직접 연결해야 한다.
- 탐지 수가 많다고 "위험" 은 아니다. 탐지 수는 **장면의 혼잡도**이고 상태 이름은 목적(혼잡 · 거리 등)에 맞게 붙인다.
- 비밀번호 · 토큰은 코드에 쓰지 않고 `.gitignore` 에 넣은 파일에서 읽는다. 올리기 전 `git status` 로 목록을 확인한다.
- 라이브러리가 고정해 둔 동작(메일 문구 등)은 클래스를 **상속해 메서드만 다시 정의**해서 바꿀 수 있다.
