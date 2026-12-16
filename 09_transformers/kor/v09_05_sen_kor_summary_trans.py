# 1. 라이브러리 불러오기
import re                                   # 문장 단위로 쪼갤 때 쓰는 정규표현식
from transformers import pipeline          # 요약 모델 호출용
from deep_translator import MyMemoryTranslator  # MyMemory 번역 래퍼 → API 키 불필요

# 2. 한국어 → 영어 번역 함수 정의
# (왜) 매번 source·target 지정 반복 번거로움 → 함수로 감싸 한 줄 호출
# (왜 문장 단위로 쪼갬) MyMemory 는 한 번에 보낼 수 있는 길이가 500바이트로 제한됨
#                       한글은 글자당 3바이트라 약 160자만 넘어도 오류 → 문장별로 나눠 번역한 뒤 이어 붙임
def trans_ko_to_en(sentence):
    """
    주어진 한국어 문장을 영어로 번역하는 함수 (길면 문장 단위로 나눠 번역)
    """
    # 마침표·물음표·느낌표 뒤의 공백을 기준으로 문장 분리 (구분 기호는 앞 문장에 남김)
    parts = re.split(r'(?<=[.!?])\s+', sentence.strip())
    translator = MyMemoryTranslator(source='ko-KR', target='en-US')  # source 출발 / target 도착 언어
    # ⚠ 언어 코드는 'ko-KR'·'en-US' 형식 ('ko'·'en' 은 LanguageNotSupportedException)
    translated = [translator.translate(p) for p in parts if p]  # 문장마다 MyMemory 서버 요청 → 영어 문자열 반환
    return " ".join(translated)

# 3. 요약 파이프라인 생성
# (왜) 토크나이저·모델·후처리 직접 짜기 번거로움 → "summarization" 한 줄로 결합
# (왜 이 모델) 영어 전용 t5-small 은 한국어를 요약하지 못함 → 한국어 요약 데이터로 미세조정한 T5 로 교체
summarizer = pipeline(
    "summarization",                                    # 수행할 작업 명시 - 요약
    model="eenzeenee/t5-base-korean-summarization"      # 약 2.2GB 한국어 요약 모델 (최초 1회 다운로드)
)

# 4. 요약할 한국어 원문 (긴 단락)
text = """
파울로 코엘료의 새로운 서문이 실린, 세계적인 베스트셀러 《연금술사》의 25주년 특별 기념판.
마법과 신비, 지혜와 경이로움을 하나로 엮어 자아 발견의 영감 어린 이야기로 풀어낸 《연금술사》는 현대의 고전이 되어 전 세계에서 수백만 부가 팔렸고, 세대를 넘어 수많은 독자의 삶을 바꾸어 놓았다.
파울로 코엘료의 걸작은 세상 어딘가에 있는 보물을 찾아 여행하기를 갈망하는 안달루시아의 양치기 소년 산티아고의 신비로운 이야기를 들려준다. 그의 여정은 그가 상상했던 것과는 전혀 다른, 훨씬 더 만족스러운 부로 그를 이끈다. 산티아고의 여행은 우리 마음의 소리에 귀 기울이는 것, 기회를 알아보는 것, 삶의 길 곳곳에 흩어진 징조를 읽는 법을 배우는 것, 그리고 무엇보다 꿈을 따르는 것이 얼마나 중요한 지혜인지를 가르쳐 준다.
"""

# 5. 요약문 생성 (T5 인코더가 문맥 압축 → 디코더가 짧은 문장 생성)
# (왜 옵션) "summarize: " 접두사는 모델 카드(공식 사용 예제)의 방식 → pipeline 이 자동으로 붙여 주지 않아 직접 붙임 (없어도 동작은 함)
#           빔 서치로 문장을 끝까지 완성시키고, 반복을 막음
summary = summarizer(
    "summarize: " + text,
    min_length=30,           # 최소 토큰 수 → 너무 짧은 요약 방지
    max_length=100,          # 최대 토큰 수 → 길이 폭주·문장 중간 잘림 방지
    do_sample=False,         # 결정적 생성 → 매번 동일 결과
    num_beams=4,             # 후보 4개를 동시에 키워 가장 자연스러운 문장 선택
    no_repeat_ngram_size=3,  # 같은 3어절 조각 반복 금지
    truncation=True          # 입력이 모델 최대 길이(512토큰)를 넘으면 자르기
)  # 반환: [{'summary_text': str}] 리스트

# 6. 요약문 텍스트 추출
sum_text = summary[0]["summary_text"]  # 첫 결과의 'summary_text' 키 → 요약 문자열

# 7. 한국어 요약문 출력
print(f"### 요약된 한국어 문장 : {sum_text} ###")
# 요약된 한국어 문장 : 파울로 코엘료의 서문이 실린 연금술사 25주년 특별 기념판은 현대의 고전이 되어 전 세계에서 수백만 부가 팔렸고 수많은 독자의 삶을 바꾸어 놓았다.

# 8. 요약문 → 영어 번역
# (왜) 요약 모델은 한국어만 출력 → 영어로 옮기려면 외부 번역기 결합 필수
# en_sum_text = MyMemoryTranslator(source='ko-KR', target='en-US').translate(sum_text)   # ← 함수 안 쓰는 1줄 버전 (짧은 문장에서만 동일 동작)
en_sum_text = trans_ko_to_en(sum_text)  # 함수 호출 → 가독성 ↑, 재사용 ↑, 긴 요약도 안전

# 9. 영어 번역문 출력
print(f"### 번역된 영어 문장 : {en_sum_text} ###")
# 번역된 영어 문장 : The 25th Anniversary Special Edition of The Alchemist, featuring a foreword by Paulo Coelho, has become a modern classic, selling millions of copies worldwide and transforming the lives of countless readers.