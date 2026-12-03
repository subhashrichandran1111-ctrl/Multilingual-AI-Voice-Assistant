
from src.tamil_text_correction import correct_tamil_text

original_text = (
    "ரயர்கை நுன்னகிவு இந்த உலகத்தில் "
    "மிகவே பெரிய சாதனைகளை புரிந்து வருகிறது, "
    "இன்னும் அது மிகவே பெரிய சாதனைகளை "
    "புரியும் என்பதில் ஐயமில்லை."
)

corrected_text = correct_tamil_text(original_text)

print("\n===== ORIGINAL TRANSCRIPTION =====")
print(original_text)

print("\n===== CORRECTED TAMIL TEXT =====")
print(corrected_text)
