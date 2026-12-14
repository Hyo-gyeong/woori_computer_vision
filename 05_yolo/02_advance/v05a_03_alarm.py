from email.header import Header
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

from ultralytics import solutions
import cv2

# 1. 비디오/스트림 경로 설정 (RTSP, 파일, 웹캠 모두 가능)
cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/152.stream/chunklist_w950961138.m3u8")

# 2. 이메일 정보 설정 (Gmail 앱 비밀번호 사용)
from_email = "cdkrcd8@gmail.com"     # 발신 Gmail 주소
to_email   = "cdkrcd8@gmail.com"  # 수신 주소 (자신 또는 관리자)

# 비밀번호는 코드에 쓰지 않고 password.txt (이 파일과 같은 폴더, .gitignore 로 제외됨) 에서 읽어옴
# → Gmail 앱 비밀번호 16자리를 password.txt 첫 줄에 붙여넣기 (일반 비밀번호 아님)
password_file = Path(__file__).parent / "password.txt"
if not password_file.exists():
    raise SystemExit(f"{password_file} 파일이 없습니다. 앱 비밀번호를 한 줄로 적어 만들어주세요.")
password = password_file.read_text(encoding="utf-8").strip().replace(" ", "")  # 공백·줄바꿈 제거
if not password or password.startswith("여기에"):
    raise SystemExit(f"{password_file} 에 앱 비밀번호를 입력해주세요.")

# 3. 메일 제목·본문을 직접 정하는 알람 클래스
#    (기본 문구는 라이브러리 안에 고정돼 있어서, SecurityAlarm 을 상속해 send_email 만 다시 정의)
class MyAlarm(solutions.SecurityAlarm):
    def send_email(self, im0, records=5):
        img_bytes = cv2.imencode(".jpg", im0)[1].tobytes()   # 현재 프레임을 JPEG 로 인코딩

        message = MIMEMultipart()
        message["From"] = self.from_email
        message["To"] = self.to_email
        message["Subject"] = Header("[CCTV 알림] 차량 다수 감지", "utf-8")   # 메일 제목

        body = f"CCTV에서 자동차 {records}대가 동시에 감지되었습니다.\n첨부 사진을 확인하세요."  # 메일 본문 (records = 감지된 수)
        message.attach(MIMEText(body, "plain", "utf-8"))     # 한글이 깨지지 않도록 utf-8 지정

        message.attach(MIMEImage(img_bytes, name="capture.jpg"))   # 감지된 순간의 사진 첨부

        try:
            self.server.send_message(message)
            print("메일 발송 완료")
        except Exception as e:
            print(f"메일 발송 실패: {e}")


# 4. 모델 로드 및 알람 객체 생성
google_alarm = MyAlarm(
    model="yolo11n.pt",
    show=False,
    records=2,      # 한 프레임에 N개 이상 탐지되면 메일 1회 (기본 5)
    classes=[2]     # 탐지 대상 클래스 (2 = 자동차)
)

# 5. SMTP 서버 인증 (1회만 실행 → 세션 유지)
google_alarm.authenticate(from_email, password, to_email)

# 6. 비디오 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("스트림 읽기 실패")
        break

    # 탐지 → 추적 → 임계치 도달 시 메일 발송 (내부 자동 처리)
    results = google_alarm(frame)

    # 처리된 프레임 표시 (show=False → 우리가 직접 창을 띄움)
    cv2.imshow("SECURITY ALARM", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

# 7. 자원 해제
cap.release()
cv2.destroyAllWindows()