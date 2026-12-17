import json
from datetime import datetime
from pathlib import Path

from openai_codex import Codex


def save_history(history):
    filename = f"chat_{datetime.now():%Y%m%d_%H%M%S}.json"
    path = Path(filename)
    path.write_text(
        json.dumps(history, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"История сохранена: {path}")


def main():
    history = []

    with Codex() as codex:
        thread = codex.thread_start()
        print("AI Study Buddy готов. Напиши /help для команд.")

        while True:
            question = input("\nТы: ").strip()

            if not question:
                continue

            if question == "/exit":
                if history:
                    save_history(history)
                print("Пока!")
                break

            if question == "/help":
                print("/help — список команд")
                print("/new — начать новый диалог")
                print("/exit — выйти и сохранить историю")
                continue

            if question == "/new":
                if history:
                    save_history(history)
                    history = []

                thread = codex.thread_start()
                print("Начали новый диалог.")
                continue

            try:
                reply = thread.run(question)
            except Exception as error:
                print(f"Не удалось получить ответ: {error}")
                continue

            answer = reply.final_response
            print(f"\nCodex: {answer}")

            history.append({
                "user": question,
                "assistant": answer,
            })


if __name__ == "__main__":
    main()
