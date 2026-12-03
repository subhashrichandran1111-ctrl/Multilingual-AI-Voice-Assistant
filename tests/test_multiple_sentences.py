
from src.speech_to_text import transcribe_audio
from src.tamil_text_correction import correct_tamil_text

test_files = [
    ("audio_samples/tamil_test.m4a", "ta"),
    ("audio_samples/tamil_speech.m4a", "ta"),
    ("audio_samples/english.m4a", "en"),
]

for audio_path, language in test_files:

    print("\n" + "=" * 50)
    print("Testing:", audio_path)

    try:
        result = transcribe_audio(
            audio_path,
            language=language
        )

        original_text = result["text"]

        if language == "ta":
            corrected_text = correct_tamil_text(original_text)
        else:
            corrected_text = original_text

        print("\nDetected language:", result["language"])
        print("\nOriginal transcription:")
        print(original_text)

        print("\nCorrected transcription:")
        print(corrected_text)

    except Exception as error:
        print("\nError:", error)
