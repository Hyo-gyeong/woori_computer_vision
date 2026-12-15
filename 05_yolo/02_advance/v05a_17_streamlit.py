from ultralytics import solutions

# 1. Streamlit 추론 인스턴스 생성
app = solutions.Inference(model="yolo11n.pt")

# 2. 웹 UI 시작 (브라우저 자동 오픈)
app.inference()

# 사전 설치: pip install streamlit
# 실행 방법: streamlit run 파일경로