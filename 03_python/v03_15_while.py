def meters_to_feet(meters:float) -> float:
    feet = meters * 3.28084
    return feet

while True:
    user_input = input("미터를 입력해주세요. : ")
    try :
        meter = float(user_input)
        feet = meters_to_feet(meter)
        print(f"{meter}m는 {feet:.2f}ft입니다.")
        break
    except ValueError:
        print("숫자를 입력해주세요!")