
import ctypes
from pathlib import Path


def play_audio(audio_file):
    audio_path = Path(audio_file).resolve()

    if not audio_path.exists():
        raise FileNotFoundError(
            f"Audio file not found: {audio_path}"
        )

    winmm = ctypes.WinDLL("winmm")

    def send_command(command):
        error_code = winmm.mciSendStringW(
            command, None, 0, None
        )

        if error_code != 0:
            error_message = ctypes.create_unicode_buffer(256)
            winmm.mciGetErrorStringW(
                error_code, error_message, 256
            )
            raise RuntimeError(error_message.value)

    print("\nPlaying AI voice response...")

    try:
        send_command(
            f'open "{audio_path}" type mpegvideo alias voice'
        )

        send_command("play voice wait")

        print("Audio playback completed!")

    finally:
        winmm.mciSendStringW(
            "close voice", None, 0, None
        )
