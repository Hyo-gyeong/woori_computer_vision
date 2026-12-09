import pyfiglet

def print_figlet(sentence: str) -> str : 
    """
    입력된 문자열을 pyfiglet 형식으로 변환해 반환합니다.
    \n 매개 변수 : sentence (str)
    \n 반환값 : str (pyfiglet 형식으로 변환된 문자열)
    """
    py_sentence = pyfiglet.figlet_format(sentence)
    # print(py_sentence)
    return py_sentence
    
rslt = print_figlet("Sleepy")
print(rslt)