# .env 읽는 도구 · 환경변수 · Groq SDK
from dotenv import load_dotenv
import os
from groq import Groq
from termcolor import colored

# 1. .env 의 키를 환경변수로 불러옴
# .env 파일에 적어둔 KEY=VALUE 설정을 읽어 현재 실행 중인 파이썬 프로세스의 환경 변수(os.environ)에 등록하는 함수
load_dotenv()

# 2. 키로 Groq 클라이언트 만들기 ("나 사용 권한 있어요")
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 질문 보내기
res = client.chat.completions.create(
    # 사용할 AI 모델 (무료·빠름)
    model="openai/gpt-oss-20b",
    # 역할 및 보낼 질문
    messages=[{"role": "user", "content": "한 문장으로 자기소개 해줘"}],
)

# 이 안에 AI 답이 들어 있음
colore_res = colored(res.choices[0].message.content, "red")
print(f"Groq 답변 : {colore_res}")