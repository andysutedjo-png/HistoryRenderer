import subprocess
import uuid
from pathlib import Path
from utils import ASSET_DIR, OUTPUT_DIR


def render_test_video():
    output_file = OUTPUT_DIR / f"{uuid.uuid4()}.mp4"
    image = ASSET_DIR / "scene1.jpg"

    if not image.exists():
        raise Exception(f"Image not found: {image.absolute()}")

    command = [
        "ffmpeg",  # Menggunakan perintah sistem FFmpeg global (bukan Mac path)
        "-y",
        "-loop", "1",
        "-framerate", "1",
        "-i", str(image),
        "-t", "5",
        "-vf",
        "scale=1080:1920:force_original_aspect_ratio=decrease,"
        "pad=1080:1920:(ow-iw)/2:(oh-ih)/2",
        "-r", "30",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        str(output_file)
    ]

    print("===================================")
    print("Running FFmpeg...")
    print("===================================")
    print(" ".join(command))

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)

    if result.returncode != 0:
        raise Exception(result.stderr)

    return str(output_file)