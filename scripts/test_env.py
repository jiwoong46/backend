import os
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()

# 환경변수 출력
print("CLOVA_CLIENT_ID:", os.getenv("CLOVA_CLIENT_ID"))     
print("CLOVA_CLIENT_SECRET:", os.getenv("CLOVA_CLIENT_SECRET"))
print("CLOVA_STT_URL:", os.getenv("CLOVA_STT_URL"))
