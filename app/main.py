from fastapi import FastAPI
from app.api.router import api_router   # ✅ api_router 객체만 import

app = FastAPI()
app.include_router(api_router)          # ✅ FastAPI Router 객체 등록
