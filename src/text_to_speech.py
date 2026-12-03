
import asyncio
import edge_tts
import os

# Voice selection
VOICES = {
    "en": "en-US-AriaNeural",
    "ta": "ta-IN-PallaviNeural"
}


async def generate_speech(text, language="en", output_file="response.mp3"):

    if not text.strip():
        raise ValueError("Text cannot be empty")

    voice = VOICES.get(language)

    if voice is None:
        raise ValueError("Unsupported language")

    communicate = edge_tts.Communicate(
        text=text,
        voice=voice
    )

    await communicate.save(output_file)

    print(f"Audio generated successfully: {output_file}")

    return output_file


def text_to_speech(text, language="en", output_file="response.mp3"):

    return asyncio.run(
        generate_speech(text, language, output_file)
    )


if __name__ == "__main__":

    text = "Hello! Welcome to my multilingual AI voice assistant."

    text_to_speech(text, "en")
