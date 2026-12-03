
from src.llm_response import generate_response

text = (
    "Explain artificial intelligence "
    "in simple English in five sentences."
)

response = generate_response(text, "English")

print("\n===== ENGLISH AI RESPONSE =====")
print(response)
