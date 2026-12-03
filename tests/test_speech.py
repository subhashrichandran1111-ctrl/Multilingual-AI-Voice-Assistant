
from src.speech_to_text import transcribe_audio


def test_audio():

    print("\nChoose an audio recording:")

    print("1. English")
    print("2. Tamil")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        audio_path = "audio_samples/english.m4a"

    elif choice == "2":
        audio_path = "audio_samples/tamil.m4a"

    else:
        print("Invalid choice!")
        return

    try:

        result = transcribe_audio(audio_path)

        print("\n===== SPEECH RECOGNITION RESULT =====")

        print("Detected Language:", result["language"])

        print("Recognised Text:", result["text"])

    except Exception as error:

        print("\nTest failed:", error)


if __name__ == "__main__":
    test_audio()
