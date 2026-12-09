# 상황 : 고객사마다 다른 데이터 수집 일정에 맞추어 스케쥴링 해보세요.
import schedule
import os
import cv2
from datetime import datetime
import time

start_time = "10:30"
end_time = "17:40"
interval_seconds = 5
interval_days = ["monday"," wednesday", "saturday"]
WEEKDAY_MAP = {"monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3,
               "friday": 4, "saturday": 5, "sunday": 6}
timezone = "Asia/Seoul"

save_dir = "04_data/captured_images"
file_name = "captured_image" # 한글은 이미지 저장이 안됨
ext = "png"

def capture_images(save_dir: str, file_name: str, ext: str = "jpg"):
    os.makedirs(save_dir, exist_ok=True)

    cap = cv2.VideoCapture(0)

    success, frame = cap.read()
    if success:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(save_dir, f"{file_name}_{timestamp}.{ext}")
        
        cv2.imwrite(file_path, frame)
        print(f"성공적으로 이미지 수집 완료! 저장 경로 : {file_path}")
    else:
        print("카메라를 찾을 수 없습니다.")

    cap.release()
    
def set_schedule(start_time : str, end_time : str, interval_seconds : str, interval_days : list, timezone,
                 save_dir : str, file_name : str, ext : str):
    def job():
        capture_images(save_dir=save_dir, file_name=file_name, ext=ext)

    # .at()은 하루 중 실행 시각, .until()은 이 반복 작업 자체의 유효기간(마감)
    schedule.every().day.at(start_time, timezone).until(end_time).do(job)

    # interval_seconds초마다 반복 실행
    schedule.every(interval_seconds).seconds.do(job)

    # 지정한 요일마다 실행
    for day in interval_days:
        day = day.strip().lower()  # 공백/대소문자 방지
        getattr(schedule.every(), day).do(job)
    
# 스케줄러 설정
set_schedule(start_time, end_time, interval_seconds, interval_days, timezone, save_dir, file_name, ext)
# 스케줄러 실행
while True:
    schedule.run_pending() # 설정된 작업을 실행
    time.sleep(1) # 1초 대기