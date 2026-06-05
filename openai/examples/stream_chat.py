import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

with client.responses.stream(
    model="gpt-5.4-nano",
    input="Count from 1 to 10, one number per line.",
    max_output_tokens=50,
) as stream:
    for event in stream:
        if event.type == "response.output_text.delta":
            print(event.delta, end="", flush=True)