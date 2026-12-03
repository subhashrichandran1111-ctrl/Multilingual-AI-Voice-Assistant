
from src.llm_response import generate_response


def test_llm():

    print("\n===== MULTILINGUAL AI ASSISTANT =====")

    print("1. English")
    print("2. Tamil")

    choice = input("\nChoose language: ").strip()

    if choice == "1":

        language = "English"

        question = input(
            "\nEnter your English question: "
        )

    elif choice == "2":

        language = "Tamil"

        question = input(
            "\nEnter your Tamil question: "
        )

    else:

        print("Invalid choice!")
        return

    print("\nGenerating AI response...")

    answer = generate_response(
        question,
        language
    )

    print("\n===== AI RESPONSE =====")

    print(answer)


if __name__ == "__main__":

    test_llm()
