import os
import cv2
from datetime import datetime
import schedule
import time

# 사진 캡쳐 간격 변수 설정
interval_time = 5

def capture_images(save_dir: str, file_name: str, ext: str = "jpg"):
    os.makedirs(save_dir, exist_ok=True) # 폴더 없으면 자동으로 만듦

    # 2. 카메라 on
    cap = cv2.VideoCapture(0) # 카메라 대수에 따라 index 늘림

    # 3. 사진 한 장 찍기
    success, frame = cap.read()
    if success:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(save_dir, f"{file_name}_{timestamp}.{ext}")
        
        # 파일로 저장
        cv2.imwrite(file_path, frame)
        print("성공적으로 이미지 수집 완료")
        print(f"경로 : {file_path}")
    else:
        print("카메라를 찾을 수 없습니다.")

    # 4. 카메라 종료
    cap.release()

save_dir = "04_data/captured_images"
file_name = "captured_image" # 한글은 이미지 저장이 안됨
ext = "png"
# capture_images(save_dir, file_name, ext)

# 스케줄러 설정
schedule.every(interval_time).seconds.do(capture_images, save_dir=save_dir, file_name=file_name, ext=ext)
print(f"{interval_time}초 간격으로 데이터를 수집합니다.")

# 스케줄러 실행
while True:
    schedule.run_pending() # 설정된 작업을 실행
    time.sleep(1) # 1초 대기
    