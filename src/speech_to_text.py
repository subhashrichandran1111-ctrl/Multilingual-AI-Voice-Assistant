
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env")


# Create Groq client
client = Groq(api_key=api_key)


# Tamil vocabulary hints for Whisper
TAMIL_WHISPER_PROMPT = """
தமிழ் மொழி பேச்சு.
செயற்கை நுண்ணறிவு, நுண்ணறிவு, தொழில்நுட்பம்,
கணினி, அறிவியல், ஆராய்ச்சி, மென்பொருள்,
இயந்திரக் கற்றல், ஆழ்ந்த கற்றல்,
மிகப்பெரிய சாதனைகள், எதிர்கால வளர்ச்சி.
பேசப்பட்ட சொற்களை அப்படியே சரியாக எழுதவும்.
"""


def detect_language(text):

    for character in text:
        if "\u0B80" <= character <= "\u0BFF":
            return "Tamil"

    return "English"


def transcribe_audio(audio_path, language=None):

    audio_path = Path(audio_path)

    if not audio_path.exists():
        raise FileNotFoundError(
            f"Audio file not found: {audio_path}"
        )

    # Prepare Tamil vocabulary prompt only for Tamil audio.
    prompt = None

    if language == "ta":
        prompt = TAMIL_WHISPER_PROMPT

    # Send audio to Groq Whisper.
    with open(audio_path, "rb") as audio_file:

        transcription = client.audio.transcriptions.create(
            file=(audio_path.name, audio_file.read()),
            model="whisper-large-v3",
            response_format="json",
            temperature=0.0,
            language=language,
            prompt=prompt
        )

    recognized_text = transcription.text.strip()

    detected_language = detect_language(recognized_text)

    return {
        "language": detected_language,
        "text": recognized_text
    }
