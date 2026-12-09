## 두 리스트 같이 돌리기
# 이름과 점수를 같은 자리끼리 이어 한 쌍씩 출력
# — for문이 한 번 돌 때마다 (name, score) 한 쌍을 받음
names = ["뽀삐", "초코", "쿠키"]
scores = [95, 88, 72]

# for name, scores in zip(names, scores):
#     print(f"{name}: {scores}점")
# print(name, scores) # 쿠키 72
# 뽀삐: 95점
# 초코: 88점
# 쿠키: 72점

## For문 없이
# list()로 감싸면 이은 결과가 한꺼번에 (이름, 점수) 튜플 리스트로 출력
# pairs = list(zip(names, scores))
# print(pairs) # [('뽀삐', 95), ('초코', 88), ('쿠키', 72)]

pairs = dict(zip(names, scores))
print(pairs) # {'뽀삐': 95, '초코': 88, '쿠키': 72}


## !!주의!!
# for문이 내부에서 하는 일

# python
# for name, scores in zip(names, scores):
#     print(...)

# 위 코드는 아래 코드와 사실상 같음.

# python
# name, scores = ("뽀삐", 95)   # 1회차
# print(...)
# name, scores = ("초코", 88)   # 2회차
# print(...)
# name, scores = ("쿠키", 72)   # 3회차
# print(...)

# 매 회차마다 name = ..., scores = ... 대입이 실제로 일어남. 그래서 원래 scores에 들어 있던 리스트가 숫자로 바뀌는 것임.

# 따라서 zip을 사용하고 그 밑에서 같은 변수에 zip을 다시 사용하면 아래와 같은 에러 발생
# ->     pairs = list(zip(names, scores))
#                  ^^^^^^^^^^^^^^^^^^
#        TypeError: 'int' object is not iterable 

# # 왜 names는 에러가 발생하지 않는가?       
# for문이 값을 넣는 변수 이름이 name(s 없음)이라서임.
# 파이썬에서 name과 names는 글자가 하나 달라서 완전히 다른 변수임.
# 그래서 names 리스트는 건드려지지 않음.
# 반면 scores는 리스트 이름과 반복 변수 이름이 똑같아서 같은 변수에 덮어쓰게 된 것임.
# Java에서는 for (int i ...)의 i가 for 블록 안에서만 존재함.
# 파이썬에는 이런 블록 범위가 없음. for문 안에서 대입한 변수도 바깥에 있는 일반 변수와 똑같이 취급돼서,
# 반복이 끝난 뒤에도 마지막 값이 그대로 남아 있음.