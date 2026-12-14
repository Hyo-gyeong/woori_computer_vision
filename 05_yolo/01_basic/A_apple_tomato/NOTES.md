# 학습 정리 메모 (README·회고 작성용)

## 데이터
- 주제: apple vs tomato · 라벨 기준: 빨간 과일, 온전한 모양 또는 자른 단면 (썩음·베어 문 것·다른 색 품종·가공품 제외)
- 수집 → 200px 미만·SVG 제거 → 중복(해시) 제거 → 눈으로 검수 → 클래스당 200장
- 분할: `split_dataset.py` (seed 0, 무작위) → train 150 · val 25 · test 25, 겹침 0

## 배운 점
- **`batch=-1` (AutoBatch) 은 실행할 때마다 값이 달라질 수 있다.** 그 순간의 GPU 여유 메모리를 재서 batch 를 정하기 때문.
  → 실험 비교(한 번에 변수 하나만 바꾸기) 때는 batch 를 숫자로 고정해야 공정하다.
- **`seed` 는 학습 안의 "운"을 고정한다** (분류 헤드 초기값·사진 순서·증강). 기본값이 0 이지만 재현 조건을 코드에 드러내려고 명시. 분할용 `SEED`(split_dataset.py)와는 별개로 각각 고정해야 한다.
- **Windows 에서는 `model.train()` 을 `if __name__ == "__main__":` 아래에 둬야 한다.** DataLoader worker 가 train.py 를 다시 import 하며 학습을 또 시작 → RuntimeError("bootstrapping phase"), 터미널 멈춤, 빈 `test_run-N` 폴더 생성. (대안: `workers=0`, 단 느림)
- **Ultralytics 는 batch 를 바꿔도 가중치 수정 1회당 약 64장(`nbs=64`)을 모은다.** batch 16 → 묶음 4개, batch 32 → 묶음 2개를 모아 한 번 수정 (`trainer.py` accumulate). 그래서 batch 변경의 효과는 정확도보다 속도·메모리 쪽이 크다.
- 경우의 수를 전부 돌려 val 1등을 고르면 val 을 "외운" 모델을 고르게 된다 (val 50장·이미 98% → 동점 다수, 1등은 운). 자동화는 반복 작업에 쓰고, 실험 목록은 "기준선 + 하나씩 변경"으로 설계 (`sweep.py`).
- **top5 는 이름만 top5, 실제로는 top-min(클래스 수, 5)** (`classify/val.py` 100줄 `n5 = min(len(names), 5)`). 2클래스면 사실상 top2 → 정답이 항상 후보 안에 있어 늘 1.0. 그래서 이 과제의 지표는 top1 만 의미 있음. fitness = (top1+top5)/2 도 결국 top1 으로 best.pt 가 정해짐
- **경로는 따옴표 없이 `ROOT / "dataset"`**. `'ROOT / "dataset"'` 처럼 감싸면 글자 그대로의 경로가 되어 FileNotFoundError. `__file__` 기준 경로 = 파일 위치 기준, 그냥 문자열 경로 = 실행 위치 기준
- `runs/classify/<name>/` 에 `args.yaml`·tfevents 만 있고 `weights/` 가 비면 학습이 중간에 죽은 것. 같은 name 으로 재실행하면 `-2`, `-3` 이 붙는다.

## test_run (동작 확인, epochs=2, batch=16, seed=0)
- 300 train / 50 val, GPU GTX 1060 (GPU_mem 0.314G), epoch 1 val top1 0.94 → epoch 2 0.98
- 2 epoch 만에 98% → 이 데이터는 쉬운 편. exp 간 차이가 작을 수 있고 val 1장 = 2%p 임을 주의

## exp1_base vs exp2_batch32 (epochs 30, seed 0, imgsz 256)
| 실험 | 바꾼 것 | best val acc | best.pt epoch | 최저 val loss | 시간 |
|---|---|---|---|---|---|
| exp1_base | 기준선 (batch 16) | 1.00 | 30 | 0.0032 | 2.2분 |
| exp2_batch32 | batch 32 | 1.00 | 22 | 0.0057 | 2.4분 |
- 둘 다 val 100% → 정확도로는 구분 불가(천장). 동점 규칙상 val loss 낮은 exp1 우세
- 안정성: exp1 은 21~30 epoch 내내 1.00·val loss 0.003~0.006 유지. exp2 는 1.00 이 22 epoch 한 번뿐, 이후 0.98·val loss 0.02~0.07 로 다시 오름. 7 epoch 에 0.82 로 급락한 구간도 있음
- 1~20 epoch 은 val 0.92~1.00 으로 출렁임 → epochs 15 였다면 불안정 구간에서 끝났을 것. 30 유지
- batch 32 가 더 빠르지 않았던 이유: 사진이 300장뿐이라 계산보다 준비 시간이 큼 (첫 epoch 약 40초 + 21 epoch 의 worker 재시작 약 36초 ≈ 전체 131초 중 76초)
- **21 epoch 에서 36초 늘어난 이유**: `close_mosaic=10` → 마지막 10 epoch 시작 때 DataLoader 를 `reset()` (trainer.py 518~521줄) → Windows 에서 worker 8개 재생성. 분류 데이터셋은 mosaic 가 없어 증강 변화는 없음
- **best.pt 는 동점이면 뒤 epoch 으로 덮어써진다** (trainer.py 857·963줄: `<` 일 때만 최고값 갱신, `==` 이면 저장) → exp1 best.pt = 30 epoch
- 결론: batch 16 고정

## exp3_freeze10 (기준선에서 freeze 0 → 10 만 변경, 헤드만 학습)
| 실험 | 바꾼 것 | best val acc | best.pt epoch | 최저 val loss | 30 epoch 시점 acc / val loss | 시간 |
|---|---|---|---|---|---|---|
| exp1_base | 기준선 | 1.00 | 30 | 0.0032 | 1.00 / 0.0042 | 2.2분 |
| exp3_freeze10 | freeze 10 | 1.00 | 12 | 0.0137 | 0.98 / 0.0594 | 2.1분 |
- 초반은 exp3 가 훨씬 매끄럽다: 4 epoch 에 0.98 도달, 큰 출렁임 없음 (exp1 은 1~20 epoch 0.92~1.00 출렁임)
- 그러나 12 epoch 이후 val 0.98 고정 + val loss 0.014 → 0.06 으로 상승, train loss 는 계속 하락 → 헤드만으로는 한계, 가벼운 과적합 신호
- 해석: freeze 는 "적은 데이터 → 빨리 안정" 효과는 있었지만, 사과·토마토의 미묘한 차이까지 맞추려면 전체 미세조정(freeze 0)이 끝에서 더 낮은 val loss 에 도달 (앞서 세운 두 가설이 각각 초반·후반에 맞음)
- 차이는 val 1장(2%p) 수준이지만 18 epoch 연속 같은 경향이라 우연보다는 신뢰할 만함

## 최종 선택 (test 보기 전, val 기준으로 확정)
- **exp1_base** (yolo11n-cls, epochs 30, batch 16, freeze 0, seed 0, imgsz 256)
- 근거: 세 실험 모두 best val acc 1.0 동점 → 동점 규칙에 따라 val loss 비교. 최저 val loss 0.0032 로 가장 낮고(exp2 0.0057, exp3 0.0137), best.pt epoch 기준으로 봐도 가장 낮음(exp1 30ep 0.0042 / exp2 22ep 0.0057 / exp3 12ep 0.0137)
- 안정성: 21~30 epoch 내내 val 1.00 유지 → best.pt 가 한 번의 우연한 최고점이 아니라 안정 구간의 모델
- test 결과는 이 선택을 바꾸지 않는다

## test 평가 (최종시험 1회, eval_test.py)
| 실험 | val best acc | test acc | test 오분류 |
|---|---|---|---|
| **exp1_base (최종 선택)** | 1.00 | **0.98** (49/50) | tomato/imgi_313 → apple (확신 0.87) |
| exp2_batch32 | 1.00 | 1.00 (50/50) | 없음 |
| exp3_freeze10 | 1.00 | 0.98 (49/50) | tomato/imgi_313 → apple (확신 0.52) |
- 선택은 바꾸지 않음: 차이는 test 1장(2%p) — 우연과 구별 불가. exp2 는 val 에서 가장 불안정했던 모델. test 를 보고 바꾸면 test 가 또 하나의 val 이 됨
- val 1.00 → test 0.98: val 점수가 실제보다 약간 후하다는 Step 0 원칙 그대로
- 틀린 사진: 꼭지가 있는 에어룸 토마토인데 윗부분이 노랗고 초록빛 → 사과처럼 보이는 색 그러데이션. 두 모델이 같은 사진을 틀림 = 모델 문제라기보다 이런 품종 사진이 train 에 적은 데이터 문제
- 개선할 점: 색이 섞인 품종 토마토·줄무늬 사과처럼 경계 사례를 train 에 더 모으기. 스톡 사진 워터마크(dreamstime 등)가 있는 사진도 섞여 있음
