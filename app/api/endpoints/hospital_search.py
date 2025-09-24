from fastapi import APIRouter

router = APIRouter()

@router.get("/test")
async def hospital_test():
    return {"message": "Hospital search endpoint is working!"}
