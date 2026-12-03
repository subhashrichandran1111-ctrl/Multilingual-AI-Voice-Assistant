
from src.llm_response import (
    generate_response,
    clear_conversation
)


print("\n===== CONVERSATION MEMORY TEST =====")

# Start a fresh conversation
clear_conversation()

# First question
question1 = "What is the capital of India?"

print("\nUser:", question1)

answer1 = generate_response(
    question1,
    "English"
)

print("\nAssistant:", answer1)


# Follow-up question
question2 = "Which languages are spoken there?"

print("\nUser:", question2)

answer2 = generate_response(
    question2,
    "English"
)

print("\nAssistant:", answer2)


# Another follow-up
question3 = "Tell me one interesting fact about that city."

print("\nUser:", question3)

answer3 = generate_response(
    question3,
    "English"
)

print("\nAssistant:", answer3)


print("\n===== MEMORY TEST COMPLETED =====")
