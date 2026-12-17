from openai_codex import Codex


def main():
    with Codex() as codex:
        thread = codex.thread_start()

        first = thread.run("Explain Python lists in two simple sentences.")
        print("First answear:", first.final_response)

        second = thread.run("Give me a short example.")
        print("Follow-up:", second.final_response)

        third = thread.run(
            "Now change that example so it removes 'banana' instead.")
        print("Third answer:", third.final_response)

        while True:
            question = input("You (or 'exit'): ")
            if question.strip().lower() == "exit":
                break

            reply = thread.run(question)
            print("Codex:", reply.final_response)


if __name__ == "__main__":
    main()
