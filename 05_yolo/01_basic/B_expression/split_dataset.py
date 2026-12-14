# split_dataset.py — raw/<클래스>/ 사진을 dataset/{train,val,test}/<클래스>/ 로 무작위 분할 (복사)
# 사용: A_apple_tomato 폴더에서  python split_dataset.py
# raw 원본은 그대로 두고 복사만 한다 → 다시 나누고 싶으면 dataset 안 사진을 지우고 재실행

import random
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
RAW = ROOT / "raw"
OUT = ROOT / "dataset"
CLASSES = ["happy", "sad", "normal"]  # 순위 서버가 이 이름(영어 소문자)으로 채점
COUNTS = {"train": 150, "val": 25, "test": 25}  # 클래스당 200장 전부 사용 (2026-12-14 normal 200장으로 맞춤)
SEED = 0


def split(files, counts, seed):
    """files(사진 경로 리스트)를 {"train": [...], "val": [...], "test": [...]} 로 나눠 반환"""
    # 섞기
    rng = random.Random(seed)     # 이 함수만 쓰는 난수 생성기 (seed 고정)
    shuffled = list(files)         # 원본을 건드리지 않도록 복사본 만들기
    rng.shuffle(shuffled)        # 리스트를 제자리에서 섞는 메서드
    
    # 연속으로 자르기
    result = {}
    start = 0
    for name, n in counts.items():          # ("train",110) → ("val",20) → ("test",20)
        result[name] = shuffled[start:start+n]
        start += n                       # 다음 구간의 시작점
    return result

for cls in CLASSES:
    files = sorted(p for p in (RAW / cls).iterdir() if p.is_file())
    if len(files) < sum(COUNTS.values()):
        raise SystemExit(f"{cls}: 사진 {len(files)}장 < 필요 {sum(COUNTS.values())}장")
    parts = split(files, COUNTS, SEED)
    for name, chosen in parts.items():
        dst = OUT / name / cls
        dst.mkdir(parents=True, exist_ok=True)
        if any(dst.iterdir()):
            raise SystemExit(f"{dst} 가 비어 있지 않음 → 비우고 다시 실행")
        for p in chosen:
            shutil.copy2(p, dst / p.name)

# 결과 표 + train/val/test 사이에 같은 파일이 없는지 확인
for cls in CLASSES:
    sets = {n: {p.name for p in (OUT / n / cls).iterdir()} for n in COUNTS}
    overlap = (sets["train"] & sets["val"]) | (sets["train"] & sets["test"]) | (sets["val"] & sets["test"])
    print(f"{cls:7s}", "  ".join(f"{n} {len(s)}" for n, s in sets.items()), "| 겹침", len(overlap))
