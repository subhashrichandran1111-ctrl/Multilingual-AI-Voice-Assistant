
from pathlib import Path
from uuid import uuid4
import time

from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename

from src.speech_to_text import transcribe_audio
from src.llm_response import generate_response, clear_conversation
from src.tamil_text_correction import correct_tamil_text
from src.text_to_speech import text_to_speech

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
AUDIO_DIR = BASE_DIR / "audio"
UPLOAD_DIR = AUDIO_DIR / "uploads"

AUDIO_DIR.mkdir(exist_ok=True)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/process", methods=["POST"])
def process_audio():
    try:
        total_start = time.perf_counter()

        if "audio" not in request.files:
            return jsonify({"error": "No audio recording received."}), 400
        audio_file = request.files["audio"]
        language = request.form.get("language", "en")

        if language not in ["en", "ta"]:
            return jsonify({"error": "Unsupported language."}), 400

        if not audio_file.filename:
            return jsonify({"error": "Empty audio recording."}), 400

        # Save the browser recording
        original_name = secure_filename(audio_file.filename)
        extension = Path(original_name).suffix or ".webm"
        input_path = UPLOAD_DIR / f"{uuid4().hex}{extension}"

        audio_file.save(input_path)

        try:
            # Convert speech to text
            start = time.perf_counter()

            speech_result = transcribe_audio(
                input_path,
                language=language
            )

            stt_time = time.perf_counter() - start
            print(f"Speech recognition: {stt_time:.2f} seconds")

            recognized_text = speech_result["text"].strip()

            if not recognized_text:
                return jsonify({"error": "No speech recognized. Please try again."}), 400

            # Correct known Tamil transcription errors
            if language == "ta":
                corrected_text = correct_tamil_text(recognized_text)
                recognized_text = corrected_text

            assistant_language = "Tamil" if language == "ta" else "English"

            # Generate AI response
            start = time.perf_counter()

            ai_response = generate_response(
                recognized_text,
                assistant_language
            )

            llm_time = time.perf_counter() - start
            print(f"AI response: {llm_time:.2f} seconds")

            # Generate voice response
            language_code = "ta" if language == "ta" else "en"
            output_name = f"response_{uuid4().hex}.mp3"
            output_path = AUDIO_DIR / output_name

            start = time.perf_counter()

            text_to_speech(
                ai_response,
                language=language_code,
                output_file=str(output_path)
            )

            tts_time = time.perf_counter() - start
            print(f"Voice generation: {tts_time:.2f} seconds")

            total_time = time.perf_counter() - total_start
            print(f"TOTAL PROCESSING TIME: {total_time:.2f} seconds")

            return jsonify({
                "recognized_text": recognized_text,
                "ai_response": ai_response,
                "audio_url": f"/audio/{output_name}"
            })

        finally:
            # Remove temporary uploaded recording
            if input_path.exists():
                input_path.unlink()

    except Exception as error:
        print("Application error:", error)
        return jsonify({"error": str(error)}), 500


@app.route("/audio/<filename>")
def serve_audio(filename):
    return send_from_directory(AUDIO_DIR, filename)


@app.route("/reset", methods=["POST"])
def reset_conversation():
    clear_conversation()
    return jsonify({"message": "Conversation memory cleared."})


if __name__ == "__main__":
    app.run(debug=True)
