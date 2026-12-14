# 01b. 학습 환경 · GPU(CUDA) 설정

학습 전용 conda 환경을 새로 만든다. **순서가 핵심** — CUDA 판 PyTorch 를 먼저, ultralytics 를 나중에.
반대로 하면 Windows 에 CPU 전용 torch 가 깔려 GPU 를 못 쓴다.

```
conda create → python setup_gpu.py (GPU 확인 → 맞는 CUDA torch → ultralytics·tensorboard → 설정) → check_gpu.py
```

## 자동 설치 (권장)

```
conda create -n yolo-cls python=3.11 -y
conda activate yolo-cls
python setup_gpu.py
```

`setup_gpu.py` 가 `nvidia-smi` 로 내 GPU·드라이버를 읽어 PyTorch 설치판을 고른다. CUDA Toolkit 은 따로 설치하지 않는다 (PyTorch 안에 포함).

| 드라이버 지원 CUDA (`nvidia-smi` 오른쪽 위) | 설치판 |
|---|---|
| 13.0 이상 | `cu130` |
| 12.8 이상 | `cu128` |
| 12.6 이상 | `cu126` (RTX 50 시리즈는 불가 → 드라이버 업데이트) |
| 11.8 이상 | `cu118` |
| 그 미만 / NVIDIA 없음 | 드라이버 업데이트 안내 / CPU 판 |

구형 GPU(GTX 10 시리즈·Titan V 등, compute capability 7.5 미만)는 드라이버가 새것이어도 `cu126`(11.8~12.5 는 `cu118`)을 고른다. `cu128`·`cu130` 판은 이 GPU 를 지원하지 않는다.

설치 없이 무엇을 고를지만 보려면 `python setup_gpu.py --dry`. 마지막에 `GPU 사용 True` 면 완료 → 아래 3번으로 한 번 더 확인.

아래 1·2·4번은 자동 설치가 실패했을 때 손으로 하는 방법이다.

## 1. 그래픽 드라이버 확인 (Anaconda Prompt)

```
nvidia-smi
```

| 결과 | 의미 |
|---|---|
| 표 오른쪽 위 `CUDA Version: 12.6` 이상 | 아래 `cu126` 명령 그대로 |
| 12.6 미만 | 드라이버 업데이트, 안 되면 `cu118` 로 바꿔 설치 |
| 명령 없음 | NVIDIA 드라이버 미설치 → 강사 호출 (또는 CPU 로 진행) |

## 2. 환경 만들기 · 설치

```
conda create -n yolo-cls python=3.11 -y
conda activate yolo-cls
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu126
pip install ultralytics tensorboard
```

## 3. 확인

```
python check_gpu.py
```

| 출력 | 조치 |
|---|---|
| `GPU : NVIDIA ...` · `device=0 사용` | 완료 |
| `CUDA 빌드: None` | CPU torch 가 깔림 → `pip uninstall -y torch torchvision` 후 2번의 torch 줄 다시 |
| `GPU 못 찾음` (빌드는 있음) | 드라이버 문제 → 1번 다시 |

## 4. Ultralytics 설정 2줄 (1회)

```
yolo settings runs_dir=runs
yolo settings tensorboard=True
```

| 설정 | 이유 |
|---|---|
| `runs_dir=runs` | 결과가 **지금 폴더의 `runs/`** 에 저장. 안 하면 예전에 YOLO 를 처음 돌린 폴더로 저장돼 결과를 못 찾는다 (설정은 PC 사용자 단위라 새 환경도 영향받음) |
| `tensorboard=True` | 학습 곡선·학습률을 TensorBoard 에 기록 (`guide/03`) |

## 참고

https://pytorch.org/get-started/locally/ · https://docs.ultralytics.com/quickstart/
