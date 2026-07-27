from moviepy import AudioFileClip


def get_audio_duration(audio_path: str) -> float:
    """
    Mengembalikan durasi audio dalam detik.
    """

    audio = AudioFileClip(audio_path)
    duration = audio.duration
    audio.close()

    return duration