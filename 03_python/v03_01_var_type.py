age = 25  # int — 나이
temperature = 36.5  # float — 체온
name = "홍길동"  # str — 이름
is_student = True  # bool — 학생인가?
fruits = ["사과", "바나나", "포도"]  # list — 장바구니
location = (37.56, 126.97)  # tuple — 서울 위도·경도 (안 바뀜)
student = {"name": "홍길동", "age": 25}  # dict — 학생 정보
lotto = {3, 12, 25, 33, 41, 45}  # set — 로또 번호 (중복 없음)
phone = None  # NoneType — 아직 모름

# <class 'int'>
print(type(age))             # <class 'int'>
# True
print(isinstance(age, int))  
# False
print(isinstance(age, str)) 