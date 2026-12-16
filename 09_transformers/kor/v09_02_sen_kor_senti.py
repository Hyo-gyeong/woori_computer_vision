from transformers import pipeline  # 핵심 진입점 → 태스크명만으로 모델·토크나이저 자동 결합

# 1. 감정 분석 파이프라인 생성
# (왜) 모델 로드 + 토크나이저 + 후처리 단계를 매번 직접 짜기 번거로움 → 한 줄로 묶기
# (왜 모델을 지정) 태스크명만 쓰면 영어 전용 기본 모델(distilbert-sst2)이 로드됨 → 한국어 문장을 넣으면 엉뚱한 결과
#                  다국어 감정 분석 모델(한국어 포함 20여 개 언어 학습)을 model= 로 직접 지정
# (어떻게) 최초 1회 HF Hub 에서 다운로드(~540MB) 후 ~/.cache 저장 → 이후 즉시 로드
# (코드 변경) 태스크명 "sentiment-analysis" 는 그대로, model 인자만 추가
classifier = pipeline(
    "sentiment-analysis",                                 # 수행할 작업 → 문장의 감정 분류
    model="tabularisai/multilingual-sentiment-analysis"   # 다국어 DistilBERT, 감정을 5단계로 분류
)

# 2. 분석할 문장 입력 → 추론 실행
# 내부 흐름: 문자열 → 토크나이즈(단어 조각화) → 모델 추론 → softmax → 라벨·점수 산출
# text = "오늘 기분이 정말 좋아요"
text = "오늘은 기분이 별로 좋지 않아요"
results = classifier(text)  # 반환 형태: [{'label': str, 'score': float}] 리스트

# 3. 결과 확인 (results[0] = 첫 입력에 대한 결과 dict)
# 'label' 키 → 5단계 중 하나: 'Very Negative' / 'Negative' / 'Neutral' / 'Positive' / 'Very Positive'
#              (영어 모델은 POSITIVE·NEGATIVE 2단계였음 → 한국어 모델은 중립·강도 구분까지 가능)
print(f"감정 분석 결과 : {results[0]['label']}")
print(f"감정 분석 점수 : {results[0]['score']:.4f}")  # 'score' 키 → 0~1 확률(5개 라벨 중 1등의 확률), :.4f 로 소수 4자리 포맷
# 1에 가까울수록 모델 확신도 높음 (5단계로 쪼개져 있어 2단계 모델보다 점수가 낮게 나오기 쉬움)
# 긍정문
  # 감정 분석 결과 : Positive
  # 감정 분석 점수 : 0.7780
# 부정문
  # 감정 분석 결과 : Negative
  # 감정 분석 점수 : 0.8555
