# eval_test.py — 최종 모델을 val 로 확정한 "뒤에" 딱 한 번: 각 실험의 best.pt 를 test 로 채점
# 사용: conda activate yolo-cls → B_expression 폴더에서  python eval_test.py
# 주의: test 는 최종시험. 이 결과를 보고 설정을 고치거나 선택을 바꾸지 않는다
# 결과: 화면에 test 정확도 + runs/classify/<실험이름>_test/ (test 혼동행렬 등)

from pathlib import Path

from ultralytics import YOLO

ROOT = Path(__file__).parent
RUNS = ROOT / "runs" / "classify"
CHOSEN = "exp5_modelyolo11s"  # test 전에 val 기준으로 확정 (1순위 동점 → 2순위 val loss 최저). NOTES.md "최종 선택"
NAMES = ["exp1_base", "exp2_epochs50", "exp3_epochs100", "exp4_freeze10", "exp5_modelyolo11s", "exp6_modelyolo11s_epochs50"]


def test_acc(weights, name):
    """best.pt 경로 → test top1 정확도 (0~1).  결과 그림은 runs/classify/<name>_test/ 에 저장"""
    model = YOLO(weights)
    metrics = model.val(
        data=str(ROOT / "dataset"),
        split="test",
        imgsz=256,
        project=str(RUNS),
        name=f"{name}_test",
    )
    return metrics.top1


if __name__ == "__main__":  # Windows: DataLoader worker 재import 시 중복 실행 방지
    results = {name: test_acc(RUNS / name / "weights" / "best.pt", name) for name in NAMES}
    print("\n===== test 정확도 (최종시험, 1회) =====")
    for name, acc in results.items():
        mark = "  ← 최종 선택 (val 기준)" if name == CHOSEN else ""
        print(f"{name:16s} test acc {acc:.3f}{mark}")
