import pyfiglet
from termcolor import colored

# pyfiglet + colored를 동시에 적용한 문자를 만들어주세요!
sentence = "Hello, World!"
figlet_sentence = pyfiglet.figlet_format(sentence)          # 1. 큰 글자 모양 만들기
py_color_sentence = colored(figlet_sentence,"light_magenta", "on_light_blue", ["bold", "italic"])
print(py_color_sentence)