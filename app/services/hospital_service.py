from fastapi import APIRouter
from app.services.symptom_mapping import detect_department

router = APIRouter()

@router.get("/search-hospital")
async def search_hospital(symptom: str):
    """
    증상 키워드 입력 → 관련 진료과 반환
    """
    department = detect_department(symptom)
    return {
        "입력한 증상": symptom,
        "추천 진료과": department
    }
