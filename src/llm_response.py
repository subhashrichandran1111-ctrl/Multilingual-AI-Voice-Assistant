
import requests


OLLAMA_URL = "http://localhost:11434/api/chat"

# Different models for different languages
MODELS = {
    "English": "qwen2.5:1.5b-instruct",
    "Tamil": "gemma3:4b"
}

# Store conversation history during the current session
conversation_history = []

# Keep the most recent 10 messages
MAX_HISTORY_MESSAGES = 10


def contains_tamil(text):
    return any(
        "\u0B80" <= char <= "\u0BFF"
        for char in text
    )


def language_matches(text, language):

    if language == "Tamil":
        return contains_tamil(text)

    if language == "English":
        return not contains_tamil(text)

    return True


def clear_conversation():
    """Clear previous conversation messages."""

    conversation_history.clear()

    print("Conversation history cleared.")


def ask_ollama(user_text, language, retry=False):

    model_name = MODELS.get(language)

    if not model_name:
        raise ValueError(f"Unsupported language: {language}")

    if language == "Tamil":

        system_prompt = """
நீங்கள் ஒரு சிறந்த தமிழ் AI உதவியாளர்.

விதிமுறைகள்:
1. இயல்பான, எளிய தமிழில் மட்டும் பதிலளிக்கவும்.
2. பயனரின் கேள்விக்கு நேரடியாக பதிலளிக்கவும்.
3. தெளிவான மற்றும் சரியான வாக்கியங்களைப் பயன்படுத்தவும்.
4. முந்தைய உரையாடலை நினைவில் கொண்டு தொடர்ச்சியான கேள்விகளுக்கு பதிலளிக்கவும்.
5. ஒரே கருத்தை மீண்டும் மீண்டும் கூற வேண்டாம்.
6. கேட்கப்பட்ட வாக்கியங்களின் எண்ணிக்கையைப் பின்பற்றவும்.
7. தேவையற்ற தகவல்களைச் சேர்க்க வேண்டாம்.
"""

    else:

        system_prompt = """
You are a helpful English AI assistant.

Rules:
1. Answer in simple, natural English.
2. Give relevant and accurate answers.
3. Use clear and grammatically correct sentences.
4. Remember previous conversation messages.
5. Understand follow-up questions using conversation context.
6. Avoid repeating the same information.
7. Follow the user's instructions.
"""

    if retry:

        if language == "Tamil":

            system_prompt += """
முந்தைய பதில் சரியாக இல்லை.
இப்போது தெளிவான, இயல்பான தமிழில் மட்டும் பதிலளிக்கவும்.
"""

        else:

            system_prompt += """
Your previous answer used the wrong language.
Answer clearly in English only.
"""

    # Build messages with conversation history
    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages.extend(conversation_history)

    messages.append({
        "role": "user",
        "content": user_text
    })

    payload = {
        "model": model_name,
        "messages": messages,
        "stream": False,
        "keep_alive": "10m",
        "options": {
            "temperature": 0.2,
            "num_predict": 150
        }
    }

    print(f"Using Ollama model: {model_name}")
    print("Waiting for Ollama response...")

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=300
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"].strip()


def generate_response(user_text, language="English"):

    if not user_text.strip():
        raise ValueError("User text cannot be empty.")

    language = language.capitalize()

    if language not in MODELS:
        raise ValueError(f"Unsupported language: {language}")

    # Generate the first response
    ai_response = ask_ollama(
        user_text,
        language
    )

    if not ai_response:
        raise RuntimeError("Ollama returned an empty response.")

    # Check response language
    if not language_matches(ai_response, language):

        print("Incorrect response language detected.")
        print("Retrying...")

        ai_response = ask_ollama(
            user_text,
            language,
            retry=True
        )

    if not language_matches(ai_response, language):
        raise RuntimeError(
            f"Could not generate a response in {language}."
        )

    # Save the completed conversation turn
    conversation_history.append({
        "role": "user",
        "content": user_text
    })

    conversation_history.append({
        "role": "assistant",
        "content": ai_response
    })

    # Keep only the latest messages
    if len(conversation_history) > MAX_HISTORY_MESSAGES:

        conversation_history[:] = conversation_history[
            -MAX_HISTORY_MESSAGES:
        ]

    return ai_response
