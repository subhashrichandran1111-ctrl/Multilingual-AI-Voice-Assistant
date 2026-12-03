from src.speech_to_text import transcribe_audio

result = transcribe_audio(
    "audio_samples/tamil.m4a",
    language="ta"
)

print("\n===== TAMIL TRANSCRIPTION =====")
print(result["text"])