import pyfiglet
from termcolor import colored

# pyfiglet + colored를 적용한 함수 정의 후 호출
# 타입 힌트, 반환 힌트, 독스트링 설정
def figlet_colored_text(sentence: str,
                        bg_color: str,
                        color: str = "yellow") -> None :
    """
    {텍스트}, {텍스트 배경색}, {텍스트 색상: 기본값 yellow}
    \n pyfiglet과 termcolor를 이용해서 텍스트 디자인을 변경해주는 함수
    \n 매개변수 : sentence (str)
    \n 반환값 : None (출력만 수행)
    """
    figlet_sentence = pyfiglet.figlet_format(sentence)
    colored_sentence = colored(figlet_sentence, color, f"on_{bg_color}") # 배경색 이름은 반드시 on_으로 시작해야함
    print(colored_sentence)
    
figlet_colored_text("Hello", "green")
figlet_colored_text("Hello", "yellow", "red")