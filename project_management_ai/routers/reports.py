from fastapi import APIRouter

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/ping")
async def ping_reports():
	return {"ok": True, "service": "reports"}