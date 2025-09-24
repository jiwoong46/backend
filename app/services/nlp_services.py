import os
import json
from typing import Dict
from openai import OpenAI

# ✅ OpenAI 클라이언트 초기화
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ✅ 간단한 오타 자동 보정 사전
AUTO_CORRECT = {
    "허리이": "허리",
    "무릎이": "무릎",
    "무릅": "무릎",
    "누릅": "무릎",
    "그룹": "무릎",   # STT가 '그룹'으로 잘못 인식하는 케이스
    "머리이": "머리",
    "대구시": "대구",
    "경상북": "경북"
}

# ✅ 룰 기반 키워드
SYMPTOM_KEYWORDS = ["허리", "무릎", "머리", "어깨", "손목", "피부", "눈", "가슴", "배"]
SEVERITY_KEYWORDS = ["심하다", "많이", "조금", "약간", "살짝"]
REGION_KEYWORDS = ["대구", "경북", "강원", "포항", "구미", "춘천", "원주"]

def auto_correct(text: str) -> str:
    """간단한 자동 보정 (사전 기반)"""
    for wrong, correct in AUTO_CORRECT.items():
        text = text.replace(wrong, correct)
    return text

def extract_keywords(text: str) -> Dict[str, str]:
    """룰 기반 텍스트 추출"""
    text = auto_correct(text)

    region = next((r for r in REGION_KEYWORDS if r in text), None)
    symptom = next((s for s in SYMPTOM_KEYWORDS if s in text), None)
    severity = next((sev for sev in SEVERITY_KEYWORDS if sev in text), None)

    return {
        "지역": region or "",
        "증상/부위": symptom or "",
        "아픈 정도": severity or "",
        "원문": text
    }

def extract_info_from_text(text: str) -> dict:
    """GPT 기반 정보 추출 (증상 부위 + 아픈 정도, 병원 분류 포함)"""
    prompt = f"""
    아래 문장에서 '증상 부위'와 '아픈 정도'를 JSON 형식으로 뽑아줘.
    증상 부위는 아래 분류 테이블 중 가장 유사한 항목으로 정규화해.

    📌 분류 테이블:
    - 감기/몸살: ["내과", "이비인후과", "가정의학과", "소아청소년과"]
    - 소화불량/복통: ["내과", "가정의학과"]
    - 두통: ["신경과", "내과", "가정의학과"]
    - 만성피로: ["내과", "가정의학과"]
    - 고혈압/당뇨: ["내과"]
    - 허리 통증: ["정형외과", "신경외과", "재활의학과", "마취통증의학과"]
    - 어깨/목 통증: ["정형외과", "재활의학과", "신경외과", "마취통증의학과"]
    - 무릎/관절 통증: ["정형외과", "재활의학과"]
    - 골절/타박상: ["정형외과", "응급의학과"]
    - 피부 트러블/알레르기: ["피부과"]
    - 비뇨기 문제: ["비뇨의학과", "산부인과"]
    - 코막힘/콧물/비염: ["이비인후과"]
    - 귀 통증/어지럼증: ["이비인후과"]
    - 눈 피로/충혈: ["안과"]

    📌 아픈 정도 변환 규칙 예시:
    - "너무 심하게", "심하다", "극심하다" → "상"
    - "많이", "꽤", "불편하다" → "중"
    - "조금", "약간", "살짝" → "하"
    
    조건:
    - 반드시 JSON만 반환할 것.
    - 코드 블록(```json) 쓰지 말 것.
    - '증상 부위'와 '아픈 정도'가 없으면 빈 문자열("")로 채울 것.

    문장: "{text}"
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",  
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)   # ✅ dict로 변환
    except json.JSONDecodeError:
        return {"증상 부위": "", "아픈 정도": "", "raw": content}  # 실패 대비
