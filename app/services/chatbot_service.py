# app/services/chatbot_service.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)

def ask_chatbot(user_text: str) -> dict:
    """
    OpenAI API를 사용해서 사용자 입력을 분석하고
    {주소, 진료과, 통증 정도}를 JSON으로 추출
    """
    prompt = f"""
    사용자의 발화를 분석해서 JSON으로 반환하세요.
    반드시 address, department, severity 세 가지 키만 포함해야 합니다.

    예시 입력: "대구 북구에서 무릎이 심하게 아파요"
    예시 출력:
    {{
      "address": "대구 북구",
      "department": "정형외과",
      "severity": "심함"
    }}

    사용자 입력: "{user_text}"
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "너는 병원 추천을 위한 의료 상담 보조 도우미야."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2
    )

    # 모델의 응답(JSON 형식 텍스트)
    reply = response.choices[0].message.content.strip()

    return {"raw": reply}
