import os
import cv2
from datetime import datetime

# 03번 코드를 함수로 만들어주세요.
def capture_images(save_dir: str, file_name: str = "captured_image", ext: str = "jpg"):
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
file_name = "캠사진" # 한글은 이미지 저장이 안됨
ext = "png"
capture_images(save_dir, file_name, ext)