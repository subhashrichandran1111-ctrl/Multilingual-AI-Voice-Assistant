
import sounddevice as sd
import soundfile as sf
from pathlib import Path


def record_audio(duration=5, output_file="audio/microphone.wav"):
    """
    Record audio from the computer microphone
    and save it as a WAV file.
    """

    sample_rate = 16000

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print("\nRecording started...")
    print("Please speak now!")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="float32"
    )

    sd.wait()

    sf.write(
        str(output_path),
        recording,
        sample_rate
    )

    print("\nRecording completed!")
    print("Audio saved at:", output_path.resolve())

    return str(output_path.resolve())
