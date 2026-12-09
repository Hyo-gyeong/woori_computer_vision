## 기본 구조 — 비가 오면 우산 챙기기
is_raining = True  # 비가 오는가?

if is_raining:
    print("우산을 챙겨요!☂")  # True이므로 이 줄 실행
else:
    print("우산 없어도 돼요!🌞")
    
## elif 활용 — 오늘 기온에 따른 옷차림
temp = -48  # 오늘 기온 (°C)

if temp >= 30:
    print("덥다! 반팔 입기👚")
elif temp >= 20:
    print("딱 좋아! 가볍게 입기🌸")  # 이 줄 출력 (28 >= 20)
elif temp >= 10:
    print("쌀쌀해, 겉옷 챙기기🌬")
else:
    print("추워! 두꺼운 코트 입기❄")