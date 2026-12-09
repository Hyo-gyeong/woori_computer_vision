# 클래스 : 객체를 만드는 설계도
# 생성자 : 객체 생성시 자동 실행
# 속성 : 객체가 가진 값
# 메서드 : 클래스 안에서 정의한 함수
# 객체 : 클래스로 만든 제품

# 클래스 정의 - (붕어빵 만들기)
# class Bbang:
#     def __init__(self, flavor, price): # 생성자
#        self.flavor = flavor # 속성
#        self.price = price # 속성
       
#     def introduce(self):
#         print(f"이건 {self.flavor}붕어빵이고, {self.price}원입니다.")
    
# # 객체 생성 - 클래스로 제품 만들기
# red_bean = Bbang("팥", 3000)
# red_bean.introduce()
# choux = Bbang("슈크림", 3500)
# choux.introduce()

class Market:
    """
    구매한 재료과 각 가격을 리스트로 받아 처리하는 클래스
    introduce : 구매한 재료와 가격을 출력 (None)
    calculate : 구매한 모든 재료 가격의 합을 반환 (int)
    """
    def __init__(self, ingredients: list, price: list, total: int = 0):
        self.ingredients = ingredients
        self.price = price
        self.total = total
    
    def introduce(self):
        for i, p in zip(self.ingredients, self.price):
            print(f"{i}의 가격은 {p}입니다.")
            
    def calculate(self) -> int:
        for p in self.price:
            self.total += p
        return self.total
            
ingredients = ["딸기","양파","브로콜리","배추"]
prices = [10000,3000,1000,5000]
my_market = Market(ingredients, prices)
my_market.introduce()
print(f"구매한 재료의 총 합계는 {my_market.calculate()}원입니다.")
