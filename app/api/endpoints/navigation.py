from fastapi import APIRouter

router = APIRouter()

@router.get("/test")
async def navigation_test():
    return {"message": "Navigation endpoint is working!"}
