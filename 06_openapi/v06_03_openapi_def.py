import urllib.request
import json
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()   # .env 의 키를 환경변수로 등록

def get_cctv_url(cctv_index: int = 77) -> str :
    key = os.getenv("ITS_API_KEY")

    road_type = "its"

    minX, maxX = 120.95, 127.02
    minY, maxY = 30.55, 37.69
    getType = "json"

    url_cctv = (
        f"https://openapi.its.go.kr:9443/cctvInfo"
        f"?apiKey={key}&type={road_type}&cctvType=1"
        f"&minX={minX}&maxX={maxX}"
        f"&minY={minY}&maxY={maxY}&getType={getType}"
    )

    response = urllib.request.urlopen(url_cctv)
    json_str = response.read().decode("utf-8")
    json_object = json.loads(json_str)
    cctv_play = pd.json_normalize(
        json_object["response"]["data"]
    )

    return cctv_play["cctvurl"][cctv_index]

# 함수 이름은 get_cctv_url, 매개변수는 cctv_index(기본값 77), 반환값은 cctv url
# 직접 실행할 때만 테스트 출력 (다른 파일에서 import 하면 API 를 호출하지 않음)
if __name__ == "__main__":
    cctv_index = 99
    print(f"{cctv_index}번 CCTV URL : {get_cctv_url(cctv_index)}")
