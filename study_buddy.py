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


def quiz_mode(codex, history):
    topic = input("Тема викторины: ").strip()
    if not topic:
        print("Темку не ввели - возвращаюсь в чат.")
        return

    quiz_thread = codex.thread_start()
    previous_question = ""

    for number in range(1, 4):
        if number == 1:
            prompt = (
                f"Ты репетитор Python. Проведи викторину на тему: {topic}. "
                "Задай один короткий вопрос. Пока не показывай ответ."
            )
        else:
            prompt = (
                f"Задай следующий вопрос викторины по теме {topic}. "
                f"Не повторяй этот вопрос: {previous_question!r}. "
                "Задай только один вопрос и не показывай ответ."
            )

        question = quiz_thread.run(prompt).final_response
        previous_question = question
        print(f"\nВопрос {number}/3: {question}")

        user_answer = input("Твой ответ: ").strip()
        if not user_answer:
            print("Пустой ответ — викторина завершена.")
            break

        feedback_prompt = (
            f"Вопрос: {question}\n"
            f"Ответ ученика: {user_answer}\n"
            "Проверь ответ. Кратко скажи, верный он или нет, "
            "объясни почему и при необходимости покажи правильный ответ."
        )
        feedback = quiz_thread.run(feedback_prompt).final_response
        print(f"\nРазбор: {feedback}")

        history.append({
            "mode": "quiz",
            "topic": topic,
            "question": question,
            "user_answer": user_answer,
            "feedback": feedback,
        })

    print("\nВикторина завершена.")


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
                print("/quiz — пройти викторину из трёх вопросов")
                print("/exit — выйти и сохранить историю")
                continue

            if question == "/new":
                if history:
                    save_history(history)
                    history = []

                thread = codex.thread_start()
                print("Начали новый диалог.")
                continue

            if question == "/quiz":
                quiz_mode(codex, history)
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
