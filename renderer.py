import base64
from pathlib import Path
from fastapi import APIRouter, Request

from models import RenderRequest
from movie_renderer import render_video
from tts import generate_tts
from utils import ASSET_DIR

router = APIRouter()


@router.post("/render")
async def render(data: RenderRequest, request: Request):

    print("=" * 60)
    print(f"TITLE: {data.title}")
    print(f"TOTAL SCENES RECEIVED: {len(data.scenes)}")

    # Simpan voiceover text
    with open(ASSET_DIR / "voiceover.txt", "w", encoding="utf-8") as f:
        f.write(data.voiceover)

    # Generate narration audio
    generate_tts(
        data.voiceover,
        str(ASSET_DIR / "narration.mp3")
    )

    # Hapus semua scene lama
    for old in ASSET_DIR.glob("scene*.*"):
        old.unlink()

    # Simpan semua gambar dari Base64
    for i, scene in enumerate(data.scenes, start=1):
        ext = scene.filename.split(".")[-1].lower()
        image_bytes = base64.b64decode(scene.image)

        with open(ASSET_DIR / f"scene{i}.{ext}", "wb") as f:
            f.write(image_bytes)

        print(f"Saved scene{i}.{ext}")

    # Render video MP4
    video_path_str = render_video()
    filename = Path(video_path_str).name

    # Buat Public URL otomatis agar bisa langsung didownload Make.com / YouTube
    base_url = str(request.base_url).rstrip("/")
    video_url = f"{base_url}/output/{filename}"

    print(f"VIDEO CREATED: {video_url}")
    print("=" * 60)

    return {
        "status": "success",
        "title": data.title,
        "video_url": video_url
    }