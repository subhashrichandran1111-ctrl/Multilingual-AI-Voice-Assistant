
from src.speech_to_text import transcribe_audio

audio_files = [
    "audio_samples/tamil_speech.m4a",
    "audio_samples/tamil_test.m4a"
]

for audio_path in audio_files:

    print("\n==============================")
    print("Testing:", audio_path)
    print("==============================")

    try:
        result = transcribe_audio(
            audio_path,
            language="ta"
        )

        print("Detected Language:", result["language"])
        print("Recognized Text:", result["text"])

    except Exception as error:
        print("Error:", error)