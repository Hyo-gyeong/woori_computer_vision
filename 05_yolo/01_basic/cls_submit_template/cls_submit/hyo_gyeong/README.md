# 분류 모델 제출 안내

## 1. 폴더 이름
`NAME_hong_gildong` → **내 이름(영문)** 으로 변경 · 예: `kim_minsu`

## 2. 최종 제출 구조 (구글 드라이브)
```
cls_submit/                     ← 강사가 만든 드라이브 공유 폴더
└─ kim_minsu/                   ← 내 이름 (영문)
   ├─ A_custom_model/           ← 내가 정한 클래스 분류
   │   ├─ best.pt
   │   ├─ results.png
   │   ├─ confusion_matrix.png
   │   ├─ train.py
   │   └─ README.md
   └─ B_expression_model/       ← 표정 분류 (happy · sad · normal)
       ├─ best.pt
       ├─ results.png
       ├─ confusion_matrix.png
       ├─ train.py
       └─ README.md
```
- 폴더마다 파일 **5개** · 모두 **베스트 실험** 것
- 이 안내 `README.md` 는 지우고 올려도 됨

## 3. 파일별 설명
| 파일 | 어디서 가져오나 | 내용 |
|------|----------------|------|
| `best.pt` | `runs/classify/<name>/weights/best.pt` | 최종 모델 (val 최고 epoch 가중치) |
| `results.png` | `runs/classify/<name>/results.png` | loss · 정확도 그래프 |
| `confusion_matrix.png` | `runs/classify/<name>/confusion_matrix.png` | 어디서 헷갈리는지 |
| `train.py` | 내가 쓴 학습 코드 | **베스트 실험**의 코드 그대로 · 맨 위에 `# 베스트 실험: exp1` 주석 |
| `README.md` | 폴더 안 양식 | 빈칸 채우기 (목적 · 데이터셋 · 실험 비교 · 최종 결과 · 개선할 점) |

> `best.pt` · `results.png` · `confusion_matrix.png` · `train.py` 는 모두 **베스트 실험 하나**의 파일 · 나머지 실험은 README 3절 표에만 기록

## 4. 올리지 말 것
| 제외 | 이유 |
|------|------|
| `dataset/` 사진 | 용량 큼 · 다른 사람 사진 포함 가능 |
| `last.pt` | best.pt 만 있으면 됨 |
| `runs/` 폴더 통째 | 필요한 파일만 골라서 |

## 5. 제출 전 체크
- [ ] 폴더 이름을 내 이름(영문)으로 변경
- [ ] A · B 폴더에 파일 5개씩 (best.pt · results.png · confusion_matrix.png · train.py · README.md)
- [ ] A · B README.md 빈칸 모두 채움 · 성능 비교 실험 2개 이상
- [ ] 내 이름 폴더째로 구글 드라이브 제출 폴더에 업로드
