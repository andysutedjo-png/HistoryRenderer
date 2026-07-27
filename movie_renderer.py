from moviepy import (
    ImageClip,
    AudioFileClip,
    concatenate_videoclips,
)
import uuid
from utils import ASSET_DIR, OUTPUT_DIR


def render_video():
    audio_file = ASSET_DIR / "narration.mp3"

    if not audio_file.exists():
        raise Exception("narration.mp3 not found.")

    audio = AudioFileClip(str(audio_file))
    total_video_duration = audio.duration

    image_files = sorted(ASSET_DIR.glob("scene*.*"))

    if len(image_files) == 0:
        raise Exception("No scene images found.")

    scene_duration = total_video_duration / len(image_files)

    clips = []
    for image in image_files:
        scene = (
            ImageClip(str(image))
            .resized(new_size=(1080, 1920))
            .with_duration(scene_duration)
        )
        clips.append(scene)

    final_clip = concatenate_videoclips(clips)
    final_clip = final_clip.with_audio(audio)

    output_filename = f"{uuid.uuid4()}.mp4"
    output_file = OUTPUT_DIR / output_filename

    final_clip.write_videofile(
        str(output_file),
        fps=30,
        codec="libx264",
        audio_codec="aac",
    )

    audio.close()
    final_clip.close()

    return str(output_file)