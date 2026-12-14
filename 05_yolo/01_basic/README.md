# YOLO 기초 01 — YOLO 창시자 이야기

> 출처: https://261207-260126-bucheon.vercel.app/yolo.html (YOLO 기초 01번)

## 내용 요약

YOLO가 무엇이고 어떻게 객체를 찾는지, 그리고 탐지 결과를 다듬는 NMS·IoU 설정을 소개하는 단원입니다. 부제는 "YOLO의 시작 — 조셉 레드먼 TED"입니다.

1. **YOLO란?**
   - 10년 전만 해도 컴퓨터는 개와 고양이를 구별하기도 어려웠지만, 지금은 99% 이상 정확하게 구별합니다. 그 변화의 중심에 YOLO가 있습니다.
   - **YOLO = You Only Look Once**("한 번만 본다"). 이미지를 한 번만 보고 얼룩말, 정지 표지판, 사람, 자동차 등을 빠르게 찾아냅니다.
   - 흐름: 이미지·영상 → 한 번 보기 → 모든 객체를 빠르게 찾기
   - 활용 분야

     | 분야 | 예 |
     |---|---|
     | 자율주행 | 도로 위 자동차·사람·신호 인식 |
     | 로봇 | 물체 잡기, 경로 찾기 |
     | 의료 | 암 진단 보조 |

   - 강연 영상 (영어, 자막 있음): [How computers learn to recognize objects instantly | Joseph Redmon (TED)](https://www.youtube.com/watch?v=Cgxsv1riJhI)

2. **YOLO의 탐지 과정 (3단계)**

   | 단계 | 하는 일 |
   |---|---|
   | 1. 그리드 | 이미지를 S × S 칸으로 나눔 |
   | 2. 동시 예측 | 칸마다 박스, 신뢰도, 클래스 확률을 **한꺼번에** 예측 |
   | 3. 최종 탐지 | 확률이 낮은 박스와 겹치는 박스를 지우고 남은 박스만 표시 (NMS) |

   - 출처: Redmon et al. 2016, Figure 2 — https://arxiv.org/abs/1506.02640

3. **1-stage vs 2-stage**
   - **1-stage (YOLO):** 박스 위치와 클래스를 한 번에 예측합니다.
   - **2-stage (Faster R-CNN):** 먼저 객체가 있을 만한 후보 영역을 약 2,000개 제안하고(RPN), 그다음 영역마다 분류하고 박스를 다듬습니다.

     | | 1-stage | 2-stage |
     |---|---|---|
     | 대표 모델 | YOLO, SSD | Faster R-CNN |
     | 속도 | 빠름 (논문 기준 약 45 FPS) | 느림 (논문 기준 약 7 FPS) |
     | 정확도 | 최신 YOLO는 2-stage와 비슷한 수준 | 높음, 작은 객체에 강함 |
     | 쓰임 | CCTV, 자율주행 등 실시간 처리 | 의료, 정밀 검사 |

4. **NMS (Non-Maximum Suppression)**
   - 한 객체에 박스가 여러 개 겹쳐 나오는 것을 정리해 **객체 하나당 박스 하나**만 남기는 과정입니다.
   - 동작 순서
     1. 신뢰도가 `conf`보다 낮은 박스를 버립니다.
     2. 남은 박스 중 신뢰도가 가장 높은 박스를 고릅니다.
     3. 그 박스와 IoU가 `iou` 이상인(많이 겹치는) 박스를 지웁니다.
     4. 객체마다 박스가 하나씩 남을 때까지 반복합니다.
   - 참고: [Ultralytics 용어집 — NMS](https://www.ultralytics.com/ko/glossary/non-maximum-suppression-nms), [WikiDocs](https://wikidocs.net/142645)

5. **IoU와 iou 설정**
   - **IoU (Intersection over Union) = 겹친 넓이 ÷ 합친 넓이.** 0이면 전혀 안 겹치고, 1이면 완전히 같은 박스입니다.
   - 상황별 설정 예

     | 상황 | 설정 | 이유 |
     |---|---|---|
     | 군중, 주차된 차처럼 객체가 빽빽함 | `iou=0.7` | 붙어 있는 서로 다른 객체를 실수로 지우지 않음 |
     | iou를 올렸더니 중복 박스가 생김 | `conf=0.4`도 함께 올림 | 자신 없는 박스를 먼저 걸러냄 |
     | 객체가 드문드문하거나 중복 박스가 많음 | `iou=0.4` | 겹치는 박스를 더 많이 지움 |

   - 코드 예 (군중 사진)

     ```python
     from ultralytics import YOLO

     model = YOLO("yolo11n.pt")
     model.predict("입력 경로(이미지·영상·HTTP 등)", iou=0.7, conf=0.4, save=True)
     ```

## 핵심 내용

- **YOLO = You Only Look Once.** 이미지를 한 번만 보고 모든 객체의 위치와 종류를 동시에 예측하는 **1-stage** 탐지 모델입니다. 그래서 빠르고, 실시간 처리에 적합합니다.
- **탐지 3단계:** 그리드로 나누기 → 칸마다 박스·신뢰도·클래스 동시 예측 → NMS로 정리
- **추론 파라미터**

  | 파라미터 | 기본값 | 올리면 | 내리면 |
  |---|---|---|---|
  | `conf` (신뢰도 기준) | 0.25 | 확실한 것만 남음 (놓치는 객체 증가) | 더 많이 찾음 (오탐 증가) |
  | `iou` (겹침 기준) | 0.5 | 붙어 있는 객체를 살림 (중복 박스 증가) | 겹친 박스를 더 많이 지움 |

- **용어**

  | 용어 | 뜻 |
  |---|---|
  | YOLO | 이미지를 한 번만 보고 객체를 찾는 실시간 탐지 모델 |
  | 1-stage | 위치와 클래스를 한 번에 예측 (빠름) |
  | 2-stage | 후보 영역을 먼저 찾고 나서 분류 (정확, 느림) |
  | NMS | 겹치는 박스 중 가장 확실한 하나만 남기는 과정 |
  | IoU | 두 박스가 겹친 정도. 겹친 넓이 ÷ 합친 넓이 |

---

# 실습 기록 (코드 · 로그 · 질문 정리)

## 1. 폴더 구성

| 경로 | 내용 |
|---|---|
| `v05b_02_cls.py` ~ `v05b_05_seg.py` | 분류 · 탐지 · 포즈 · 세그멘테이션 기본 예제 (입력: `det_input.jpg` · `pose_input.jpg` · `seg_input.jpg`) |
| `v05b_06_train.py` ~ `v05b_09_class.py` | 학습 · 저장 · 추론 파라미터 · 특정 클래스만 탐지 |
| `v05b_10_stream.py` ~ `v05b_12_puttext.py` | CCTV 스트림 → YOLO 탐지 → 화면에 상태 글자 표시 |
| `A_apple_tomato/` | 커스텀 분류 모델 A (apple vs tomato) — 학습·분할·평가 스크립트와 `NOTES.md` |
| `B_expression/` | 커스텀 분류 모델 B (표정: happy · sad · normal) — 같은 구성 + `NOTES.md` |
| `cls_submit_template/` | 제출 양식. `cls_submit/` = 1차 제출본, `cls_submit_v2/` = 데이터 정리 후 재학습한 최신 B 제출본 |
| `make_cls_yolo_model/` | 분류 모델 만드는 방법 가이드 (단계별 `guide/*.md`) |

> 얼굴 사진이 들어 있는 `raw/` · `dataset/` · `_excluded/` 와 학습 결과 `runs/` 는 `.gitignore` 로 제외 (개인정보 · 용량). 비교용으로 받은 `best_B_expression_model/` 도 루트 `.gitignore` 로 제외.

## 2. 파일별 정리

| 파일 | 핵심 | 확인한 점 |
|---|---|---|
| `v05b_06_train.py` | `YOLO("yolo11n-cls.pt").train(...)` 의 주요 인자(epochs · batch · imgsz · patience · freeze · device · name · resume) | `batch=-1` 은 GPU 여유 메모리로 자동 결정 → 실행마다 값이 달라져 실험 비교에는 숫자로 고정해야 함 |
| `v05b_07_save.py` | `model(경로, save=True)` 로 결과 이미지 저장 | 결과는 `runs/detect/predict*/` 에 저장 |
| `v05b_08_param.py` | 추론 인자 `conf` · `max_det` · `save_txt` · `visualize` | `save_txt` 는 클래스/x/y/w/h 라벨 텍스트 생성 → 1차 자동 라벨링에 활용 가능. `visualize` 는 모델이 보는 위치 히트맵 |
| `v05b_09_class.py` | `classes=[0, 2]` (person · car 만) + `iou=0.01` | 클래스 번호는 `print(model.names)` 로 확인. `iou` 를 낮추면 조금만 겹쳐도 하나만 남김 → 밀집도가 낮은 장면에 적합 |
| `v05b_10_stream.py` | `cv2.VideoCapture(m3u8 URL)` 로 CCTV 스트림을 읽어 원본 그대로 표시 | 스트림 연결 확인 단계 |
| `v05b_11_stream_yolo.py` | 위 영상의 프레임마다 `model(frame, conf=0.3)` → `results[0].plot()` | v10 과의 차이 = **프레임마다 YOLO 추론**. 추론이 들어가서 더 느리고(GTX 1060 3GB) 끊기거나 지연될 수 있음 |
| `v05b_12_puttext.py` | 탐지 수 `len(results[0].boxes)` 로 `status` · `color` 를 정해 `cv2.putText` 로 표시 | 아래 3절 참고 |

### 스트림 + 상태 표시 (`v05b_12_puttext.py`)
- 탐지 객체 수에 따라 글자와 색이 바뀜 (OpenCV 색은 **BGR** 순서)

  | 탐지 수 | status | 색 |
  |---|---|---|
  | 10개 이상 | Crowded | 빨강 `(0, 0, 255)` |
  | 5~9개 | Normal | 주황 `(0, 165, 255)` |
  | 4개 이하 | Quiet | 파랑 `(255, 0, 0)` |

- 질문: "객체가 많이 잡히는 게 좋은 거 아닌가? 왜 Danger?" → **탐지 수는 모델 성능이 아니라 장면의 혼잡도**를 뜻함. 그래서 `Danger` 대신 `Crowded / Normal / Quiet` 처럼 장면을 설명하는 중립적인 이름으로 변경. 임계값(10, 5)은 영상에 맞게 조정
- `conf` 를 낮추면 더 많이 잡히지만 오탐도 늘어 카운트가 실제 수와 달라질 수 있음

## 3. 커스텀 분류 모델 프로젝트

### A. apple vs tomato (`A_apple_tomato/`)
- 클래스당 200장 → train 150 / val 25 / test 25 (`split_dataset.py`, seed 0, 겹침 0)
- 실험(30 epoch, seed 0, imgsz 256): 기준선 · batch 32 · freeze 10 모두 val 정확도 1.00 → **정확도는 천장**이라 val loss · 안정성으로 비교. 선택: exp1_base (test 0.98)
- 기준선의 val 이 이미 1.0 이라 `args.yaml` 튜닝으로 더 올릴 여지가 없었음 → 튜닝은 B 로 진행

### B. 표정 happy · sad · normal (`B_expression/`)
**1) args.yaml 튜닝 (기준선 yolo11s, 한 번에 하나씩 · 좋아지면 유지)**

| 시도 | 변경 | val | test | 판정 |
|---|---|---|---|---|
| 기준선 | — | 0.920 | 0.880 | |
| try1 | erasing 0.4 → 0 | 0.907 | 0.920 | 되돌림 (val 하락) |
| try2 | scale 0.5 → 0.2 | 0.907 | 0.893 | 유지 |
| try3 | + dropout 0.3 | 0.920 | 0.920 | 유지 |
| **try4** | **+ cos_lr true** | **0.933** | **0.920** | **최종 선택** |
| try5 | + epochs 40 | 0.893 | 0.893 | 되돌림 (과적합) |

- 위 표는 **normal 을 재검수해 클래스당 200장으로 맞춘 새 dataset(150/25/25)** 에서 6개 설정을 모두 다시 학습해 같은 test 로 채점한 값
- 처음(옛 dataset, 클래스당 195장)에는 val 만 try4 0.973 로 올랐지만 test 는 기준선 0.867 > try4 0.840 으로 뒤집힘 → **val 75장에서 여러 번 고르면 val 점수가 부풀려짐** (선택 편향)

**2) 데이터 개선**
- val 오답을 직접 확인한 결과 5장 중 4장이 **라벨 오류 · 기준과 충돌하는 사진** (normal 에 웃는 얼굴, 눈물+미소의 sad 등) → 모델보다 **데이터 품질**이 점수를 좌우
- normal 189 → 추가 수집 → 정리 → **세 클래스 모두 200장**. `split_dataset.py` 의 `COUNTS` 를 150/25/25 로 변경하고 재분할 (옛 dataset 은 `dataset_old/` 로 보관)
- 재분할하면 val/test 사진이 바뀌므로 **이전 점수와 직접 비교 불가** → 이전 가중치를 재사용하지 않고 history 의 설정(`runs/classify/history/*_args.yaml`)으로 6개를 다시 학습

**3) 다른 베스트 모델(`best_B_expression_model`)과 비교**
- 같은 yolo11s-cls. 차이는 데이터(내 직접 수집 150장 vs 직접 수집 100 + 외부 FER2013 500)와 학습 방식
- 내 test 75장에 상대 모델을 돌리면 0.787, 내 모델은 0.920. 단 내 모델은 이 val · test 로 설정을 고른 것이라 유리한 비교이고, 상대 모델은 FER(48×48 흑백)과 내 사진의 **도메인 차이** 영향이 큼
- 두 모델 모두 가장 많이 틀리는 쌍은 **sad ↔ normal**
- 개선 방향: 데이터 늘리기(외부 데이터는 train 에만, 조금씩), 과적합 줄이기(조기 종료 · dropout · weight_decay), val 확대 또는 seed 평균, **test 는 선택에 쓰지 않고 마지막에 한 번**, sad ↔ normal 경계 보강, 얼굴 crop 학습

## 4. 배운 점 (작업 중 확인한 것)
- **같은 사진이 train 과 val/test 에 나뉘면 점수가 부풀려진다** → 파일 해시 외에 모양 해시(dHash)로 비슷한 사진 검사, 클래스 사이 중복도 검사
- **val 동점이면** 정확도 → val loss → 마지막 10 epoch 안정성 순으로 고르고, test 로는 고르지 않는다 (test 가 선택에 쓰이면 더는 최종시험이 아님)
- 사진 수가 적으면 1장이 1~2%p 라 **1~3장 차이는 우연**일 수 있다 → val 확대 · seed 평균
- 설정이 좋아져도 **긴 학습(epochs ↑)은 큰 모델에서 오히려 과적합**을 키울 수 있다 (yolo11s: 22~27 epoch 무렵이 최적)
- Windows 에서 `model.train()` 은 `if __name__ == "__main__":` 아래에 둬야 한다 (DataLoader worker 가 파일을 다시 import)
- `args.yaml` 의 `model:` 값은 학습에 쓰이지 않고, 모델은 `YOLO("...")` 가 정한다
- 학습 결과 폴더는 덮어써지므로 `history.csv`(성능 한 줄) + `history/<시각>_args.yaml`(설정 스냅샷)로 기록을 남긴다 → 나중에 설정만으로 재학습해 같은 조건에서 비교 가능
- 더 자세한 메모: `A_apple_tomato/NOTES.md`, `B_expression/NOTES.md`

## 5. 실행 방법

```bash
conda activate yolo-cls
cd 05_yolo/01_basic/B_expression
python split_dataset.py        # raw/ → dataset/ (train/val/test) 분할
python train.py "메모"          # args.yaml 설정으로 학습 + history.csv 기록
python eval_test.py            # 최종 모델을 test 로 1회 채점
```
- 단일 파일 예제는 레포 루트에서 `python 05_yolo/01_basic/v05b_08_param.py` 처럼 실행 (경로가 루트 기준)
- CCTV 스트림 예제(`v05b_10~12`)는 `q` 키로 종료

## 6. git 에 올리기
- 얼굴 사진(`raw/` · `dataset/` · `_excluded/`)과 학습 결과(`runs/`)는 `.gitignore` 로 제외돼 있으므로 `git add -A 05_yolo/01_basic` 처럼 폴더째 add 해도 올라가지 않는다
- 올리기 전 `git status --short` 와 `git diff --cached --stat` 로 목록·용량을 확인
- 파일 성격별로 나눠 commit 한다 (스크립트 · 정리 메모 · 제출물 · README)
