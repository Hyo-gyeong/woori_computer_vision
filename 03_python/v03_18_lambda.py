## 람다 양식
# 함수명 = lambda 매개변수 : 반환값

# def add(a, b):
#     return a + b

# print(add(5, 5))
# # 10

# add = lambda a, b : a + b
# print(add(5, 5))

import pyfiglet

def decorate_text(text):
    return pyfiglet.figlet_format(text)

print(decorate_text("LEMON"))
#  _     _____ __  __  ___  _   _ 
# | |   | ____|  \/  |/ _ \| \ | |
# | |   |  _| | |\/| | | | |  \| |
# | |___| |___| |  | | |_| | |\  |
# |_____|_____|_|  |_|\___/|_| \_|

# decorate_text() 함수를 함다 함수로
decorate_text = lambda text : pyfiglet.figlet_format(text)
print(decorate_text("Well Done!"))
# __        __   _ _   ____                   _ 
# \ \      / /__| | | |  _ \  ___  _ __   ___| |
#  \ \ /\ / / _ \ | | | | | |/ _ \| '_ \ / _ \ |
#   \ V  V /  __/ | | | |_| | (_) | | | |  __/_|
#    \_/\_/ \___|_|_| |____/ \___/|_| |_|\___(_)