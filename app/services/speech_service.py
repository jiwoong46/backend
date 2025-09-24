import os
import requests
from dotenv import load_dotenv

# .env 불러오기
load_dotenv()

# ✅ 환경 변수 불러오기
CLOVA_CLIENT_ID = os.getenv("CLOVA_CLIENT_ID")
CLOVA_CLIENT_SECRET = os.getenv("CLOVA_CLIENT_SECRET")
CLOVA_STT_URL = os.getenv("CLOVA_STT_URL")

def clova_stt(audio_file: str) -> str:
    """
    CLOVA STT API 호출 함수
    :param audio_file: 음성 파일 경로
    :return: 변환된 텍스트
    """
    with open(audio_file, "rb") as f:
        audio_data = f.read()

    headers = {
        "X-NCP-APIGW-API-KEY-ID": CLOVA_CLIENT_ID,   # Access Key ID
        "X-NCP-APIGW-API-KEY": CLOVA_CLIENT_SECRET,  # Secret Key
        "Content-Type": "application/octet-stream"
    }

    response = requests.post(
    CLOVA_STT_URL,
    headers=headers,
    params={"lang": "Kor"},  # ✅ 언어 파라미터 추가
    data=audio_data
)


    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"STT 요청 실패: {response.status_code} - {response.text}")
