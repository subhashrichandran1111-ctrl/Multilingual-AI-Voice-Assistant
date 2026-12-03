# Multilingual AI Voice Assistant

An AI-powered voice assistant that understands and responds in **English and Tamil** using speech recognition, local Large Language Models (LLMs), and text-to-speech technology.

## Project Overview

This project allows users to communicate with an AI assistant through their microphone. It recognizes spoken English and Tamil, generates intelligent responses, and converts the responses into natural-sounding speech.

The application provides a web interface built with Flask.

## Key Features

- English and Tamil speech recognition.
- Speech-to-text conversion using Groq Whisper.
- Tamil transcription correction.
- AI-generated responses using Ollama.
- Conversation memory for follow-up questions.
- English and Tamil text-to-speech generation.
- Live microphone recording through the browser.
- Flask-based web interface.
- Audio playback in the browser.
- Conversation reset functionality.

## Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python |
| Speech Recognition | Groq Whisper |
| AI Language Models | Ollama |
| English Model | Qwen 2.5 1.5B |
| Tamil Model | Gemma 3 4B |
| Text-to-Speech | Edge-TTS |
| Web Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Microphone Recording | Browser MediaRecorder |

## Project Architecture

1. User speaks through the browser microphone.
2. Audio is sent to the Flask backend.
3. Groq Whisper converts speech into text.
4. Tamil text correction is applied when Tamil is selected.
5. Ollama generates an AI response.
6. Edge-TTS converts the response into speech.
7. The browser displays the text and plays the generated audio.

## Project Structure

```text
multilingual-ai-voice-assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── main.py
│   ├── speech_to_text.py
│   ├── llm_response.py
│   ├── tamil_text_correction.py
│   ├── text_to_speech.py
│   ├── microphone.py
│   └── audio_player.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── tests/
├── audio_samples/
└── audio/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd multilingual-ai-voice-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Groq API key

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

### 5. Install Ollama models

Install Ollama and download the required models:

```bash
ollama pull qwen2.5:1.5b-instruct
ollama pull gemma3:4b
```

Make sure the Ollama service is running.

### 6. Run the application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

Allow microphone access when prompted.

## Future Improvements

- Improve Tamil speech recognition accuracy.
- Reduce AI response generation time.
- Add support for more Indian languages.
- Improve conversation memory management.
- Add user authentication and individual conversation histories.
- Deploy the application to a cloud platform.

## Learning Outcomes

Through this project, I explored:

- Speech recognition and audio processing.
- Multilingual NLP.
- Large Language Model integration.
- Local AI model deployment using Ollama.
- Text-to-speech systems.
- Flask backend development.
- Browser microphone integration.
- End-to-end AI application development.

## Author

subhashri c