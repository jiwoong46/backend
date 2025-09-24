import os
import subprocess
import aiofiles
import httpx
from fastapi import APIRouter, UploadFile, File
from app.services.nlp_services import auto_correct, extract_keywords, extract_info_from_text

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

CLOVA_STT_URL = os.getenv("CLOVA_STT_URL")
CLOVA_CLIENT_ID = os.getenv("CLOVA_CLIENT_ID")
CLOVA_CLIENT_SECRET = os.getenv("CLOVA_CLIENT_SECRET")

async def convert_to_wav(input_path: str, output_path: str):
    """ffmpeg으로 wav 변환"""
    cmd = ["ffmpeg", "-y", "-i", input_path, "-ar", "16000", "-ac", "1", output_path]
    subprocess.run(cmd, check=True)

async def call_clova_stt(wav_path: str) -> str:
    """네이버 CLOVA STT 호출"""
    headers = {
        "X-NCP-APIGW-API-KEY-ID": CLOVA_CLIENT_ID,
        "X-NCP-APIGW-API-KEY": CLOVA_CLIENT_SECRET,
        "Content-Type": "application/octet-stream"
    }
    async with httpx.AsyncClient() as client:
        with open(wav_path, "rb") as f:
            response = await client.post(CLOVA_STT_URL, headers=headers, content=f.read())
    
    print("📌 CLOVA 응답 코드:", response.status_code)
    print("📌 CLOVA 응답 내용:", response.text)

    response.raise_for_status()
    return response.json().get("text", "")

@router.post("/voice-to-keywords")
async def voice_to_keywords(file: UploadFile = File(...), method: str = "rule"):
    """음성 업로드 → STT → 키워드 추출"""
    # 1. 파일 저장
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    async with aiofiles.open(file_path, "wb") as out_file:
        content = await file.read()
        await out_file.write(content)

    # 2. wav 변환
    wav_path = file_path.rsplit(".", 1)[0] + ".wav"
    await convert_to_wav(file_path, wav_path)

    # 3. CLOVA STT 호출
    text = await call_clova_stt(wav_path)

    # ✅ 4. 자동 보정 먼저 적용
    text = auto_correct(text)

    # 5. 키워드 추출 (룰 기반 or GPT 기반)
    if method == "gpt":
        result = extract_info_from_text(text)   # GPT 사용
    else:
        result = extract_keywords(text)         # 룰 기반

    return {
        "original_text": text,
        "method": method,
        "result": result
    }
