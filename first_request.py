import os
from dotenv import load_dotenv
from anthropic import Anthropic


def main():
    load_dotenv()
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key or api_key == "your-api-key-here":
        print("API-ключ пока не задан - запрос не отправляю.")
        return

    client = Anthropic(api_key=api_key)
    messages = []

    def add_user_message(text):
        messages.append({"role": "user", "content": text})

    def add_assistant_message(text):
        messages.append({"role": "assistant", "content": text})

    add_user_message(
        "What is quantum computing? Explain it simply in two sentences.")

    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=300,
        messages=messages,
    )

    answer = response.content[0].text
    print(answer)

    add_assistant_message(answer)
    add_user_message("How is that different from an ordinary computer?")

    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=300,
        messages=messages,
    )

    print(response.content[0].text)
    print("Входных токенов:", response.usage.input_tokens)
    print("Выходных токенов:", response.usage.output_tokens)


if __name__ == "__main__":
    main()
