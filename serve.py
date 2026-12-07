"""API RCIP + frontend hasil build di satu port (frontend memakai hash routing, jadi cukup file statis)."""
from fastapi.staticfiles import StaticFiles

from app.main import app

app.mount("/", StaticFiles(directory="web/dist", html=True), name="web")  # didaftarkan terakhir: /api tetap menang
