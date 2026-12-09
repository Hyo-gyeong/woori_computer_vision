import pyfiglet

def print_figlet(sentence: str) -> None : 
    """
    입력된 문자열을 pyfiglet 형식으로 출력합니다.
    \n 매개 변수 : sentence (str)
    \n 반환값 : None (출력만 수행)
    """
    py_sentence = pyfiglet.figlet_format(sentence)
    print(py_sentence)
    
print_figlet("Sleepy")
#  ____  _                       
# / ___|| | ___  ___ _ __  _   _ 
# \___ \| |/ _ \/ _ \ '_ \| | | |
#  ___) | |  __/  __/ |_) | |_| |
# |____/|_|\___|\___| .__/ \__, |
#                   |_|    |___/ 
print_figlet("COFFEE")
#   ____ ___  _____ _____ _____ _____ 
#  / ___/ _ \|  ___|  ___| ____| ____|
# | |  | | | | |_  | |_  |  _| |  _|  
# | |__| |_| |  _| |  _| | |___| |___ 
#  \____\___/|_|   |_|   |_____|_____|