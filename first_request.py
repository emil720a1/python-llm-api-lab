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
    messages = [
        {
            "role": "user",
            "content": "What is quantum computing? Answer in one sentence.",
        }
    ],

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
