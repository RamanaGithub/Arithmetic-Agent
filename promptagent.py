import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

DEFAULT_MODEL = "gpt-4o-mini"


def query_llm(prompt: str) -> str:
    print("\n--- Flow ---")
    print("1. User prompt received")
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("2. Error: OPENAI_API_KEY not set")
        print("--- End flow ---\n")
        return "Error: Set OPENAI_API_KEY in your environment or in a .env file."

    print("2. API key loaded from environment")
    client = OpenAI(api_key=api_key)

    model = os.getenv("OPENAI_MODEL", DEFAULT_MODEL)
    print(f"3. Sending request to OpenAI (model: {model})...")

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt},
            ],
            max_tokens=256,
        )
        print("4. Response received from OpenAI")
        text = response.choices[0].message.content.strip()
        print("5. Extracted assistant message")
        print("--- End flow ---\n")
        return text
    except Exception as e:
        print(f"4. Error: {e}")
        print("--- End flow ---\n")
        return f"Error querying LLM: {e}"


def main():
    print("Welcome to the LLM Prompt Agent!")
    print("Type your prompt and get a response from the LLM.")
    print("Type 'quit' to exit.\n")

    if not os.getenv("OPENAI_API_KEY"):
        print(
            "Warning: OPENAI_API_KEY is not set. "
            "Create a .env file (see .env.example) or set the variable in your shell.\n"
        )

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSession ended. Goodbye!")
            break

        if user_input.lower() == "quit":
            print("Session ended. Goodbye!")
            break
        if not user_input:
            print("Please enter a non-empty prompt.")
            continue
        response = query_llm(user_input)
        print("LLM:", response)


if __name__ == "__main__":
    main()
