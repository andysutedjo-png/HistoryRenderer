from openai import OpenAI

client = OpenAI()  # Mengambil API Key dari Environment Variable OPENAI_API_KEY


def generate_tts(text: str, output_file: str):
    response = client.audio.speech.create(
        model="tts-1",
        voice="onyx",  # Voice pria berat cocok untuk dokumenter
        input=text,
    )
    
    response.stream_to_file(output_file)