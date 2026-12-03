
from src.text_to_speech import text_to_speech

# English test
english_text = "Hello! I am your multilingual AI assistant."

text_to_speech(
    english_text,
    language="en",
    output_file="english_response.mp3"
)

# Tamil test
tamil_text = "வணக்கம்! நான் உங்கள் செயற்கை நுண்ணறிவு உதவியாளர்."

text_to_speech(
    tamil_text,
    language="ta",
    output_file="tamil_response.mp3"
)

print("Both speech tests completed!")
