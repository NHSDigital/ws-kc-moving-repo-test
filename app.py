from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI(title="Mini Web Page Opener")
BASE_DIR = Path(__file__).resolve().parent


@app.get("/")
def root() -> FileResponse:
    return FileResponse(BASE_DIR / "index.html")
