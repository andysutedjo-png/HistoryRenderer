from pathlib import Path

ASSET_DIR = Path("assets")
OUTPUT_DIR = Path("output")
TEMP_DIR = Path("temp")

ASSET_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)
TEMP_DIR.mkdir(exist_ok=True)