import schedule
import os
import cv2
from datetime import datetime
import time

start_time = "10:30"                                       # 데이터 수집 시작 시각 (HH:MM)
end_time = "17:40"                                          # 데이터 수집 종료 시각 (HH:MM)
interval_seconds = 5                                         # 몇 초 간격으로 체크/캡처할지
interval_days = ["monday", " thursday", "saturday"]         # 수집할 요일 목록 (공백/대소문자 섞여 있어도 되도록 나중에 정리함)
timezone = "Asia/Seoul"                                      # 고객사 기준 타임존 (현재 코드에서는 실질적으로 미사용 - 아래 note 참고)

save_dir = "04_data/captured_images"                         # 캡처 이미지 저장 폴더 경로
file_name = "captured_image"                                 # 저장 파일명 접두어 (한글은 cv2.imwrite에서 실패할 수 있어 영문 유지)
ext = "png"                                                  # 저장 확장자

VALID_DAYS = {"monday", "tuesday", "wednesday", "thursday",
              "friday", "saturday", "sunday"}                # schedule 라이브러리가 인식하는 요일 속성명 집합 (유효성 검사용)
WEEKDAY_MAP = {"monday": 0, "tuesday": 1, "wednesday": 2,
               "thursday": 3, "friday": 4, "saturday": 5,
               "sunday": 6}                                  # datetime.weekday()가 반환하는 정수(월=0~일=6)와 매핑


def capture_images(save_dir: str, file_name: str, ext: str = "jpg"):
    os.makedirs(save_dir, exist_ok=True)                     # 저장 폴더 없으면 생성 (이미 있으면 무시)

    cap = cv2.VideoCapture(0)                                # 0번 카메라 장치 열기

    success, frame = cap.read()                              # 프레임 한 장 읽기 시도 (성공여부, 이미지 데이터)
    if success:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") # 파일명 중복 방지용 현재 시각 문자열
        file_path = os.path.join(save_dir, f"{file_name}_{timestamp}.{ext}")  # 최종 저장 경로 조합

        cv2.imwrite(file_path, frame)                        # 디스크에 이미지 저장
        print(f"성공적으로 이미지 수집 완료! 저장 경로 : {file_path}")
    else:
        print("카메라를 찾을 수 없습니다.")                        # 카메라 접근 실패 시 (연결 안 됨/다른 프로세스 점유 등)

    cap.release()                                            # 카메라 장치 반드시 해제 (안 하면 다음 호출에서 장치 점유 문제 생길 수 있음)


def set_schedule(start_time: str, end_time: str, interval_seconds: int, interval_days: list,
                  save_dir: str, file_name: str, ext: str):
    allowed_weekdays = set()                                 # 실제로 수집을 허용할 요일(정수)을 모을 집합
    for day in interval_days:
        day = day.strip().lower()                            # 앞뒤 공백 제거 + 소문자 통일 (" wednesday" 같은 입력 방지)
        if day not in VALID_DAYS:
            print(f"잘못된 요일: {day}")                        # 오타 등 잘못된 요일명이 섞여 있으면 알려주고 건너뜀
            continue
        print(f"{day}마다 스케줄이 돌아가도록 세팅되었습니다.")
        allowed_weekdays.add(WEEKDAY_MAP[day])               # 정수 요일값으로 변환해서 저장 (0=월요일 ... 6=일요일)

    start = datetime.strptime(start_time, "%H:%M").time()    # "10:30" 문자열을 time 객체로 변환 (시각 비교용)
    end = datetime.strptime(end_time, "%H:%M").time()        # "17:40" 문자열을 time 객체로 변환 (시각 비교용)

    def job():
        now = datetime.now()                                 # job이 호출된 현재 시점
        if now.weekday() not in allowed_weekdays:
            return                                            # 오늘이 허용 요일이 아니면 캡처하지 않고 종료
        if not (start <= now.time() <= end):
            return                                            # 현재 시각이 지정 시간대(start~end) 밖이면 캡처하지 않고 종료
        capture_images(save_dir=save_dir, file_name=file_name, ext=ext)  # 조건 통과 시에만 실제 캡처 실행

    schedule.every(interval_seconds).seconds.do(job)          # interval_seconds마다 job을 호출 (job 내부에서 요일/시간 필터링)


set_schedule(start_time, end_time, interval_seconds, interval_days,
             save_dir, file_name, ext)                        # 위에서 정의한 설정값으로 스케줄 등록

while True:
    schedule.run_pending()
    time.sleep(1)