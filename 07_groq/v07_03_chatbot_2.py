# .env 읽는 도구 · 환경변수 · Groq SDK
from dotenv import load_dotenv
import os
from groq import Groq
from termcolor import colored
import pyfiglet

# 1. .env 의 키를 환경변수로 불러옴
# .env 파일에 적어둔 KEY=VALUE 설정을 읽어 현재 실행 중인 파이썬 프로세스의 환경 변수(os.environ)에 등록하는 함수
load_dotenv()

# 2. 키로 Groq 클라이언트 만들기
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = [{"role": "system", "content": "너는 아주 친절한 AI 전문가야. 대답은 짧게 하고 항상 한국말로 대답해줘"}]

print(pyfiglet.figlet_format("WELCOME!"))
while True:
    
    q = input("나: ")
    if q == "exit":
        break
    # 내 질문을 기록에 추가
    messages.append({"role": "user", "content": q})
    # 질문 보내기
    res = client.chat.completions.create(
        # 사용할 AI 모델 (무료·빠름)
        model="openai/gpt-oss-20b", # 20b : 레이어수, 성능에 비례하지만 속도에 반비례
        # 역할 및 보낼 질문
        # API는 기억을 안 함 (stateless)
        # client.chat.completions.create()는 매 호출마다 완전히 독립임.
        # 서버는 이전 대화를 하나도 기억 못 함.
        # 그래서 messages에 지금까지의 전체 대화를 매번 통째로 다시 보내야 모델이 맥락을 앎.
        messages=messages,
        temperature=0.7, # 모델의 창의성 조절. 높으면 다양한 대답을 함
    )
    answer = res.choices[0].message.content
    # AI 답도 기록에 추가 → 다음 질문 때 앞 대화를 앎
    messages.append({"role": "assistant", "content": answer})
    # 이 안에 AI 답이 들어 있음
    colore_res = colored(answer, "red")
    print(f"Groq 답변 : {colore_res}")
print(colored("챗봇이 종료되었습니다.", "red"))