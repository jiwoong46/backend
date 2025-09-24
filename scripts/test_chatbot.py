from app.services.chatbot_service import extract_medical_info

if __name__ == "__main__":
    sample_text = "저는 대구에 사는데 무릎이 너무 아프고 걸을 때 통증이 심해요"
    result = extract_medical_info(sample_text)
    print("🎤 분석 결과:", result)
