from fastapi import FastAPI

from routers.tasks import router as tasks_router
from routers.slack import router as slack_router
from routers.reports import router as reports_router
from routers.meetings import router as meetings_router
from routers.auth import router as auth_router
from database import connect_db, disconnect_db


app = FastAPI(title="Project Management AI", version="0.1.0")


@app.on_event("startup")
async def on_startup() -> None:
	await connect_db()


@app.on_event("shutdown")
async def on_shutdown() -> None:
	await disconnect_db()


@app.get("/health")
async def health_check():
	return {"status": "ok"}


# Include feature routers
app.include_router(tasks_router)
app.include_router(slack_router)
app.include_router(reports_router)
app.include_router(meetings_router)
app.include_router(auth_router)