from pydantic import BaseModel
from typing import List


class Scene(BaseModel):
    filename: str
    image: str  # Base64 String dari Make.com


class RenderRequest(BaseModel):
    title: str
    voiceover: str
    scenes: List[Scene]