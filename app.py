from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from renderer import router
from utils import OUTPUT_DIR

app = FastAPI(
    title="History Renderer",
    version="1.0"
)

app.include_router(router)

# Membuka folder /output agar file video MP4 bisa didownload oleh Make.com
app.mount("/output", StaticFiles(directory=OUTPUT_DIR), name="output")