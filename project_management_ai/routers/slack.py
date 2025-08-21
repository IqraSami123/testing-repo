from fastapi import APIRouter

router = APIRouter(prefix="/slack", tags=["slack"])


@router.get("/ping")
async def ping_slack():
	return {"ok": True, "service": "slack"}