# app/api/endpoints/voice_command.py
import os
import time
import tempfile
from fastapi import APIRouter, UploadFile, File
from pydub import AudioSegment

from app.services.speech_service import clova_stt
from app.services.chatbot_service import ask_chatbot
from app.services.hospital_service import detect_department

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

router = APIRouter()

# -------------------------------
# 🔹 유틸 함수: 파일 변환 & 청소
# -------------------------------
def convert_to_wav(upload_file: UploadFile) -> str:
    """업로드 파일을 wav로 변환 후 경로 반환"""
    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{upload_file.filename.split('.')[-1]}") as tmp:
        tmp.write(upload_file.file.read())
        input_path = tmp.name

    wav_path = input_path.rsplit(".", 1)[0] + ".wav"
    audio = AudioSegment.from_file(input_path)
    audio.export(wav_path, format="wav")
    return wav_path


def cleanup_uploads(max_age_minutes=10):
    """uploads 폴더에서 오래된 파일 삭제"""
    now = time.time()
    for filename in os.listdir(UPLOAD_DIR):
        file_path = os.path.join(UPLOAD_DIR, filename)
        if os.path.isfile(file_path):
            file_age = (now - os.path.getmtime(file_path)) / 60
            if file_age > max_age_minutes:
                os.remove(file_path)
                print(f"🗑 삭제됨: {file_path}")


# -------------------------------
# 🔹 API 엔드포인트
# -------------------------------

@router.post("/upload-and-stt")
async def upload_and_stt(file: UploadFile = File(...)):
    """파일 업로드 + STT + 병원 추천"""
    save_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(save_path, "wb") as f:
        f.write(await file.read())

    wav_path = convert_to_wav(file)
    text_result = clova_stt(wav_path)
    recognized_text = text_result.get("text", "")
    department = detect_department(recognized_text)

    cleanup_uploads()

    return {
        "저장된 파일": save_path,
        "인식된 텍스트": recognized_text,
        "추천 진료과": department,
    }


@router.post("/stt-and-chat")
async def stt_and_chat(file: UploadFile = File(...)):
    """STT + 챗봇"""
    wav_path = convert_to_wav(file)
    text_result = clova_stt(wav_path)
    recognized_text = text_result.get("text", "")
    answer = ask_chatbot(recognized_text)
    return {"인식된 텍스트": recognized_text, "챗봇 답변": answer}


@router.post("/stt-and-hospital")
async def stt_and_hospital(file: UploadFile = File(...)):
    """STT + 병원 추천"""
    wav_path = convert_to_wav(file)
    text_result = clova_stt(wav_path)
    recognized_text = text_result.get("text", "")
    department = detect_department(recognized_text)
    return {"인식된 음성": recognized_text, "추천 진료과": department}
