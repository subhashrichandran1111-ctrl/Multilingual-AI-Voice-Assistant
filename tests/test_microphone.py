
from src.microphone import record_audio

print("MICROPHONE TEST")

duration = int(input("Enter recording duration in seconds: "))

audio_path = record_audio(
    duration=duration,
    output_file="audio/microphone_test.wav"
)

print("\nMicrophone test successful!")
print("Saved file:", audio_path)
