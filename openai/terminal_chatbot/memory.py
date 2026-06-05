from terminal_chatbot.config import SYSTEM_PROMPT


def create_memory():
    return [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]


def add_user_message(messages, content):
    messages.append({"role": "user", "content": content})


def add_assistant_message(messages, content):
    messages.append({"role": "assistant", "content": content})


def clear_memory():
    return create_memory()