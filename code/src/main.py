from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from src.routes.tasks import router as task_router
from pathlib import Path

app = FastAPI(
    title="Smart Task Manager",
    description="A task management application built using FastAPI",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent  # Point to code/ directory

app.include_router(task_router)

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/health")
def health_check():
    return {"status": "healthy"}