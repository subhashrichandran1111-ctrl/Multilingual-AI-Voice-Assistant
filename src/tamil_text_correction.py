
VERIFIED_PHRASES = {
    # Common Whisper mistakes for செயற்கை நுண்ணறிவு
    "ரயர்கை நுன்னகிவு": "செயற்கை நுண்ணறிவு",
    "ரயர்கை நுன்னைவு": "செயற்கை நுண்ணறிவு",
    "ரயற் கை நுன்னயவு": "செயற்கை நுண்ணறிவு",
    "செயர்க்கையில் ஒள்ளரிவு": "செயற்கை நுண்ணறிவு",
    "செயர்க்கை நுண்ணறிவு": "செயற்கை நுண்ணறிவு",
    "ஸ்ரையற்கை நுண்ணலிவு": "செயற்கை நுண்ணறிவு",
    "ரையர்கை நுன்னைவு": "செயற்கை நுண்ணறிவு",
    "செயற்கை நுன்பு": "செயற்கை நுண்ணறிவு",
    "செயர்க்கை நுன்னரிவு": "செயற்கை நுண்ணறிவு",
    "Ἀயற்கை நுண்ணறிவு": "செயற்கை நுண்ணறிவு",
    "யोहியின்": "யோகியின்",
    "சுய சरிதம்": "சுயசரிதம்",
    "நியானம்": "ஞானம்",
    "நியाனம்": "ஞானம்",
    # Common transcription mistakes
    "வரிகிறது": "வருகிறது",
    "வரியாது": "வருகிறது",
}


def correct_tamil_text(transcribed_text):

    if not transcribed_text or not transcribed_text.strip():
        return transcribed_text

    corrected_text = transcribed_text

    for wrong, correct in VERIFIED_PHRASES.items():
        corrected_text = corrected_text.replace(wrong, correct)

    return corrected_text
