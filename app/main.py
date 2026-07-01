from pathlib import Path
from sqlite3 import IntegrityError

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .database import create_link, get_link, increment_clicks, init_db, list_links
from .utils import generate_code, is_valid_url


class ShortenPayload(BaseModel):
    url: str
    custom_code: str | None = None


app = FastAPI(title="ShortNeko API", version="1.0.0")
ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / "frontend"
app.mount("/static", StaticFiles(directory=FRONTEND), name="static")


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def home():
    return FileResponse(FRONTEND / "index.html")


@app.get("/api/links")
def api_links():
    return {"links": list_links()}


@app.post("/api/shorten", status_code=201)
def shorten(payload: ShortenPayload):
    if not is_valid_url(payload.url):
        raise HTTPException(status_code=422, detail="Use a valid http or https URL.")
    for _ in range(8):
        code = (payload.custom_code or generate_code()).strip()
        if not code.isalnum() or len(code) < 3:
            raise HTTPException(status_code=422, detail="Codes need at least 3 letters or numbers.")
        try:
            link = create_link(code, payload.url)
            return {"link": link, "short_url": f"/{code}"}
        except IntegrityError:
            if payload.custom_code:
                raise HTTPException(status_code=409, detail="That custom code is already taken.")
    raise HTTPException(status_code=500, detail="Could not create a unique code.")


@app.get("/{code}")
def redirect(code: str):
    link = get_link(code)
    if not link:
        raise HTTPException(status_code=404, detail="Short link not found")
    increment_clicks(code)
    return RedirectResponse(link["original_url"], status_code=307)
