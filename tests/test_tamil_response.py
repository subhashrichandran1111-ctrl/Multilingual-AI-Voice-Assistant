
from src.llm_response import generate_response

text = (
    "செயற்கை நுண்ணறிவு இந்த உலகத்தில் "
    "மிகப்பெரிய சாதனைகளைப் புரிந்து வருகிறது. "
    "இன்னும் அது மிகப்பெரிய சாதனைகளைப் புரியும் "
    "என்பதில் ஐயமில்லை."
)

response = generate_response(text, "Tamil")

print("\n===== TAMIL AI RESPONSE =====")
print(response)
