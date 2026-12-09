# Data — 학습 허브 정리

> 출처: https://261207-260126-bucheon.vercel.app/data.html

## 내용 요약

AI 학습에 쓸 데이터를 **수집 → 로컬 촬영 → 자동 수집 → 증강 → 라벨링** 순서로 준비하는 방법을 소개하는 학습 페이지입니다. 로드맵은 7단계입니다. 각 단계 아래의 **📝 내 정리** 항목은 이 디렉터리의 실습 파일(`v04_XX_*.py`)과 `captured_images` 폴더의 결과물에서 정리한 내용입니다.

> 실습 파일의 경로는 모두 `"04_data/captured_images"`처럼 상위 폴더(`woori`) 기준입니다. 터미널을 `woori` 폴더에서 열고 실행해야 경로가 맞습니다.

1. **01 데이터 수집 (공개 데이터)**
   - AI 학습에는 예시 사진·영상이 많이 필요하며, 무료 공개 사이트에서 내려받아 씁니다.
   - 흐름: 공개 데이터 사이트 → CSV·JSON·이미지 다운로드 → 내 데이터셋
   - 주요 소스 5가지와 추가 링크는 아래 핵심 내용에 정리했습니다.

2. **02 데이터 수집 탐구 (과제)**
   - 만들고 싶은 서비스를 먼저 정하고, 그에 필요한 데이터를 탐구합니다.
   - 탐구 질문: ① 서비스 ② 필요한 데이터 ③ 입력값·출력값 ④ 타겟층 ⑤ 자유 작성
   - 제출: `data_이름.md` 파일을 구글 드라이브 제출 폴더에 업로드합니다.

3. **03 로컬 데이터 수집 — 카메라 촬영** (`v04_03_cv2_capture.py`)
   - 웹캠으로 직접 찍어 나만의 이미지 데이터셋을 만듭니다. 설치: `pip install opencv-python`
   - 사진 1장 저장 4단계

     | 단계 | 코드 | 역할 |
     |---|---|---|
     | 1. 폴더 준비 | `os.makedirs(save_dir, exist_ok=True)` | 폴더가 없으면 만듦 |
     | 2. 카메라 켜기 | `cap = cv2.VideoCapture(0)` | 0 = 첫 번째 카메라, 두 번째는 1 |
     | 3. 촬영·저장 | `success, frame = cap.read()` → `cv2.imwrite(경로, frame)` | 한 장 찍어 파일로 저장 |
     | 4. 카메라 끄기 | `cap.release()` | 빠뜨리면 다른 프로그램이 카메라를 못 씀 |

   - 파일명에 **타임스탬프**(`datetime.now().strftime("%Y%m%d_%H%M%S")`, 예: `20260510_143022`)를 쓰면 여러 장을 찍어도 이름이 겹치지 않습니다.
   - 여러 장을 찍으려면 `cap.read()`를 `for`나 `while` 반복문 안에 넣습니다.
   - 📝 내 정리
     - `cv2`는 computer vision의 약자입니다.
     - `cap.read()`는 `(성공 여부, 이미지)` 한 쌍을 돌려주므로 `success, frame`으로 나눠 받습니다(03_python의 언패킹과 같음).
     - 경로는 문자열을 직접 이어 붙이지 않고 `os.path.join(save_dir, 파일명)`으로 만듭니다.
     - "카메라를 찾을 수 없습니다"가 뜨는 경우: 카메라가 연결되지 않았거나, 다른 프로그램(또는 `release()` 안 한 이전 실행)이 카메라를 쓰고 있을 때입니다. 그래서 `cap.release()`를 매번 반드시 호출합니다.

4. **04 함수로 만들기 def** (`v04_04_cv2_capture_def.py`)
   - 03번의 4단계를 `capture_images()` 함수 하나로 묶어, 이름만 부르면 몇 번이든 다시 찍을 수 있게 합니다. 이 함수는 05번 스케줄에 그대로 넘겨 씁니다.
   - 페이지 코드는 마지막에 `cv2.destroyAllWindows()`(OpenCV 창 모두 닫기)도 호출합니다.
   - 📝 내 정리 — 매개변수로 확장한 함수

     ```python
     def capture_images(save_dir: str, file_name: str = "captured_image", ext: str = "jpg"):
         ...
         file_path = os.path.join(save_dir, f"{file_name}_{timestamp}.{ext}")
     ```

     - 저장 폴더, 파일 이름, 확장자를 매개변수로 받아 같은 함수로 여러 상황에 대응합니다. `file_name`과 `ext`에는 기본값을 줬습니다.
     - `ext="png"`로 넘기면 PNG로 저장됩니다. `cv2.imwrite`는 확장자를 보고 형식을 정합니다.
     - **한글 파일명은 저장되지 않습니다.** `file_name = "캠사진"`으로 실행하면 사진이 저장되지 않습니다. Windows에서 `cv2.imwrite`는 경로에 한글이 있으면 에러 없이 실패하므로, 파일명과 폴더명은 영문으로 짓습니다.

5. **05 스케줄 자동 수집 schedule** (`v04_05_schedule.py`, `v04_05_schedule_lab.py`)
   - `schedule` 라이브러리로 04번 함수를 정해진 간격마다 자동 실행합니다. 설치: `pip install schedule`
   - 흐름: 예약을 한 번 설정 → `while True` 안에서 `run_pending()`이 시간이 된 작업만 실행 → 1초 대기. 시작 직후가 아니라 5초, 10초, 15초 시점마다 찍습니다.
   - `.do(함수)`에는 괄호 없이 **함수 이름만** 넘깁니다. `.do(capture_images())`처럼 쓰면 함수가 바로 한 번 실행되고 그 결과(None)가 넘어갑니다.
   - `while True`는 끝나지 않으므로 터미널에서 `Ctrl + C`로 멈춥니다.
   - 📝 내 정리 — 매개변수가 있는 함수 예약하기
     - `.do()` 뒤에 인자를 이어 쓰면 실행할 때 함수에 그대로 전달됩니다.

       ```python
       schedule.every(5).seconds.do(capture_images, save_dir=save_dir, file_name=file_name, ext=ext)
       ```

   - 📝 내 정리 — 실습: 고객사별 수집 일정 (`v04_05_schedule_lab.py`)
     - 목표: "월·수·토요일, 10:30~17:40 사이에만 5초마다" 촬영하기
     - **처음 시도한 방식과 문제점**
       - 처음에는 schedule 예약 3개를 따로 걸었습니다.

         | 문법 | 뜻 |
         |---|---|
         | `every().day.at("10:30", "Asia/Seoul")` | 매일 지정한 시각에 실행 (시간대 지정 가능) |
         | `.until("17:40")` | 이 예약 작업 자체의 **유효기간**(마감). 이 시각이 지나면 예약이 사라짐 |
         | `every(5).seconds` | 5초마다 실행 |
         | `getattr(schedule.every(), "monday")` | `schedule.every().monday`와 같음. 요일 이름을 문자열로 받아 속성처럼 꺼냄 |

       - 하지만 예약끼리는 **서로 AND로 묶이지 않고 각자 따로** 동작합니다. 그래서 5초 촬영이 요일·시간과 상관없이 계속 돌았습니다. `.until("17:40")`도 "매일 17:40까지"가 아니라, 그 시각이 지나면 예약 자체가 영구히 사라진다는 뜻입니다.
     - **고친 방식: 예약은 하나만 걸고, 조건은 `job()` 안에서 거르기**

       ```python
       schedule.every(interval_seconds).seconds.do(job)   # 예약은 5초 간격 하나뿐

       def job():
           now = datetime.now()
           if now.weekday() not in allowed_weekdays:  # 허용 요일이 아니면
               return                                 #   캡처하지 않고 종료
           if not (start <= now.time() <= end):       # 시간대 밖이면
               return                                 #   캡처하지 않고 종료
           capture_images(...)                        # 조건을 통과할 때만 촬영
       ```

       - 5초마다 `job()`이 불리긴 하지만, 조건에 맞을 때만 실제로 촬영합니다.
       - 조건이 안 맞으면 `return`으로 먼저 빠져나갑니다(**early return**). `if`를 겹겹이 중첩하지 않아도 되어 읽기 쉽습니다.
     - **요일 처리: 문자열 → 정수**
       - `datetime.weekday()`는 요일을 정수로 돌려줍니다(월=0 … 일=6). 그래서 `WEEKDAY_MAP`으로 `"monday"` → `0`처럼 바꿔 비교합니다.
       - 변환한 값은 `set()`(`allowed_weekdays`)에 모았습니다. 중복이 저절로 없어지고, `in`으로 포함 여부를 확인하기 좋습니다.
       - `VALID_DAYS`로 요일 이름이 맞는지 먼저 검사하고, 오타가 있으면 `print`로 알려준 뒤 `continue`로 그 요일만 건너뜁니다.
       - `day.strip().lower()`로 앞뒤 공백과 대소문자를 정리합니다. 리스트에 `" wednesday"`처럼 공백이 섞여 있어도 동작합니다.
     - **시각 처리: 문자열 → time 객체**
       - `datetime.strptime("10:30", "%H:%M").time()`으로 문자열을 `time` 객체로 바꿔야 시각끼리 크기를 비교할 수 있습니다.
       - `start <= now.time() <= end`처럼 파이썬은 비교를 이어 쓸 수 있습니다(`start <= t and t <= end`와 같음).
       - 변환은 `job()` 밖에서 한 번만 해 두고, `job()` 안에서는 비교만 합니다.
     - **timezone은 뺐습니다.** `datetime.now()`는 내 PC의 시간대를 기준으로 하므로 `timezone` 변수는 지금 코드에서 실제로 쓰이지 않습니다. 고객사 시간대가 PC와 다르면 따로 처리해야 합니다.
     - 그 밖에: `interval_seconds`의 타입 힌트를 `str`에서 `int`로 바로잡았습니다.

6. **06 데이터 증강 — 이미지 변환** (`V04_06_augmentation.py`)
   - 사진 1장을 회전·밝기·반전 등으로 변형해 학습 데이터를 늘립니다. 학습 이미지가 적으면 모델이 특정 각도·밝기에만 익숙해지기 때문입니다.
   - 설치: `pip install pillow matplotlib`
   - `img.convert("RGB")`: PNG의 투명 채널(RGBA의 A)을 없앱니다. 하지 않으면 `.jpg`로 저장할 때 오류가 납니다.
   - PIL과 OpenCV: 파일 변환·저장은 PIL, 실시간 처리·카메라 연동은 OpenCV를 씁니다.
   - 📝 내 정리 — 페이지의 3가지(회전·밝기·반전)에 **블러와 모자이크를 추가**해 6칸을 모두 채웠습니다.

     | 증강 | 코드 |
     |---|---|
     | 회전 | `img.rotate(90)` (반시계 방향) |
     | 밝기 50% | `ImageEnhance.Brightness(img).enhance(0.5)` |
     | 좌우 반전 | `ImageOps.mirror(img)` |
     | 블러 | `img.filter(ImageFilter.BoxBlur(radius=50))` |
     | 모자이크 | 작게 줄였다가 `Image.NEAREST`로 다시 키우기 |

   - 📝 내 정리 — 모자이크 원리

     ```python
     block = 200                                                    # 클수록 더 뭉개짐
     w, h = img.size
     img_mosaic = img.resize((w // block, h // block), Image.NEAREST)  # 아주 작게 축소
     img_mosaic = img_mosaic.resize((w, h), Image.NEAREST)            # 가까운 픽셀을 복사해 원래 크기로
     ```

     - `NEAREST`가 아닌 기본 방식으로 키우면 블록 경계가 부드럽게 섞여서 모자이크가 아니라 흐린 사진처럼 보입니다.

   - 📝 내 정리 — 시각화와 저장을 반복문으로 줄이기
     - `plt.subplots(2, 3, figsize=(20, 10))`: 2행 3열(6칸), 전체 크기는 가로 20 × 세로 10인치
     - 칸마다 3줄씩 반복하던 코드를 `ax.flatten()`과 `zip`으로 줄였습니다. `flatten()`은 2×3 배열을 6칸짜리 1줄로 펼칩니다.

       ```python
       for a, im, t in zip(ax.flatten(), images, titles):
           a.imshow(im); a.axis('off'); a.set_title(t)
       ```

     - 저장도 `{"파일이름": 이미지}` 딕셔너리를 만들고 `.items()`로 반복해 한 번에 처리했습니다.
     - 결과: `captured_images/`에 `img_rotated`, `img_brightness`, `img_flip`, `img_blur`, `img_mosaic` 5장이 저장됐습니다.

7. **07 데이터 라벨링 — 위치 기록**
   - 이미지 속 객체 위치를 박스(바운딩 박스)로 표시하고 좌표를 기록합니다.
   - **박스 하나 = txt 한 줄**이며, 이미지와 같은 이름의 txt 파일에 저장합니다(형식은 아래 핵심 내용 참고).
   - 라벨링 도구

     | 도구 | 형태 | 특징 |
     |---|---|---|
     | LabelImg | 로컬 설치형 | 2024년 개발 종료, Label Studio로 이전 |
     | Roboflow | 웹 | 브라우저 라벨링, 팀 협업, 자동 증강 |
     | Label Studio | 로컬·웹 겸용 | 무료 오픈소스, 데이터 외부 유출 없음, YOLO 형식 내보내기 |

   - **AI 초안 라벨링:** 예전에는 사람이 박스를 전부 직접 그렸지만, 지금은 AI(YOLO-World, SAM 3)가 초안을 그리고 사람은 검수·수정만 합니다. 모델이 헷갈린 사진만 다시 검수하는 것을 **능동 학습**이라고 합니다.

     ```python
     from ultralytics import YOLOWorld          # pip install ultralytics

     model = YOLOWorld("yolov8s-worldv2.pt")    # 글자로 클래스를 지정하는 탐지 모델
     model.predict("이미지 경로", save_txt=True)  # runs/detect/predict/labels/ 에 txt 저장
     ```

   - **Label Studio 사용 순서:** 회원가입(Sign Up) → 프로젝트 만들기 → 사진 올리기(Data Import) → 라벨 종류 정하기(Labeling Setup → Bounding Boxes) → 박스 그리기(Submit) → 내보내기(Export → YOLO with Images). 결과 zip에는 `images/`, `labels/`, `classes.txt`가 들어 있습니다.
   - **Roboflow로 AI 초안 고치기:** `predict(save_txt=True)`로 만든 txt와 사진, `classes.txt`를 업로드 → Annotate에서 틀린 박스만 수정 → YOLO 형식으로 Export
   - **classes.txt:** YOLO 라벨에는 이름 없이 번호만 있으므로, 번호와 이름을 연결하는 대응표가 필요합니다. 줄 순서가 곧 번호입니다(0번 줄 = 0번 클래스). 없으면 Roboflow에서 박스 이름이 `0`, `2`처럼 숫자로만 보입니다.
   - 학습(`model.train`)에는 `classes.txt` 대신 `data.yaml`의 `names`를 씁니다.
   - YOLO 학습에 쓸 때는 이미지를 `images/train`, 같은 이름의 라벨 txt를 `labels/train`에 둡니다.
   - 📝 내 정리 — 꽃 사진 라벨링 결과 (`captured_images/`)
     - 클래스는 `flower` 하나(0번)이고, 사진마다 꽃 3송이에 박스를 그렸습니다(txt 한 파일에 3줄).
     - 원본(`flowers.jpg`)과 증강 이미지 5장 모두 같은 이름의 txt 라벨이 있습니다.
     - 증강 종류에 따라 박스 좌표가 달라집니다.
       - **회전·반전:** 꽃 위치가 바뀌므로 좌표가 크게 달라집니다. 예를 들어 반전 이미지에서는 x 중심이 `1 - 원래 x` 근처로 옮겨갑니다.
       - **밝기·블러·모자이크:** 위치는 그대로라서 원본과 거의 같은 좌표입니다.
       - 즉, 위치를 바꾸는 증강을 하면 라벨도 다시 만들거나 같이 변환해야 합니다.

## 핵심 내용

- **데이터 준비 흐름:** 수집(공개 데이터 / 카메라) → 자동 수집(schedule) → 증강(Pillow) → 라벨링(Label Studio · Roboflow · YOLO-World)
- **주요 공개 데이터 소스**

  | 이름 | 특징 | 링크 |
  |---|---|---|
  | AIhub | 한국 정부 AI 데이터, 한국어 음성·이미지·영상 | https://www.aihub.or.kr/ |
  | CrowdHuman | 사람 탐지용, 사람 위치 표시 포함 | https://www.crowdhuman.org/ |
  | 서울 열린데이터광장 | 서울시 실시간 데이터 (CCTV·교통·인구) | https://data.seoul.go.kr/ |
  | Pexels | 고화질 사진·영상, 상업적 이용 가능 | https://www.pexels.com/ |
  | EarthCam | 전 세계 실시간 CCTV | https://www.earthcam.com/ |
  | 공공데이터포털 | 정부 부처 공개 데이터 통합 | https://www.data.go.kr/ |
  | Kaggle | 데이터셋·경진대회·노트북 | https://www.kaggle.com/datasets |
  | Hugging Face Datasets | NLP·비전 데이터셋 허브 | https://huggingface.co/datasets |
  | UCI ML Repository | 연구용 고전 데이터셋 | https://archive.ics.uci.edu/ |
  | Google Dataset Search | 데이터셋 메타 검색 | https://datasetsearch.research.google.com/ |
  | Roboflow Universe | 컴퓨터 비전 데이터셋 공유 | https://universe.roboflow.com/ |
  | Open Images (Google) | 약 900만 장, 박스 포함 | https://storage.googleapis.com/openimages/web/index.html |
  | COCO | 33만 장, 80개 카테고리 | https://cocodataset.org/ |
  | ImageNet | 1,400만 장, 2만 개 카테고리 | https://image-net.org/ |

- **설치 명령 모음**

  ```bash
  pip install opencv-python        # cv2 (카메라)
  pip install schedule             # 자동 실행
  pip install pillow matplotlib    # 증강·시각화
  pip install ultralytics          # YOLO-World 자동 라벨링
  pip install label-studio         # 라벨링 도구
  label-studio start               # http://localhost:8080 에서 열림
  ```

  - Label Studio 실행 중 `TypeError: Unknown option 'send_default_pii'`가 나면 `pip install "sentry-sdk<3"` 후 다시 실행합니다.

- **schedule 핵심**

  | 코드 | 역할 |
  |---|---|
  | `schedule.every(5).seconds.do(함수)` | 5초마다 실행 예약 (함수 이름만, 괄호 없이) |
  | `schedule.every(5).seconds.do(함수, 인자=값)` | 인자를 함께 넘겨 예약 |
  | `schedule.every().day.at("10:30")` | 매일 지정 시각 |
  | `schedule.every().monday` | 매주 월요일 |
  | `.until("17:40")` | 예약 자체의 마감 시각 |
  | `schedule.run_pending()` | 시간이 된 작업만 실행 (`while True` 안에서 반복) |

  - 예약 여러 개는 각자 따로 동작합니다. "요일 + 시간대 + 간격"처럼 조건을 겹치려면 간격 예약 하나만 걸고 `job()` 안에서 `if`로 거릅니다.

- **YOLO 라벨 형식 (.txt)**

  ```
  # class x_center y_center width height   (모든 값은 0~1 비율)
  0 0.525 0.376 0.284 0.418
  ```

  | 값 | 계산 |
  |---|---|
  | class | 클래스 번호 (0부터, `classes.txt`의 줄 순서) |
  | x_center | 박스 중심 x ÷ 이미지 너비 |
  | y_center | 박스 중심 y ÷ 이미지 높이 |
  | width | 박스 너비 ÷ 이미지 너비 |
  | height | 박스 높이 ÷ 이미지 높이 |

- **classes.txt 자동 생성**

  ```python
  from ultralytics import YOLOWorld

  model = YOLOWorld("yolov8s-worldv2.pt")
  names = model.names                     # {0: "person", 1: "bicycle", ...}

  with open("classes.txt", "w") as f:
      for number in names:
          f.write(names[number] + "\n")    # 0번부터 한 줄씩
  ```

- **용어**

  | 용어 | 뜻 |
  |---|---|
  | 타임스탬프 | 찍은 시간. 파일명에 쓰면 이름이 겹치지 않음 |
  | 스케줄러 | 정해진 시간·간격에 작업을 대신 실행하는 도구 |
  | 데이터 증강 | 원본을 변형해 학습 데이터 수를 늘리는 것 |
  | 바운딩 박스 | 객체를 둘러싼 사각형 |
  | 정규화 | 픽셀 값을 이미지 크기로 나눠 0~1로 바꾸는 것 |
  | 자동 라벨링 | AI가 박스를 먼저 그리고 사람은 검수하는 방식 |
  | 능동 학습 | 모델이 헷갈린 데이터만 골라 사람이 라벨링하는 방식 |
  | 합성 데이터 | 실제 촬영 대신 생성 AI·시뮬레이션으로 만든 데이터 |

- **내가 겪은 주의점**
  - `cv2.imwrite`는 한글 경로·파일명이면 에러 없이 저장에 실패합니다. 영문을 씁니다.
  - 상대 경로는 터미널을 연 위치 기준입니다. 이 폴더의 코드는 `woori` 폴더에서 실행해야 합니다.
  - 회전·반전처럼 위치를 바꾸는 증강을 하면 라벨 좌표도 새로 만들어야 합니다.
  - schedule 예약 여러 개는 AND로 묶이지 않습니다. `.until()`은 매일의 종료 시각이 아니라 예약 자체의 마감입니다.
