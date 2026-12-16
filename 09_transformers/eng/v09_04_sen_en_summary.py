from transformers import pipeline

# 1. 요약 파이프라인 생성
# (왜) T5는 "task prefix + 입력 → 출력" 형태로 학습된 다목적 모델 → pipeline이 "summarize: " 접두사 자동 부착
summarizer = pipeline("summarization", model="t5-small")  # 약 240MB 경량 버전

# 2. 요약할 원문 (영어 단락)
text = "The gentle hum of the early morning city slowly began to replace the quiet stillness of the night as golden rays of sunlight crept over the distant horizon, casting long, dramatic shadows across the cobblestone streets. In a small, cozy corner cafe tucked away between an antique bookstore and a bustling flower shop, the rich, inviting aroma of freshly roasted coffee beans mingled with the sweet scent of warm, flaky pastries straight from the oven. People from all walks of life gradually trickled through the heavy wooden door, each carrying their own unique stories, silent ambitions, and quiet worries for the day ahead. Some sat alone by the rain-streaked window, lost in the pages of a worn paperback novel or furiously typing away on their laptops, while others engaged in animated conversations over steaming mugs of dark espresso. Outside, the rhythm of daily life accelerated as bicycles whizzed past, delivery trucks unloaded fresh produce, and the vibrant tapestry of urban existence came fully alive once again, reminding everyone that every ordinary morning holds the quiet promise of a brand-new beginning."

# 3. 요약 실행 (길이 옵션 지정)
# (왜) 기본값은 모델마다 다름 → 명시 지정해야 결과 길이 예측 가능
summary = summarizer(
    text,
    min_length=50,   # 최소 토큰 수 → 너무 짧은 요약 방지
    max_length=70,   # 최대 토큰 수 → 길이 폭주 방지
    do_sample=False  # 결정적(greedy) 생성 → 매번 동일 결과
)  # 반환: [{'summary_text': str}] 리스트

# 4. 결과 텍스트 추출 → 출력
sum_text = summary[0]['summary_text']  # 첫 결과의 'summary_text' 키 → 요약 문자열
print(f"요약된 문장 : {sum_text}")
# 요약된 문장 : people from all walks of life trickled through the wooden door, each carrying their own unique stories, silent ambitions, and quiet worries for the day ahead . bicycles whizzed past, delivery trucks unloaded fresh produce, and the vibrant tapestry of urban existence came fully alive once again .