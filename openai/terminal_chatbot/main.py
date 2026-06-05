from terminal_chatbot.memory import (
    create_memory,
    add_user_message,
    add_assistant_message,
    clear_memory,
)

from terminal_chatbot.openai_client import stream_chat_response


def main():
    messages = create_memory()

    print("Terminal Chatbot")
    print("Type /exit to quit, /clear to reset memory, /history to view memory.\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input == "/exit":
            print("Goodbye!")
            break

        if user_input == "/clear":
            messages = clear_memory()
            print("Memory cleared.\n")
            continue

        if user_input == "/history":
            for message in messages:
                print(f"{message['role']}: {message['content']}")
            print()
            continue

        add_user_message(messages, user_input)

        print("AI: ", end="", flush=True)
        assistant_response = stream_chat_response(messages)

        add_assistant_message(messages, assistant_response)


if __name__ == "__main__":
    main()