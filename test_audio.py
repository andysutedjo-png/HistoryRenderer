from moviepy import AudioFileClip


def get_audio_duration(audio_path: str) -> float:
    audio = AudioFileClip(audio_path)
    duration = audio.duration
    audio.close()
    return duration


if __name__ == "__main__":
    try:
        dur = get_audio_duration("assets/narration.mp3")
        print(f"Audio duration: {dur:.2f} seconds")
    except Exception as e:
        print(f"Audio test error: {e}")