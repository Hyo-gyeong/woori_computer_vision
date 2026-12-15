# YOLO 심화 02 — 추적 · 히트맵 · 알람 · 블러 · 거리 · 구역/선 카운팅 · 속도 · SAHI · SAM · 웹 앱

> `ultralytics.solutions` 와 `model.track()` 으로 CCTV 영상을 분석하고(01~09 · 13), SAHI · SAM · 웹 앱(10~12 · 14~17)까지 다룬 실습 모음.
> 입력은 공개 CCTV 스트림(m3u8)이나 이 폴더의 mp4 · 이미지 파일이고, 영상 창은 모두 `q` 키로 종료한다.

## 1. 파일 구성

| 파일 | 하는 일 | 핵심 API |
|---|---|---|
| `v05a_01_track.py` | CCTV 스트림의 객체에 ID 를 붙여 추적 | `model.track(frame, persist=True)` |
| `v05a_02_heatmap.py` | 객체가 오래 머문 곳을 열지도로 표시 | `solutions.Heatmap` |
| `v05a_03_alarm.py` | 차량이 N대 이상 잡히면 사진을 첨부해 이메일 발송 | `solutions.SecurityAlarm` 상속 |
| `v05a_04_blur.py` | 얼굴을 찾아 자동으로 블러 처리 | `solutions.ObjectBlurrer` |
| `v05a_05_distance.py` | 클릭한 두 객체 사이의 픽셀 거리 표시 | `solutions.DistanceCalculation` |
| `v05a_06_distance_status.py` | 거리에 따라 Safe / Warning / Danger 상태 출력 | `results.pixels_distance` |
| `v05a_07_region.py` | 지정한 구역(다각형) 안의 객체 수를 구역별로 셈 | `solutions.RegionCounter` |
| `v05a_08_get_region.py` | 영상 창을 클릭해 구역 좌표를 얻는 도우미 | `cv2.setMouseCallback` |
| `v05a_09_inandout.py` | 가상 선을 지나는 객체를 IN / OUT 으로 카운트 | `solutions.ObjectCounter` |
| `v05a_10_sahi_img.py` | SAHI 실습용 샘플 이미지 2장 내려받기 | `download_from_url` |
| `v05a_11_sahi_basic.py` | 슬라이싱 없이 한 번에 추론 (비교 기준) | `get_prediction` |
| `v05a_12_sahi_slice.py` | 이미지를 타일로 쪼개 작은 객체까지 탐지 | `get_sliced_prediction` |
| `v05a_13_speed.py` | 차량 속도(km/h) 추정 | `solutions.SpeedEstimator` |
| `v05a_14_sam.py` | 이미지의 모든 물체를 픽셀 단위로 분할하고 추론 시간 측정 | `SAM("sam_b.pt")` |
| `v05a_15_fastsam.py` | 텍스트(`"green leaf"`)로 원하는 물체만 분할 | `FastSAM`, `texts=` |
| `v05a_16_search.py` | 내 사진을 글로 검색하는 웹 앱 | `solutions.SearchApp` |
| `v05a_17_streamlit.py` | 브라우저에서 YOLO 추론을 해 보는 Streamlit UI | `solutions.Inference` |
| `sam.jpg` · `fastsam.jpg` | 14 · 15 실습용 입력 이미지 | |
| `people_blur.mp4` · `people_distance.mp4` | 블러 · 거리 실습용 영상 | |

### 올라가지 않는 파일 (`.gitignore`)
| 파일 | 이유 | 준비 방법 |
|---|---|---|
| `password.txt` | Gmail 앱 비밀번호 — 코드에 직접 쓰지 않으려고 분리 (`password.txt`, `*_password.txt` 제외) | 이 폴더에 만들고 첫 줄에 앱 비밀번호 16자리 |
| `yolov11n-face.pt` | `*.pt` 모델 파일은 제외 | 얼굴 전용 모델을 받아 이 폴더에 둠 (`v05a_04_blur.py` 에서 사용) |
| `sam_b.pt` · `FastSAM-s.pt` | `*.pt` 모델 파일은 제외 | 14 · 15 를 처음 실행하면 자동으로 내려받음 |
| `clip_b32_datacomp.ts` (약 290MB) | GitHub 파일 100MB 제한, 자동으로 다시 받아짐 | FastSAM 의 텍스트 프롬프트(15)나 SearchApp(16)을 쓸 때 ultralytics 가 자동 다운로드 |
| `demo_data/` | `v05a_10` 이 다시 만들 수 있음 | `python 05_yolo/02_advance/v05a_10_sahi_img.py` |
| `sahi/` · `fastsam_result.jpg` · `runs/` | 실행 결과물 | 각 스크립트를 실행하면 생김 |

## 2. 실행
레포 루트(`woori/`)에서 실행한다 (스크립트 안의 영상·모델 경로가 루트 기준).

```bash
conda activate yolo-cls
python 05_yolo/02_advance/v05a_01_track.py
```
- 스트림 예제(01 · 02 · 03 · 07 · 08 · 09 · 13)는 인터넷 연결이 필요하다. 스트림 읽기에 실패하면 "읽기 실패" 를 출력하고 종료한다.
- 16 은 실행 후 브라우저에서 `http://127.0.0.1:5000` 으로 접속하고, 17 은 `pip install streamlit` 후 `streamlit run 05_yolo/02_advance/v05a_17_streamlit.py` 로 실행한다 (`python` 으로 직접 실행하지 않는다).
- 11 · 12 는 `demo_data/` 의 이미지를 쓰므로 먼저 `v05a_10` 을 한 번 실행한다.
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

### 07. 구역 카운팅 — `v05a_07_region.py`
- `solutions.RegionCounter(model=..., region={"region-01": [(x, y), ...]}, show=False)`: 지정한 다각형 구역 안에 들어온 객체 수를 **구역별로** 센다. dict 키로 구역을 구분하므로 `"region-02"` 를 더하면 여러 구역을 따로 센다.
- **구역을 설정하는 이유**: 화면 전체가 아니라 횡단보도 · 주차 구역 · 출입구처럼 **관심 장소의 통행 · 점유만** 세기 위해서다. 구역 밖 탐지는 집계에서 빠지므로 노이즈가 줄어든다.
- **`cv2.resize(frame, (640, 480))` 를 쓰는 이유**: 구역 좌표가 640×480 화면을 기준으로 잡은 값이라, 입력 프레임도 같은 크기로 맞춰 **좌표계를 통일**해야 한다. CCTV 원본 해상도는 스트림마다 달라서 그대로 넣으면 같은 좌표가 화면의 다른 위치를 가리켜 구역이 엉뚱하게 잡힌다. 입력이 작아져 추론이 빨라지는 효과도 있다.
- `conf=0.1` (주석 처리): 저화질 CCTV 에서 탐지가 끊기면 임계값을 낮춰 본다.
- 반환값은 `SolutionResults` 라서 `results.plot_im` 으로 그린다.

### 08. 구역 좌표 얻기 — `v05a_08_get_region.py`
- `cv2.setMouseCallback("GET_X_Y", mouse_callback)`: **지정한 창에서 마우스 이벤트가 생길 때마다 호출할 함수를 등록**한다. 콜백은 `(event, x, y, flags, param)` 형태이고, 여기서는 좌클릭(`cv2.EVENT_LBUTTONDOWN`) 때 좌표 `(x, y)` 를 `points` 에 저장하고 출력한다.
- 창(`namedWindow`)을 먼저 만들어야 하고, 콜백에 쓴 창 이름이 `imshow` 의 창 이름과 같아야 한다.
- 꼭짓점은 좌상 → 좌하 → 우하 → 우상 순서로 클릭해 07 의 `region_points` 에 넣는다. **07 과 같은 640×480 resize 를 거쳐야** 클릭한 좌표가 그대로 맞는다.

### 09. 선 통과 IN / OUT — `v05a_09_inandout.py`
- `solutions.ObjectCounter(model=..., region=[(241, 290), (448, 235)])`: 점 2개면 가상의 **선**을 지나는 객체를 IN / OUT 으로 세고, 4개면 다각형 영역으로 센다. 탐지 · 트래킹 · 통과 판정 · 카운트가 한 번에 처리된다.
- 트래킹을 솔루션이 내부에서 하므로 01 처럼 `persist=True` 를 직접 넘길 곳이 없다 (내부에서 처리하는 것으로 이해했고, ultralytics 소스로 확인이 필요하다).
- ID 가 자주 바뀌어 카운트가 흔들리면: `conf` 를 낮춰 탐지가 끊기지 않게 하고(오탐은 늘어남), `classes` 로 필요한 클래스만 남기고, `tracker="bytetrack.yaml"` · 트래커 설정의 `track_buffer` 를 조정해 본다 (인자 이름은 버전별 확인 필요). 작은 `yolo11n` 은 탐지가 불안정해 모델을 키우는 방법도 있다.

### 10. SAHI 샘플 이미지 — `v05a_10_sahi_img.py`
- `sahi.utils.file.download_from_url` 로 작은 차량 사진(`small-vehicles1.jpeg`)과 항공 지형 사진(`terrain2.png`)을 `demo_data/` 에 내려받는다. 이 폴더는 `.gitignore` 대상이라 스크립트로 다시 만든다.

### 11. SAHI 기본 추론 — `v05a_11_sahi_basic.py`
- `AutoDetectionModel.from_pretrained(model_type="ultralytics", model_path="yolo11n.pt", confidence_threshold=0.4)` 로 모델을 불러오고 `get_prediction` 으로 사진을 **통째로 한 번에** 추론한다. 12 와 비교할 기준 숫자를 만든다.
- `export_visuals(export_dir="sahi/", file_name="result_org")`: `export_dir` 은 **폴더** 경로이고 `file_name` 은 확장자 없이 쓴다. 결과는 `sahi/result_org.png`. 탐지 수는 `len(results.object_prediction_list)`.

### 12. SAHI 슬라이싱 — `v05a_12_sahi_slice.py`
- `get_sliced_prediction(..., slice_height=600, slice_width=600, overlap_height_ratio=0.05, overlap_width_ratio=0.05)`: 큰 이미지를 600×600 타일로 쪼개 각각 추론한 뒤 합친다. 원본을 모델 입력 크기로 줄이면 사라지는 **작은 객체**를 잡는 데 쓴다. 타일 경계에 걸친 객체를 놓치지 않도록 5% 겹치게 자른다.
- `export_visuals(export_dir="sahi/")` 에 파일명을 주면 그 이름의 *폴더* 가 만들어진다. 저장 이름은 SAHI 가 `prediction_visual.png` 로 정한다.
- ⚠️ 11 은 `small-vehicles1.jpeg`, 12 는 `terrain2.png` 로 **서로 다른 이미지**다. SAHI 효과를 숫자로 비교하려면 같은 이미지에 11 과 12 를 모두 돌려야 한다.

### 13. 속도 추정 — `v05a_13_speed.py`
- `solutions.SpeedEstimator(model=..., max_speed=120, meter_per_pixel=0.2, classes=[2], line_width=1)`: 차량(`classes=[2]`)을 추적하며 이동 거리로 속도(km/h)를 추정한다. `max_speed` 를 넘는 값은 상한으로 표시한다.
- **`meter_per_pixel`**: 픽셀 1개가 실제 몇 미터인지 정하는 값이라 카메라 환경마다 **직접 보정해야** 한다. 보정하지 않으면 표시되는 속도는 참고용일 뿐이다.

### 14. SAM — `v05a_14_sam.py`
- `SAM("sam_b.pt")` 는 Meta 의 Segment Anything Model 로, 학습 없이 이미지의 물체를 픽셀 단위로 분할한다. `model(path, save=True)` 로 결과를 저장하고 `time.time()` 으로 추론 시간을 잰다. 무거워서 CPU 에서는 오래 걸린다.

### 15. FastSAM — `v05a_15_fastsam.py`
- `FastSAM("FastSAM-s.pt")` 는 SAM 을 YOLO 구조로 가볍게 만들어 훨씬 빠르다. `model(source, texts="green leaf")` 처럼 **텍스트 한 구절로 원하는 물체만** 골라 분할한다 (이 기능이 CLIP 모델을 자동 다운로드한다).
- `results[0].plot()` 은 마스크가 합성된 **이미지 배열**이라 그대로 `print` 하면 숫자가 쏟아진다. `cv2.imwrite` 로 저장하고 경로만 출력한다. 14 와 추론 시간을 비교해 본다.

### 16. 이미지 검색 웹 앱 — `v05a_16_search.py`
- `solutions.SearchApp(device="cpu")` → `app.run(debug=True)` 로 로컬 웹 서버를 띄우고 브라우저에서 `http://127.0.0.1:5000` 으로 접속해 사진을 글로 검색한다. `data="내 사진 폴더"` 로 검색 대상을 지정할 수 있다. `debug=True` 는 개발용이다.

### 17. Streamlit 추론 UI — `v05a_17_streamlit.py`
- `solutions.Inference(model="yolo11n.pt").inference()` 한 줄로 브라우저에서 모델을 고르고 영상 · 웹캠으로 추론하는 화면이 뜬다. `pip install streamlit` 후 `streamlit run 파일경로` 로 실행한다.

## 4. 배운 점
- **`model(...)` · `model.track(...)` 과 `solutions` 의 반환값이 다르다.** 앞은 `results[0].plot()`, 뒤(`SolutionResults`)는 `results.plot_im`.
- **`show=False` + 직접 `imshow` 면** 창 이름을 맞추고, `waitKey` 를 반드시 호출하고, 마우스 이벤트가 필요하면 콜백을 직접 연결해야 한다.
- 탐지 수가 많다고 "위험" 은 아니다. 탐지 수는 **장면의 혼잡도**이고 상태 이름은 목적(혼잡 · 거리 등)에 맞게 붙인다.
- 비밀번호 · 토큰은 코드에 쓰지 않고 `.gitignore` 에 넣은 파일에서 읽는다. 올리기 전 `git status` 로 목록을 확인한다.
- 라이브러리가 고정해 둔 동작(메일 문구 등)은 클래스를 **상속해 메서드만 다시 정의**해서 바꿀 수 있다.
- **좌표를 쓰는 기능(구역 · 선)은 입력 크기를 고정**해야 한다. 좌표를 얻는 도구(08)와 쓰는 코드(07 · 09)가 같은 `resize` 크기를 써야 한다. `cv2.setMouseCallback` 은 창 이름으로 연결한다.
- **`solutions` 는 탐지 · 트래킹 · 계산을 한 번에 해 주는 대신**, 내부 동작(`persist` 등)을 직접 만질 수 없다. 세밀하게 제어하려면 `model.track()` 으로 돌아가 직접 구현한다.
- **작은 객체는 SAHI 로 슬라이싱**한다. 효과를 비교하려면 같은 이미지에서 기본 추론과 슬라이싱 추론의 탐지 수를 본다.
- **SAM 은 정확하지만 무겁고, FastSAM 은 빠르고 텍스트로 대상을 고를 수 있다.** 용도에 맞춰 추론 시간과 결과를 비교한다.
- **자동으로 내려받는 모델 · 데이터(`*.pt`, `clip_b32_datacomp.ts`, `demo_data/`)는 `.gitignore` 에 넣는다.** GitHub 는 파일 하나가 100MB 를 넘으면 push 를 거부한다.
