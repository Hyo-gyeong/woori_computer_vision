# sweep.py — 여러 실험을 순서대로 자동 학습하고, 결과를 표 하나로 모은다
# 사용: conda activate yolo-cls → B_expression 폴더에서  python sweep.py
# 결과: runs/classify/expN_<바꾼것>/  +  runs/classify/sweep_summary.csv
# 끝까지 돈 실험(results.png 있음)은 건너뜀 → 중간에 끊겨도 다시 실행하면 이어서 진행
#
# sweep_summary.csv 칸 읽는 법 (한 줄 = 실험 1개, val 정확도 높은 순 → 같으면 val loss 낮은 순)
#   name          결과 폴더 이름 → runs/classify/<name>/
#   changes       기준선(BASE)에서 바꾼 것. "기준선" = 아무것도 안 바꾼 실험 (비교의 잣대)
#   best_acc      전체 epoch 중 가장 높았던 val 정확도 (1.0 = val 사진 전부 맞힘, test 점수 아님)
#   best_epoch    best.pt 가 저장된 epoch → best.pt 안의 모델이 "몇 번째 epoch 을 마친 모델"인지
#   min_val_loss  전체 epoch 중 가장 낮았던 val loss. 낮을수록 확신 있게 맞힘 (정확도 동점일 때 판정 기준)
#                 ※ best_epoch 과 다른 epoch 의 값일 수 있음
#   epochs_run    실제로 돈 epoch 수 (patience 로 일찍 멈추면 epochs 보다 작아짐)
#   time_min      학습 시간(분). results.csv 의 time 열 마지막 값 ÷ 60
# 측정은 Ultralytics 가 매 epoch 끝에 val 을 채점해 results.csv 에 기록 → 이 파일의 summarize() 가 읽어서 정리

import csv
from pathlib import Path

import torch
from ultralytics import YOLO

ROOT = Path(__file__).parent
PROJECT = ROOT / "runs" / "classify"

# 모든 실험의 공통 기준값 (= 기준선). 실험마다 여기서 "바꾼 것만" 덮어쓴다
BASE = {
    "model": "yolo11n-cls.pt",
    "data": str(ROOT / "dataset"),
    "epochs": 30,
    "batch": 16,
    "imgsz": 256,      # 챌린지 조건 — 고정
    "seed": 0,         # 공정 비교 — 고정
    "patience": 100,
    "freeze": 0,
    "device": 0,
}

# 실험 목록: 각 항목은 BASE 에서 바꿀 것만 적은 dict.  {} = 기준선
EXPERIMENTS = [
    {},  # 기준선
    # TODO(human): B(표정) 데이터에서 비교할 실험을 추가 — 한 항목에 바꿀 값은 하나만
    {"epochs": 50},
    {"epochs": 100},
    {"freeze": 10},
    {"model": "yolo11s-cls.pt"},
    {"model": "yolo11s-cls.pt", "epochs": 50}
]


def tag(changes):
    """{"batch": 32} → "batch32",  {"model": "yolo11s-cls.pt"} → "modelyolo11s",  {} → "base" """
    if not changes:
        return "base"
    return "_".join(f"{k}{str(v).removesuffix('.pt').replace('-cls', '')}" for k, v in changes.items())


def summarize(csv_path):
    """results.csv → 최고 val 정확도, best.pt 가 저장된 epoch, 최저 val loss, 학습 시간"""
    with open(csv_path, newline="", encoding="utf-8") as f:
        rows = [{k.strip(): v.strip() for k, v in r.items()} for r in csv.DictReader(f)]
    acc = [float(r["metrics/accuracy_top1"]) for r in rows]  # epoch 별 val 정확도
    loss = [float(r["val/loss"]) for r in rows]               # epoch 별 val loss
    best = max(acc)
    last_best = len(acc) - 1 - acc[::-1].index(best)  # 동점이면 Ultralytics 가 best.pt 를 뒤 epoch 으로 덮어씀
    return {
        "best_acc": best,                                    # 가장 높았던 val 정확도
        "best_epoch": int(float(rows[last_best]["epoch"])),  # best.pt 가 저장된 epoch
        "min_val_loss": round(min(loss), 4),                 # 가장 낮았던 val loss (낮을수록 확신 있게 맞힘)
        "epochs_run": len(rows),                             # 실제로 돈 epoch 수 (patience 조기 종료 확인용)
        "time_min": round(float(rows[-1]["time"]) / 60, 1),  # 학습 시간(분) — time 열은 누적 초
    }


if __name__ == "__main__":  # Windows: DataLoader worker 가 이 파일을 다시 읽어도 학습이 중복 실행되지 않게
    if not EXPERIMENTS:
        raise SystemExit("EXPERIMENTS 가 비어 있음 → 실험 목록을 먼저 채우세요")

    plan = [(f"exp{i}_{tag(ch)}", ch) for i, ch in enumerate(EXPERIMENTS, 1)]
    print(f"실행 계획 ({len(plan)}개):")
    for name, ch in plan:
        print(f"  {name:28s} 바꾼 것: {ch or '없음 (기준선)'}")

    done, failed = [], []
    for name, changes in plan:
        if not (PROJECT / name / "results.png").exists():  # results.png = 끝까지 돈 실험에만 생김
            print(f"\n===== {name} 시작 =====")
            cfg = {**BASE, **changes}
            model = None
            try:
                model = YOLO(cfg.pop("model"))
                model.train(**cfg, project=str(PROJECT), name=name, exist_ok=True)  # 미완성 폴더는 덮어씀
            except Exception as e:  # 예: 큰 모델에서 CUDA out of memory → 기록하고 다음 실험으로
                print(f"{name} 실패: {e}")
            finally:
                del model
                torch.cuda.empty_cache()  # 다음 실험 전에 GPU 메모리 비우기
        if (PROJECT / name / "results.png").exists():
            # 표 한 줄 = 폴더 이름 + 바꾼 것 + summarize() 가 뽑은 5개 값
            done.append({"name": name, "changes": changes or "기준선", **summarize(PROJECT / name / "results.csv")})
        else:
            failed.append(name)

    done.sort(key=lambda r: (-r["best_acc"], r["min_val_loss"]))  # val 정확도 ↓, 같으면 val loss ↑
    out = PROJECT / "sweep_summary.csv"
    if done:
        with open(out, "w", newline="", encoding="utf-8-sig") as f:  # utf-8-sig: 엑셀에서 한글 안 깨짐
            w = csv.DictWriter(f, fieldnames=done[0].keys())
            w.writeheader()
            w.writerows(done)

    print("\n===== 요약 (val 기준 정렬) =====")
    for r in done:
        print(f"{r['name']:28s} acc {r['best_acc']:.3f} (ep {r['best_epoch']:>2})  "
              f"val_loss {r['min_val_loss']:.4f}  {r['time_min']}분  | {r['changes']}")
    if failed:
        print("실패:", ", ".join(failed))
    print(f"표 저장: {out}")
