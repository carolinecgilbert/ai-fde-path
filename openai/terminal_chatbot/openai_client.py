import os
from dotenv import load_dotenv
from openai import OpenAI

from terminal_chatbot.config import MODEL, MAX_OUTPUT_TOKENS

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def stream_chat_response(messages):
    assistant_response = ""

    with client.responses.stream(
        model=MODEL,
        input=messages,
        max_output_tokens=MAX_OUTPUT_TOKENS,
    ) as stream:
        for event in stream:
            if event.type == "response.output_text.delta":
                print(event.delta, end="", flush=True)
                assistant_response += event.delta

    print()
    return assistant_response