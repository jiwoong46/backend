from fastapi import APIRouter
from app.api.endpoints import (
    hospital_search,
    navigation,
    tts,
    voice_command,
    extract_info,
    stt_pipeline   # ✅ 여기에서 한 번에 import
)

api_router = APIRouter()

api_router.include_router(voice_command.router, prefix="/voice", tags=["Voice Commands"])
api_router.include_router(hospital_search.router, prefix="/hospital", tags=["Hospital"])
api_router.include_router(navigation.router, prefix="/nav", tags=["Navigation"])
api_router.include_router(tts.router, prefix="/tts", tags=["Text-to-Speech"])
api_router.include_router(extract_info.router, prefix="/nlp", tags=["NLP"])
api_router.include_router(stt_pipeline.router, prefix="/stt", tags=["STT Pipeline"])
