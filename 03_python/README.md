# Python — 학습 허브 정리

> 출처: https://261207-260126-bucheon.vercel.app/python.html

## 내용 요약

Python 기초 문법을 변수부터 람다까지 단계별로 소개하는 학습 페이지입니다. 로드맵은 19단계이며, 단계마다 복습용 미니게임(Play)이 붙어 있습니다. 각 단계 아래의 **📝 내 정리** 항목은 이 디렉터리의 실습 파일(`v03_XX_*.py`)에 주석으로 정리한 내용입니다.

1. **01 변수 타입** (`v03_01_var_type.py`)
   - 변수는 데이터를 담는 "이름표 붙은 상자"입니다. 기본 타입 9가지를 다룹니다(아래 핵심 내용 참고).
   - 타입 확인: `type(age)` → `<class 'int'>`, `isinstance(age, int)` → `True`
   - 변수 이름 규칙: 영문자·숫자·`_`만 쓰고, 숫자로 시작하지 않으며, 대소문자를 구분하고, 예약어는 쓸 수 없습니다.
   - 자주 내는 에러: `2score = 95`(숫자로 시작), `user name = "AI"`(공백), `if = 10`(예약어)
   - 네이밍 스타일: 변수·함수는 `snake_case`(PEP 8 권장), 클래스는 `PascalCase`. `camelCase`는 동작하지만 Python에서는 권장하지 않습니다.
   - 📝 내 정리
     - `isinstance(age, str)`처럼 타입이 다르면 `False`가 나옵니다.

2. **02 기초 연산** (`v03_02_operations.py`)
   - 산술 연산자 `+ - * / // % **`, 문자열 연산 `+`(이어붙이기)와 `*`(반복), 복합 대입 연산자 `+= -= *= /=`를 다룹니다.
   - 📝 내 정리
     - `/` 나눗셈은 나누어떨어져도 항상 **float**를 반환합니다. 그래서 `score /= 2`의 결과는 `7`이 아니라 `7.0`입니다.
     - 문자열끼리 곱하면(`"hello" * "world"`) `TypeError`가 납니다. 문자열에는 정수만 곱할 수 있습니다.

3. **03 리스트** (`v03_03_list.py`)
   - 리스트는 순서가 있고(0부터 시작), 수정할 수 있으며, 중복을 허용합니다.
   - 인덱싱 `colors[0]`, 음수 인덱스 `colors[-1]`(마지막), 슬라이싱 `colors[0:2]`(끝 번호는 포함하지 않음)
   - 주요 메서드: `append`, `insert`, `remove`, `sort`, `sort(reverse=True)`, `reverse`, 포함 여부 `in`
   - 📝 내 정리
     - 메서드를 차례로 적용한 결과: `["red","green","blue"]` → 값 변경·추가·삽입·제거 후 `['red', 'green', 'black', 'pink']`
     - `sort(reverse=True)`는 내림차순 **정렬**이고, `reverse()`는 정렬 없이 현재 순서를 **뒤집기만** 합니다.

4. **04 f-string** (`v03_04_f_string.py`)
   - Python 3.6 이상에서 문자열 앞에 `f`를 붙이고 `{}` 안에 변수나 식을 넣습니다.
   - 표현식 삽입 `{a + b}`, 포맷 지정 `{3.14159:.2f}` → `3.14`
   - 예전 방식인 `.format()`은 `{}` 자리에 인자를 순서대로 채웁니다.
   - 📝 내 정리
     - `print("저는", name, "입니다.")`처럼 쉼표로 이으면 자동으로 공백이 들어가서 원하는 모양을 만들기 불편합니다. f-string을 권장합니다.

5. **05 조건문 if / elif / else** (`v03_05_if.py`)
   - 위에서부터 차례로 확인하고, 처음으로 맞는 조건 **하나만** 실행합니다.
   - 예: 비가 오면 우산 챙기기, 기온에 따른 옷차림(30도 이상 / 20도 이상 / 10도 이상 / 그 외)
   - 📝 내 정리
     - `temp = -48`로 바꿔 실행하면 어떤 조건에도 맞지 않으므로 `else`인 "추워! 두꺼운 코트 입기❄"가 출력됩니다.

6. **06 반복문 for** (`v03_06_for.py`)
   - `for item in 리스트:`로 요소를 하나씩 꺼냅니다. 타입이 섞인 리스트도 반복할 수 있습니다.
   - `enumerate()`를 쓰면 인덱스와 값을 함께 받습니다: `for index, item in enumerate(mixed):`

7. **07 zip()** (`v03_07_zip.py`)
   - 두 리스트를 지퍼처럼 같은 자리끼리 한 쌍(튜플)으로 묶습니다.
   - `for name, score in zip(names, scores)` → 한 쌍씩 처리
   - `list(zip(...))` → `[('뽀삐', 95), ...]` (번호로 꺼냄: `pairs[0]`)
   - `dict(zip(...))` → `{'뽀삐': 95, ...}` (이름표로 꺼냄: `person["이름"]`)
   - 길이가 다르면 **짧은 쪽** 기준으로 끝나고, 긴 쪽의 남는 항목은 버려집니다.
   - 순서 보장: list·tuple·str·range·dict(3.7+)는 순서가 보장되고, set은 순서가 없으며, int는 이터러블이 아닙니다(`for`에 넣으면 `TypeError`).
   - 📝 내 정리 — **반복 변수 이름이 리스트 이름을 덮어쓰는 문제**
     - `for name, scores in zip(names, scores):`처럼 반복 변수를 리스트 이름(`scores`)과 똑같이 지으면, 매 회차마다 `name, scores = ("뽀삐", 95)` 같은 대입이 실제로 일어납니다.
     - 그래서 반복이 끝나면 `scores`에는 리스트 대신 마지막 숫자(`72`)가 남습니다. 그 뒤에 `zip(names, scores)`를 다시 쓰면 다음 에러가 납니다.

       ```
       TypeError: 'int' object is not iterable
       ```

     - `names`는 반복 변수 이름이 `name`(s 없음)이라 다른 변수이므로 영향을 받지 않습니다.
     - Java의 `for (int i ...)`에서 `i`는 블록 안에서만 존재하지만, **Python에는 이런 블록 범위가 없습니다.** for문 안에서 대입한 변수도 일반 변수와 똑같이 취급되어 반복이 끝난 뒤에도 마지막 값이 남습니다.
     - 결론: 반복 변수는 리스트 이름과 다르게 짓습니다(`scores` → `score`).

8. **08 pyfiglet — 아스키 아트** (`v03_08_pyfiglet.py`)
   - 텍스트를 큰 아스키 아트 글자로 바꾸는 외부 라이브러리입니다. 설치: `pip install pyfiglet`
   - 사용: `pyfiglet.figlet_format("Hello")`

9. **09 termcolor — 컬러 출력** (`v03_09_termcolor.py`)
   - 형태: `colored(문자열, 글자색, 배경색, [스타일])`. 설치: `pip install termcolor`
   - 색·스타일은 터미널이 지원해야 보입니다. `blink`, `dark`, `concealed` 등은 무시하는 터미널이 많으며, 안 보이면 코드 문제가 아니라 터미널 문제입니다.
   - 📝 내 정리 — 페이지에 없는 추가 사용법

     | 사용법 | 예시 | 설명 |
     |---|---|---|
     | `attrs=` 키워드 | `colored("Hi", "red", attrs=["reverse", "blink"])` | 배경색 없이 스타일만 지정 |
     | `cprint` | `cprint("Hi", "green", "on_red")` | `colored` + `print`를 한 번에 |
     | `cprint` + `end=` | `cprint(i, "magenta", end=" ")` | `print`처럼 줄바꿈 대신 다른 문자 |
     | `cprint` + `file=` | `cprint("Attention!", "red", file=sys.stderr)` | 표준 에러로 출력 |
     | RGB 튜플 | `cprint("text", (100, 150, 250), (50, 60, 70))` | 0~255 RGB 값으로 글자색·배경색 지정 |
     | 람다로 묶기 | `p = lambda x: cprint(x, "red", "on_cyan")` | 자주 쓰는 색 조합을 함수로 |
     | 색 함수 | `bold(red("Hello"))` | 색·스타일 이름을 함수처럼 호출 |
     | 색 상수 + f-string | `f"{red}{on_blue}Hello{reset}"` | `reset`으로 색을 끝냄 |

     - 색 함수를 중첩하면 범위에 주의합니다. `red(f"Error in {blue('config.toml')}: not found")`에서 안쪽 `blue`가 끝나면 색이 초기화되어 `: not found`는 빨간색이 아닙니다.

10. **10 pyfiglet + termcolor** (`v03_10_figlet_termcolor_lab.py`)
    - 아스키 아트를 만든 뒤 그 결과에 색을 입힙니다: `colored(pyfiglet.figlet_format(문장), 색, ...)`
    - 📝 내 정리: 실습에서 `"light_magenta"` 글자색, `"on_light_blue"` 배경색, `["bold", "italic"]` 스타일을 적용했습니다.

11. **11 함수 def (pyfiglet)** (`v03_11_def.py`)
    - 함수는 다시 쓸 수 있는 코드 상자입니다.
    - 구성: 독스트링 `"""설명"""`, 매개변수 타입 힌트 `sentence: str`, 반환 타입 힌트 `-> None`
    - 예: `print_figlet("Sleepy")`, `print_figlet("COFFEE")`

12. **12 함수 def (pyfiglet + termcolor)** (`v03_12_figlet_termcolor.py`)
    - 11번 함수에 `colored`를 더해 색을 입힌 아스키 아트를 출력합니다.
    - 📝 내 정리
      - **기본값 매개변수:** `color: str = "yellow"`처럼 기본값을 주면 호출할 때 생략할 수 있습니다. 기본값이 있는 매개변수는 기본값이 없는 매개변수 **뒤에** 와야 합니다.
      - 배경색 이름은 반드시 `on_`으로 시작해야 하므로, 사용자는 `"green"`만 넘기고 함수 안에서 `f"on_{bg_color}"`로 붙여 줍니다.
      - 호출 예: `figlet_colored_text("Hello", "green")`(글자는 기본값 yellow), `figlet_colored_text("Hello", "yellow", "red")`

13. **13 return (반환)** (`v03_13_return_lab.py`)
    - `print`는 화면에 보여주기만 하고(변수에 담으면 `None`), `return`은 결과를 함수 바깥으로 돌려주어 재사용할 수 있게 합니다.
    - `return` 버전은 호출만 하면 아무것도 출력되지 않으므로 `print(함수())`로 감싸야 합니다.
    - 📝 내 정리: 함수 안의 `print`를 지우고 `return py_sentence`로 바꾼 뒤, `rslt = print_figlet("Sleepy")`로 받아서 `print(rslt)`로 출력했습니다. 반환 힌트도 `-> str`로 바꿉니다.

14. **14 예외 처리 try / except** (`v03_14_try_except.py`)
    - `try` 실행 중 오류가 나면 즉시 `except`로 이동하고, 오류가 없으면 `except`를 건너뜁니다.
    - 예: 미터 → 피트 변환(1m = 3.28084ft)에서 숫자가 아닌 값을 넣으면 `ValueError`가 발생합니다.
    - 그 밖의 예: `10 / 0` → `ZeroDivisionError`, `"나이: " + 20` → `TypeError`(`str(20)`으로 변환 필요)
    - 자주 만나는 오류 6가지와 try 문 확장 문법은 아래 핵심 내용에 정리했습니다.
    - 📝 내 정리: `input()`은 항상 **문자열**을 돌려주므로 `float(user_input)`으로 변환해야 계산할 수 있고, 이 변환 단계에서 `ValueError`가 납니다.

15. **15 반복문 while** (`v03_15_while.py`)
    - 조건이 `True`인 동안 반복하고, `break`를 만나면 즉시 빠져나옵니다.
    - 페이지의 단계별 예
      1. `float()` 없이 문자열을 계산하면 `TypeError`가 나는데 `except ValueError`로는 잡히지 않아 프로그램이 종료됩니다.
      2. `break`가 없으면 성공해도 계속 반복하므로 `Ctrl + C`로 멈춰야 합니다.
      3. 완성본: 성공하면 `break`, 실패하면 "다시 시도하세요"를 출력하고 다시 입력받습니다.
    - 카운트다운(`number -= 1`)과 회전목마(`lap += 1`) 예제도 있습니다.
    - 📝 내 정리: 변환 로직을 `meters_to_feet(meters: float) -> float` 함수로 분리하고, `while True` + `try/except` + `break`로 숫자를 입력할 때까지 반복하도록 만들었습니다.

16. **16 파일 입출력 with** (`v03_16_read.py`)
    - `with open(...) as f:` 블록이 끝나면 파일이 자동으로 닫힙니다. 한글이 있으면 `encoding="utf-8"`을 권장합니다.
    - 읽기: `read()`는 전체를 한 번에, `readlines()`는 줄 단위 리스트로 가져옵니다.
    - 파일 모드는 아래 핵심 내용에 정리했습니다.
    - 📝 내 정리
      - 파일 경로는 **터미널의 현재 위치(작업 디렉터리)** 기준입니다. 상위 폴더(`woori`)에서 실행하면 `"03_python/memo.txt"`, `03_python` 안에서 실행하면 `"memo.txt"`처럼 경로가 달라집니다.
      - 실습 결과 `memo.txt`에 "w" 모드로 두 줄을 쓰고, "a" 모드로 한 줄을 덧붙였습니다.

17. **17 클래스 class** (`v03_17_class.py`)
    - 붕어빵 틀 비유: 정보(속성)와 행동(메서드)을 하나의 설계도에 묶습니다.
    - 함수만으로 만들면 변수가 폭발적으로 늘고, 정보를 매번 따로 전달해야 해서 추적이 어렵습니다. 클래스는 이것을 한 묶음으로 관리합니다.
    - 📝 내 정리 — 용어

      | 용어 | 뜻 | 예 |
      |---|---|---|
      | 클래스 | 객체를 만드는 설계도 | `class Bbang:` |
      | 생성자 | 객체를 만들 때 자동 실행 | `def __init__(self, flavor, price):` |
      | 속성 | 객체가 가진 값 | `self.flavor`, `self.price` |
      | 메서드 | 클래스 안에서 정의한 함수 | `def introduce(self):` |
      | 객체 | 클래스로 만든 제품 | `red_bean = Bbang("팥", 3000)` |

    - 📝 내 정리 — 응용 실습 `Market` 클래스
      - 재료 리스트와 가격 리스트를 받아 처리합니다.
      - `introduce()`: `zip`으로 재료와 가격을 짝지어 출력합니다(반환값 None).
      - `calculate() -> int`: 가격을 모두 더해 합계를 반환합니다.

      ```python
      my_market = Market(["딸기", "양파", "브로콜리", "배추"], [10000, 3000, 1000, 5000])
      my_market.introduce()
      print(f"구매한 재료의 총 합계는 {my_market.calculate()}원입니다.")  # 19000원
      ```

      - 주의: `calculate()`는 `self.total`에 계속 더하므로 **두 번 호출하면 합계가 두 배**가 됩니다. 메서드 안에서 `total = 0`부터 새로 더하거나 `sum(self.price)`를 쓰면 이 문제가 없습니다.

18. **18 람다 함수 lambda** (`v03_18_lambda.py`)
    - 이름 없이 쓰는 한 줄 함수입니다. 양식: `함수명 = lambda 매개변수 : 반환값`
    - 일반 함수는 "긴 편지", 람다는 "짧은 쪽지"입니다. 한두 줄 작업은 람다, 단계가 많으면 일반 함수를 씁니다.
    - 📝 내 정리: `def decorate_text(text): return pyfiglet.figlet_format(text)`를 `decorate_text = lambda text: pyfiglet.figlet_format(text)` 한 줄로 바꿨습니다. 09번의 `print_red_on_cyan = lambda x: cprint(...)`도 같은 활용입니다.

19. **19 파이썬 전체 점검**
    - 10문제, 제한 시간 10분의 종합 퀴즈입니다. 이름을 입력해야 문제가 열립니다.

## 핵심 내용

- **기본 타입 9가지**

  | 타입 | 예시 | 특징 |
  |---|---|---|
  | `int` | `age = 25` | 정수 |
  | `float` | `temperature = 36.5` | 실수 |
  | `str` | `name = "홍길동"` | 문자열 (큰따옴표·작은따옴표 모두 가능) |
  | `bool` | `is_student = True` | True / False |
  | `list` | `["사과", "바나나"]` | 순서 O, 수정 O |
  | `tuple` | `(37.56, 126.97)` | 순서 O, 수정 X |
  | `dict` | `{"name": "홍길동"}` | 키-값 쌍 |
  | `set` | `{3, 12, 25}` | 순서 X, 중복 X |
  | `NoneType` | `phone = None` | 값 없음 |

- **산술 연산자 (a = 5, b = 2)**

  | 연산 | 결과 | 의미 |
  |---|---|---|
  | `a + b` | 7 | 덧셈 |
  | `a - b` | 3 | 뺄셈 |
  | `a * b` | 10 | 곱셈 |
  | `a / b` | 2.5 | 나눗셈 (항상 float) |
  | `a // b` | 2 | 몫 |
  | `a % b` | 1 | 나머지 |
  | `a ** b` | 25 | 거듭제곱 |

- **Python 주요 예약어** (변수 이름으로 쓸 수 없음)
  - 조건·반복: `if elif else for while break continue pass`
  - 함수·클래스: `def return class lambda yield`
  - 논리·값: `True False None and or not in is`
  - 모듈·예외: `import from as try except finally raise with`

- **print vs return**

  | | print | return |
  |---|---|---|
  | 하는 일 | 화면에 보여주기만 함 | 결과를 함수 밖으로 돌려줌 |
  | 변수에 담으면 | `None` | 결과값 |
  | 재사용 | 불가 | 가능 |

- **자주 만나는 오류 6가지**

  | 오류 | 언제 (예) | 해결 |
  |---|---|---|
  | `ModuleNotFoundError` | 설치 안 한 라이브러리 `import cv2` | `pip install`, 가상환경 확인 |
  | `FileNotFoundError` | 없는 파일 `open("memo.txt")` | 파일 이름·경로(작업 디렉터리) 확인 |
  | `KeyError` | dict에 없는 키 `person["주소"]` | `person.get("주소")` |
  | `IndexError` | 범위 밖 `nums[3]` (길이 3) | 0부터 시작, 마지막은 `[-1]` |
  | `NameError` | 없는 이름·오타 `print(nmae)` | 변수 이름 확인 |
  | `AttributeError` | 없는 메서드 `[1, 2].push(3)` | `append` 등 올바른 이름 사용 |

  - 내가 겪은 오류: `TypeError: 'int' object is not iterable` (07 zip 참고), `"hello" * "world"` → `TypeError` (02 연산 참고)

- **try 문 확장**

  | 문법 | 역할 |
  |---|---|
  | `except ValueError as e:` | 오류 메시지를 받아 `print(e)` |
  | `else:` | 오류가 없을 때만 실행 |
  | `finally:` | 오류와 관계없이 항상 실행 (예: 파일 닫기) |
  | `raise ValueError("나이는 0 이상")` | 직접 오류를 발생시킴 |

- **파일 모드**

  | 모드 | 뜻 | 쓰임 |
  |---|---|---|
  | `"w"` | 새로 쓰기 (기존 내용 덮어씀, 없으면 생성) | 보고서·설정 저장 |
  | `"r"` | 읽기 | 파일 내용 불러오기 |
  | `"a"` | 이어 쓰기 (끝에 덧붙임) | 일기·로그 |
  | `"x"` | 새 파일 만들기 (이미 있으면 오류) | 덮어쓰기 방지 |
  | `"rb"` / `"wb"` | 바이너리 읽기 / 쓰기 | 이미지 등 |
  | `"r+"` | 읽기와 쓰기 둘 다 | 일부 수정 |

- **termcolor 값**
  - 글자색: `black grey red green yellow blue magenta cyan white`, 밝은 톤은 `light_` 접두어 (`light_red`)
  - 배경색: 글자색 앞에 `on_` (`on_red`, `on_light_blue`)
  - 스타일: `bold dark italic underline blink reverse concealed strike`, 여러 개는 리스트 `["bold", "underline"]`

- **외부 라이브러리 설치**

  ```bash
  pip install pyfiglet
  pip install termcolor
  ```

- **함수 작성 습관:** 독스트링, 매개변수 타입 힌트(`: str`), 반환 타입 힌트(`-> None` / `-> str`)를 함께 적습니다.
- **반복 변수 이름 주의:** Python의 for 변수는 블록이 끝나도 남으므로, 리스트 이름과 겹치지 않게 짓습니다.
