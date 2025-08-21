from fastapi import APIRouter

router = APIRouter(prefix="/meetings", tags=["meetings"])


@router.get("/ping")
async def ping_meetings():
	return {"ok": True, "service": "meetings"}