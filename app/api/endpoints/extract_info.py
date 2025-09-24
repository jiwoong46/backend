from fastapi import APIRouter
from app.services.nlp_services import extract_keywords, extract_info_from_text

router = APIRouter()

@router.post("/extract-info/rule")
async def extract_info_rule(text: str):
    """룰 기반 키워드 추출"""
    result = extract_keywords(text)
    return {"method": "rule", "result": result}

@router.post("/extract-info/gpt")
async def extract_info_gpt(text: str):
    """GPT 기반 정보 추출"""
    result = extract_info_from_text(text)
    return {"method": "gpt", "result": result}
    
