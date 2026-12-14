# setup_gpu.py — 내 GPU 에 맞는 PyTorch(CUDA) + ultralytics 자동 설치 (제공 도구, 수정 없이 실행만)
# 사용: conda create -n yolo-cls python=3.11 -y  →  conda activate yolo-cls  →  python setup_gpu.py
# 확인만 (설치 안 함): python setup_gpu.py --dry

import re
import subprocess
import sys

DRY = "--dry" in sys.argv


def run(cmd):
    print(">", " ".join(cmd))
    if not DRY:
        subprocess.check_call(cmd)


def nvidia():
    """(GPU 이름, compute capability, 드라이버가 지원하는 CUDA 버전) — NVIDIA 없으면 None"""
    try:
        name = subprocess.run(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"],
                              capture_output=True, text=True).stdout.strip().splitlines()[0]
        cap = subprocess.run(["nvidia-smi", "--query-gpu=compute_cap", "--format=csv,noheader"],
                             capture_output=True, text=True).stdout.strip().splitlines()
        cuda = re.search(r"CUDA Version:\s*([\d.]+)", subprocess.run(["nvidia-smi"], capture_output=True, text=True).stdout)
    except (FileNotFoundError, IndexError):
        return None
    cap = float(cap[0]) if cap and re.fullmatch(r"[\d.]+", cap[0]) else 0.0
    return name, cap, float(cuda.group(1)) if cuda else 0.0


def pick(cap, cuda):
    """드라이버 CUDA 버전·GPU 세대로 PyTorch 설치판 선택"""
    if 0 < cap < 7.5:  # GTX 10 시리즈·V100 등 구형 GPU: cu128·cu130 판은 미지원 → cu126 이하만 동작
        return "cu126" if cuda >= 12.6 else "cu118" if cuda >= 11.8 else None
    if cuda >= 13.0:
        return "cu130"
    if cap >= 12.0:  # RTX 50 시리즈(Blackwell)는 cu128 이상만 동작
        return "cu128" if cuda >= 12.8 else None
    if cuda >= 12.8:
        return "cu128"
    if cuda >= 12.6:
        return "cu126"
    if cuda >= 11.8:
        return "cu118"
    return None


gpu = nvidia()
if gpu is None:
    print("NVIDIA GPU/드라이버 없음 → CPU 판으로 설치 (학습은 느림)")
    tag = "cpu"
else:
    name, cap, cuda = gpu
    print(f"GPU: {name}  |  compute capability {cap}  |  드라이버 지원 CUDA {cuda}")
    tag = pick(cap, cuda)
    if tag is None:
        sys.exit("드라이버가 너무 오래됨 → NVIDIA 드라이버 업데이트 후 다시 실행 (https://www.nvidia.com/Download/index.aspx)")
print("선택한 PyTorch:", tag)

# 1) PyTorch 먼저 (ultralytics 를 먼저 깔면 CPU 판 torch 가 들어온다)
pip = [sys.executable, "-m", "pip", "install", "--upgrade"]
run(pip + ["torch", "torchvision", "--index-url", f"https://download.pytorch.org/whl/{tag}"])
# 2) ultralytics · tensorboard
run(pip + ["ultralytics", "tensorboard"])
if DRY:
    print("(--dry: 설치하지 않고 종료)")
    sys.exit()

# 3) Ultralytics 설정 — 결과는 지금 폴더 runs/ 에, 학습 곡선은 TensorBoard 에
from ultralytics import settings  # noqa: E402

settings.update({"runs_dir": "runs", "tensorboard": True})
print("설정: runs_dir=runs, tensorboard=True")

# 4) 확인
import torch  # noqa: E402

ok = torch.cuda.is_available()
print("PyTorch", torch.__version__, "| CUDA", torch.version.cuda, "| GPU 사용", ok)
if tag != "cpu" and not ok:
    sys.exit("GPU 인식 실패 → 오류 화면을 강사에게 보여주세요")
print("완료! train() 에", "device=0" if ok else "device='cpu'", "사용")
