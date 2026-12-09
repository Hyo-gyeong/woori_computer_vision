# Anaconda — 학습 허브 정리

> 출처: https://261207-260126-bucheon.vercel.app/anaconda.html

## 내용 요약

Python 데이터 과학 라이브러리 관리자인 Anaconda의 환경 설정 방법을 단계별로 소개하는 학습 페이지입니다. 로드맵은 다섯 단계로 되어 있습니다. 페이지 번호가 04에서 06으로 바로 넘어가며 05는 없습니다.

1. **01 Anaconda란?**
   - 프로젝트마다 서로 간섭하지 않는 별도의 "방"(가상환경)을 만들어 주는 관리자입니다.
   - 집 비유

     | 집 비유 | 코딩 |
     |---|---|
     | 집 | 내 컴퓨터 |
     | 방 (주방 · 거실 · 안방) | **가상환경** (프로젝트마다 하나) |
     | 방마다 다른 도구 | 환경마다 다른 라이브러리 · 버전 |
     | 집 관리자 | **Anaconda** |

   - 용어
     - **가상환경:** 프로젝트별로 따로 관리하는 Python과 라이브러리 묶음
     - **라이브러리:** 다시 쓸 수 있는 코드 패키지 (예: numpy, pandas)
   - 공식 사이트: https://www.anaconda.com
   - 아카이브: https://repo.anaconda.com/archive/

2. **02 설치하기 (Windows)**
   1. `Anaconda3-…-Windows-x86_64.exe` 설치 파일을 다운로드합니다.
   2. 더블클릭한 뒤 `Next` → `I Agree` → `Just Me`를 차례로 누릅니다.
   3. 설치 경로는 기본값 그대로 두고 `Next`를 누릅니다.
   4. **`Add to PATH`에 체크**하고 `Install`을 누릅니다. 이 단계는 빠뜨리면 안 됩니다.
   - 설치 확인 명령

     ```bash
     conda --version
     conda info
     python --version
     ```

   - 다운로드 아카이브: https://repo.anaconda.com/archive/

3. **03 가상환경 관리**
   - 흐름: 생성 → 들어가기(activate) → 작업(pip install) → 나오기(deactivate) → 삭제(env remove)
   - 명령은 아래 핵심 내용에 정리했습니다.

4. **04 라이브러리 설치**
   - 활성화한 가상환경 안에서 `pip`로 설치합니다.
   - 고급 설치(페이지에서 비밀번호로 잠긴 항목): 여러 개 설치, 파일로 설치, 버전 지정, 업그레이드, 목록 보기

5. **06 환경 내보내기 & 공유**
   - `environment.yml` 파일 하나로 팀원이 똑같은 환경을 만들 수 있습니다.
   - 흐름: 내 환경 → `env export` → `environment.yml` → 팀원에게 전달 → `env create -f` → 같은 환경 복원
   - 의존성 추출(페이지에서 비밀번호로 잠긴 항목): `pip freeze`와 `pipreqs`로 `requirements.txt`를 만듭니다.

## 핵심 내용

- **설치할 때 `Add to PATH` 체크를 빠뜨리지 않습니다.**
- **우리 과정 환경:** 이름은 `bucheon`, Python 버전은 3.11입니다.
- **가상환경 명령**

  | 명령 | 기능 |
  |---|---|
  | `conda create -n 환경이름 python=3.11` | 환경 생성 (기본 형식) |
  | `conda create -n bucheon python=3.11` | 우리 과정 환경 생성 |
  | `conda activate bucheon` | 환경 활성화 |
  | `conda deactivate` | 환경 비활성화 |
  | `conda env list` | 환경 목록 보기 |
  | `conda env remove -n bucheon` | 환경 삭제 |
  | `python --version` / `conda --version` | 버전 확인 |

- **Anaconda 유지보수**

  | 명령 | 기능 |
  |---|---|
  | `conda info` | 설치 정보 확인 |
  | `conda update conda` | conda 업데이트 |
  | `conda clean --all` | 캐시 정리 |

- **라이브러리 설치 (pip)**

  | 명령 | 기능 |
  |---|---|
  | `pip install 라이브러리명` | 기본 설치 |
  | `pip install 라이브러리1 라이브러리2 라이브러리3` | 여러 개 한 번에 설치 |
  | `pip install -r requirements.txt` | 파일에 적힌 목록으로 설치 |
  | `pip install 라이브러리==1.2.3` | 특정 버전 설치 |
  | `pip install --upgrade 라이브러리` | 업그레이드 |
  | `pip list` | 설치된 목록 보기 |

- **환경 내보내기 & 복원**

  ```bash
  conda env export > environment.yml      # 내보내기
  conda env create -f environment.yml     # 복원
  ```

- **의존성 추출**

  ```bash
  pip freeze                              # 설치된 라이브러리 목록 출력
  pip freeze > requirements.txt           # 목록을 파일로 저장
  pip install pipreqs
  pipreqs --force --savepath=requirements.txt .   # 코드에서 실제로 쓰는 라이브러리만 추출
  ```
