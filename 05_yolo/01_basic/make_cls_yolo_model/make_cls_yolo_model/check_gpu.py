# check_gpu.py — 내 PC 가 GPU 로 학습할 수 있는지 확인 (제공 도구, 수정 없이 실행만)
# 사용: conda activate yolo-cls  →  python check_gpu.py

import torch

print("PyTorch :", torch.__version__)
print("CUDA 빌드:", torch.version.cuda)  # None 이면 CPU 전용 torch 가 설치된 것

if torch.cuda.is_available():
    p = torch.cuda.get_device_properties(0)
    print("GPU     :", p.name, f"({p.total_memory / 1024**3:.1f} GB)")
    print("→ train() 에 device=0 사용")
elif getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
    print("→ Mac GPU: train() 에 device='mps' 사용")
else:
    print("→ GPU 못 찾음: device='cpu' 로 학습 (느림)")
    print("  NVIDIA 그래픽카드가 있다면 guide/01b 의 CUDA torch 재설치를 확인")
