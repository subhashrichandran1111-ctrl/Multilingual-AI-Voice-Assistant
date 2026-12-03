
from pathlib import Path

from src.speech_to_text import transcribe_audio
from src.llm_response import generate_response, clear_conversation
from src.text_to_speech import text_to_speech
from src.tamil_text_correction import correct_tamil_text
from src.microphone import record_audio
from src.audio_player import play_audio


BASE_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = BASE_DIR / "audio"
AUDIO_DIR.mkdir(exist_ok=True)


def process_audio(audio_path, speech_language):

    print("\nProcessing speech...")

    speech_result = transcribe_audio(
        audio_path,
        language=speech_language
    )

    user_text = speech_result["text"]
    detected_language = speech_result["language"]

    if not user_text:
        print("No speech recognized. Please try again.")
        return

    # Correct Tamil transcription
    if speech_language == "ta":

        print("\nCorrecting Tamil transcription...")

        corrected_text = correct_tamil_text(user_text)

        print("\nOriginal Tamil Text:", user_text)
        print("\nCorrected Tamil Text:", corrected_text)

        user_text = corrected_text

    print("\nDetected Language:", detected_language)
    print("Recognized Text:", user_text)

    # Use the language selected by the user for model routing
    assistant_language = (
        "Tamil" if speech_language == "ta" else "English"
    )

    print("\nGenerating AI response...")

    ai_response = generate_response(
        user_text,
        assistant_language
    )

    print("\n===== AI RESPONSE =====")
    print(ai_response)

    # Generate voice response
    print("\nGenerating voice response...")

    language_code = "ta" if assistant_language == "Tamil" else "en"

    output_file = AUDIO_DIR / f"ai_response_{language_code}.mp3"

    text_to_speech(
        ai_response,
        language=language_code,
        output_file=str(output_file)
    )

    print("\nAudio saved at:", output_file)

    # Automatically play the generated audio
    play_audio(output_file)


def run_voice_assistant():

    print("\n===================================")
    print(" MULTILINGUAL AI VOICE ASSISTANT")
    print("===================================")

    # Start a fresh conversation
    clear_conversation()

    print("\nChoose input method:")
    print("1. Audio file")
    print("2. Live microphone")

    choice = input("\nEnter your choice: ").strip()

    if choice not in ["1", "2"]:
        print("Invalid input choice.")
        return

    # Select language
    print("\nChoose language:")
    print("1. English")
    print("2. Tamil")

    language_choice = input(
        "\nEnter language choice: "
    ).strip()

    if language_choice == "1":
        speech_language = "en"
        filename = "microphone_english.wav"

    elif language_choice == "2":
        speech_language = "ta"
        filename = "microphone_tamil.wav"

    else:
        print("Invalid language choice.")
        return

    # Ask recording duration for microphone mode
    if choice == "2":

        try:
            duration = int(
                input("\nEnter recording duration in seconds: ")
            )

            if duration <= 0:
                print("Duration must be greater than zero.")
                return

        except ValueError:
            print("Please enter a valid number.")
            return

    print("\n===================================")
    print(" CONVERSATION STARTED")
    print("===================================")

    print("\nCommands:")
    print("Press Enter to start the next turn.")
    print("Type 'reset' to clear conversation memory.")
    print("Type 'exit' to stop the assistant.")

    turn = 1

    while True:

        print(f"\n========== TURN {turn} ==========")

        command = input(
            "\nPress Enter to continue, or type a command: "
        ).strip().lower()

        if command == "exit":
            print("\nEnding conversation...")
            break

        if command == "reset":
            clear_conversation()
            print("You can start a new conversation.")
            continue

        try:

            # Audio file input
            if choice == "1":

                audio_path = input(
                    "\nEnter audio file path: "
                ).strip().strip('"')

                if audio_path.lower() == "exit":
                    break

                if audio_path.lower() == "reset":
                    clear_conversation()
                    continue

            # Live microphone input
            else:

                audio_path = record_audio(
                    duration=duration,
                    output_file=str(AUDIO_DIR / filename)
                )

            process_audio(
                audio_path,
                speech_language
            )

            turn += 1

        except FileNotFoundError as error:
            print("\nFile Error:", error)

        except Exception as error:
            print("\nAn error occurred:", error)
            print("You can try again.")

    print("\n===================================")
    print(" VOICE ASSISTANT STOPPED")
    print("===================================")


if __name__ == "__main__":
    run_voice_assistant()
