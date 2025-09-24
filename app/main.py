from fastapi import FastAPI
from dotenv import load_dotenv
from app.api.router import api_router   # ✅ 프로젝트 라우터 import
from pydantic import BaseModel

load_dotenv()

app = FastAPI(
    title="My Backend API",
    description="백엔드 서비스 API 명세서",
    version="1.0.0",
)

# ✅ 다른 라우터 등록
app.include_router(api_router)

# ✅ 여기서도 모델과 엔드포인트 추가 가능
class LoginRequest(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    profile_image: str

@app.post("/auth/login", response_model=UserResponse, summary="사용자 로그인")
def login(req: LoginRequest):
    return {
        "id": 1,
        "name": "홍길동",
        "profile_image": "https://example.com/profile.jpg"
    }
