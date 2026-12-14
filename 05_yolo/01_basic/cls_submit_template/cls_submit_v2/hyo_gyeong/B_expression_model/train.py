# 베스트 실험: try4 (yolo11s + scale 0.2 + dropout 0.3 + cos_lr true — 새 dataset 클래스당 200장 재학습, val 0.933 · test 0.920)
# train.py — B 표정 분류 모델 (happy · sad · normal) 학습
# 사용: conda activate yolo-cls → B_expression 폴더에서  python train.py
# 실험 결과(exp1~6 비교)는 README 표에 기록 → 이 파일은 그중 베스트(exp5) 설정만 남김
#
# 설정은 코드가 아니라 args.yaml 에서 관리한다 (강사님 방식)
#   runs/classify/train/args.yaml 의 값을 바꾸고 → 다시 python train.py
#   결과는 항상 runs/classify/train/ 에 덮어씀 (args.yaml 의 name: train · exist_ok: true · save_dir)
#   → 덮어써지기 전에 log_run() 이 기록을 남김:
#      runs/classify/history.csv              실행 1번 = 1줄 (설정 요약 + 성능)
#      runs/classify/history/<시각>_args.yaml  그 실행의 설정 전체 복사본
#
# 사용 예: args.yaml 에서 erasing: 0.4 → 0.0 으로 바꾸고   python train.py "erasing 0.4→0"
#
# args.yaml 에서 바꿔볼 만한 값 (현재 = 베스트, 분류 학습 코드에서 실제로 쓰이는 것만)
#   학습: epochs: 30 · batch: 16 · patience: 100 · freeze: 0 · dropout: 0.3 (베스트) · cos_lr: true (베스트)
#         optimizer: auto · lr0: 0.01  ← optimizer 가 auto 면 lr0 는 무시됨 (바꾸려면 optimizer: AdamW 등으로 함께)
#   고정: imgsz: 256(챌린지 조건) · seed: 0(공정 비교)
#   증강(분류에서 실제로 쓰이는 것): scale: 0.2 (베스트) · fliplr: 0.5 · flipud: 0.0 · auto_augment: randaugment · erasing: 0.4
#                                  hsv_h / hsv_s / hsv_v 는 auto_augment: null 일 때만 효과
#   degrees · translate · shear · perspective · mosaic · mixup 등은 탐지용 → 분류에선 바꿔도 효과 없음
#
# 주의: args.yaml 의 model: 값은 학습에 쓰이지 않는다. 모델은 아래 YOLO("...") 가 정함 → 두 곳을 같게 유지

# 1. 라이브러리 불러오기
import csv
import shutil
import sys
from datetime import datetime
from pathlib import Path

from ultralytics import YOLO
from ultralytics.utils import YAML

RUN = Path("runs/classify/train")            # 매번 덮어써지는 결과 폴더
HISTORY = Path("runs/classify/history.csv")  # 덮어써지지 않는 성능 이력
SNAP = Path("runs/classify/history")         # 덮어써지지 않는 설정 스냅샷


def log_run(memo=""):
    """방금 끝난 학습의 설정·성능을 history 에 한 줄 추가 (train/ 이 다음 실행에 덮어써지기 전에)"""
    args = YAML.load(RUN / "args.yaml")  # 이번 실행에 실제로 쓰인 설정 (dict)
    rows = [{k.strip(): v for k, v in r.items()} for r in csv.DictReader(open(RUN / "results.csv", encoding="utf-8"))]
    acc = [float(r["metrics/accuracy_top1"]) for r in rows]  # epoch 별 val 정확도
    loss = [float(r["val/loss"]) for r in rows]              # epoch 별 val loss
    best = max(acc)
    i = max(j for j, a in enumerate(acc) if a == best)       # best.pt 가 저장된 epoch 의 위치 (동점이면 뒤쪽)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    SNAP.mkdir(parents=True, exist_ok=True)
    shutil.copy(RUN / "args.yaml", SNAP / f"{stamp}_args.yaml")

    row = {
        "stamp": stamp,                        # 실행 시각 = 스냅샷 파일 이름 (history/<stamp>_args.yaml)
        "memo": memo,                          # 왜 바꿨는지:  python train.py "erasing 0.4→0 (입 가림 줄이기)"
        # ── 성능 (val 기준) ──
        "val_acc": best,                       # 최고 val 정확도 (1순위)
        "best_epoch": i + 1,                   # best.pt 가 저장된 epoch
        "val_loss": round(loss[i], 4),         # 그 epoch 의 val loss (동점 판정, 2순위)
        "epochs_run": len(rows),               # 실제로 돈 epoch (patience 로 일찍 멈췄는지)
        "time_min": round(float(rows[-1]["time"]) / 60, 1),
        # ── 학습 설정 ──
        "epochs": args["epochs"],
        "batch": args["batch"],
        "patience": args["patience"],
        "freeze": args["freeze"],
        "optimizer": args["optimizer"],        # auto 면 lr0 는 무시되고 자동 결정
        "lr0": args["lr0"],
        "cos_lr": args["cos_lr"],
        "dropout": args["dropout"],            # 분류 헤드의 dropout 비율
        # ── 데이터 증강 (분류에서 쓰이는 것) ──
        "scale": args["scale"],
        "fliplr": args["fliplr"],
        "auto_augment": args["auto_augment"],
        "erasing": args["erasing"],
        "hsv_s": args["hsv_s"],                # hsv_* 는 auto_augment 가 null 일 때만 효과
        "hsv_v": args["hsv_v"],
        # ── 고정 확인용 ──
        "imgsz": args["imgsz"],
        "seed": args["seed"],
    }

    new = not HISTORY.exists()
    with open(HISTORY, "a", newline="", encoding="utf-8-sig") as f:  # utf-8-sig: 엑셀에서 한글 안 깨짐
        w = csv.DictWriter(f, fieldnames=list(row.keys()))
        if new:
            w.writeheader()
        w.writerow(row)
    print(f"기록 추가: {HISTORY}  /  설정 스냅샷: {SNAP / f'{stamp}_args.yaml'}")


if __name__ == '__main__':
    # 2. 모델 로드 (분류 전용 pretrained: yolo11s-cls.pt — n 보다 큰 모델)
    model = YOLO("yolo11s-cls.pt")

    # 3. 모델 학습 — 모든 설정을 args.yaml 에서 읽음
    model.train(
        cfg="runs/classify/train/args.yaml",  # B_expression 폴더 기준 상대 경로
                                              # = 05_yolo/01_basic/B_expression/runs/classify/train/args.yaml
    )

    # 4. 기록 남기기 (다음 실행에서 train/ 이 덮어써지기 전에)
    log_run(memo=" ".join(sys.argv[1:]))  # python train.py "메모" → history.csv 의 memo 열
